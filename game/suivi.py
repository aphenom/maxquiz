"""Suivi des élèves pour l'école et les parents :
- élèves à risque (décrochage, difficulté dans une matière, baisse des résultats) ;
- bilan hebdomadaire court envoyé aux parents par SMS.

Calculs groupés (quelques requêtes pour toute l'école), pour rester rapides même
avec plusieurs centaines d'élèves."""
import urllib.parse
from datetime import timedelta

from django.db.models import Count, Max, Q
from django.utils import timezone

from .models import Answer, GameSession, LessonView

INACTIF_JOURS = 7          # sans aucune activité depuis 7 jours : décrochage
FENETRE = 14               # résultats récents : 14 derniers jours
SEUIL_MATIERE = 40         # moins de 40 % de bonnes réponses dans une matière (au moins 6 réponses)
MIN_REPONSES = 6
BAISSE = 20                # baisse d'au moins 20 points entre les deux dernières quinzaines


def _derniere_activite(space, player_ids):
    quiz = dict(GameSession.objects.filter(space=space, player_id__in=player_ids, flagged=False)
                .exclude(status="playing").values("player_id").annotate(d=Max("day"))
                .values_list("player_id", "d"))
    cours = dict(LessonView.objects.filter(player_id__in=player_ids).values("player_id")
                 .annotate(d=Max("day")).values_list("player_id", "d"))
    out = {}
    for pid in player_ids:
        dates = [d for d in (quiz.get(pid), cours.get(pid)) if d]
        out[pid] = max(dates) if dates else None
    return out


def _reponses(space, player_ids, debut, fin):
    """Réponses aux quiz par (élève, matière) entre deux dates incluses."""
    rows = (Answer.objects.filter(session__space=space, session__player_id__in=player_ids,
                                  session__flagged=False, session__day__gte=debut, session__day__lte=fin,
                                  question__kind="quiz")
            .values("session__player_id", "question__sub_category__name")
            .annotate(n=Count("id"), ok=Count("id", filter=Q(is_correct=True))))
    par_eleve = {}
    for r in rows:
        par_eleve.setdefault(r["session__player_id"], []).append(
            (r["question__sub_category__name"] or "", r["n"], r["ok"]))
    return par_eleve


def _pct(lignes):
    n = sum(x[1] for x in lignes)
    return (round(100 * sum(x[2] for x in lignes) / n), n) if n else (None, 0)


def _wa(phone, texte):
    return ("https://wa.me/225" + phone + "?text=" + urllib.parse.quote(texte)) if phone else ""


def eleves_a_risque(space, today=None, category_id=None):
    """Élèves à suivre, du plus urgent au moins urgent. Chaque ligne : membre,
    niveau (« élevé » / « à surveiller »), raisons lisibles, dernière activité,
    lien WhatsApp vers le parent avec un message prêt."""
    today = today or timezone.localdate()
    members = space.members.select_related("category").filter(player__isnull=False)
    if category_id:
        members = members.filter(category_id=category_id)
    members = list(members.order_by("category__order", "full_name"))
    pids = [m.player_id for m in members]
    if not pids:
        return []
    derniere = _derniere_activite(space, pids)
    recentes = _reponses(space, pids, today - timedelta(days=FENETRE - 1), today)
    avant = _reponses(space, pids, today - timedelta(days=2 * FENETRE - 1), today - timedelta(days=FENETRE))
    out = []
    for m in members:
        raisons, score = [], 0
        d = derniere.get(m.player_id)
        if d is None:
            raisons.append("n'a encore jamais révisé")
            score += 2
        elif (today - d).days >= INACTIF_JOURS:
            raisons.append(f"aucune activité depuis {(today - d).days} jours")
            score += 4 if (today - d).days >= 2 * INACTIF_JOURS else 3
        lignes = recentes.get(m.player_id, [])
        faibles = sorted([(nom, round(100 * ok / n)) for nom, n, ok in lignes
                          if nom and n >= MIN_REPONSES and 100 * ok / n < SEUIL_MATIERE], key=lambda x: x[1])
        for nom, p in faibles[:2]:
            raisons.append(f"en difficulté en {nom} ({p} %)")
            score += 2
        p_rec, n_rec = _pct(lignes)
        p_av, n_av = _pct(avant.get(m.player_id, []))
        if p_rec is not None and p_av is not None and n_rec >= MIN_REPONSES and n_av >= MIN_REPONSES \
                and p_av - p_rec >= BAISSE:
            raisons.append(f"résultats en baisse ({p_av} % → {p_rec} %)")
            score += 2
        if not raisons:
            continue
        prenom = (m.full_name.split() or [""])[-1]
        texte = (f"Bonjour, ici {space.name}. Nous suivons la révision de {prenom} sur MaxQuiz : "
                 + " ; ".join(raisons) + ". Pouvez-vous l'encourager à réviser un peu chaque jour ? Merci.")
        out.append({"member": m, "score": score, "niveau": "élevé" if score >= 3 else "à surveiller",
                    "raisons": raisons, "derniere": d, "pct": p_rec,
                    "parent_phone": m.parent_phone or "", "whatsapp": _wa(m.parent_phone, texte)})
    out.sort(key=lambda r: (-r["score"], r["member"].full_name))
    return out


