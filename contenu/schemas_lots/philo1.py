# Schémas — Philosophie 1ère (préfixe ph1)


@schema
def ph1_frise_periodes():
    s = S(560, 270)
    s.text(280, 24, "Les quatre périodes de la philosophie", 14, c=ENCRE, bold=True)
    y = 90
    blocs = [
        ("Antiquité", "", "VIe s. av. – Ve s.", BLEU,
         ["Protagoras", "Socrate, Platon", "Aristote", "Épicure, stoïciens"]),
        ("Moyen Âge", "et Renaissance", "Ve – XVIe s.", VERT,
         ["Augustin", "Averroès", "Thomas d'Aquin", "Machiavel, More,", "Érasme"]),
        ("Période", "moderne", "XVIIe – XVIIIe s.", ORANGE,
         ["Descartes", "Locke", "Hume", "Kant"]),
        ("Période", "contemporaine", "XIXe s. à nos jours", ROUGE,
         ["Claude Bernard", "Bachelard", "Popper", "Sartre"]),
    ]
    w, gap = 128, 8
    for k, (t1, t2, d, col, noms) in enumerate(blocs):
        x = 16 + k * (w + gap)
        s.rect(x, y - 46, w, 40, c=col, sw=2, fill=col, r=6)
        if t2:
            s.text(x + w / 2, y - 30, t1, 12, c="#FFFFFF", bold=True)
            s.text(x + w / 2, y - 14, t2, 12, c="#FFFFFF", bold=True)
        else:
            s.text(x + w / 2, y - 21, t1, 12.5, c="#FFFFFF", bold=True)
        s.text(x + w / 2, y + 22, d, 10.5, c=col, bold=True)
        s.line(x + 4, y + 34, x + w - 4, y + 34, c=GRIS, w=1)
        for i, n in enumerate(noms):
            s.text(x + w / 2, y + 56 + i * 24, n, 11.5, c=ENCRE)
    s.arrow(10, y + 2, 552, y + 2, c=ENCRE, w=2.5, head=10)
    return s


@schema
def ph1_grille_lecture():
    s = S(520, 300)
    s.text(260, 24, "La grille de lecture d'un texte", 14, c=ENCRE, bold=True)
    items = [
        ("Thème", "de quoi parle le texte ?", BLEU),
        ("Thèse", "que soutient l'auteur ?", ORANGE),
        ("Problème", "à quelle question répond-il ?", VERT),
        ("Structure logique", "quels sont les mouvements ?", ROUGE),
        ("Connecteurs", "car, mais, donc, ainsi…", BRUN),
        ("Concepts", "quels mots clés définir ?", BLEU),
        ("Arguments", "par quelles raisons ?", ORANGE),
        ("Intérêt", "portée et limites", VERT),
    ]
    for i, (t, q, col) in enumerate(items):
        cx = 14 + (i % 2) * 254
        cy = 44 + (i // 2) * 62
        s.rect(cx, cy, 238, 50, c=col, sw=2, fill="#FFFFFF", r=8)
        s.rect(cx, cy, 238, 20, c=col, sw=2, fill=col, r=8)
        s.text(cx + 119, cy + 15, t, 12, c="#FFFFFF", bold=True)
        s.text(cx + 119, cy + 39, q, 11.5, c=ENCRE, italic=True)
    return s


def _etapes(titre, etapes, couleur):
    n = len(etapes)
    h = 52 + n * 54
    s = S(480, h)
    s.text(240, 24, titre, 14, c=ENCRE, bold=True)
    for i, (t, ex) in enumerate(etapes):
        y = 40 + i * 54
        s.rect(60, y, 360, 38, c=couleur, sw=2, fill="#FFFFFF", r=8)
        s.circle(40, y + 19, 14, c=couleur, w=2, fill=couleur)
        s.text(40, y + 24, str(i + 1), 13, c="#FFFFFF", bold=True)
        s.text(240, y + 16, t, 12.5, c=ENCRE, bold=True)
        s.text(240, y + 31, ex, 10.5, c=GRIS, italic=True)
        if i < n - 1:
            s.arrow(240, y + 38, 240, y + 54, c=ENCRE, w=1.5, head=6)
    return s


@schema
def ph1_intro_commentaire():
    return _etapes("Introduction du commentaire de texte", [
        ("Le thème", "« Ce texte porte sur… »"),
        ("Le problème", "« L'auteur se demande si… ? »"),
        ("La thèse", "« Il soutient que… »"),
        ("La structure logique", "« Il montre d'abord… puis… »"),
    ], BLEU)


@schema
def ph1_problematisation():
    return _etapes("L'essai de problématisation", [
        ("Définir les mots essentiels", "argent, faire, bonheur…"),
        ("Reformuler le sujet", "la richesse suffit-elle à rendre heureux ?"),
        ("Formuler le problème (question)", "le bonheur dépend-il des biens matériels ?"),
        ("Dégager les axes d'analyse", "axe 1 : en quoi… ? axe 2 : n'est-il pas… ?"),
    ], VERT)


@schema
def ph1_intro_dissertation():
    return _etapes("Introduction de la dissertation", [
        ("Entrée en matière", "constat, situation, citation précise"),
        ("Position du sujet", "le sujet et sa tension (pourtant…)"),
        ("Problème", "la question centrale"),
        ("Annonce des axes", "« Nous verrons d'abord… puis… »"),
    ], ORANGE)
