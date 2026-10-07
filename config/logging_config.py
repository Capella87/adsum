"""
Custom logging configuration for Django.
Provides formatters and a monthly rotating file handler for application logs.
"""
import logging
import logging.handlers
import os
import re
import time
import pytz
from datetime import datetime
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError
from pathlib import Path


# ANSI color code pattern
ANSI_PATTERN = re.compile(r'\x1b\[[0-9;]*m')


class TimezoneAwareFormatter(logging.Formatter):
    """Formatter with timezone support and ANSI code stripping."""

    def __init__(self, fmt: str | None = None,
                 datefmt: str | None = None,
                 timezone: str = 'UTC',
                 style: str = '{'):
        super().__init__(fmt, datefmt, style=style)
        try:
            self.timezone = pytz.timezone(timezone)
        except pytz.exceptions.UnknownTimeZoneError:
            self.timezone = pytz.UTC

    def formatTime(self, record: logging.LogRecord, datefmt: str | None = None):
        """Format the time in the specified timezone."""
        dt = datetime.fromtimestamp(record.created, tz=self.timezone)
        if datefmt:
            return dt.strftime(datefmt)
        return dt.isoformat()

    def format(self, record: logging.LogRecord):
        """Format the log record and strip ANSI codes."""
        msg = super().format(record)
        # Remove ANSI color codes
        msg = ANSI_PATTERN.sub('', msg)
        return msg


class CleanFormatter(logging.Formatter):
    """Formatter that strips ANSI color codes from log messages."""

    def format(self, record: logging.LogRecord):
        """Format the log record and strip ANSI codes."""
        msg = super().format(record)
        # Remove ANSI color codes
        msg = ANSI_PATTERN.sub('', msg)
        return msg


class MonthlyRotatingFileHandler(logging.handlers.BaseRotatingHandler):
    """
    File handler that writes to one log file per calendar month.

    Given ``filename='logs/django.log'`` the handler writes to
    ``logs/django.2026-09.log`` during September 2026 and switches to
    ``logs/django.2026-10.log`` at the first record emitted in October.
    The month in the file name is the month the records belong to, and it is
    computed in ``timezone`` (an IANA name such as ``Asia/Seoul``); ``None``
    uses the local time of the machine.

    Because the file name is derived from the clock and not from a rename,
    several processes (e.g. Hypercorn workers) can share the same handler
    configuration safely: they all append to the same monthly file.

    Old monthly files are removed on start-up and after every rotation:

    * ``backupCount`` - keep at most this many past monthly files. The file
      for the current month is not counted. ``0`` disables the limit.
    * ``retentionMonths`` - delete files whose month is more than this many
      months before the current month. With ``retentionMonths=3`` in
      September, files for June through August are kept and files for May
      and earlier are removed. ``0`` disables the limit.

    Files that do not match ``<stem>.YYYY-MM<ext>`` are never touched.
    """

    def __init__(self,
                 filename: str,
                 backupCount: int = 0,
                 retentionMonths: int = 0,
                 encoding: str | None = None,
                 delay: bool =False,
                 timezone: ZoneInfo | None = None,
                 errors: str | None = None):
        if backupCount < 0 or retentionMonths < 0:
            raise ValueError('backupCount and retentionMonths must be >= 0')
        self.backupCount = backupCount
        self.retentionMonths = retentionMonths
        self.timezone = self._resolve_timezone(timezone)

        filename = os.fspath(filename)
        self.log_dir = os.path.dirname(os.path.abspath(filename))
        self.stem, self.ext = os.path.splitext(os.path.basename(filename))
        self._file_pattern = re.compile(
            rf'^{re.escape(self.stem)}\.(\d{{4}})-(\d{{2}}){re.escape(self.ext)}$'
        )

        self.current_month = self._month_of(time.time())
        self.rolloverAt = self._next_month_start(self.current_month)
        super().__init__(self._filename_for(self.current_month), 'a',
                         encoding=encoding, delay=delay, errors=errors)
        self._prune()

    # -- time helpers -------------------------------------------------------

    @staticmethod
    def _resolve_timezone(name: str | None) -> ZoneInfo | None:
        if name is None:
            return None
        try:
            return ZoneInfo(name)
        except (ZoneInfoNotFoundError, ValueError):
            return ZoneInfo('UTC')

    def _month_of(self, timestamp: float) -> tuple[int, int]:
        """Return (year, month) of a POSIX timestamp in the handler's timezone."""
        dt = datetime.fromtimestamp(timestamp, tz=self.timezone)
        return dt.year, dt.month

    def _next_month_start(self, month: tuple[int, int]) -> float:
        """Return the POSIX timestamp at which the month after ``month`` begins."""
        year, mon = month
        if mon == 12:
            year, mon = year + 1, 1
        else:
            mon += 1
        # With timezone=None the datetime is naive and timestamp() treats it as local time.
        return datetime(year, mon, 1, tzinfo=self.timezone).timestamp()

    def _filename_for(self, month: tuple[int, int]) -> str:
        year, mon = month
        return os.path.join(self.log_dir, f'{self.stem}.{year:04d}-{mon:02d}{self.ext}')

    # -- rotation -----------------------------------------------------------

    def shouldRollover(self, record: logging.LogRecord) -> bool:
        return time.time() >= self.rolloverAt

    def doRollover(self):
        if self.stream:
            self.stream.close()
            self.stream = None

        self.current_month = self._month_of(time.time())
        self.rolloverAt = self._next_month_start(self.current_month)
        self.baseFilename = self._filename_for(self.current_month)

        if not self.delay:
            self.stream = self._open()

        self._prune()

    # -- retention ----------------------------------------------------------

    def getFilesToDelete(self) -> list[str]:
        """Return the absolute paths of past monthly files that exceed the limits."""
        try:
            entries = os.listdir(self.log_dir)
        except OSError:
            return []

        current_index = self._month_index(self.current_month)
        candidates = []
        for entry in entries:
            match = self._file_pattern.match(entry)
            if match is None:
                continue
            month = (int(match.group(1)), int(match.group(2)))
            if not 1 <= month[1] <= 12 or month == self.current_month:
                continue
            candidates.append((self._month_index(month), os.path.join(self.log_dir, entry)))

        candidates.sort()  # oldest first
        to_delete = []

        if self.retentionMonths:
            keep = []
            for index, path in candidates:
                if current_index - index > self.retentionMonths:
                    to_delete.append(path)
                else:
                    keep.append((index, path))
            candidates = keep

        if self.backupCount and len(candidates) > self.backupCount:
            excess = len(candidates) - self.backupCount
            to_delete.extend(path for _, path in candidates[:excess])

        return to_delete

    @staticmethod
    def _month_index(month: tuple[int, int]) -> int:
        year, mon = month
        return year * 12 + mon

    def _prune(self):
        for path in self.getFilesToDelete():
            try:
                os.remove(path)
            except FileNotFoundError:
                # Another process pruned the same file first.
                pass
