{% if cookiecutter.use_celery == 'yes' %}
import os

from celery import Celery

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "{{ cookiecutter.package_name }}.settings.development")

app = Celery("{{ cookiecutter.package_name }}")

app.config_from_object("django.conf:settings", namespace="CELERY")

app.autodiscover_tasks()
{% endif %}
