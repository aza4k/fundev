import json
import logging
import os
import urllib.parse
import urllib.request

from django.conf import settings
from django.core.cache import cache
from django.core.paginator import Paginator
from django.http import HttpResponse, JsonResponse
from django.shortcuts import get_object_or_404, render
from django.views.decorators.http import require_GET, require_POST

from .i18n_data import CASE_STUDIES, DEFAULT_LANG, SUPPORTED_LANGS, UI_STRINGS
from .models import ContactInquiry, Post
from .seo import blog_schema, home_schema, llms_full, llms_summary, post_schema

logger = logging.getLogger(__name__)

FIELD_LIMITS = {
    'name': 120,
    'contact': 160,
    'company': 120,
    'service': 100,
    'message': 3000,
}

def _safe_json(data):
    return (
        json.dumps(data, ensure_ascii=False)
        .replace('<', '\\u003c')
        .replace('>', '\\u003e')
        .replace('&', '\\u0026')
        .replace(' ', '\\u2028')
        .replace(' ', '\\u2029')
    )

def _resolve_lang(url_lang):
    if url_lang in SUPPORTED_LANGS:
        return url_lang
    return DEFAULT_LANG

def _home_url(lang):
    return '/' if lang == DEFAULT_LANG else f'/{lang}/'

def _lang_prefix(lang):
    return '' if lang == DEFAULT_LANG else f'/{lang}'

def _base_context(lang, bundle, **extra):
    context = {
        'lang': lang,
        'lp': _lang_prefix(lang),
        't': UI_STRINGS[lang],
        'nav_base': _home_url(lang),
        'i18n_bundle_json': _safe_json(bundle),
    }
    context.update(extra)
    return context

def _localized_cases(lang):
    items = []
    for case in CASE_STUDIES:
        loc = case.get(lang, case['en'])
        items.append({
            'id': case['id'],
            'slug': case['slug'],
            'filter': case['filter'],
            'year': case['year'],
            'image': case['image'],
            'live_url': case['live_url'],
            'stack': case['stack'],
            'award': loc['award'],
            'title': loc['title'],
            'domain': loc['domain'],
            'summary': loc['summary'],
            'translations': {code: case[code] for code in SUPPORTED_LANGS},
        })
    return items

@require_GET
def index(request, lang=None):
    active_lang = _resolve_lang(lang)
    posts = [p.localized(active_lang) for p in Post.objects.filter(is_published=True)[:3]]
    cases = _localized_cases(active_lang)
    bundle = {
        'ui': UI_STRINGS,
        'cases': {c['id']: c['translations'] for c in cases},
        'posts': {str(p['id']): p['translations'] for p in posts},
    }
    context = _base_context(
        active_lang, bundle, nav_base='', cases=cases, posts=posts,
        schema_json=_safe_json(home_schema(active_lang)),
    )
    return render(request, 'index.html', context)

@require_GET
def all_posts(request, lang=None):
    active_lang = _resolve_lang(lang)
    paginator = Paginator(Post.objects.filter(is_published=True), 9)
    page_obj = paginator.get_page(request.GET.get('page'))
    posts = [p.localized(active_lang) for p in page_obj.object_list]
    bundle = {
        'ui': UI_STRINGS,
        'posts': {str(p['id']): p['translations'] for p in posts},
    }
    context = _base_context(
        active_lang, bundle, active_nav='journal', page_obj=page_obj, posts=posts,
        schema_json=_safe_json(blog_schema(active_lang)),
    )
    return render(request, 'all_posts.html', context)

@require_GET
def post_detail(request, slug, lang=None):
    active_lang = _resolve_lang(lang)
    post_obj = get_object_or_404(Post, slug=slug, is_published=True)
    related = [
        rp.localized(active_lang)
        for rp in Post.objects.filter(is_published=True).exclude(id=post_obj.id)[:3]
    ]
    bundle = {
        'ui': UI_STRINGS,
        'article': {code: post_obj.article_fields(code) for code in SUPPORTED_LANGS},
        'posts': {str(rp['id']): rp['translations'] for rp in related},
    }
    context = _base_context(
        active_lang,
        bundle,
        active_nav='journal',
        post_obj=post_obj,
        post=post_obj.localized(active_lang),
        related_posts=related,
        schema_json=_safe_json(post_schema(post_obj, active_lang)),
    )
    return render(request, 'blog_detail.html', context)

