from urllib.parse import urlsplit

from django.conf import settings
from django.contrib.sitemaps import Sitemap
from django.urls import reverse
from .models import Post

class SiteSitemap(Sitemap):
    def get_domain(self, site=None):
        return urlsplit(settings.SITE_URL).netloc

    def get_protocol(self, protocol=None):
        return urlsplit(settings.SITE_URL).scheme

POST_ROUTES = ('post_detail', 'post_detail_uz', 'post_detail_ru')

class PostSitemap(SiteSitemap):
    changefreq = "weekly"
    priority = 0.8

    def items(self):
        posts = Post.objects.filter(is_published=True)
        return [(route, post) for post in posts for route in POST_ROUTES]

    def location(self, item):
        route, post = item
        return reverse(route, kwargs={'slug': post.slug})

    def lastmod(self, item):
        return item[1].updated_at

class StaticViewSitemap(SiteSitemap):
    priority = 0.9
    changefreq = 'weekly'

    def items(self):
        return ['index', 'index_uz', 'index_ru', 'all_posts', 'all_posts_uz', 'all_posts_ru']

    def location(self, item):
        return reverse(item)
