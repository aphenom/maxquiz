from datetime import timedelta
from io import StringIO

from django.core.management import call_command
from django.test import TestCase, override_settings
from django.urls import reverse
from django.utils import timezone

from .models import (Answer, Category, GameSession, License, Membership, Player, Question, SmsEnvoi, Space,
                     SubCategory)
from .suivi import bilan_semaine, eleves_a_risque


class SuiviTests(TestCase):
    """Élèves à risque et bilan hebdomadaire des parents."""

    def setUp(self):
        self.today = timezone.localdate()
        self.space = Space.objects.create(name="Collège Suivi", slug="college-suivi", dashboard_code="secret123",
                                          members_only=True, subscription_required=False, consent_required=False)
        lic = License.objects.create(space=self.space, period_label="2026-2027", seat_count=50,
                                     start_date=self.today - timedelta(days=60),
                                     end_date=self.today + timedelta(days=200))
        self.cat = Category.objects.create(space=self.space, name="3ème", slug="3eme")
        self.maths = SubCategory.objects.create(category=self.cat, name="Mathématiques", slug="maths")
        self.q = [Question.objects.create(space=self.space, sub_category=self.maths, kind="quiz", category="ec",
                                          difficulty=1, text=f"Q{i}", option_a="a", option_b="b", option_c="c",
                                          option_d="d", correct=0) for i in range(10)]

        def eleve(nom, phone, parent="0707000001"):
            p = Player.objects.create(pseudo=nom, phone=phone)
            Membership.objects.create(space=self.space, license=lic, full_name=f"Kouassi {nom}", phone=phone,
                                      external_ref=phone[-4:], player=p, category=self.cat,
                                      sub_category=self.maths, parent_phone=parent)
            return p

        self.assidu = eleve("Aya", "0707070701")
        self.absent = eleve("Koffi", "0707070702", parent="0707000002")
        self.faible = eleve("Awa", "0707070703", parent="")
        self.jamais = eleve("Yao", "0707070704", parent="0707000004")

    def jouer(self, player, jours, bonnes, total=10):
        s = GameSession.objects.create(player=player, space=self.space, mode="space", status="finished",
                                       day=self.today - timedelta(days=jours))
        for i in range(total):
            Answer.objects.create(session=s, question=self.q[i], choice=0, time_ms=1000, is_correct=i < bonnes)

    def test_eleves_a_risque(self):
        self.jouer(self.assidu, 1, 8)
        self.jouer(self.absent, 12, 7)            # rien depuis 12 jours
        self.jouer(self.faible, 2, 2)             # 20 % en maths
        rows = {r["member"].player_id: r for r in eleves_a_risque(self.space, self.today)}
        self.assertNotIn(self.assidu.id, rows)
        self.assertIn("aucune activité depuis 12 jours", rows[self.absent.id]["raisons"])
        self.assertEqual(rows[self.absent.id]["niveau"], "élevé")
        self.assertTrue(any("Mathématiques (20 %)" in x for x in rows[self.faible.id]["raisons"]))
        self.assertIn("n'a encore jamais révisé", rows[self.jamais.id]["raisons"])
        self.assertTrue(rows[self.absent.id]["whatsapp"].startswith("https://wa.me/2250707000002"))
        self.assertEqual(rows[self.faible.id]["whatsapp"], "")

    def test_baisse_des_resultats(self):
        self.jouer(self.assidu, 20, 9)
        self.jouer(self.assidu, 3, 5)             # 90 % → 50 %
        rows = {r["member"].player_id: r for r in eleves_a_risque(self.space, self.today)}
        self.assertTrue(any("baisse (90 % → 50 %)" in x for x in rows[self.assidu.id]["raisons"]))

    def test_page_eleves_a_risque_et_tableau_de_bord(self):
        self.jouer(self.absent, 15, 7)
        s = self.client.session
        s[f"dash_{self.space.id}"] = self.space.dashboard_code
        s.save()
        r = self.client.get(reverse("dashboard_risque", args=[self.space.slug]))
        self.assertContains(r, "Kouassi Koffi")
        self.assertContains(r, "Prévenir le parent")
        r = self.client.get(reverse("dashboard_risque", args=[self.space.slug]) + "?export=csv")
        self.assertIn("Kouassi Koffi", r.content.decode("utf-8"))
        r = self.client.get(reverse("space_dashboard", args=[self.space.slug]))
        self.assertContains(r, "Élèves à risque")

    def test_page_protegee(self):
        r = self.client.get(reverse("dashboard_risque", args=[self.space.slug]))
        self.assertEqual(r.status_code, 302)

    def test_bilan_semaine_messages(self):
        for j in (0, 1, 2):
            self.jouer(self.assidu, j, 8)
        rows = {r["member"].player_id: r for r in bilan_semaine(self.space, self.today)}
        self.assertNotIn(self.faible.id, rows)                       # pas de numéro de parent
        m = rows[self.assidu.id]["message"]
        self.assertIn("3 jours de révision", m)
        self.assertIn("80 % de réussite", m)
        self.assertIn("n'a pas révisé cette semaine", rows[self.absent.id]["message"])
        self.assertTrue(all(len(r["message"]) <= 300 for r in rows.values()))

    @override_settings(SMS_PROVIDER="console")
    def test_commande_bilan_hebdo_une_fois_par_semaine(self):
        self.jouer(self.assidu, 1, 8)
        out = StringIO()
        call_command("bilan_hebdo", stdout=out)                       # espace non activé : rien
        self.assertEqual(SmsEnvoi.objects.filter(kind="bilan").count(), 0)
        self.space.parent_weekly_sms = True
        self.space.save()
        call_command("bilan_hebdo", stdout=out)
        self.assertEqual(SmsEnvoi.objects.filter(kind="bilan").count(), 3)
        call_command("bilan_hebdo", stdout=out)                       # relancée : pas de doublon
        self.assertEqual(SmsEnvoi.objects.filter(kind="bilan").count(), 3)

    def test_activation_depuis_les_bilans(self):
        s = self.client.session
        s[f"dash_{self.space.id}"] = self.space.dashboard_code
        s.save()
        url = reverse("dashboard_reports", args=[self.space.slug])
        self.assertContains(self.client.get(url), "Bilan hebdomadaire automatique")
        self.client.post(url, {"action": "bilan_hebdo", "valeur": "1"})
        self.space.refresh_from_db()
        self.assertTrue(self.space.parent_weekly_sms)


