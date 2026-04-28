"""ASGI config for the simple Django app."""
import os

from django.core.asgi import get_asgi_application


os.environ.setdefault("DJANGO_SETTINGS_MODULE", "simple_django_app.settings")

application = get_asgi_application()
