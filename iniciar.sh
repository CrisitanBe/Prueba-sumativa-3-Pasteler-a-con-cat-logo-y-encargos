#!/bin/sh
set -e
VOL="${RAILWAY_VOLUME_MOUNT_PATH:-}"
if [ -n "$VOL" ] && [ ! -f "$VOL/db.sqlite3" ]; then
  mkdir -p "$VOL/media"
  cp db.sqlite3 "$VOL/db.sqlite3"
  [ -d media ] && cp -r media/. "$VOL/media/"
fi
python manage.py migrate --noinput
python manage.py collectstatic --noinput
exec gunicorn config.wsgi --bind 0.0.0.0:${PORT:-8000}