"""
Custom logging configuration for Django.
Provides file handlers for application logs.
"""
import logging
import logging.handlers
import os
import re
import zoneinfo
from datetime import datetime

# ANSI color code pattern
ANSI_PATTERN = re.compile(r'\x1b\[[0-9;]*m')


def namer(name):
    """
    Rename log files with timestamp when rotating.
    Converts django.2026-08-04.log to django.2026-08-04_12-30-45.log
    """
    base, ext = os.path.splitext(name)
    timestamp = datetime.now().strftime('%Y-%m-%d_%H-%M-%S')
    return f'{base}.{timestamp}{ext}'


class TimezoneAwareFormatter(logging.Formatter):
    """Formatter with timezone support and ANSI code stripping."""

    def __init__(self, fmt=None, datefmt=None, timezone='UTC', style='{'):
        super().__init__(fmt, datefmt, style=style)
        try:
            self.timezone = zoneinfo.ZoneInfo(timezone)
        except zoneinfo.ZoneInfoNotFoundError:
            self.timezone = zoneinfo.ZoneInfo('UTC')

    def formatTime(self, record, datefmt=None):
        """Format the time in the specified timezone."""
        dt = datetime.fromtimestamp(record.created, tz=self.timezone)
        if datefmt:
            return dt.strftime(datefmt)
        return dt.isoformat()

    def format(self, record):
        """Format the log record and strip ANSI codes."""
        msg = super().format(record)
        # Remove ANSI color codes
        msg = ANSI_PATTERN.sub('', msg)
        return msg


class CleanFormatter(logging.Formatter):
    """Formatter that strips ANSI color codes from log messages."""

    def format(self, record):
        """Format the log record and strip ANSI codes."""
        msg = super().format(record)
        # Remove ANSI color codes
        msg = ANSI_PATTERN.sub('', msg)
        return msg


class CustomTimedRotatingFileHandler(logging.handlers.TimedRotatingFileHandler):
    """TimedRotatingFileHandler that accepts a namer function during initialization."""

    def __init__(self, filename, when='h', interval=1, backupCount=0,
                 encoding=None, delay=False, utc=False, atTime=None, namer=None):
        super().__init__(filename, when, interval, backupCount, encoding, delay, utc, atTime)
        if namer is not None:
            self.namer = namer
