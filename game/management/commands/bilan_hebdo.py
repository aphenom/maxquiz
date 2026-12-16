"""Bilan hebdomadaire des parents, pour les espaces où il est activé : par WhatsApp
(modèle approuvé par Meta) quand c'est configuré, sinon par SMS ; si l'envoi
WhatsApp échoue, le SMS prend le relais.

À lancer une fois par semaine (cron, par exemple le dimanche à 18 h) :
    python manage.py bilan_hebdo            # tous les espaces activés
    python manage.py bilan_hebdo --espace college-x --essai   # affiche sans envoyer
    python manage.py bilan_hebdo --canal sms                  # forcer le SMS

Un parent ne reçoit qu'un bilan par semaine, même si la commande est relancée."""
from django.conf import settings
from django.core.management.base import BaseCommand
from django.utils import timezone

from game import sms, whatsapp
from game.models import SmsEnvoi, Space
from game.suivi import bilan_semaine, debut_semaine


class Command(BaseCommand):
    help = "Envoie le bilan hebdomadaire des parents (WhatsApp, sinon SMS)."

    def add_arguments(self, parser):
        parser.add_argument("--espace", help="identifiant d'un espace (défaut : tous les espaces activés)")
        parser.add_argument("--essai", action="store_true", help="affiche les messages sans envoyer")
        parser.add_argument("--canal", choices=["auto", "whatsapp", "sms"], default="auto",
                            help="auto (défaut) : WhatsApp si configuré, sinon SMS")

    def handle(self, espace=None, essai=False, canal="auto", **opts):
        today = timezone.localdate()
        spaces = Space.objects.filter(active=True)
        spaces = spaces.filter(slug=espace) if espace else spaces.filter(parent_weekly_sms=True)
        lundi = debut_semaine(today)
        wa_ok = canal != "sms" and whatsapp.actif()
        if canal == "whatsapp" and not wa_ok:
            self.stderr.write(self.style.WARNING("WhatsApp non configuré (WHATSAPP_TOKEN, WHATSAPP_PHONE_ID, "
                                                 "WHATSAPP_TEMPLATE_BILAN) : rien n'est envoyé."))
            return
        n = {"total": 0, "whatsapp": 0, "sms": 0, "deja": 0, "echec": 0}
        for sp in spaces:
            for r in bilan_semaine(sp, today):
                n["total"] += 1
                phone = r["parent_phone"]
                if essai:
                    self.stdout.write(f"[{sp.slug}] {phone} ({'WhatsApp' if wa_ok else 'SMS'}) : {r['message']}")
                    continue
                if SmsEnvoi.objects.filter(phone=phone, kind="bilan", created_at__date__gte=lundi
                                           ).exclude(status="failed").exists():
                    n["deja"] += 1
                    continue
                if wa_ok:
                    try:
                        whatsapp.envoyer_modele(phone, settings.WHATSAPP_TEMPLATE_BILAN, r["parametres"])
                        n["whatsapp"] += 1
                        continue
                    except whatsapp.WhatsAppError:
                        if canal == "whatsapp":
                            n["echec"] += 1
                            continue
                try:
                    sms.envoyer(phone, r["message"], kind="bilan")
                    n["sms"] += 1
                except sms.SmsError:
                    n["echec"] += 1
        self.stdout.write(self.style.SUCCESS(
            f"{n['total']} bilan(s) : {n['whatsapp']} par WhatsApp, {n['sms']} par SMS, "
            f"{n['deja']} déjà envoyé(s) cette semaine, {n['echec']} échec(s)."
            + (" (essai : rien n'a été envoyé)" if essai else "")))
