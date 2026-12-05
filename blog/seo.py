import html
import re

from django.conf import settings
from django.templatetags.static import static
from django.utils.html import strip_tags

from .i18n_data import CASE_STUDIES, SUPPORTED_LANGS, UI_STRINGS

PHONE = '+998913911801'
TELEGRAM = 'https://t.me/fundevuz'
SAME_AS = [
    'https://www.linkedin.com/company/fundev-uzbekistan/',
    'https://www.instagram.com/fundev.uz/',
    TELEGRAM,
    'https://github.com/aza4k/fundev',
]
TEAM = [
    {'name': 'Semyon Shuchkin', 'role': 'role_semyon', 'same_as': ['https://github.com/SeedyROLL', 'https://t.me/Nihilist_13']},
    {'name': 'Azamat Dúysenbaev', 'role': 'role_azamat', 'same_as': ['https://github.com/aza4k', 'https://t.me/thedurev']},
    {'name': 'Salamat Perdebaev', 'role': 'role_salamat', 'same_as': ['https://t.me/Perdebaev_design', 'https://www.behance.net/perdebevs']},
]
KNOWS_ABOUT = [
    'Web development', 'Mobile app development', 'iOS', 'Android', 'Telegram bots',
    'Artificial intelligence', 'Machine learning', 'CRM systems', 'UI/UX design',
    'Python', 'Django', 'GIS mapping', 'Cybersecurity',
]
SERVICE_KEYS = ['srv_1', 'srv_2', 'srv_3', 'srv_4', 'srv_5']
IN_LANGUAGE = {'en': 'en', 'uz': 'uz', 'ru': 'ru'}

def site_url():
    return settings.SITE_URL.rstrip('/')

def absolute(path):
    return site_url() + path

def page_url(lang, path=''):
    prefix = '' if lang == 'en' else f'/{lang}'
    return absolute(f'{prefix}/{path}')

def organization_ref():
    return {'@id': absolute('/#organization')}

def organization(lang):
    t = UI_STRINGS[lang]
    return {
        '@type': 'Organization',
        '@id': absolute('/#organization'),
        'name': 'FunDev',
        'alternateName': ['FunDev Uzbekistan', 'fundev.uz'],
        'url': absolute('/'),
        'logo': {'@type': 'ImageObject', 'url': absolute(static('images/logo-og.png'))},
        'image': absolute(static('images/logo-og.png')),
        'description': t['meta_desc'],
        'slogan': t['footer_tagline'],
        'email': settings.CONTACT_EMAIL or None,
        'telephone': PHONE,
        'address': {
            '@type': 'PostalAddress',
            'addressLocality': 'Nukus',
            'addressRegion': 'Karakalpakstan',
            'addressCountry': 'UZ',
        },
        'areaServed': {'@type': 'Country', 'name': 'Uzbekistan'},
        'knowsLanguage': ['uz', 'ru', 'en'],
        'knowsAbout': KNOWS_ABOUT,
        'contactPoint': {
            '@type': 'ContactPoint',
            'telephone': PHONE,
            'contactType': 'sales',
            'url': TELEGRAM,
            'availableLanguage': ['Uzbek', 'Russian', 'English'],
        },
        'founder': [person(member, lang) for member in TEAM[:2]],
        'employee': [person(member, lang) for member in TEAM],
        'award': [case[lang]['award'] for case in CASE_STUDIES],
        'hasOfferCatalog': {
            '@type': 'OfferCatalog',
            'name': t['srv_title'],
            'itemListElement': [
                {
                    '@type': 'Offer',
                    'itemOffered': {
                        '@type': 'Service',
                        'name': t[f'{key}_title'],
                        'description': t[f'{key}_desc'],
                        'provider': organization_ref(),
                        'areaServed': 'Uzbekistan',
                    },
                }
                for key in SERVICE_KEYS
            ],
        },
        'sameAs': SAME_AS,
    }

def person(member, lang):
    return {
        '@type': 'Person',
        'name': member['name'],
        'jobTitle': UI_STRINGS[lang][member['role']],
        'worksFor': organization_ref(),
        'sameAs': member['same_as'],
    }

