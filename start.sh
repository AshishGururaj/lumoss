#!/bin/bash
set -e

# Collect static files
echo "Collecting static files..."
python manage.py collectstatic --noinput || true

# Run migrations
echo "Running migrations..."
python manage.py migrate --noinput

# Start the server
echo "Starting Django server..."
# Use PORT environment variable if set, otherwise default to 8000
PORT=${PORT:-8000}
exec gunicorn cricket_platform.wsgi:application --bind 0.0.0.0:$PORT --workers 2 --timeout 120 --access-logfile - --error-logfile -