class BilanWhatsAppTests(SuiviTests):
    """Bilan hebdomadaire par WhatsApp, avec repli SMS."""

    WA = dict(WHATSAPP_TOKEN="jeton", WHATSAPP_PHONE_ID="123", WHATSAPP_TEMPLATE_BILAN="bilan_hebdo",
              SMS_PROVIDER="console")

    def _activer(self):
        self.space.parent_weekly_sms = True
        self.space.save()

    def test_envoi_whatsapp_avec_les_parametres_du_modele(self):
        from unittest import mock
        self._activer()
        self.jouer(self.assidu, 1, 8)
        envoyes = []

        def faux(phone, template, params, **kw):
            envoyes.append((phone, template, params))
            return SmsEnvoi.objects.create(phone=phone, kind="bilan", provider="whatsapp", status="sent")
        with self.settings(**self.WA), mock.patch("game.whatsapp.envoyer_modele", side_effect=faux):
            call_command("bilan_hebdo", stdout=StringIO())
        self.assertEqual(len(envoyes), 3)
        aya = next(e for e in envoyes if e[0] == "0707000001")
        self.assertEqual(aya[1], "bilan_hebdo")
        self.assertEqual(aya[2][0], "Aya")
        self.assertIn("80 % de réussite", aya[2][2])
        self.assertEqual(SmsEnvoi.objects.filter(provider="console").count(), 0)

    def test_repli_sms_si_whatsapp_echoue(self):
        from unittest import mock
        from game.whatsapp import WhatsAppError
        self._activer()
        with self.settings(**self.WA), mock.patch("game.whatsapp.envoyer_modele",
                                                  side_effect=WhatsAppError("pas sur WhatsApp")):
            call_command("bilan_hebdo", stdout=StringIO())
        self.assertEqual(SmsEnvoi.objects.filter(kind="bilan", provider="console").count(), 3)

    def test_requete_envoyee_a_meta(self):
        import json as _json
        from unittest import mock
        from game import whatsapp
        captured = {}

        class Rep:
            def __enter__(self): return self
            def __exit__(self, *a): return False
            def read(self): return b'{"messages":[{"id":"wamid.X"}]}'

        def urlopen(req, timeout=0):
            captured["url"], captured["body"] = req.full_url, _json.loads(req.data)
            return Rep()
        with self.settings(**self.WA), mock.patch("urllib.request.urlopen", side_effect=urlopen):
            row = whatsapp.envoyer_modele("0707000001", "bilan_hebdo", ["Aya", "du 10/12\nau 16/12", "x", "y"])
        self.assertEqual(row.resource_id, "wamid.X")
        self.assertIn("/123/messages", captured["url"])
        self.assertEqual(captured["body"]["to"], "2250707000001")
        params = captured["body"]["template"]["components"][0]["parameters"]
        self.assertEqual(params[1]["text"], "du 10/12 au 16/12")     # pas de retour à la ligne

    def test_vue_semaine_avec_liens_whatsapp(self):
        s = self.client.session
        s[f"dash_{self.space.id}"] = self.space.dashboard_code
        s.save()
        r = self.client.get(reverse("dashboard_reports", args=[self.space.slug]) + "?vue=semaine")
        self.assertContains(r, "Bilan de la semaine")
        self.assertContains(r, "https://wa.me/2250707000002")
