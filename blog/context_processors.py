import os

from django.conf import settings
from django.utils import timezone

OG_LOCALES = {'en': 'en_US', 'uz': 'uz_UZ', 'ru': 'ru_RU'}

def season(request):
    mode = os.environ.get('FESTIVE_MODE', 'auto').strip().lower()
    if mode in ('on', 'off'):
        return {'festive': mode == 'on'}
    today = timezone.localdate()
    return {'festive': (today.month == 12) or (today.month == 1 and today.day <= 14)}

def seo(request):
    return {
        'site_url': settings.SITE_URL,
        'site_verification': [(name, value) for name, value in settings.SITE_VERIFICATION.items() if value],
        'og_locales': OG_LOCALES,
    }
