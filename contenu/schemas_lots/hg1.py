# Schémas Histoire-Géographie 1ère (préfixe hg1_)


@schema
def hg1_rev_industrielles():
    s = S(500, 270)
    s.text(250, 28, "Les deux révolutions industrielles", 13, c=ENCRE, bold=True)
    cols = [(14, "1re révolution", "fin XVIIIe – milieu XIXe", BLEU,
             ["Angleterre d'abord", "charbon, vapeur", "textile, sidérurgie", "chemin de fer"]),
            (256, "2e révolution", "fin XIXe – début XXe", ORANGE,
             ["Allemagne, États-Unis", "électricité, pétrole", "acier, chimie, automobile", "taylorisme, grandes firmes"])]
    for x, t, d, col, items in cols:
        s.rect(x, 44, 230, 212, c=col, sw=2, fill="#FFFFFF", r=10)
        s.rect(x, 44, 230, 50, c=col, sw=2, fill=col, r=10)
        s.text(x + 115, 66, t, 13, c="#FFFFFF", bold=True)
        s.text(x + 115, 84, d, 11, c="#FFFFFF")
        for i, it in enumerate(items):
            s.text(x + 115, 128 + i * 34, it, 12, c=ENCRE)
    return s


@schema
def hg1_admin_coloniale():
    s = S(500, 330)
    s.text(250, 24, "L'administration coloniale française (AOF)", 13, c=ENCRE, bold=True)
    niv = ["Ministre des Colonies (Paris)", "Gouverneur général de l'AOF (Dakar)",
           "Lieutenant-gouverneur (une colonie)", "Commandant de cercle",
           "Chef de subdivision", "Chef de canton", "Chef de village"]
    cols = [ROUGE, ROUGE, ORANGE, ORANGE, ORANGE, VERT, VERT]
    for i, (t, c) in enumerate(zip(niv, cols)):
        y = 40 + i * 40
        s.rect(110, y, 280, 28, c=c, sw=2, fill="#FFFFFF", r=6)
        s.text(250, y + 19, t, 12, c=ENCRE, bold=(i < 2))
        if i < 6:
            s.arrow(250, y + 28, 250, y + 40, c=ENCRE, w=1.5, head=6)
    s.text(400, 66, "Européens", 10.5, c=ROUGE, anchor="start", italic=True)
    s.text(400, 300, "Africains", 10.5, c=VERT, anchor="start", italic=True)
    s.text(400, 314, "(auxiliaires)", 10.5, c=VERT, anchor="start", italic=True)
    return s


@schema
def hg1_conquete_ci():
    s = S(500, 210)
    s.text(250, 26, "La conquête de la Côte d'Ivoire", 13, c=ENCRE, bold=True)
    y = 110
    s.arrow(14, y, 488, y, w=3)
    x0, k = 30, 13     # 1887 -> 30 ; 1 an = 13 px

    def X(a):
        return x0 + (a - 1887) * k
    s.rect(X(1893), y - 34, X(1908) - X(1893), 34, c="none", sw=0, fill="#CDEBDB")
    s.text((X(1893) + X(1908)) / 2, y - 20, "pénétration pacifique", 11, c=ENCRE, bold=True)
    s.text((X(1893) + X(1908)) / 2, y - 6, "(traités, explorations)", 10, c=BRUN)
    s.rect(X(1908), y - 34, X(1920) - X(1908), 34, c="none", sw=0, fill="#F6C9A0")
    s.text((X(1908) + X(1920)) / 2, y - 20, "« manière forte »", 11, c=ENCRE, bold=True)
    s.text((X(1908) + X(1920)) / 2, y - 6, "(Angoulvant)", 10, c=BRUN)
    for a, lab in [(1887, "1887"), (1893, "1893"), (1908, "1908"), (1920, "1920")]:
        s.line(X(a), y - 6, X(a), y + 8, w=2)
        s.text(X(a) + (10 if a == 1887 else 0), y + 25, lab, 12, c=ORANGE, bold=True)
    s.text(X(1887) + 4, y + 44, "Treich-Laplène,", 10, c=BRUN, anchor="start")
    s.text(X(1887) + 4, y + 58, "Binger", 10, c=BRUN, anchor="start")
    s.text(X(1893), y + 72, "colonie (10 mars)", 10, c=BRUN)
    s.text(X(1908), y + 44, "Angoulvant", 10, c=BRUN)
    s.text(X(1908), y + 58, "gouverneur", 10, c=BRUN)
    s.text(X(1920) + 8, y + 44, "fin des grandes", 10, c=BRUN, anchor="end")
    s.text(X(1920) + 8, y + 58, "résistances", 10, c=BRUN, anchor="end")
    return s


