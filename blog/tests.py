import json

from django.core.cache import cache
from django.core.management import call_command
from django.test import Client, TestCase, override_settings

from blog.i18n_data import CASE_STUDIES
from blog.middleware import INLINE_SCRIPT
from blog.models import ContactInquiry, Post

class FundevSiteTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        call_command('seed_fundev_content')

    def setUp(self):
        cache.clear()
        self.client = Client()

    def test_seeded_articles_exist(self):
        self.assertEqual(Post.objects.filter(is_published=True).count(), 6)

    def test_index_renders_all_three_languages(self):
        for path, expected in [
            ('/', 'We build modern'),
            ('/uz/', 'Biznesingiz uchun zamonaviy'),
            ('/ru/', 'Создаём современные'),
        ]:
            resp = self.client.get(path)
            self.assertEqual(resp.status_code, 200)
            self.assertContains(resp, expected)
            self.assertContains(resp, 'StudyAi')
            self.assertContains(resp, 'EnkiVision')
            self.assertContains(resp, 'HealD')
            self.assertContains(resp, 'Verdanté')
            self.assertContains(resp, 'GuarDy')
            self.assertContains(resp, 'https://study-ai.uz')
            self.assertContains(resp, 'https://heald.vercel.app')

    def test_blog_list_and_detail_multilingual(self):
        resp_list = self.client.get('/ru/blog/')
        self.assertEqual(resp_list.status_code, 200)
        self.assertContains(resp_list, 'Новости и статьи')

        resp_detail = self.client.get('/uz/blog/study-ai-adaptive-learning-platform/')
        self.assertEqual(resp_detail.status_code, 200)
        self.assertContains(resp_detail, 'StudyAi')

    def test_contact_inquiry_submission(self):
        resp = self.client.post(
            '/api/contact/',
            data=json.dumps({
                'name': 'Jasur',
                'contact': '@jasur',
                'company': 'Acme',
                'service': 'Telegram Bot / AI',
                'message': 'Telegram bot kerak',
                'lang': 'uz',
            }),
            content_type='application/json',
        )
        self.assertEqual(resp.status_code, 200)
        self.assertTrue(resp.json()['ok'])
        self.assertEqual(ContactInquiry.objects.count(), 1)

    def test_contact_honeypot_is_silently_dropped(self):
        resp = self.client.post(
            '/api/contact/',
            data=json.dumps({'name': 'Bot', 'contact': 'x', 'message': 'spam', 'website': 'http://spam'}),
            content_type='application/json',
        )
        self.assertEqual(resp.status_code, 200)
        self.assertEqual(ContactInquiry.objects.count(), 0)

    def test_contact_rejects_non_object_json(self):
        resp = self.client.post('/api/contact/', data='[1, 2]', content_type='application/json')
        self.assertEqual(resp.status_code, 400)

    def test_i18n_bundle_cannot_break_out_of_script(self):
        post = Post.objects.filter(is_published=True).first()
        post.title_uz = '</script><script>alert(1)</script>'
        post.save()
        resp = self.client.get('/uz/')
        self.assertNotContains(resp, '</script><script>alert(1)')
        self.assertContains(resp, '\\u003c/script\\u003e')

    def test_sitemap_lists_localized_urls(self):
        resp = self.client.get('/sitemap.xml')
        self.assertEqual(resp.status_code, 200)
        self.assertContains(resp, '/ru/blog/study-ai-adaptive-learning-platform/')
        self.assertContains(resp, '/uz/blog/')
        self.assertNotContains(resp, '/en/')

    def test_english_is_default_and_en_prefix_redirects(self):

        self.client.cookies['fundev_lang'] = 'ru'
        resp = self.client.get('/')
        self.assertContains(resp, '<html lang="en"')
        self.assertContains(resp, 'href="/blog/"')
        self.assertRedirects(self.client.get('/en/'), '/', status_code=301)
        self.assertRedirects(
            self.client.get('/en/blog/study-ai-adaptive-learning-platform/'),
            '/blog/study-ai-adaptive-learning-platform/', status_code=301)
        uz = self.client.get('/uz/')
        self.assertContains(uz, 'href="/uz/blog/"')
        self.assertContains(uz, 'href="/uz/blog/study-ai-adaptive-learning-platform/"')

    def test_articles_cite_external_sources(self):
        for path, src in [
            ('/blog/enkivision-green-digital-central-asia/', 'https://startupbase.uz/en/news/winners-of-the-regional-hackathon-announced-at-gsm'),
            ('/uz/blog/heald-clinical-ai-healthtech/', 'https://kun.uz/news/2025/10/03/nukusda-sogliqni-saqlash-sohasida-ai-hackathon-boshlandi'),
            ('/ru/blog/study-ai-adaptive-learning-platform/', 'https://t.me/ITPark_Kr/3994'),
        ]:
            resp = self.client.get(path)
            self.assertContains(resp, 'class="article-sources"')
            self.assertContains(resp, src)

    def test_contact_rejects_get_and_non_string_fields(self):
        self.assertEqual(self.client.get('/api/contact/').status_code, 405)
        resp = self.client.post(
            '/api/contact/',
            data=json.dumps({'name': ['x'], 'contact': 5, 'message': {'a': 1}, 'website': 0}),
            content_type='application/json',
        )
        self.assertEqual(resp.status_code, 200)

    @override_settings(CONTACT_RATE_LIMIT=2)
    def test_contact_is_rate_limited_per_ip(self):
        body = json.dumps({'name': 'A', 'contact': '@a', 'message': 'hi', 'lang': 'en'})
        codes = [
            self.client.post('/api/contact/', data=body, content_type='application/json').status_code
            for _ in range(3)
        ]
        self.assertEqual(codes, [200, 200, 429])
        self.assertEqual(ContactInquiry.objects.count(), 2)

    def test_security_headers_and_csp_hash_match_inline_script(self):
        resp = self.client.get('/')
        self.assertContains(resp, f'<script>{INLINE_SCRIPT}</script>')
        self.assertIn("script-src 'self' 'sha256-", resp['Content-Security-Policy'])
        self.assertIn("frame-ancestors 'none'", resp['Content-Security-Policy'])
        self.assertIn('camera=()', resp['Permissions-Policy'])
        self.assertEqual(resp['X-Frame-Options'], 'DENY')

    def test_unused_endpoints_are_gone(self):
        self.assertEqual(self.client.get('/tinymce/compressor/').status_code, 404)
        self.assertEqual(self.client.get('/', {'lang': 'ru'}).context['lang'], 'en')

    def test_localized_canonical_on_blog_detail(self):
        resp = self.client.get('/ru/blog/study-ai-adaptive-learning-platform/')
        self.assertContains(resp, 'rel="canonical" href="https://fundev.uz/ru/blog/study-ai-adaptive-learning-platform/"')

    def _schema(self, url):
        html = self.client.get(url).content.decode()
        raw = html.split('<script type="application/ld+json">', 1)[1].split('</script>', 1)[0]
        return {node['@type']: node for node in json.loads(raw)['@graph']}

    def test_structured_data_describes_company_and_articles(self):
        home = self._schema('/ru/')
        self.assertEqual(home['Organization']['name'], 'FunDev')
        self.assertEqual(home['WebPage']['inLanguage'], 'ru')
        self.assertEqual(len(home['ItemList']['itemListElement']), len(CASE_STUDIES))
        article = self._schema('/blog/study-ai-adaptive-learning-platform/')
        self.assertIn('BlogPosting', article)
        self.assertEqual(len(article['BreadcrumbList']['itemListElement']), 3)

    def test_ai_discovery_files(self):
        robots = self.client.get('/robots.txt').content.decode()
        self.assertIn('User-agent: GPTBot', robots)
        self.assertIn('User-agent: ClaudeBot', robots)
        self.assertIn('Sitemap: https://fundev.uz/sitemap.xml', robots)
        summary = self.client.get('/llms.txt')
        self.assertEqual(summary['Content-Type'], 'text/plain; charset=utf-8')
        self.assertContains(summary, '# FunDev')
        self.assertContains(summary, 'StudyAi')
        full = self.client.get('/llms-full.txt').content.decode()
        self.assertIn('t.me/ITPark_Kr', full)
        self.assertNotIn('<p>', full)

    @override_settings(SITE_VERIFICATION={'google-site-verification': 'abc123'})
    def test_search_console_meta_tag(self):
        self.assertContains(self.client.get('/'), '<meta name="google-site-verification" content="abc123"/>')
