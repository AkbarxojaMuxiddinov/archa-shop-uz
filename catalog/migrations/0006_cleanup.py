import django.core.validators
import django.db.models.deletion
from django.db import migrations, models


def remove_project_links(apps, schema_editor):
    apps.get_model("catalog", "HomeLink").objects.filter(action="projects").delete()


class Migration(migrations.Migration):

    dependencies = [
        ('catalog', '0005_homelink'),
    ]

    operations = [
        migrations.RunPython(remove_project_links, migrations.RunPython.noop),
        migrations.RemoveField(
            model_name='projectimage',
            name='project',
        ),
        migrations.RemoveField(
            model_name='company',
            name='homepage_project',
        ),
        migrations.DeleteModel(
            name='Reel',
        ),
        migrations.DeleteModel(
            name='Service',
        ),
        migrations.AlterModelOptions(
            name='category',
            options={'ordering': ['name'], 'verbose_name': 'Kategoriya', 'verbose_name_plural': 'Kategoriyalar'},
        ),
        migrations.AlterModelOptions(
            name='company',
            options={'verbose_name': 'Sayt sozlamalari', 'verbose_name_plural': 'Sayt sozlamalari'},
        ),
        migrations.AlterModelOptions(
            name='product',
            options={'ordering': ['-created_at', '-id'], 'verbose_name': 'Mahsulot', 'verbose_name_plural': 'Mahsulotlar'},
        ),
        migrations.AlterModelOptions(
            name='productimage',
            options={'ordering': ['id'], 'verbose_name': 'Qo‘shimcha rasm', 'verbose_name_plural': 'Qo‘shimcha rasmlar'},
        ),
        migrations.RemoveField(
            model_name='company',
            name='hero_image',
        ),
        migrations.RemoveField(
            model_name='company',
            name='homepage_image_2',
        ),
        migrations.RemoveField(
            model_name='company',
            name='homepage_image_3',
        ),
        migrations.RemoveField(
            model_name='company',
            name='mobile_hero_image',
        ),
        migrations.RemoveField(
            model_name='homelink',
            name='icon',
        ),
        migrations.AlterField(
            model_name='category',
            name='image',
            field=models.ImageField(blank=True, upload_to='categories/', verbose_name='Rasm'),
        ),
        migrations.AlterField(
            model_name='category',
            name='is_active',
            field=models.BooleanField(default=True, verbose_name='Saytda ko‘rsatish'),
        ),
        migrations.AlterField(
            model_name='category',
            name='name',
            field=models.CharField(max_length=100, verbose_name='Nomi'),
        ),
        migrations.AlterField(
            model_name='category',
            name='name_ru',
            field=models.CharField(blank=True, max_length=200, verbose_name='Ruscha nomi'),
        ),
        migrations.AlterField(
            model_name='category',
            name='slug',
            field=models.SlugField(unique=True, verbose_name='Havola nomi'),
        ),
        migrations.AlterField(
            model_name='company',
            name='about',
            field=models.TextField(blank=True, verbose_name='Biz haqimizda'),
        ),
        migrations.AlterField(
            model_name='company',
            name='address',
            field=models.CharField(max_length=255, verbose_name='Manzil'),
        ),
        migrations.AlterField(
            model_name='company',
            name='instagram_url',
            field=models.URLField(blank=True, verbose_name='Instagram'),
        ),
        migrations.AlterField(
            model_name='company',
            name='logo',
            field=models.ImageField(blank=True, upload_to='company/', verbose_name='Logotip'),
        ),
        migrations.AlterField(
            model_name='company',
            name='map_url',
            field=models.URLField(blank=True, verbose_name='Xarita havolasi'),
        ),
        migrations.AlterField(
            model_name='company',
            name='name',
            field=models.CharField(default='Nodir Archa', max_length=150, verbose_name='Nomi'),
        ),
        migrations.AlterField(
            model_name='company',
            name='phone',
            field=models.CharField(max_length=30, verbose_name='Telefon'),
        ),
        migrations.AlterField(
            model_name='company',
            name='second_phone',
            field=models.CharField(blank=True, max_length=30, verbose_name='Ikkinchi telefon'),
        ),
        migrations.AlterField(
            model_name='company',
            name='telegram_url',
            field=models.URLField(blank=True, verbose_name='Telegram'),
        ),
        migrations.AlterField(
            model_name='company',
            name='working_hours',
            field=models.CharField(max_length=150, verbose_name='Ish vaqti'),
        ),
        migrations.AlterField(
            model_name='company',
            name='youtube_url',
            field=models.URLField(blank=True, verbose_name='YouTube'),
        ),
        migrations.AlterField(
            model_name='homelink',
            name='action',
            field=models.CharField(choices=[('catalog', 'Katalog sahifasi'), ('ai', 'AI bog‘bon oynasi'), ('contact', 'Biz bilan aloqa sahifasi'), ('visit', 'Manzilimiz (xarita)'), ('youtube', 'YouTube (Sayt sozlamalaridagi havola)'), ('instagram', 'Instagram (Sayt sozlamalaridagi havola)'), ('telegram', 'Telegram (Sayt sozlamalaridagi havola)'), ('phone', 'Qo‘ng‘iroq qilish'), ('url', 'Boshqa havola')], default='url', max_length=20, verbose_name='Bosilganda'),
        ),
        migrations.AlterField(
            model_name='homelink',
            name='image',
            field=models.ImageField(blank=True, help_text='Bo‘sh qoldirilsa, belgi ko‘rsatiladi.', upload_to='home/', verbose_name='Rasm'),
        ),
        migrations.AlterField(
            model_name='product',
            name='available',
            field=models.BooleanField(default=True, verbose_name='Sotuvda bor'),
        ),
        migrations.AlterField(
            model_name='product',
            name='care',
            field=models.TextField(blank=True, verbose_name='Parvarish'),
        ),
        migrations.AlterField(
            model_name='product',
            name='category',
            field=models.ForeignKey(on_delete=django.db.models.deletion.PROTECT, related_name='products', to='catalog.category', verbose_name='Kategoriya'),
        ),
        migrations.AlterField(
            model_name='product',
            name='created_at',
            field=models.DateTimeField(auto_now_add=True, verbose_name='Qo‘shilgan sana'),
        ),
        migrations.AlterField(
            model_name='product',
            name='description',
            field=models.TextField(verbose_name='Tavsif'),
        ),
        migrations.AlterField(
            model_name='product',
            name='description_ru',
            field=models.TextField(blank=True, verbose_name='Ruscha tavsif'),
        ),
        migrations.AlterField(
            model_name='product',
            name='height',
            field=models.CharField(blank=True, max_length=100, verbose_name='Bo‘yi'),
        ),
        migrations.AlterField(
            model_name='product',
            name='image',
            field=models.ImageField(upload_to='products/', verbose_name='Asosiy rasm'),
        ),
        migrations.AlterField(
            model_name='product',
            name='is_active',
            field=models.BooleanField(default=True, verbose_name='Saytda ko‘rsatish'),
        ),
        migrations.AlterField(
            model_name='product',
            name='is_featured',
            field=models.BooleanField(default=False, verbose_name='Tavsiya etish'),
        ),
        migrations.AlterField(
            model_name='product',
            name='name',
            field=models.CharField(max_length=150, verbose_name='Nomi'),
        ),
        migrations.AlterField(
            model_name='product',
            name='name_ru',
            field=models.CharField(blank=True, max_length=200, verbose_name='Ruscha nomi'),
        ),
        migrations.AlterField(
            model_name='product',
            name='origin',
            field=models.CharField(blank=True, max_length=200, verbose_name='Kelib chiqishi'),
        ),
        migrations.AlterField(
            model_name='product',
            name='origin_ru',
            field=models.CharField(blank=True, max_length=200, verbose_name='Kelib chiqishi (ruscha)'),
        ),
        migrations.AlterField(
            model_name='product',
            name='price',
            field=models.DecimalField(blank=True, decimal_places=2, max_digits=12, null=True, validators=[django.core.validators.MinValueValidator(0)], verbose_name='Narxi'),
        ),
        migrations.AlterField(
            model_name='product',
            name='slug',
            field=models.SlugField(unique=True, verbose_name='Havola nomi'),
        ),
        migrations.AlterField(
            model_name='productimage',
            name='caption',
            field=models.CharField(blank=True, max_length=150, verbose_name='Izoh'),
        ),
        migrations.AlterField(
            model_name='productimage',
            name='image',
            field=models.ImageField(upload_to='products/gallery/', verbose_name='Rasm'),
        ),
        migrations.DeleteModel(
            name='ProjectImage',
        ),
        migrations.DeleteModel(
            name='Project',
        ),
    ]
