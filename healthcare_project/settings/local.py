# Local development settings
from .base import *

DEBUG = True

# Database for local development (you can use SQLite for testing)
# DATABASES = {
#     'default': {
#         'ENGINE': 'django.db.backends.sqlite3',
#         'NAME': BASE_DIR / 'db.sqlite3',
#     }
# }

# Allow all hosts in development
ALLOWED_HOSTS = ['*']

# CORS allow all origins in development
CORS_ALLOW_ALL_ORIGINS = True

# Email backend for development
EMAIL_BACKEND = 'django.core.mail.backends.console.EmailBackend'