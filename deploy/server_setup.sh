#!/usr/bin/env bash
set -euo pipefail

APP_DIR=/var/www/fundev
REPO=https://github.com/aza4k/fundev.git
DOMAIN=fundev.uz
ADMIN_USER="${1:-thedurev}"
STAMP="$(date +%Y%m%d%H%M%S)"
BACKUP=""

if [ "$(id -u)" -ne 0 ]; then
    echo "Run as root: sudo bash server_setup.sh" >&2
    exit 1
fi

echo "Installing system packages..."
apt-get update -q
apt-get install -y -q git python3-venv python3-dev build-essential libpq-dev nginx certbot ufw fail2ban

if [ -d "$APP_DIR" ]; then
    echo "Stopping and backing up the current site..."
    systemctl stop fundev 2>/dev/null || true
    BACKUP="$APP_DIR.old-$STAMP"
    mv "$APP_DIR" "$BACKUP"
    chmod 700 "$BACKUP"
fi

echo "Cloning the repository..."
git clone --depth 1 "$REPO" "$APP_DIR"
cd "$APP_DIR"
python3 -m venv venv

if [ -n "$BACKUP" ] && [ -f "$BACKUP/.env" ]; then
    cp "$BACKUP/.env" .env
else
    cp .env.example .env
fi
if [ -n "$BACKUP" ] && [ -f "$BACKUP/db.sqlite3" ]; then
    cp -a "$BACKUP/db.sqlite3" .
fi
if [ -n "$BACKUP" ] && [ -d "$BACKUP/media" ]; then
    cp -a "$BACKUP/media" .
fi

set_env() {
    if grep -q "^$1=" .env; then
        sed -i "s|^$1=.*|$1=$2|" .env
    else
        printf '%s=%s\n' "$1" "$2" >> .env
    fi
}

set_env DJANGO_DEBUG False
set_env DJANGO_SECRET_KEY "$(python3 -c 'import secrets; print(secrets.token_urlsafe(50))')"
if ! grep -q '^DJANGO_ADMIN_URL=.\+' .env || grep -q '^DJANGO_ADMIN_URL=change-me' .env; then
    set_env DJANGO_ADMIN_URL "panel-$(python3 -c 'import secrets; print(secrets.token_hex(8))')/"
fi
set_env ALLOWED_HOSTS "$DOMAIN,www.$DOMAIN"
set_env CSRF_TRUSTED_ORIGINS "https://$DOMAIN,https://www.$DOMAIN"
set_env SITE_URL "https://$DOMAIN"
sed -i '/^DATABASE_URL=.*change-me/d; /^DJANGO_SUPERUSER_/d' .env
chmod 600 .env

echo "Configuring nginx and systemd..."
mkdir -p /var/www/certbot "/root/nginx-backup-$STAMP"
for conf in /etc/nginx/sites-enabled/*; do
    [ -e "$conf" ] || continue
    if [ "$(basename "$conf")" = default ] || { [ "$(basename "$conf")" != fundev ] && grep -q "$DOMAIN" "$conf"; }; then
        mv "$conf" "/root/nginx-backup-$STAMP/"
    fi
done

if [ ! -f "/etc/letsencrypt/live/$DOMAIN/fullchain.pem" ]; then
    echo "Requesting a TLS certificate..."
    certbot certonly --standalone -d "$DOMAIN" -d "www.$DOMAIN" \
        --pre-hook "systemctl stop nginx" --post-hook "systemctl start nginx"
fi

cp deploy/nginx-fundev.conf /etc/nginx/sites-available/fundev
ln -sf /etc/nginx/sites-available/fundev /etc/nginx/sites-enabled/fundev
cp deploy/fundev.service /etc/systemd/system/fundev.service
systemctl daemon-reload
systemctl enable fundev nginx

echo "Deploying the application..."
bash deploy/deploy.sh

echo "Enabling firewall and brute-force protection..."
for port in $(sshd -T 2>/dev/null | awk '/^port /{print $2}'); do
    ufw allow "$port/tcp"
done
ufw allow OpenSSH
ufw allow 'Nginx Full'
ufw --force enable
systemctl enable --now fail2ban

echo "Creating the admin account (you will be asked for a password)..."
if sudo -u www-data venv/bin/python manage.py shell -c "import sys; from django.contrib.auth import get_user_model; sys.exit(0 if get_user_model().objects.filter(username='$ADMIN_USER').exists() else 1)"; then
    sudo -u www-data venv/bin/python manage.py changepassword "$ADMIN_USER"
else
    sudo -u www-data venv/bin/python manage.py createsuperuser --username "$ADMIN_USER"
fi

echo
echo "Done. Site: https://$DOMAIN"
echo "Admin: https://$DOMAIN/$(grep '^DJANGO_ADMIN_URL=' .env | cut -d= -f2-)"
if [ -n "$BACKUP" ]; then echo "Old site backup: $BACKUP"; fi
