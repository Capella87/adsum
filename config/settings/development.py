from .base import *

DEBUG = True

ALLOWED_HOSTS = ['*']

# INSTALLED_APPS += ['debug_toolbar']

INTERNAL_IPS = ['127.0.0.1', 'localhost']

# Add database query logging in debug mode
LOGGING['loggers']['django.db.backends'] = {
    'handlers': ['db_file'],
    'level': os.getenv('DJANGO_LOG_LEVEL', 'INFO'),
    'propagate': False,
}


# Spectacular settings for development
SPECTACULAR_SETTINGS['SERVE_INCLUDE_SCHEMA'] = True

# CORS settings

CORS_ALLOW_ALL_ORIGINS = True

CORS_ALLOWED_ORIGINS += [

]

CORS_ALLOW_ORIGIN_REGEXES += [

]

CORS_URLS_REGEX = ''

CORS_ALLOW_HEADERS += [

]

CORS_EXPOSE_HEADERS += [

]

CORS_ALLOW_PRIVATE_NETWORK = True


# Session settings for development

SESSION_COOKIE_SECURE = False


# CSRF settings for development

CSRF_COOKIE_SECURE = False


# Static file configuration for development

STATIC_URL = 'static/'

STATIC_ROOT = BASE_DIR / 'static'

MEDIA_URL = 'media/'

MEDIA_ROOT = BASE_DIR / 'media'