def website():
    return {
        '@type': 'WebSite',
        '@id': absolute('/#website'),
        'url': absolute('/'),
        'name': 'FunDev',
        'publisher': organization_ref(),
        'inLanguage': list(SUPPORTED_LANGS),
    }

def projects(lang):
    return {
        '@type': 'ItemList',
        '@id': page_url(lang) + '#work',
        'name': UI_STRINGS[lang]['work_title'],
        'itemListElement': [
            {
                '@type': 'ListItem',
                'position': index,
                'item': {
                    '@type': 'CreativeWork',
                    'name': case[lang]['title'],
                    'description': case[lang]['summary'],
                    'genre': case[lang]['domain'],
                    'award': case[lang]['award'],
                    'dateCreated': case['year'],
                    'url': case['live_url'] or None,
                    'image': absolute(static(case['image'])),
                    'keywords': ', '.join(case['stack']),
                    'creator': organization_ref(),
                },
            }
            for index, case in enumerate(CASE_STUDIES, start=1)
        ],
    }

def breadcrumbs(lang, trail):
    return {
        '@type': 'BreadcrumbList',
        'itemListElement': [
            {'@type': 'ListItem', 'position': index, 'name': name, 'item': url}
            for index, (name, url) in enumerate(trail, start=1)
        ],
    }

def graph(*nodes):
    return {'@context': 'https://schema.org', '@graph': [clean(node) for node in nodes]}

def clean(value):
    if isinstance(value, dict):
        return {k: clean(v) for k, v in value.items() if v not in (None, '', [])}
    if isinstance(value, list):
        return [clean(v) for v in value]
    return value

def home_schema(lang):
    t = UI_STRINGS[lang]
    url = page_url(lang)
    return graph(
        organization(lang),
        website(),
        {
            '@type': 'WebPage',
            '@id': url + '#webpage',
            'url': url,
            'name': t['meta_title'],
            'description': t['meta_desc'],
            'inLanguage': IN_LANGUAGE[lang],
            'isPartOf': {'@id': absolute('/#website')},
            'about': organization_ref(),
            'mainEntity': {'@id': url + '#work'},
        },
        projects(lang),
    )

def blog_schema(lang):
    t = UI_STRINGS[lang]
    url = page_url(lang, 'blog/')
    return graph(
        {
            '@type': 'CollectionPage',
            '@id': url + '#webpage',
            'url': url,
            'name': t['blog_all_heading'],
            'description': t['blog_all_sub'],
            'inLanguage': IN_LANGUAGE[lang],
            'isPartOf': {'@id': absolute('/#website')},
            'publisher': organization_ref(),
        },
        breadcrumbs(lang, [('FunDev', page_url(lang)), (t['blog_all_heading'], url)]),
    )

def post_image(post_obj):
    if post_obj.thumbnail:
        return absolute(post_obj.thumbnail.url)
    if post_obj.static_cover:
        return absolute(static(post_obj.static_cover))
    return absolute(static('images/logo-og.png'))

def post_schema(post_obj, lang):
    t = UI_STRINGS[lang]
    fields = post_obj.card_fields(lang)
    url = page_url(lang, f'blog/{post_obj.slug}/')
    return graph(
        {
            '@type': 'BlogPosting',
            '@id': url + '#article',
            'mainEntityOfPage': url,
            'url': url,
            'headline': fields['title'][:110],
            'description': strip_tags(post_obj.meta_description or fields['excerpt'])[:300],
            'articleSection': fields['category'],
            'image': [post_image(post_obj)],
            'datePublished': post_obj.effective_date.isoformat(),
            'dateModified': post_obj.updated_at.isoformat(),
            'inLanguage': IN_LANGUAGE[lang],
            'author': organization_ref(),
            'publisher': organization_ref(),
            'isPartOf': {'@id': absolute('/#website')},
        },
        organization(lang),
        breadcrumbs(lang, [
            ('FunDev', page_url(lang)),
            (t['blog_all_heading'], page_url(lang, 'blog/')),
            (fields['title'], url),
        ]),
    )