def _client_ip(request):
    return request.META.get('HTTP_X_REAL_IP') or request.META.get('REMOTE_ADDR', 'unknown')

def _rate_limited(request):
    key = f'contact-rate:{_client_ip(request)}'
    if cache.add(key, 1, settings.CONTACT_RATE_WINDOW):
        return False
    try:
        count = cache.incr(key)
    except ValueError:
        cache.set(key, 1, settings.CONTACT_RATE_WINDOW)
        return False
    return count > settings.CONTACT_RATE_LIMIT

def _notify_telegram(inquiry):
    token = os.environ.get('TELEGRAM_BOT_TOKEN', '').strip()
    chat_id = os.environ.get('TELEGRAM_CHAT_ID', '').strip()
    if not token or not chat_id:
        return
    text = (
        f'Yangi murojaat — fundev.uz (#{inquiry.id})\n\n'
        f'Ism: {inquiry.name}\n'
        f'Aloqa: {inquiry.contact}\n'
        f'Kompaniya: {inquiry.company or "-"}\n'
        f'Xizmat: {inquiry.service or "-"}\n'
        f'Til: {inquiry.language.upper()}\n\n'
        f'Xabar:\n{inquiry.message}'
    )
    data = urllib.parse.urlencode({'chat_id': chat_id, 'text': text}).encode('utf-8')
    request = urllib.request.Request(f'https://api.telegram.org/bot{token}/sendMessage', data=data)
    try:
        with urllib.request.urlopen(request, timeout=4):
            pass
    except Exception:
        logger.warning('Telegram notification failed for inquiry #%s', inquiry.id)

@require_POST
def submit_inquiry(request):
    try:
        payload = json.loads(request.body.decode('utf-8'))
    except (ValueError, UnicodeDecodeError):
        payload = request.POST
    if not hasattr(payload, 'get'):
        payload = {}

    lang = str(payload.get('lang') or DEFAULT_LANG).strip().lower()
    if lang not in SUPPORTED_LANGS:
        lang = DEFAULT_LANG
    strings = UI_STRINGS[lang]

    if str(payload.get('website') or '').strip():
        return JsonResponse({'ok': True, 'message': strings['form_success']})

    if _rate_limited(request):
        return JsonResponse({'ok': False, 'error': strings['form_rate_limited']}, status=429)

    fields = {
        name: str(payload.get(name) or '').strip()[:limit]
        for name, limit in FIELD_LIMITS.items()
    }
    if not fields['name'] or not fields['contact'] or not fields['message']:
        return JsonResponse({'ok': False, 'error': strings['form_error']}, status=400)

    inquiry = ContactInquiry.objects.create(language=lang, **fields)
    _notify_telegram(inquiry)
    return JsonResponse({'ok': True, 'message': strings['form_success']})

AI_CRAWLERS = (
    'GPTBot', 'OAI-SearchBot', 'ChatGPT-User', 'ClaudeBot', 'Claude-SearchBot', 'Claude-User',
    'anthropic-ai', 'PerplexityBot', 'Perplexity-User', 'Google-Extended', 'Applebot-Extended',
    'Amazonbot', 'meta-externalagent', 'cohere-ai', 'DuckAssistBot', 'MistralAI-User',
)

def _text(content):
    response = HttpResponse(content, content_type='text/plain; charset=utf-8')
    response['Cache-Control'] = 'public, max-age=3600'
    return response

@require_GET
def robots_txt(request):
    site = settings.SITE_URL
    lines = ['User-agent: *', 'Allow: /', 'Disallow: /api/', '']
    for bot in AI_CRAWLERS:
        lines += [f'User-agent: {bot}', 'Allow: /', 'Disallow: /api/', '']
    lines += [f'Sitemap: {site}/sitemap.xml', '']
    return _text('\n'.join(lines))

@require_GET
def llms_txt(request):
    return _text(llms_summary(Post.objects.filter(is_published=True)))

@require_GET
def llms_full_txt(request):
    return _text(llms_full(Post.objects.filter(is_published=True)))

@require_GET
def google_verification(request):
    return _text(f'google-site-verification: {settings.GOOGLE_VERIFICATION_FILE}')
