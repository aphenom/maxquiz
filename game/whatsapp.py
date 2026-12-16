"""Envoi de messages WhatsApp par l'API WhatsApp Business (Cloud API de Meta).

Les messages envoyés à l'initiative de MaxQuiz (bilan hebdomadaire des parents…)
passent par un modèle (« template ») approuvé par Meta. Réglages (variables
d'environnement) :
  WHATSAPP_TOKEN            jeton d'accès permanent (utilisateur système)
  WHATSAPP_PHONE_ID         identifiant du numéro d'envoi (Phone number ID)
  WHATSAPP_TEMPLATE_BILAN   nom du modèle du bilan hebdomadaire (ex. bilan_hebdo)
  WHATSAPP_TEMPLATE_LANG    langue du modèle (défaut : fr)
  WHATSAPP_API_VERSION      version de l'API Graph (défaut : v21.0)
Sans WHATSAPP_TOKEN ni WHATSAPP_PHONE_ID, rien ne part par WhatsApp : le SMS prend le relais."""
import json
import logging
import urllib.error
import urllib.request

from django.conf import settings

from .sms import international, operateur

log = logging.getLogger(__name__)


class WhatsAppError(Exception):
    pass


def actif(template_setting="WHATSAPP_TEMPLATE_BILAN"):
    return bool(getattr(settings, "WHATSAPP_TOKEN", "") and getattr(settings, "WHATSAPP_PHONE_ID", "")
                and getattr(settings, template_setting, ""))


def _nettoyer(v):
    """Un paramètre de modèle ne doit contenir ni retour à la ligne, ni tabulation, ni 4 espaces de suite."""
    v = " ".join(str(v).replace("\t", " ").split())
    return v[:300] or "-"


def envoyer_modele(phone, template, params, kind="bilan", lang=None):
    """Envoie un modèle WhatsApp ; renvoie la ligne SmsEnvoi (provider « whatsapp »).
    Lève WhatsAppError si Meta refuse l'envoi."""
    from .models import SmsEnvoi
    to = international(phone)
    url = (f"https://graph.facebook.com/{getattr(settings, 'WHATSAPP_API_VERSION', '') or 'v21.0'}"
           f"/{settings.WHATSAPP_PHONE_ID}/messages")
    body = {
        "messaging_product": "whatsapp", "to": to, "type": "template",
        "template": {
            "name": template,
            "language": {"code": lang or getattr(settings, "WHATSAPP_TEMPLATE_LANG", "") or "fr"},
            "components": [{"type": "body",
                            "parameters": [{"type": "text", "text": _nettoyer(p)} for p in params]}],
        },
    }
    row = SmsEnvoi(phone=phone, operateur=operateur(phone), kind=kind, provider="whatsapp")
    req = urllib.request.Request(url, data=json.dumps(body).encode(), method="POST", headers={
        "Authorization": f"Bearer {settings.WHATSAPP_TOKEN}", "Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=15) as r:
            data = json.loads(r.read() or b"{}")
    except urllib.error.HTTPError as exc:
        err = exc.read()[:300].decode(errors="replace")
        row.status, row.error = "failed", f"HTTP {exc.code} {err}"[:200]
        row.save()
        raise WhatsAppError(row.error) from exc
    except Exception as exc:
        row.status, row.error = "failed", str(exc)[:200]
        row.save()
        raise WhatsAppError(row.error) from exc
    row.resource_id = ((data.get("messages") or [{}])[0].get("id") or "")[:120]
    row.status = "sent"
    row.save()
    return row
