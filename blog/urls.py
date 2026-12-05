from django.urls import path
from django.views.generic import RedirectView
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('uz/', views.index, {'lang': 'uz'}, name='index_uz'),
    path('ru/', views.index, {'lang': 'ru'}, name='index_ru'),
    path('en/', RedirectView.as_view(url='/', permanent=True, query_string=True), name='index_en'),
    path('blog/', views.all_posts, name='all_posts'),
    path('uz/blog/', views.all_posts, {'lang': 'uz'}, name='all_posts_uz'),
    path('ru/blog/', views.all_posts, {'lang': 'ru'}, name='all_posts_ru'),
    path('en/blog/', RedirectView.as_view(url='/blog/', permanent=True, query_string=True), name='all_posts_en'),
    path('blog/<slug:slug>/', views.post_detail, name='post_detail'),
    path('uz/blog/<slug:slug>/', views.post_detail, {'lang': 'uz'}, name='post_detail_uz'),
    path('ru/blog/<slug:slug>/', views.post_detail, {'lang': 'ru'}, name='post_detail_ru'),
    path('en/blog/<slug:slug>/', RedirectView.as_view(url='/blog/%(slug)s/', permanent=True), name='post_detail_en'),
    path('api/contact/', views.submit_inquiry, name='submit_inquiry'),
]
