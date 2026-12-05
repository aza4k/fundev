from django.db import migrations, models

class Migration(migrations.Migration):

    dependencies = [
        ('blog', '0003_contactinquiry_alter_post_options_post_category_and_more'),
    ]

    operations = [
        migrations.AlterField(
            model_name='post',
            name='static_cover',
            field=models.CharField(blank=True, default='', help_text='Optional static asset path fallback', max_length=255),
        ),
    ]
