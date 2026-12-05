<div align="center">

<img src="static/images/brand/logo-dark.webp" alt="FunDev" height="56"/>

# FunDev

**Custom websites, mobile apps, Telegram bots and AI solutions — built in Nukus, Uzbekistan.**

[fundev.uz](https://fundev.uz) · [Telegram](https://t.me/fundevuz) · [Instagram](https://www.instagram.com/fundev.uz/) · [LinkedIn](https://www.linkedin.com/company/fundev-uzbekistan/)

![Python](https://img.shields.io/badge/Python-3.10+-3776AB?logo=python&logoColor=white)
![Django](https://img.shields.io/badge/Django-5.2-092E20?logo=django&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-6E6CFE)
![Languages](https://img.shields.io/badge/i18n-EN%20%C2%B7%20UZ%20%C2%B7%20RU-6E6CFE)

<img src="static/images/hero/hero-wide.webp" alt="FunDev website hero" width="100%"/>

</div>

## About

This repository contains the source code of [fundev.uz](https://fundev.uz), the company website of FunDev — a software development team from Nukus, Karakalpakstan. The site presents our services, award-winning projects, team and news in three languages.

## Features

- **Three languages** — English at `/`, Uzbek at `/uz/`, Russian at `/ru/`, with instant client-side switching and proper `hreflang` tags
- **Portfolio** — filterable case studies: StudyAi, EnkiVision, HealD, Verdanté, GuarDy
- **Interactive builder** — pick modules (website, bot, app, AI, CRM, payments) and get a live system diagram with an estimated timeline
- **News** — trilingual articles managed in the Django admin with a TinyMCE editor and cited sources
- **Contact form** — saved to the database and forwarded to Telegram, with honeypot and per-IP rate limiting
- **Seasonal mode** — New Year decorations in the navbar from 1 December to 14 January
- **SEO** — schema.org graph (Organization, WebSite, projects, BlogPosting, breadcrumbs), sitemap, canonical URLs, Open Graph
- **AI discovery** — [`/llms.txt`](https://fundev.uz/llms.txt) and [`/llms-full.txt`](https://fundev.uz/llms-full.txt), explicit rules for AI crawlers in `robots.txt`

## Tech stack

| Layer | Tools |
|---|---|
| Backend | Python, Django 5.2, PostgreSQL or SQLite |
| Frontend | Django templates, vanilla JavaScript, CSS |
| Content | django-tinymce, Pillow |
| Serving | Gunicorn, Nginx, WhiteNoise, Let's Encrypt |

## Project structure

```
blog/            pages, articles, contact API, SEO, security middleware
  i18n_data.py   interface translations and case studies
  seo.py         schema.org data and llms.txt content
  management/    seed_fundev_content command for official articles
studio/          Django settings and URL configuration
templates/       base layout, pages and partials
static/          styles, script and images
deploy/          nginx, systemd and deployment scripts
```

## Getting started

```bash
git clone https://github.com/aza4k/fundev.git
cd fundev
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
```

Set `DJANGO_DEBUG=True` in `.env` for local development, then:

```bash
python manage.py migrate
python manage.py seed_fundev_content
python manage.py createsuperuser
python manage.py runserver
```

Open http://127.0.0.1:8000. The admin lives at `/admin/` unless `DJANGO_ADMIN_URL` is set.

## Configuration

All settings come from environment variables (see [`.env.example`](.env.example)).

| Variable | Purpose |
|---|---|
| `DJANGO_DEBUG` | `True` only for local development |
| `DJANGO_SECRET_KEY` | Required in production |
| `DJANGO_ADMIN_URL` | Hidden path for the admin panel |
| `ALLOWED_HOSTS`, `CSRF_TRUSTED_ORIGINS` | Domains the site answers on |
| `DATABASE_URL` | PostgreSQL connection; SQLite is used when empty |
| `TELEGRAM_BOT_TOKEN`, `TELEGRAM_CHAT_ID` | Where contact requests are forwarded |
| `SITE_URL` | Canonical origin for sitemap and structured data |
| `GOOGLE_SITE_VERIFICATION`, `YANDEX_VERIFICATION`, `BING_SITE_VERIFICATION` | Search console ownership tags |
| `FESTIVE_MODE` | `auto`, `on` or `off` |
| `CONTACT_RATE_LIMIT`, `CONTACT_RATE_WINDOW` | Contact form limits per IP |

## Tests

```bash
DJANGO_DEBUG=True python manage.py test blog
```

## Deployment

First install on a fresh Ubuntu server (run as root):

```bash
curl -fsSL https://raw.githubusercontent.com/aza4k/fundev/main/deploy/server_setup.sh -o server_setup.sh
bash server_setup.sh <admin-username>
```

Later updates:

```bash
cd /var/www/fundev && bash deploy/deploy.sh
```

## Security

- Strict Content Security Policy, HSTS, `X-Frame-Options: DENY`, Permissions-Policy
- Secure, HttpOnly, SameSite cookies; HTTPS-only in production
- Hidden admin URL and 12+ character passwords
- Rate-limited contact endpoint with input length limits
- Hardened systemd unit and nginx rules for uploaded media

Found a vulnerability? Please read [SECURITY.md](SECURITY.md).

## Team

| | Role |
|---|---|
| [Semyon Shuchkin](https://github.com/SeedyROLL) | CEO & Software Developer |
| [Azamat Dúysenbaev](https://github.com/aza4k) | Backend & AI Developer |
| [Salamat Perdebaev](https://www.behance.net/perdebevs) | Graphic & UI/UX Designer |

## License

[MIT](LICENSE) © FunDev
