from django.contrib import admin
from django.db import models
from tinymce.widgets import TinyMCE
from .models import Post, ContactInquiry

@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ('title', 'title_uz', 'category', 'published_date', 'is_published', 'created_at')
    list_filter = ('is_published', 'category', 'created_at')
    search_fields = ('title', 'title_uz', 'title_ru', 'content', 'content_uz', 'content_ru')
    prepopulated_fields = {'slug': ('title',)}
    date_hierarchy = 'created_at'
    fieldsets = (
        ('Core / English', {
            'fields': ('title', 'slug', 'subtitle', 'category', 'read_time', 'published_date', 'is_published', 'thumbnail', 'static_cover', 'excerpt', 'content')
        }),
        ('O‘zbekcha (UZ)', {
            'fields': ('title_uz', 'subtitle_uz', 'category_uz', 'excerpt_uz', 'content_uz'),
        }),
        ('Русский (RU)', {
            'fields': ('title_ru', 'subtitle_ru', 'category_ru', 'excerpt_ru', 'content_ru'),
        }),
        ('SEO Metadata', {
            'fields': ('seo_title', 'meta_description'),
            'classes': ('collapse',),
        }),
    )

    formfield_overrides = {
        models.TextField: {'widget': TinyMCE()},
    }

@admin.register(ContactInquiry)
class ContactInquiryAdmin(admin.ModelAdmin):
    list_display = ('name', 'contact', 'company', 'service', 'language', 'is_processed', 'created_at')
    list_filter = ('is_processed', 'service', 'language', 'created_at')
    search_fields = ('name', 'contact', 'company', 'message')
    readonly_fields = ('created_at',)
