from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('catalog', '0003_category_name_ru_company_homepage_project_and_more'),
    ]

    operations = [
        migrations.AddField(
            model_name='company',
            name='homepage_image_2',
            field=models.ImageField(blank=True, upload_to='company/', verbose_name='Bosh sahifa 2-rasm'),
        ),
        migrations.AddField(
            model_name='company',
            name='homepage_image_3',
            field=models.ImageField(blank=True, upload_to='company/', verbose_name='Bosh sahifa 3-rasm'),
        ),
        migrations.AddField(
            model_name='project',
            name='before_image',
            field=models.ImageField(blank=True, upload_to='projects/before/', verbose_name='Oldin rasmi'),
        ),
    ]