@schema
def hg1_alliances_1914():
    s = S(500, 230)
    s.text(250, 26, "Les deux blocs d'alliances en 1914", 13, c=ENCRE, bold=True)
    blocs = [(20, "TRIPLE ALLIANCE", "(Triplice, 1882)", ROUGE, ["Allemagne", "Autriche-Hongrie", "Italie*"]),
             (270, "TRIPLE ENTENTE", "(1907)", BLEU, ["France", "Royaume-Uni", "Russie"])]
    for x, t, d, col, pays in blocs:
        s.rect(x, 44, 210, 150, c=col, sw=2.5, fill="#FFFFFF", r=10)
        s.text(x + 105, 70, t, 13, c=col, bold=True)
        s.text(x + 105, 88, d, 11, c=BRUN)
        for i, p in enumerate(pays):
            s.text(x + 105, 120 + i * 24, p, 12.5, c=ENCRE)
    s.text(250, 122, "⟷", 22, c=ENCRE)
    s.text(250, 216, "* L'Italie reste neutre en 1914 puis rejoint l'Entente en 1915.", 10.5, c=BRUN, italic=True)
    return s


@schema
def hg1_frise_2gm():
    s = S(500, 230)
    s.text(250, 24, "De la crise de 1929 à la fin de la guerre", 13, c=ENCRE, bold=True)
    y = 112
    s.arrow(14, y, 488, y, w=3)
    x0, k = 30, 26     # 1929 -> 30

    def X(a):
        return x0 + (a - 1929) * k
    s.rect(X(1939.67), y - 26, X(1945.67) - X(1939.67), 26, c="none", sw=0, fill="#F6C9A0")
    s.text((X(1939.67) + X(1945.67)) / 2, y - 9, "Seconde Guerre mondiale", 11, c=ENCRE, bold=True)
    haut = [(1929, "1929", "krach"), (1933, "1933", "Hitler")]
    for a, lab, ev in haut:
        s.line(X(a), y - 6, X(a), y + 8, w=2)
        s.text(X(a) + (10 if a == 1929 else 0), y + 25, lab, 12, c=ORANGE, bold=True)
        s.text(X(a) + (10 if a == 1929 else 0), y + 41, ev, 10, c=BRUN)
    for a, lab, ev, dy in [(1936.2, "1936", "Rhénanie", 0), (1938.2, "1938", "Anschluss", -60),
                           (1939.67, "1939", "Pologne", 0), (1941.9, "1941", "Pearl Harbor", -60),
                           (1944.4, "1944", "Débarquement", 0)]:
        s.line(X(a), y - 6, X(a), y + 8, w=2)
        if dy == 0:
            s.text(X(a), y + 25, lab, 12, c=ORANGE, bold=True)
            s.text(X(a), y + 41, ev, 10, c=BRUN)
        else:
            s.text(X(a), y - 50, lab, 12, c=ORANGE, bold=True)
            s.text(X(a), y - 36, ev, 10, c=BRUN)
            s.line(X(a), y - 32, X(a), y - 27, c=GRIS, w=1)
    s.line(X(1945.6), y - 6, X(1945.6), y + 8, w=2)
    s.text(X(1945.6) - 6, y + 60, "1945 : capitulation de", 10, c=ROUGE, bold=True, anchor="end")
    s.text(X(1945.6) - 6, y + 74, "l'Allemagne (mai), du Japon (sept.)", 10, c=ROUGE, anchor="end")
    s.line(X(1945.6), y + 10, X(1945.6), y + 64, c=GRIS, w=1, dash="2,3")
    return s


