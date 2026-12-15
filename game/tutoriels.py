"""Tutoriels intégrés : choix des visites guidées à proposer sur la page en cours,
mémorisation de ce que chacun a déjà vu, relecture à la demande."""
import json

from django.http import JsonResponse
from django.middleware.csrf import get_token
from django.urls import NoReverseMatch, reverse
from django.views.decorators.http import require_POST

from .models import Teacher, Tutorial, TutorialSeen


def _public(request):
    """(public, player_id, teacher_id) ; public None = pas de tutoriel ici."""
    path = request.path
    if path.startswith("/admin/") or path.startswith("/api/"):
        return None, None, None
    staff_page = "/tableau-de-bord" in path or "/ressources/" in path
    if staff_page:
        tid = request.session.get("teacher_id")
        direction = any(k.startswith("dash_") for k in request.session.keys())
        return ("ecole", None, tid) if (tid or direction) else (None, None, None)
    pid = request.session.get("player_id")
    return ("eleve", pid, None) if pid else (None, None, None)


def _lien(tuto, slug):
    """Adresse de la première page du tutoriel (pour le relancer depuis l'Aide)."""
    for name in tuto.page_list():
        if name == "*":
            continue
        for kwargs in ({"slug": slug} if slug else None, None):
            try:
                return reverse(name, kwargs=kwargs) if kwargs else reverse(name)
            except NoReverseMatch:
                continue
    return None


def context(request):
    """Processeur de contexte : JSON des tutoriels de la page (base.html) et liste
    complète pour la page Aide."""
    public, pid, tid = _public(request)
    if not public:
        return {}
    match = getattr(request, "resolver_match", None)
    page = match.url_name if match else ""
    tutos = list(Tutorial.objects.filter(active=True, audience=public).prefetch_related("steps"))
    if not tutos:
        return {}
    vus = {}
    if pid or tid:
        qs = TutorialSeen.objects.filter(player_id=pid) if pid else TutorialSeen.objects.filter(teacher_id=tid)
        vus = dict(qs.values_list("tutorial__slug", "version"))
    ici = [t for t in tutos if page in t.page_list() or "*" in t.page_list()]
    out = {}
    if ici:
        data = {
            "url": reverse("tuto_vu"), "csrf": get_token(request),
            "serveur": bool(pid or tid),
            "tutos": [{
                "slug": t.slug, "titre": t.title, "type": t.kind, "version": t.version,
                "auto": t.auto and vus.get(t.slug, 0) < t.version,
                "etapes": [{"titre": s.title, "texte": s.text, "cible": s.target, "image": s.image}
                           for s in t.steps.all()],
            } for t in sorted(ici, key=lambda t: (t.kind != "nouveautes", t.order, t.id)) if t.steps.all()],
        }
        if data["tutos"]:
            out["tutoriels_json"] = data
    if page == "aide":
        slug = None
        ns = None
        try:
            from .context_processors import navigation
            ns = navigation(request).get("nav_space")
        except Exception:
            ns = None
        slug = ns.slug if ns else None
        out["tutoriels_aide"] = [{"titre": t.title, "slug": t.slug, "lien": l} for t in tutos
                                 if (l := _lien(t, slug))]
    return out


@require_POST
def tuto_vu(request):
    """Mémorise qu'un tutoriel a été vu ou passé (dans sa version actuelle)."""
    try:
        body = json.loads(request.body or b"{}")
    except ValueError:
        return JsonResponse({"ok": False}, status=400)
    pid, tid = request.session.get("player_id"), request.session.get("teacher_id")
    tuto = Tutorial.objects.filter(slug=str(body.get("slug", ""))[:60], active=True).first()
    if tuto:   # le public du tutoriel décide qui l'a vu (élève ou enseignant)
        pid, tid = (pid, None) if tuto.audience == "eleve" else (None, tid)
    if not tuto or not (pid or tid):
        return JsonResponse({"ok": False})
    if tid and not Teacher.objects.filter(id=tid, active=True).exists():
        return JsonResponse({"ok": False})
    lookup = {"tutorial": tuto, "player_id": pid} if pid else {"tutorial": tuto, "teacher_id": tid}
    TutorialSeen.objects.update_or_create(**lookup, defaults={"version": tuto.version})
    return JsonResponse({"ok": True})

