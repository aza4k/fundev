from django.db import migrations, models

class Migration(migrations.Migration):

    dependencies = [
        ('blog', '0002_post_meta_description_post_seo_title'),
    ]

    operations = [
        migrations.CreateModel(
            name='ContactInquiry',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('name', models.CharField(max_length=120)),
                ('contact', models.CharField(help_text='Phone, Telegram @username, or Email', max_length=160)),
                ('company', models.CharField(blank=True, default='', max_length=120)),
                ('service', models.CharField(blank=True, default='', max_length=100)),
                ('message', models.TextField()),
                ('language', models.CharField(default='uz', max_length=8)),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('is_processed', models.BooleanField(default=False)),
            ],
            options={
                'verbose_name': 'Contact Inquiry',
                'verbose_name_plural': 'Contact Inquiries',
                'ordering': ['-created_at'],
            },
        ),
        migrations.AlterModelOptions(
            name='post',
            options={'ordering': ['-published_date', '-created_at']},
        ),
        migrations.AddField(
            model_name='post',
            name='category',
            field=models.CharField(blank=True, default='Engineering', max_length=80),
        ),
        migrations.AddField(
            model_name='post',
            name='category_ru',
            field=models.CharField(blank=True, default='', max_length=80),
        ),
        migrations.AddField(
            model_name='post',
            name='category_uz',
            field=models.CharField(blank=True, default='', max_length=80),
        ),
        migrations.AddField(
            model_name='post',
            name='content_ru',
            field=models.TextField(blank=True, default=''),
        ),
        migrations.AddField(
            model_name='post',
            name='content_uz',
            field=models.TextField(blank=True, default=''),
        ),
        migrations.AddField(
            model_name='post',
            name='excerpt_ru',
            field=models.TextField(blank=True, default=''),
        ),
        migrations.AddField(
            model_name='post',
            name='excerpt_uz',
            field=models.TextField(blank=True, default=''),
        ),
        migrations.AddField(
            model_name='post',
            name='published_date',
            field=models.DateField(blank=True, null=True),
        ),
        migrations.AddField(
            model_name='post',
            name='read_time',
            field=models.PositiveSmallIntegerField(default=4),
        ),
        migrations.AddField(
            model_name='post',
            name='static_cover',
            field=models.CharField(blank=True, default='', help_text='Optional static asset path fallback (e.g. images/covers/verdante.svg)', max_length=255),
        ),
        migrations.AddField(
            model_name='post',
            name='subtitle_ru',
            field=models.CharField(blank=True, default='', max_length=255),
        ),
        migrations.AddField(
            model_name='post',
            name='subtitle_uz',
            field=models.CharField(blank=True, default='', max_length=255),
        ),
        migrations.AddField(
            model_name='post',
            name='title_ru',
            field=models.CharField(blank=True, default='', max_length=255),
        ),
        migrations.AddField(
            model_name='post',
            name='title_uz',
            field=models.CharField(blank=True, default='', max_length=255),
        ),
    ]