@schema
def hg1_pyramides():
    s = S(500, 270)
    s.text(250, 24, "Deux formes de pyramides des âges", 13, c=ENCRE, bold=True)
    base = 220
    # pyramide jeune
    cx = 125
    s.line(cx, 48, cx, base, c=GRIS, w=1)
    for i in range(8):
        w = 100 - i * 12.5
        y = base - (i + 1) * 20
        s.rect(cx - w, y, w, 19, c="none", sw=0, fill="#9DBFE3")
        s.rect(cx, y, w, 19, c="none", sw=0, fill="#F6C9A0")
    s.text(cx, base + 20, "Base large, sommet étroit", 11.5, c=ENCRE, bold=True)
    s.text(cx, base + 36, "population jeune (Côte d'Ivoire)", 10.5, c=BRUN)
    # pyramide vieillie (ogive)
    cx = 375
    s.line(cx, 48, cx, base, c=GRIS, w=1)
    larg = [52, 54, 58, 62, 64, 62, 56, 44]
    for i, w in enumerate(larg):
        y = base - (i + 1) * 20
        s.rect(cx - w, y, w, 19, c="none", sw=0, fill="#9DBFE3")
        s.rect(cx, y, w, 19, c="none", sw=0, fill="#F6C9A0")
    s.text(cx, base + 20, "Base rétrécie (ogive)", 11.5, c=ENCRE, bold=True)
    s.text(cx, base + 36, "population vieillissante (Europe)", 10.5, c=BRUN)
    s.text(18, 56, "âges élevés", 10, c=BRUN, anchor="start", italic=True)
    s.text(18, 214, "jeunes", 10, c=BRUN, anchor="start", italic=True)
    s.text(250, 56, "hommes | femmes", 10, c=BRUN, italic=True)
    return s


@schema
def hg1_croissance_mondiale():
    s = S(480, 290)
    s.text(240, 24, "Évolution de la population mondiale", 13, c=ENCRE, bold=True)
    s.text(240, 42, "(milliards d'habitants, valeurs arrondies)", 11, c=BRUN)
    data = [("1800", 1.0), ("1900", 1.6), ("1950", 2.5), ("2000", 6.1), ("2022", 8.0)]
    base, top = 245, 75
    sc = (base - top) / 8
    s.line(40, base, 460, base, w=2)
    for i, (an, v) in enumerate(data):
        x = 62 + i * 80
        h = v * sc
        s.rect(x, base - h, 48, h, c="none", sw=0, fill=BLEU if i < 3 else ORANGE)
        s.text(x + 24, base - h - 6, f"{v:g}".replace(".", ","), 12, c=ENCRE, bold=True)
        s.text(x + 24, base + 18, an, 12, c=ENCRE)
    s.text(130, 110, "croissance lente", 11, c=BLEU, italic=True)
    s.text(130, 126, "puis régulière", 11, c=BLEU, italic=True)
    s.text(246, 140, "« explosion »", 11, c=ORANGE, bold=True)
    s.text(246, 156, "après 1950", 11, c=ORANGE, italic=True)
    return s


