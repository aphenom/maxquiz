"""Bilan hebdomadaire des parents par SMS, pour les espaces où il est activé.

À lancer une fois par semaine (cron, par exemple le dimanche à 18 h) :
    python manage.py bilan_hebdo            # tous les espaces activés
    python manage.py bilan_hebdo --espace college-x --essai   # affiche sans envoyer

Un parent ne reçoit qu'un bilan par semaine, même si la commande est relancée."""
from django.core.management.base import BaseCommand
from django.utils import timezone

from game import sms
from game.models import SmsEnvoi, Space
from game.suivi import bilan_semaine, debut_semaine


class Command(BaseCommand):
    help = "Envoie le bilan hebdomadaire des parents par SMS."

    def add_arguments(self, parser):
        parser.add_argument("--espace", help="identifiant d'un espace (défaut : tous les espaces activés)")
        parser.add_argument("--essai", action="store_true", help="affiche les messages sans envoyer")

    def handle(self, espace=None, essai=False, **opts):
        today = timezone.localdate()
        spaces = Space.objects.filter(active=True)
        spaces = spaces.filter(slug=espace) if espace else spaces.filter(parent_weekly_sms=True)
        lundi = debut_semaine(today)
        total = envoyes = deja = echecs = 0
        for sp in spaces:
            for r in bilan_semaine(sp, today):
                total += 1
                phone = r["parent_phone"]
                if essai:
                    self.stdout.write(f"[{sp.slug}] {phone} : {r['message']}")
                    continue
                if SmsEnvoi.objects.filter(phone=phone, kind="bilan", created_at__date__gte=lundi).exists():
                    deja += 1
                    continue
                try:
                    sms.envoyer(phone, r["message"], kind="bilan")
                    envoyes += 1
                except sms.SmsError:
                    echecs += 1
        self.stdout.write(self.style.SUCCESS(
            f"{total} bilan(s) : {envoyes} envoyé(s), {deja} déjà envoyé(s) cette semaine, {echecs} échec(s)."
            + (" (essai : rien n'a été envoyé)" if essai else "")))
