import json
from datetime import timedelta

from django.test import TestCase
from django.urls import reverse
from django.utils import timezone

from .models import (Category, License, Membership, Player, Space, SubCategory, Teacher,
                     Tutorial, TutorialSeen)


class TutorielsTests(TestCase):
    """Visites guidées : affichage automatique, mémorisation, nouvelle version, relecture."""

    def setUp(self):
        today = timezone.localdate()
        self.space = Space.objects.create(name="Collège Tuto", slug="college-tuto", dashboard_code="secret123",
                                          members_only=True, subscription_required=False, consent_required=False)
        lic = License.objects.create(space=self.space, period_label="2026-2027", seat_count=50,
                                     start_date=today - timedelta(days=30), end_date=today + timedelta(days=200))
        cat = Category.objects.create(space=self.space, name="3ème", slug="3eme")
        sub = SubCategory.objects.create(category=cat, name="Mathématiques", slug="maths")
        self.player = Player.objects.create(pseudo="Aya", phone="0707070707")
        Membership.objects.create(space=self.space, license=lic, full_name="Aya K", phone="0707070707",
                                  external_ref="M1", player=self.player, category=cat, sub_category=sub)
        self.tuto = Tutorial.objects.get(slug="accueil-eleve")      # créé par la migration de départ

    def _login(self):
        s = self.client.session
        s["player_id"] = self.player.id
        s["verified_player_id"] = self.player.id
        s.save()

    def _tutos(self, url):
        r = self.client.get(url)
        self.assertEqual(r.status_code, 200)
        data = r.context.get("tutoriels_json") if r.context else None
        return {t["slug"]: t for t in (data or {}).get("tutos", [])}, r

    def test_tutoriels_de_depart_crees(self):
        self.assertTrue(Tutorial.objects.filter(audience="eleve").exists())
        self.assertTrue(Tutorial.objects.filter(audience="ecole").exists())
        self.assertGreater(self.tuto.steps.count(), 3)

    def test_visiteur_sans_compte_sans_tutoriel(self):
        tutos, r = self._tutos(reverse("space_home", args=[self.space.slug]))
        self.assertEqual(tutos, {})
        self.assertNotContains(r, "tuto.js")

    def test_eleve_premiere_visite_puis_vu_puis_nouvelle_version(self):
        self._login()
        url = reverse("space_home", args=[self.space.slug])
        tutos, r = self._tutos(url)
        self.assertTrue(tutos["accueil-eleve"]["auto"])
        self.assertContains(r, "tuto.js")
        self.assertContains(r, 'data-tuto="onglet-reviser"')
        # Vu (ou passé) : ne se relance plus seul, mais reste disponible (bouton « ? »).
        rv = self.client.post(reverse("tuto_vu"), json.dumps({"slug": "accueil-eleve"}),
                              content_type="application/json")
        self.assertTrue(rv.json()["ok"])
        self.assertEqual(TutorialSeen.objects.get(player=self.player).version, 1)
        tutos, _ = self._tutos(url)
        self.assertFalse(tutos["accueil-eleve"]["auto"])
        # Nouvelle version (nouveauté ou changement) : il se relance une fois.
        self.tuto.version = 2
        self.tuto.save()
        tutos, _ = self._tutos(url)
        self.assertTrue(tutos["accueil-eleve"]["auto"])

    def test_page_sans_tutoriel_et_tutoriel_desactive(self):
        self._login()
        self.tuto.active = False
        self.tuto.save()
        tutos, _ = self._tutos(reverse("space_home", args=[self.space.slug]))
        self.assertNotIn("accueil-eleve", tutos)

    def test_tutoriel_nouveautes_sur_toutes_les_pages_passe_en_premier(self):
        self._login()
        n = Tutorial.objects.create(slug="nouveau", title="Quoi de neuf", audience="eleve",
                                    kind="nouveautes", pages="*")
        n.steps.create(order=0, title="Nouveau", text="Une nouveauté.")
        tutos, r = self._tutos(reverse("space_home", args=[self.space.slug]))
        data = r.context["tutoriels_json"]["tutos"]
        self.assertEqual(data[0]["slug"], "nouveau")

    def test_enseignant_voit_les_tutoriels_ecole_et_les_memorise(self):
        t = Teacher(space=self.space, full_name="M. Kouadio", username="kouadio.tuto", role="direction")
        t.set_password("motdepasse1")
        t.save()
        s = self.client.session
        s["teacher_id"] = t.id
        s[f"dash_{self.space.id}"] = self.space.dashboard_code
        s.save()
        tutos, _ = self._tutos(reverse("space_dashboard", args=[self.space.slug]))
        self.assertIn("tableau-de-bord", tutos)
        self.assertNotIn("accueil-eleve", tutos)
        self.client.post(reverse("tuto_vu"), json.dumps({"slug": "tableau-de-bord"}),
                         content_type="application/json")
        self.assertTrue(TutorialSeen.objects.filter(teacher=t, tutorial__slug="tableau-de-bord").exists())

    def test_page_aide_propose_de_revoir_les_guides(self):
        self._login()
        r = self.client.get(reverse("aide"))
        self.assertContains(r, "Revoir les guides")
        self.assertContains(r, "?tuto=accueil-eleve")

    def test_vu_sans_connexion_refuse(self):
        r = self.client.post(reverse("tuto_vu"), json.dumps({"slug": "accueil-eleve"}),
                             content_type="application/json")
        self.assertFalse(r.json()["ok"])
        self.assertFalse(TutorialSeen.objects.exists())
