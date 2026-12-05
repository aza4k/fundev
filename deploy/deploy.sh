#!/usr/bin/env bash
set -euo pipefail

APP_DIR=/var/www/fundev
cd "$APP_DIR"

if [ "$(id -u)" -ne 0 ]; then
    echo "Run as root: sudo bash deploy/deploy.sh" >&2
    exit 1
fi

git config --global --get-all safe.directory | grep -qx "$APP_DIR" || git config --global --add safe.directory "$APP_DIR"

if [ ! -f .env ]; then
    echo "Missing $APP_DIR/.env (copy .env.example and fill it in)." >&2
    exit 1
fi

source "$APP_DIR/venv/bin/activate"

echo "Pulling latest code..."
git pull --ff-only origin main

echo "Installing dependencies..."
pip install --quiet --upgrade pip
pip install --quiet -r requirements.txt

echo "Checking configuration..."
python manage.py check --deploy

echo "Applying migrations..."
python manage.py migrate --noinput

echo "Syncing official articles..."
python manage.py seed_fundev_content

echo "Collecting static files..."
python manage.py collectstatic --noinput --clear

mkdir -p media
chown -R www-data:www-data "$APP_DIR"
chmod 600 .env

echo "Restarting services..."
systemctl restart fundev
nginx -t
systemctl reload nginx

echo "Deployment finished."
