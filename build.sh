#!/usr/bin/env bash
set -o errexit

pip install -r requirements.txt
python manage.py collectstatic --no-input
python manage.py migrate

# Create a superuser from env vars for the /admin/ login.
# No-op (|| true) on redeploys once the user already exists.
python manage.py createsuperuser --noinput || true