def llms_summary(posts):
    t = UI_STRINGS['en']
    lines = [
        '# FunDev',
        '',
        f"> {t['meta_desc']}",
        '',
        'FunDev (fundev.uz) is a software development company based in Nukus, Karakalpakstan, Uzbekistan. '
        'The team builds custom websites, CRM platforms, iOS and Android mobile apps, Telegram bots, AI assistants '
        'and UI/UX design for businesses in Uzbekistan. The site is available in English, Uzbek and Russian.',
        '',
        '## Key facts',
        '',
        '- Name: FunDev',
        f'- Website: {absolute("/")}',
        '- Location: Nukus, Karakalpakstan, Uzbekistan',
        '- Phone: +998 91 391 18 01',
        f'- Telegram: {TELEGRAM}',
        '- Languages of work: Uzbek, Russian, English',
        f"- Recognition: {t['stat_1_val']} {t['stat_1_label'].lower()}, {t['stat_2_val']} {t['stat_2_label'].lower()}",
        '',
        '## Services',
        '',
    ]
    lines += [f"- {t[f'{key}_title']}: {t[f'{key}_desc']}" for key in SERVICE_KEYS]
    lines += ['', '## Projects', '']
    for case in CASE_STUDIES:
        loc = case['en']
        link = f" ({case['live_url']})" if case['live_url'] else ''
        lines.append(f"- {loc['title']}{link}: {loc['summary']} Award: {loc['award']}. Stack: {', '.join(case['stack'])}.")
    lines += ['', '## Team', '']
    lines += [f"- {m['name']} — {t[m['role']]}" for m in TEAM]
    lines += ['', '## How we work', '']
    lines += [f"{i}. {t[f'proc_{i}_title']}: {t[f'proc_{i}_desc']}" for i in range(1, 5)]
    lines += ['', '## Pages', '']
    lines += [
        f'- [Home (English)]({absolute("/")})',
        f'- [Home (Uzbek)]({absolute("/uz/")})',
        f'- [Home (Russian)]({absolute("/ru/")})',
        f'- [News and articles]({absolute("/blog/")})',
        f'- [Full text for language models]({absolute("/llms-full.txt")})',
    ]
    if posts:
        lines += ['', '## Articles', '']
        for post in posts:
            fields = post.card_fields('en')
            lines.append(f"- [{fields['title']}]({page_url('en', f'blog/{post.slug}/')}): {strip_tags(fields['excerpt']).strip()}")
    lines += ['', '## Contact', '', f'To start a project, message {TELEGRAM} or call +998 91 391 18 01.', '']
    return '\n'.join(lines)

def html_to_text(markup):
    text = re.sub(r'<a\s[^>]*href="([^"]+)"[^>]*>(.*?)</a>', lambda m: f'{m.group(2)} ({m.group(1)})', markup, flags=re.S | re.I)
    text = re.sub(r'</(span|strong|small|em|b)>', ' ', text, flags=re.I)
    text = re.sub(r'<h[2-4][^>]*>', '\n### ', text, flags=re.I)
    text = re.sub(r'<li[^>]*>', '\n- ', text, flags=re.I)
    text = re.sub(r'</(p|h[1-6]|li|ul|ol|aside|div)>|<br\s*/?>', '\n', text, flags=re.I)
    text = html.unescape(strip_tags(text))
    return '\n'.join(re.sub(r'\s+', ' ', line).strip() for line in text.splitlines() if line.strip())

def llms_full(posts):
    parts = [llms_summary(posts), '', '# Articles', '']
    for post in posts:
        fields = post.article_fields('en')
        body = html_to_text(fields['content'])
        parts += [
            f"## {fields['title']}",
            '',
            f"URL: {page_url('en', f'blog/{post.slug}/')}",
            f'Published: {post.effective_date.isoformat()}',
            f"Category: {fields['category']}",
            '',
            body,
            '',
        ]
    return '\n'.join(parts)
