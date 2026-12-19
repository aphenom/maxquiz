"""MaxQuiz École : la Philosophie commence en 1ère pour toutes les séries.

Ajoute la matière aux classes « 1ère C » et « 1ère D » des catalogues déjà créés
(les nouveaux catalogues la reçoivent via game/student.py)."""
from django.db import migrations


def ajouter(apps, schema_editor):
    Category = apps.get_model("game", "Category")
    SubCategory = apps.get_model("game", "SubCategory")
    for cat in Category.objects.filter(space__kind="catalog", name__in=["1ère C", "1ère D"]):
        if not cat.subcategories.filter(name="Philosophie").exists():
            SubCategory.objects.create(category=cat, name="Philosophie", slug="philosophie",
                                       order=cat.subcategories.count())


class Migration(migrations.Migration):
    dependencies = [("game", "0044_tutoriel_eleves_a_risque")]
    operations = [migrations.RunPython(ajouter, migrations.RunPython.noop)]