@schema
def hg1_admin_ci():
    s = S(500, 300)
    s.text(250, 24, "L'organisation administrative de la Côte d'Ivoire", 13, c=ENCRE, bold=True)
    s.rect(170, 40, 160, 34, c=ENCRE, sw=2, fill="#EADFCE", r=8)
    s.text(250, 62, "ÉTAT", 14, c=ENCRE, bold=True)
    s.arrow(210, 74, 125, 102, c=ENCRE, w=2, head=8)
    s.arrow(290, 74, 375, 102, c=ENCRE, w=2, head=8)
    s.rect(20, 104, 210, 40, c=BLEU, sw=2, fill="#E8F1FB", r=8)
    s.text(125, 122, "DÉCONCENTRATION", 12, c=BLEU, bold=True)
    s.text(125, 137, "agents nommés par l'État", 10, c=BLEU)
    s.rect(270, 104, 210, 40, c=VERT, sw=2, fill="#EAF7F0", r=8)
    s.text(375, 122, "DÉCENTRALISATION", 12, c=VERT, bold=True)
    s.text(375, 137, "élus locaux, autonomie", 10, c=VERT)
    for i, (t, a) in enumerate([("région", "préfet de région"), ("département", "préfet"),
                                ("sous-préfecture", "sous-préfet"), ("village", "chef de village")]):
        y = 170 + i * 26
        s.text(30, y, "• " + t, 11.5, c=ENCRE, anchor="start", bold=True)
        s.text(150, y, a, 10.5, c=BRUN, anchor="start")
    for i, (t, a) in enumerate([("région (31)", "conseil régional"), ("commune (201)", "conseil municipal, maire"),
                                ("district autonome*", "Abidjan, Yamoussoukro")]):
        y = 170 + i * 34
        s.text(280, y, "• " + t, 11.5, c=ENCRE, anchor="start", bold=True)
        s.text(292, y + 14, a, 10, c=BRUN, anchor="start")
    s.text(250, 288, "* Seuls districts autonomes depuis 2026, dirigés par un ministre-gouverneur.", 10, c=BRUN, italic=True)
    return s


@schema
def hg1_carte_amenagement_ci():
    s = S(400, 360)
    P = _ci(s, x0=40, y0=40, k=42)
    x, y = P(-5.4, 7.15)
    s.ellipse(x, y, 10, 14, c=BLEU, w=1.5, fill="#BFDDF5")
    s.text(x - 14, y - 4, "Kossou", 10.5, c=BLEU, anchor="end", bold=True)
    s.text(x - 14, y + 9, "(AVB)", 10, c=BLEU, anchor="end")
    _villes(s, P, ("Abidjan", "San-Pédro", "Yamoussoukro", "Bouaké"))
    x, y = P(*VILLES["San-Pédro"])
    s.text(x + 6, y + 10, "port (ARSO)", 10, c=ORANGE, anchor="start", bold=True)
    x, y = P(*VILLES["Abidjan"])
    s.text(x + 6, y - 19, "port (1951)", 10, c=ORANGE, anchor="start", bold=True)
    x, y = P(*VILLES["Yamoussoukro"])
    s.text(x - 6, y + 14, "capitale politique (1983)", 10, c=ROUGE, anchor="middle", bold=True)
    x, y = P(-7.3, 5.6)
    s.text(x, y, "Sud-Ouest", 11, c=VERT, bold=True, italic=True)
    _ocean(s, P)
    s.text(200, 22, "Quelques grandes réalisations d'aménagement", 12, c=ENCRE, bold=True)
    return s


@schema
def hg1_triade():
    s = S(480, 280)
    s.text(240, 24, "La Triade, cœur de la mondialisation", 13, c=ENCRE, bold=True)
    pts = {"am": (100, 100), "eu": (380, 100), "as": (240, 230)}
    s.line(*pts["am"], *pts["eu"], c=ORANGE, w=5)
    s.line(*pts["am"], *pts["as"], c=ORANGE, w=5)
    s.line(*pts["eu"], *pts["as"], c=ORANGE, w=5)
    for k, t1, t2 in [("am", "Amérique", "du Nord"), ("eu", "Union", "européenne"), ("as", "Asie", "orientale")]:
        x, y = pts[k]
        s.circle(x, y, 44, c=BLEU, w=2.5, fill="#E8F1FB")
        s.text(x, y - 2, t1, 12, c=BLEU, bold=True)
        s.text(x, y + 14, t2, 12, c=BLEU, bold=True)
    s.text(240, 74, "flux de marchandises,", 10.5, c=BRUN)
    s.text(240, 88, "capitaux, informations", 10.5, c=BRUN)
    s.text(36, 220, "Afrique :", 11, c=ROUGE, bold=True, anchor="start")
    s.text(36, 236, "faible part", 10.5, c=ROUGE, anchor="start")
    s.text(36, 250, "des échanges", 10.5, c=ROUGE, anchor="start")
    return s
