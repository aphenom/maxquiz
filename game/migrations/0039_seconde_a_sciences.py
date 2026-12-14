"""MaxQuiz École : la 2nde A suit aussi la Physique-Chimie et les SVT.

Ajoute ces deux matières à la classe « 2nde A » des catalogues déjà créés
(les nouveaux catalogues les reçoivent via game/student.py)."""
from django.db import migrations
from django.utils.text import slugify


def ajouter(apps, schema_editor):
    Category = apps.get_model("game", "Category")
    SubCategory = apps.get_model("game", "SubCategory")
    for cat in Category.objects.filter(space__kind="catalog", name="2nde A"):
        existantes = set(cat.subcategories.values_list("name", flat=True))
        ordre = cat.subcategories.count()
        for nom in ("Physique-Chimie", "SVT"):
            if nom not in existantes:
                SubCategory.objects.create(category=cat, name=nom, slug=slugify(nom)[:60], order=ordre)
                ordre += 1


class Migration(migrations.Migration):
    dependencies = [("game", "0038_illustrations")]
    operations = [migrations.RunPython(ajouter, migrations.RunPython.noop)]
