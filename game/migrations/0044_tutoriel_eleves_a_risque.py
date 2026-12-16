from django.db import migrations


def creer(apps, schema_editor):
    Tutorial = apps.get_model("game", "Tutorial")
    Step = apps.get_model("game", "TutorialStep")
    if Tutorial.objects.filter(slug="eleves-a-risque").exists():
        return
    t = Tutorial.objects.create(slug="eleves-a-risque", title="Les élèves à risque", audience="ecole",
                                pages="dashboard_risque", order=10)
    for i, (cible, titre, texte) in enumerate([
        ("", "Les élèves à suivre en priorité",
         "MaxQuiz repère automatiquement les élèves qui décrochent, ceux en difficulté dans une matière et ceux "
         "dont les résultats baissent. Les cas les plus urgents sont en haut, en rouge."),
        ("[data-tuto=risque-filtre]", "Filtrer par classe",
         "Choisissez une classe pour la donner au professeur principal, ou téléchargez la liste en CSV."),
        ("", "Prévenir le parent",
         "Le bouton « Prévenir le parent » ouvre WhatsApp avec un message prêt. Le bilan hebdomadaire par SMS "
         "s'active dans « Bilans parents »."),
    ]):
        Step.objects.create(tutorial=t, order=i, title=titre, text=texte, target=cible)


class Migration(migrations.Migration):
    dependencies = [("game", "0043_bilan_hebdo_parents")]
    operations = [migrations.RunPython(creer, migrations.RunPython.noop)]
