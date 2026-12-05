from django.db import models
from django.utils import timezone
from django.utils.text import slugify
from django.urls import reverse

class Post(models.Model):
    title = models.CharField(max_length=200)
    slug = models.SlugField(unique=True, max_length=255)
    subtitle = models.CharField(max_length=255, blank=True, null=True)
    excerpt = models.TextField(help_text="Short summary for the grid cards")
    content = models.TextField()
    thumbnail = models.ImageField(upload_to='blog_thumbnails/', blank=True, null=True)
    static_cover = models.CharField(
        max_length=255,
        blank=True,
        default='',
        help_text="Optional static asset path fallback",
    )
    category = models.CharField(max_length=80, blank=True, default='Engineering')
    category_uz = models.CharField(max_length=80, blank=True, default='')
    category_ru = models.CharField(max_length=80, blank=True, default='')
    read_time = models.PositiveSmallIntegerField(default=4)
    published_date = models.DateField(blank=True, null=True)

    title_uz = models.CharField(max_length=255, blank=True, default='')
    subtitle_uz = models.CharField(max_length=255, blank=True, default='')
    excerpt_uz = models.TextField(blank=True, default='')
    content_uz = models.TextField(blank=True, default='')

    title_ru = models.CharField(max_length=255, blank=True, default='')
    subtitle_ru = models.CharField(max_length=255, blank=True, default='')
    excerpt_ru = models.TextField(blank=True, default='')
    content_ru = models.TextField(blank=True, default='')

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    is_published = models.BooleanField(default=True)
    seo_title = models.CharField(max_length=255, blank=True, null=True, help_text="Optional SEO Title to override the default title")
    meta_description = models.TextField(blank=True, null=True, help_text="Optional Meta Description for SEO purposes")

    class Meta:
        ordering = ['-published_date', '-created_at']

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse('post_detail', kwargs={'slug': self.slug})

    @property
    def effective_date(self):
        if self.published_date:
            return self.published_date
        return self.created_at.date() if self.created_at else timezone.now().date()

    def _field(self, name, lang):
        base = getattr(self, name) or ''
        if lang == 'en':
            return base
        return getattr(self, f'{name}_{lang}', '') or base

    def article_fields(self, lang):
        return {
            'title': self._field('title', lang),
            'subtitle': self._field('subtitle', lang),
            'category': self._field('category', lang),
            'content': self._field('content', lang),
        }

    def card_fields(self, lang):
        return {
            'title': self._field('title', lang),
            'subtitle': self._field('subtitle', lang),
            'excerpt': self._field('excerpt', lang),
            'category': self._field('category', lang),
        }

    def localized(self, lang='en'):
        lang = lang if lang in ('uz', 'ru', 'en') else 'en'
        prefix = '' if lang == 'en' else f'/{lang}'
        return {
            'id': self.id,
            'slug': self.slug,
            'content': self._field('content', lang),
            'read_time': self.read_time,
            'date': self.effective_date,
            'thumbnail_url': self.thumbnail.url if self.thumbnail else '',
            'static_cover': self.static_cover,
            'url': prefix + self.get_absolute_url(),
            'translations': {code: self.card_fields(code) for code in ('uz', 'ru', 'en')},
            **self.card_fields(lang),
        }

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)

class ContactInquiry(models.Model):
    name = models.CharField(max_length=120)
    contact = models.CharField(max_length=160, help_text="Phone, Telegram @username, or Email")
    company = models.CharField(max_length=120, blank=True, default='')
    service = models.CharField(max_length=100, blank=True, default='')
    message = models.TextField()
    language = models.CharField(max_length=8, default='uz')
    created_at = models.DateTimeField(auto_now_add=True)
    is_processed = models.BooleanField(default=False)

    class Meta:
        ordering = ['-created_at']
        verbose_name = 'Contact Inquiry'
        verbose_name_plural = 'Contact Inquiries'

    def __str__(self):
        return f"{self.name} ({self.contact}) — {self.service or 'General'}"
