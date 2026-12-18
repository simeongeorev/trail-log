web: gunicorn terra_log.wsgi:application
worker: celery -A terra_log worker --loglevel=info