def debut_semaine(today):
    return today - timedelta(days=today.weekday())        # lundi


def bilan_semaine(space, today=None):
    """Bilan des 7 derniers jours, un message court (≤ 2 SMS) par élève ayant un
    téléphone de parent."""
    today = today or timezone.localdate()
    debut = today - timedelta(days=6)
    members = list(space.members.filter(player__isnull=False).exclude(parent_phone=""))
    pids = [m.player_id for m in members]
    if not pids:
        return []
    sessions = dict(GameSession.objects.filter(space=space, player_id__in=pids, flagged=False,
                                               day__gte=debut, day__lte=today).exclude(status="playing")
                    .values("player_id").annotate(n=Count("id")).values_list("player_id", "n"))
    jours = {}
    for pid, d in (GameSession.objects.filter(space=space, player_id__in=pids, day__gte=debut, day__lte=today)
                   .values_list("player_id", "day").distinct()):
        jours.setdefault(pid, set()).add(d)
    for pid, d in (LessonView.objects.filter(player_id__in=pids, day__gte=debut, day__lte=today)
                   .values_list("player_id", "day").distinct()):
        jours.setdefault(pid, set()).add(d)
    rep = _reponses(space, pids, debut, today)
    periode = f"du {debut:%d/%m} au {today:%d/%m}"
    out = []
    for m in members:
        prenom = (m.full_name.split() or [""])[-1]
        nj, nq = len(jours.get(m.player_id, ())), sessions.get(m.player_id, 0)
        lignes = rep.get(m.player_id, [])
        p, _ = _pct(lignes)
        if nj:
            resume = f"{nj} jour{'s' if nj > 1 else ''} de révision"
            if nq:
                resume += f", {nq} quiz"
            if p is not None:
                resume += f", {p} % de réussite"
            conseil = ""
            matieres = sorted([(nom, ok / n) for nom, n, ok in lignes if nom and n >= 4], key=lambda x: x[1])
            if matieres and matieres[0][1] < 0.5:
                conseil = f"À revoir : {matieres[0][0]}. "
            conseil += "Bravo, encouragez-le !" if nj >= 3 else "Encouragez-le à réviser plus souvent."
            texte = f"MaxQuiz - {prenom}, semaine {periode} : {resume}. {conseil}"
        else:
            resume = "aucune révision cette semaine"
            conseil = "10 minutes par jour suffisent : encouragez-le !"
            texte = f"MaxQuiz - {prenom} n'a pas révisé cette semaine ({periode}). {conseil}"
        # Paramètres du modèle WhatsApp : {{1}} prénom, {{2}} période, {{3}} résumé, {{4}} conseil.
        out.append({"member": m, "jours": nj, "quiz": nq, "pct": p, "message": texte[:300],
                    "parametres": [prenom, periode, resume, conseil],
                    "parent_phone": m.parent_phone, "whatsapp": _wa(m.parent_phone, texte[:300])})
    return out
