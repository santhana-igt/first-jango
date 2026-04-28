"""WSGI config for the simple Django app."""
import os

from django.core.wsgi import get_wsgi_application


os.environ.setdefault("DJANGO_SETTINGS_MODULE", "simple_django_app.settings")

application = get_wsgi_application()
