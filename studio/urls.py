from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.contrib.sitemaps.views import sitemap
from django.urls import include, path
from django.views.generic import RedirectView

from blog.sitemaps import PostSitemap, StaticViewSitemap
from blog.views import google_verification, llms_full_txt, llms_txt, robots_txt

sitemaps = {
    'posts': PostSitemap,
    'static': StaticViewSitemap,
}

admin.site.site_header = 'FunDev'
admin.site.site_title = 'FunDev'

urlpatterns = [
    path(settings.ADMIN_URL, admin.site.urls),
    path('sitemap.xml', sitemap, {'sitemaps': sitemaps}, name='django.contrib.sitemaps.views.sitemap'),
    path('robots.txt', robots_txt),
    path('llms.txt', llms_txt),
    path('llms-full.txt', llms_full_txt),
    path('favicon.ico', RedirectView.as_view(url=settings.STATIC_URL + 'images/brand/favicon.png', permanent=True)),
    path('', include('blog.urls')),
]

if settings.GOOGLE_VERIFICATION_FILE:
    urlpatterns.insert(0, path(settings.GOOGLE_VERIFICATION_FILE, google_verification))

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
