from .base import *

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
