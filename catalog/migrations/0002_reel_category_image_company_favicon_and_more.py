from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('catalog', '0001_initial'),
    ]

    operations = [
        migrations.CreateModel(
            name='Reel',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('title', models.CharField(max_length=150, verbose_name='Nomi')),
                ('cover', models.ImageField(upload_to='reels/', verbose_name='Muqova rasmi')),
                ('url', models.URLField(verbose_name='Video havolasi')),
                ('position', models.PositiveIntegerField(default=0, verbose_name='Tartib')),
                ('is_active', models.BooleanField(default=True, verbose_name='Ko‘rsatish')),
            ],
            options={
                'verbose_name_plural': 'Bizning Reels',
                'ordering': ['position', 'id'],
            },
        ),
        migrations.AddField(
            model_name='category',
            name='image',
            field=models.ImageField(blank=True, upload_to='categories/', verbose_name='Kategoriya rasmi'),
        ),
        migrations.AddField(
            model_name='company',
            name='favicon',
            field=models.ImageField(blank=True, upload_to='company/', verbose_name='Brauzer belgisi'),
        ),
        migrations.AddField(
            model_name='company',
            name='hero_image',
            field=models.ImageField(blank=True, upload_to='company/', verbose_name='Bosh sahifa rasmi'),
        ),
        migrations.AddField(
            model_name='company',
            name='mobile_hero_image',
            field=models.ImageField(blank=True, upload_to='company/', verbose_name='Telefon uchun bosh rasm'),
        ),
    ]
