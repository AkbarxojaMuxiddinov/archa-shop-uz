from django.db import migrations, models


DEFAULT_LINKS = [
    ("Katalog", "Каталог", "", "", "catalog", "", False),
    ("AI bog‘bon", "AI садовник", "Hovlingizga mosini topamiz", "Подберём растения для вашего двора", "ai", "✦", True),
    ("Loyihalarimiz", "Наши проекты", "Oldin va keyin", "До и после", "projects", "", False),
    ("Biz bilan aloqa", "Связаться с нами", "Telefon, Telegram, Instagram", "Телефон, Telegram, Instagram", "contact", "☎", False),
    ("YouTube kanalimiz", "Наш YouTube", "Videolarimizni ko‘ring", "Смотрите наши видео", "youtube", "▶", False),
    ("Manzilimiz", "Наш адрес", "Xarita va yo‘nalish", "Карта и маршрут", "visit", "⌖", False),
]


def create_default_links(apps, schema_editor):
    HomeLink = apps.get_model("catalog", "HomeLink")
    if HomeLink.objects.exists():
        return
    for position, (title, title_ru, subtitle, subtitle_ru, action, icon, highlight) in enumerate(DEFAULT_LINKS, start=1):
        HomeLink.objects.create(title=title, title_ru=title_ru, subtitle=subtitle, subtitle_ru=subtitle_ru, action=action, icon=icon, highlight=highlight, position=position)


class Migration(migrations.Migration):

    dependencies = [
        ('catalog', '0004_company_homepage_image_2_company_homepage_image_3_and_more'),
    ]

    operations = [
        migrations.CreateModel(
            name='HomeLink',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('title', models.CharField(max_length=80, verbose_name='Sarlavha')),
                ('title_ru', models.CharField(blank=True, max_length=80, verbose_name='Ruscha sarlavha')),
                ('subtitle', models.CharField(blank=True, help_text='Katalog uchun bo‘sh qoldirilsa, o‘simliklar soni avtomatik yoziladi.', max_length=120, verbose_name='Izoh')),
                ('subtitle_ru', models.CharField(blank=True, max_length=120, verbose_name='Ruscha izoh')),
                ('action', models.CharField(choices=[('catalog', 'Katalog sahifasi'), ('ai', 'AI bog‘bon oynasi'), ('projects', 'Loyihalar sahifasi'), ('contact', 'Biz bilan aloqa sahifasi'), ('visit', 'Manzilimiz (xarita)'), ('youtube', 'YouTube (Sayt sozlamalaridagi havola)'), ('instagram', 'Instagram (Sayt sozlamalaridagi havola)'), ('telegram', 'Telegram (Sayt sozlamalaridagi havola)'), ('phone', 'Qo‘ng‘iroq qilish'), ('url', 'Boshqa havola')], default='url', max_length=20, verbose_name='Bosilganda')),
                ('url', models.URLField(blank=True, help_text='Faqat “Boshqa havola” tanlanganda kerak.', verbose_name='Havola')),
                ('image', models.ImageField(blank=True, upload_to='home/', verbose_name='Rasm')),
                ('icon', models.CharField(blank=True, help_text='Rasm bo‘lmasa ko‘rsatiladi, masalan: ✦ ☎ ▶ ⌖', max_length=4, verbose_name='Belgi')),
                ('highlight', models.BooleanField(default=False, verbose_name='Ajratib ko‘rsatish')),
                ('position', models.PositiveIntegerField(default=0, verbose_name='Tartib')),
                ('is_active', models.BooleanField(default=True, verbose_name='Ko‘rsatish')),
            ],
            options={
                'verbose_name': 'Bosh sahifa tugmasi',
                'verbose_name_plural': 'Bosh sahifa tugmalari',
                'ordering': ['position', 'id'],
            },
        ),
        migrations.RunPython(create_default_links, migrations.RunPython.noop),
    ]
