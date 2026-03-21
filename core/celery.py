import os
from celery import Celery

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'mini_quera.settings')

app = Celery('mini_quera')
app.config_from_object('django.conf:settings', namespace='CELERY')
app.autodiscover_tasks()
