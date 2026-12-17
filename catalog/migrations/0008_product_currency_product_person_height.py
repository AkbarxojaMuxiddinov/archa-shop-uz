import django.core.validators
from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('catalog', '0007_reorder_home_links'),
    ]

    operations = [
        migrations.AddField(
            model_name='product',
            name='currency',
            field=models.CharField(choices=[('USD', 'Dollar ($)'), ('UZS', 'So‘m (UZS)')], db_default='USD', default='USD', max_length=3, verbose_name='Valyuta'),
        ),
        migrations.AddField(
            model_name='product',
            name='person_height',
            field=models.PositiveSmallIntegerField(db_default=170, default=170, validators=[django.core.validators.MinValueValidator(1)], verbose_name='Odam bo‘yi (sm)'),
        ),
    ]
