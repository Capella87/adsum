from .base import *

# TLS terminates at Traefik, so Django only ever sees plain HTTP: trust the
# forwarded headers nginx passes through, or every built URL comes out as http://
SECURE_PROXY_SSL_HEADER = ('HTTP_X_FORWARDED_PROTO', 'https')
USE_X_FORWARDED_HOST = True

REST_FRAMEWORK['DEFAULT_THROTTLE_CLASSES'] = [
    'rest_framework.throttling.AnonRateThrottle',
    'rest_framework.throttling.UserRateThrottle',
]

REST_FRAMEWORK['DEFAULT_THROTTLE_RATES'] = {
    'anon': '10/day',
    'user': '1000/day',
}

# CORS settings

CORS_ALLOW_ALL_ORIGINS = False

CORS_ALLOWED_ORIGINS += [

]

CORS_ALLOW_ORIGIN_REGEXES += [

]

CORS_URLS_REGEX = ''

CORS_ALLOW_HEADERS += [

]

CORS_EXPOSE_HEADERS += [

]

CORS_ALLOW_PRIVATE_NETWORK = False


# Static file configuration for production (You may need to change docker container configuration)

STATIC_URL = 'static/'

STATIC_ROOT = BASE_DIR / 'static'

MEDIA_URL = 'media/'

MEDIA_ROOT = BASE_DIR / 'media'
