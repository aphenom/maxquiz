"""Tutoriels de départ (élèves, enseignants et direction). Modifiables ensuite dans
l'admin (Tutoriels). Créés seulement si aucun tutoriel n'existe encore."""
from django.db import migrations

TUTOS = [
    ("accueil-eleve", "Découvrir MaxQuiz École", "eleve", "space_home", [
        ("", "Bienvenue sur MaxQuiz École 👋",
         "En deux minutes, on te montre comment réviser efficacement. Tu pourras revoir ce guide à tout moment avec le bouton « ? »."),
        ("[data-tuto=a-faire]", "Ton programme du jour",
         "Chaque jour, quelques activités courtes dans plusieurs matières. Fais-en au moins une pour garder ta série 🔥."),
        ("[data-tuto=progression]", "Ta progression",
         "Ici tu vois où tu en es dans chaque matière : chapitres travaillés, réussis et en retard. Touche une matière pour voir ses cours."),
        ("#quizList", "Les quiz",
         "Entraîne-toi avec des quiz chronométrés. À la fin, tu vois les bonnes réponses et leurs explications."),
        ("[data-tuto=onglet-reviser]", "Réviser",
         "Tous les cours du programme, matière par matière : la fiche à lire, le PDF à télécharger et le quiz du chapitre."),
        ("[data-tuto=onglet-seances]", "Séances",
         "Les cours en direct avec des professeurs : réserve ta place et rejoins la séance à l'heure."),
        ("[data-tuto=onglet-moi]", "Moi", "Tes résultats, tes rappels, ton abonnement et l'aide."),
        ("[data-tuto=cloche]", "Les notifications",
         "La cloche t'avertit des nouveaux cours, des rappels de révision et des messages de ton école."),
        ("", "C'est parti !",
         "Pour revoir ce guide, touche le bouton « ? » en bas de l'écran, ou va dans Moi › Aide."),
    ]),
    ("reviser", "Réviser un chapitre", "eleve", "lessons_list", [
        ("#mqSearch", "Chercher une notion",
         "Tape un mot (par exemple « Thalès » ou « photosynthèse ») pour trouver tout de suite le bon chapitre."),
        ("#revise details.subj", "Les matières", "Ouvre une matière pour voir ses chapitres dans l'ordre du programme."),
        (".les-quiz", "Le quiz du chapitre",
         "Après la fiche, teste-toi avec le quiz du chapitre pour vérifier que tu as compris."),
    ]),
    ("fiche-cours", "Lire une fiche de cours", "eleve", "lesson_detail", [
        (".fiche", "La fiche de cours",
         "L'essentiel du chapitre : définitions, méthodes, exemples et pièges à éviter. Les schémas t'aident à visualiser."),
        ("[data-tuto=pdf]", "Le PDF", "La même fiche en PDF, à télécharger pour réviser sans connexion ou à imprimer."),
        ("[data-tuto=signaler]", "Une erreur ?", "Si tu repères une erreur, signale-la ici : l'équipe la corrige rapidement."),
    ]),
    ("moi", "Ton espace « Moi »", "eleve", "student_me", [
        ("[data-tuto=menu-moi]", "Ton espace",
         "Tes résultats détaillés, ton abonnement, tes notifications, ta classe et l'aide."),
        ("#mesRappels", "Tes rappels", "Choisis l'heure à laquelle on te rappelle de réviser chaque jour."),
    ]),
    ("tableau-de-bord", "Découvrir le tableau de bord", "ecole", "space_dashboard", [
        ("", "Bienvenue sur votre tableau de bord",
         "Ce guide vous présente l'essentiel en quelques étapes. Vous pourrez le revoir avec le bouton « ? »."),
        ("#dash-nav-toggle", "Le menu",
         "Toutes les rubriques sont ici : élèves, codes PIN, bilans parents, cours, quiz, séances, équipe…"),
        (".todo", "À traiter", "Les actions qui demandent votre attention en priorité."),
        ("[data-tuto=resultats]", "Les résultats",
         "Les résultats de vos élèves par classe et par quiz, pour repérer les notions à retravailler."),
    ]),
    ("eleves-ecole", "Gérer les élèves", "ecole", "dashboard_members", [
        ("#member-filters", "Rechercher et filtrer",
         "Retrouvez un élève par nom, téléphone ou référence, ou filtrez par classe."),
        ("#add-form", "Ajouter des élèves",
         "Ajoutez un élève à la main, ou importez toute une classe avec le modèle Excel."),
    ]),
    ("cours-prof", "Publier un cours", "ecole", "staff_lessons", [
        ("[data-tuto=ajout-cours]", "Publier un cours",
         "Indiquez le titre, la classe et la matière, puis un résumé ou un PDF. Vos élèves le voient aussitôt dans « Réviser »."),
    ]),
]


def creer(apps, schema_editor):
    Tutorial = apps.get_model("game", "Tutorial")
    Step = apps.get_model("game", "TutorialStep")
    if Tutorial.objects.exists():
        return
    for ordre, (slug, titre, public, pages, etapes) in enumerate(TUTOS):
        t = Tutorial.objects.create(slug=slug, title=titre, audience=public, pages=pages, order=ordre)
        for i, (cible, et, texte) in enumerate(etapes):
            Step.objects.create(tutorial=t, order=i, title=et, text=texte, target=cible)


class Migration(migrations.Migration):
    dependencies = [("game", "0041_tutoriels")]
    operations = [migrations.RunPython(creer, migrations.RunPython.noop)]
