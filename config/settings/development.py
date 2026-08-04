from .base import *

DEBUG = True

ALLOWED_HOSTS = ['*']

# INSTALLED_APPS += ['debug_toolbar']

INTERNAL_IPS = ['127.0.0.1', 'localhost']

# Add database query logging in debug mode
LOGGING['loggers']['django.db.backends'] = {
    'handlers': ['console', 'db_file'],
    'level': os.getenv('DJANGO_LOG_LEVEL', 'INFO'),
    'propagate': False,
}
