from django.db import migrations

OLD = ("Hovlingizga mosini topamiz", "Подберём растения для вашего двора")
NEW = ("Parvarish sirlari — bir savol narida", "Секреты ухода — в одном вопросе")


def set_subtitle(old, new):
    def run(apps, schema_editor):
        HomeLink = apps.get_model("catalog", "HomeLink")
        # Faqat eski matn turgan bo‘lsa almashtiramiz: admin paneldan
        # qo‘lda kiritilgan matnga tegilmaydi.
        HomeLink.objects.filter(action="ai", subtitle=old[0]).update(subtitle=new[0])
        HomeLink.objects.filter(action="ai", subtitle_ru=old[1]).update(subtitle_ru=new[1])
    return run


class Migration(migrations.Migration):
    dependencies = [("catalog", "0009_contact_before_visit")]

    operations = [migrations.RunPython(set_subtitle(OLD, NEW), set_subtitle(NEW, OLD))]
