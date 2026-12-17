from django.db import migrations

ORDER = ["catalog", "ai", "visit", "contact", "youtube"]


def reorder(apps, schema_editor):
    HomeLink = apps.get_model("catalog", "HomeLink")
    for position, action in enumerate(ORDER, start=1):
        HomeLink.objects.filter(action=action).update(position=position)


class Migration(migrations.Migration):
    dependencies = [("catalog", "0006_cleanup")]
    operations = [migrations.RunPython(reorder, migrations.RunPython.noop)]
