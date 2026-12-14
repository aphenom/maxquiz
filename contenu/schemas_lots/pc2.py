# Schémas de Physique-Chimie de 2nde A (chimie commune A/C + physique série A) — préfixe pc2_


def _pc2_lewis(s, x, y, sym, sides, size=22, c=ENCRE, cd=ORANGE):
    """Symbole + électrons de valence. sides = (haut, droite, bas, gauche) : 'd' doublet (tiret), 'e' électron (point)."""
    s.text(x, y + size * 0.36, sym, size, c=c, bold=True)
    off = size * 0.78
    offx = size * 0.36 * len(sym) + 7
    pos = [(0, -1), (1, 0), (0, 1), (-1, 0)]
    for k, kind in enumerate(sides):
        if not kind:
            continue
        ux, uy = pos[k]
        cx, cy = x + ux * offx, y + uy * off
        if kind == "e":
            s.circle(cx, cy, 3, c=cd, w=1, fill=cd)
        else:
            if ux == 0:
                s.line(cx - 8, cy, cx + 8, cy, c=cd, w=2.5)
            else:
                s.line(cx, cy - 8, cx, cy + 8, c=cd, w=2.5)


@schema
def pc2_modele_atome():
    s = S(460, 270)
    cx, cy = 140, 135
    for r, lab in ((42, "K"), (74, "L"), (106, "M")):
        s.circle(cx, cy, r, c=GRIS, w=1.5, dash="5,4")
        s.text(cx + r * 0.71 + 8, cy - r * 0.71 - 4, lab, 13, c=GRIS, bold=True)
    s.circle(cx, cy, 15, c=ORANGE, w=2, fill="#FBD9B8")
    s.text(cx, cy + 5, "+", 15, c=ORANGE, bold=True)
    for r, n, a0 in ((42, 2, 0), (74, 8, 22.5), (106, 1, 200)):
        for k in range(n):
            a = math.radians(a0 + 360 * k / n)
            s.circle(cx + r * math.cos(a), cy - r * math.sin(a), 5, c=BLEU, w=1, fill=BLEU)
    s.text(268, 50, "Sodium (Z = 11)", 14, c=ENCRE, bold=True, anchor="start")
    s.circle(276, 82, 7, c=ORANGE, w=2, fill="#FBD9B8")
    s.text(290, 87, "noyau : 11 protons", 12, anchor="start")
    s.text(290, 104, "et 12 neutrons", 12, anchor="start")
    s.circle(276, 130, 5, c=BLEU, w=1, fill=BLEU)
    s.text(290, 135, "11 électrons", 12, anchor="start")
    s.text(270, 172, "Couches : K (2), L (8), M (1)", 12, c=BRUN, anchor="start")
    s.text(270, 198, "Formule électronique :", 12, c=BRUN, anchor="start")
    s.text(270, 222, "K² L⁸ M¹", 16, c=VERT, bold=True, anchor="start")
    s.text(270, 252, "(schéma non à l'échelle)", 11, c=GRIS, italic=True, anchor="start")
    return s


@schema
def pc2_tableau_periodique():
    s = S(470, 300)
    x0, y0, w, h = 55, 42, 50, 46
    rows = [
        [(1, "H"), None, None, None, None, None, None, (2, "He")],
        [(3, "Li"), (4, "Be"), (5, "B"), (6, "C"), (7, "N"), (8, "O"), (9, "F"), (10, "Ne")],
        [(11, "Na"), (12, "Mg"), (13, "Al"), (14, "Si"), (15, "P"), (16, "S"), (17, "Cl"), (18, "Ar")],
        [(19, "K"), (20, "Ca"), (31, "Ga"), (32, "Ge"), (33, "As"), (34, "Se"), (35, "Br"), (36, "Kr")],
    ]
    fills = {0: "#FBD9B8", 1: "#FCEBC2", 6: "#CBEBD9", 7: "#D3E2F3"}
    for j in range(8):
        s.text(x0 + j * w + w / 2, y0 - 10, str(j + 1), 13, c=BRUN, bold=True)
    for i, row in enumerate(rows):
        s.text(x0 - 14, y0 + i * h + h / 2 + 5, str(i + 1), 13, c=BRUN, bold=True)
        for j, cell in enumerate(row):
            if cell is None:
                continue
            z, sym = cell
            fill = fills.get(j, "#FFFFFF")
            if sym == "H":
                fill = "#FFFFFF"
            x, y = x0 + j * w, y0 + i * h
            s.rect(x, y, w, h, c=ENCRE, sw=1.2, fill=fill)
            s.text(x + 5, y + 13, str(z), 10, c=BRUN, anchor="start")
            s.text(x + w / 2, y + 36, sym, 16, bold=True)
    ly = 250
    for x, (fill, lab) in zip((20, 112, 262, 370), [("#FBD9B8", "alcalins"), ("#FCEBC2", "alcalino-terreux"),
                                     ("#CBEBD9", "halogènes"), ("#D3E2F3", "gaz rares")]):
        s.rect(x, ly, 16, 14, c=ENCRE, sw=1, fill=fill)
        s.text(x + 22, ly + 12, lab, 12, anchor="start")
    s.text(235, 288, "Classement par numéro atomique Z croissant", 12, c=BRUN)
    return s


@schema
def pc2_lewis_atomes():
    s = S(460, 190)
    data = [("H", 1, (None, "e", None, None)), ("C", 6, ("e", "e", "e", "e")),
            ("N", 7, ("d", "e", "e", "e")), ("O", 8, ("d", "e", "d", "e")),
            ("Cl", 17, ("d", "e", "d", "d")), ("Ne", 10, ("d", "d", "d", "d"))]
    for k, (sym, z, sides) in enumerate(data):
        x = 42 + k * 75
        _pc2_lewis(s, x, 70, sym, sides)
        s.text(x, 132, f"Z = {z}", 12, c=BRUN)
    s.circle(60, 168, 3, c=ORANGE, w=1, fill=ORANGE)
    s.text(70, 172, "électron célibataire", 12, anchor="start")
    s.line(240, 168, 256, 168, c=ORANGE, w=2.5)
    s.text(264, 172, "doublet d'électrons", 12, anchor="start")
    return s


@schema
def pc2_lewis_molecules():
    s = S(460, 296)
    cd = ORANGE

    def at(x, y, sym):
        s.text(x, y + 7, sym, 20, bold=True)

    def dbl(x, y, horiz=True):
        if horiz:
            s.line(x - 8, y, x + 8, y, c=cd, w=2.5)
        else:
            s.line(x, y - 8, x, y + 8, c=cd, w=2.5)
    # H2O
    x, y = 90, 70
    at(x, y, "O")
    s.line(x - 12, y, x - 38, y, w=2.5); at(x - 50, y, "H")
    s.line(x + 12, y, x + 38, y, w=2.5); at(x + 50, y, "H")
    dbl(x, y - 17); dbl(x, y + 17)
    s.text(x, y + 48, "H₂O : eau", 12, c=BRUN, bold=True)
    # NH3
    x, y = 320, 62
    at(x, y, "N")
    s.line(x - 12, y, x - 38, y, w=2.5); at(x - 50, y, "H")
    s.line(x + 12, y, x + 38, y, w=2.5); at(x + 50, y, "H")
    s.line(x, y + 13, x, y + 36, w=2.5); at(x, y + 50, "H")
    dbl(x, y - 17)
    s.text(x, y + 82, "NH₃ : ammoniac", 12, c=BRUN, bold=True)
    # CH4
    x, y = 90, 205
    at(x, y, "C")
    s.line(x - 12, y, x - 38, y, w=2.5); at(x - 50, y, "H")
    s.line(x + 12, y, x + 38, y, w=2.5); at(x + 50, y, "H")
    s.line(x, y - 13, x, y - 32, w=2.5); at(x, y - 46, "H")
    s.line(x, y + 13, x, y + 32, w=2.5); at(x, y + 46, "H")
    s.text(x, y + 78, "CH₄ : méthane", 12, c=BRUN, bold=True)
    # CO2
    x, y = 320, 205
    at(x, y, "C")
    for sg in (-1, 1):
        s.line(x + sg * 12, y - 4, x + sg * 40, y - 4, w=2.5)
        s.line(x + sg * 12, y + 4, x + sg * 40, y + 4, w=2.5)
        ox = x + sg * 54
        at(ox, y, "O")
        dbl(ox, y - 17); dbl(ox, y + 17)
    s.text(x, y + 48, "CO₂ : dioxyde de carbone", 12, c=BRUN, bold=True)
    s.text(446, 270, "noir : liaison", 11, c=ENCRE, anchor="end")
    s.text(446, 285, "orange : doublet non liant", 11, c=ORANGE, anchor="end")
    return s


@schema
def pc2_cristal_nacl():
    s = S(460, 280)
    a, dx, dy = 70, 48, -34
    ox, oy = 60, 215
    pts = []
    for k in (1, 0):            # face arrière d'abord
        for j in range(3):
            for i in range(3):
                x = ox + i * a + k * dx
                y = oy - j * a + k * dy
                pts.append((k, i, j, x, y))
    # arêtes
    for k in (1, 0):
        for t in range(3):
            c = GRIS if k else ENCRE
            s.line(ox + k * dx, oy - t * a + k * dy, ox + 2 * a + k * dx, oy - t * a + k * dy, c=c, w=1)
            s.line(ox + t * a + k * dx, oy + k * dy, ox + t * a + k * dx, oy - 2 * a + k * dy, c=c, w=1)
    for j in range(3):
        for i in range(3):
            s.line(ox + i * a, oy - j * a, ox + i * a + dx, oy - j * a + dy, c=GRIS, w=1)
    for k, i, j, x, y in pts:
        if (i + j + k) % 2 == 0:
            s.circle(x, y, 15, c=VERT, w=1.5, fill="#CBEBD9" if k else "#7FD1A8")
        else:
            s.circle(x, y, 8, c=ORANGE, w=1.5, fill="#FBD9B8" if k else "#F5A55C")
    s.circle(330, 70, 15, c=VERT, w=1.5, fill="#7FD1A8")
    s.text(352, 75, "ion Cl⁻", 13, anchor="start", bold=True)
    s.circle(330, 110, 8, c=ORANGE, w=1.5, fill="#F5A55C")
    s.text(352, 115, "ion Na⁺", 13, anchor="start", bold=True)
    s.text(318, 160, "Chaque ion est", 12, c=BRUN, anchor="start")
    s.text(318, 177, "entouré de 6 ions", 12, c=BRUN, anchor="start")
    s.text(318, 194, "de signe contraire.", 12, c=BRUN, anchor="start")
    s.text(318, 224, "Formule statistique :", 12, c=BRUN, anchor="start")
    s.text(318, 246, "NaCl", 16, c=VERT, bold=True, anchor="start")
    return s


@schema
def pc2_tests_ions():
    s = S(470, 300)
    data = [("Cu²⁺", "soude", "#2F6FB5", "#D3E2F3", "bleu"),
            ("Fe²⁺", "soude", "#7DAF6B", "#E3F0DA", "vert"),
            ("Fe³⁺", "soude", "#B5542A", "#F6E0C8", "rouille"),
            ("Cl⁻", "nitrate d'argent", "#FFFFFF", "#F2F2F2", "blanc")]
    for k, (ion, reac, col, liq, nom) in enumerate(data):
        x = 62 + k * 115
        top, bot, w = 40, 190, 34
        s.path(f"M{x - w / 2},{top + 50} L{x - w / 2},{bot - 17} A17,17 0 0,0 {x + w / 2},{bot - 17} "
               f"L{x + w / 2},{top + 50} Z", c="none", w=0, fill=liq)
        s.path(f"M{x - w / 2 + 2},{bot - 30} L{x - w / 2 + 2},{bot - 17} A15,15 0 0,0 {x + w / 2 - 2},{bot - 17} "
               f"L{x + w / 2 - 2},{bot - 30} Z", c=GRIS if col == "#FFFFFF" else col, w=1, fill=col)
        s.path(f"M{x - w / 2},{top} L{x - w / 2},{bot - 17} A17,17 0 0,0 {x + w / 2},{bot - 17} L{x + w / 2},{top}",
               c=ENCRE, w=2)
        for t in range(5):
            s.circle(x - 8 + 4 * t, bot - 40 - (t % 2) * 10, 2.5, c=GRIS if col == "#FFFFFF" else col, w=1,
                     fill=col)
        s.text(x, 26, ion, 15, bold=True)
        s.text(x, 216, "+ " + reac, 11, c=BRUN)
        s.text(x, 238, "précipité", 12, c=ENCRE)
        s.text(x, 256, nom, 13, c=ENCRE if col == "#FFFFFF" else col, bold=True)
    s.text(235, 288, "Quelques gouttes de réactif → précipité caractéristique", 12, c=BRUN)
    return s


@schema
def pc2_trajectoires():
    s = S(470, 210)
    # rectiligne
    for k in range(6):
        s.dot(25 + 24 * k, 150 - 18 * k, "", c=BLEU)
    s.line(20, 154, 150, 56, c=GRIS, w=1, dash="4,4")
    s.text(85, 192, "rectiligne", 13, c=BLEU, bold=True)
    # circulaire
    cx, cy, r = 235, 100, 52
    s.circle(cx, cy, r, c=GRIS, w=1, dash="4,4")
    for k in range(8):
        a = math.radians(45 * k)
        s.dot(cx + r * math.cos(a), cy - r * math.sin(a), "", c=ORANGE)
    s.dot(cx, cy, "", c=GRIS)
    s.text(cx, 192, "circulaire", 13, c=ORANGE, bold=True)
    # curviligne
    s.path("M320,150 C350,40 400,40 420,110", c=GRIS, w=1, dash="4,4")
    for t in [0.0, 0.2, 0.4, 0.6, 0.8, 1.0]:
        p0, p1, p2, p3 = (320, 150), (350, 40), (400, 40), (420, 110)
        x = (1 - t) ** 3 * p0[0] + 3 * (1 - t) ** 2 * t * p1[0] + 3 * (1 - t) * t * t * p2[0] + t ** 3 * p3[0]
        y = (1 - t) ** 3 * p0[1] + 3 * (1 - t) ** 2 * t * p1[1] + 3 * (1 - t) * t * t * p2[1] + t ** 3 * p3[1]
        s.dot(x, y, "", c=VERT)
    s.text(390, 192, "curviligne", 13, c=VERT, bold=True)
    s.text(235, 20, "Positions successives d'un point mobile", 12, c=BRUN)
    return s


@schema
def pc2_types_equilibre():
    s = S(470, 200)
    # stable : bille au fond d'un bol
    s.path("M20,80 Q85,190 150,80", c=ENCRE, w=2.5)
    s.circle(85, 120, 12, c=ORANGE, w=2, fill="#FBD9B8")
    s.text(85, 178, "stable", 14, c=VERT, bold=True)
    # instable : bille au sommet d'un dôme
    s.path("M170,160 Q235,50 300,160", c=ENCRE, w=2.5)
    s.circle(235, 93, 12, c=ORANGE, w=2, fill="#FBD9B8")
    s.text(235, 178, "instable", 14, c=ROUGE, bold=True)
    # indifférent : plan horizontal
    s.line(320, 140, 455, 140, c=ENCRE, w=2.5)
    s.circle(387, 128, 12, c=ORANGE, w=2, fill="#FBD9B8")
    s.circle(427, 128, 12, c=ORANGE, w=1.5, fill="none", dash="3,3")
    s.arrow(402, 110, 416, 110, c=GRIS, w=1.5, head=6)
    s.text(387, 178, "indifférent", 14, c=BLEU, bold=True)
    s.text(235, 22, "Une bille légèrement écartée de sa position d'équilibre", 12, c=BRUN)
    return s


@schema
def pc2_livre_table():
    s = S(440, 260)
    s.rect(40, 150, 220, 14, c=BRUN, sw=0, fill=BRUN)
    s.line(70, 164, 70, 250, c=BRUN, w=6)
    s.line(230, 164, 230, 250, c=BRUN, w=6)
    s.rect(100, 112, 100, 38, sw=2, fill="#D3E2F3")
    s.text(178, 126, "livre", 11, c=BRUN, italic=True)
    G = (150, 131)
    s.arrow(150, 150, 150, 70, c=VERT, w=3)
    s.text(164, 80, "R", 16, c=VERT, bold=True)
    s.arrow(G[0], G[1], G[0], G[1] + 80, c=ORANGE, w=3)
    s.text(G[0] + 14, G[1] + 76, "P", 16, c=ORANGE, bold=True)
    s.dot(G[0], G[1], "G", dx=-14, dy=4, size=13)
    s.dot(150, 150, "", c=VERT)
    s.text(290, 80, "Système : le livre", 12, c=ENCRE, bold=True, anchor="start")
    s.text(290, 104, "P : poids (Terre)", 12, c=ORANGE, anchor="start")
    s.text(290, 124, "R : réaction de", 12, c=VERT, anchor="start")
    s.text(290, 140, "la table", 12, c=VERT, anchor="start")
    s.text(290, 172, "Équilibre :", 12, c=BRUN, bold=True, anchor="start")
    s.text(290, 192, "P + R = 0", 14, c=BRUN, bold=True, anchor="start")
    s.text(290, 212, "R = P", 14, c=BRUN, bold=True, anchor="start")
    return s


@schema
def pc2_trois_forces_fils():
    s = S(480, 270)
    s.rect(15, 28, 310, 10, c=BRUN, sw=0, fill=BRUN)
    O = (170, 120)
    L = 82 / math.cos(math.radians(60))       # fils à 60° de la verticale
    A = (O[0] - L * math.sin(math.radians(60)), O[1] - 82)
    B = (O[0] + L * math.sin(math.radians(60)), O[1] - 82)
    s.line(O[0], O[1], A[0], A[1], w=2)
    s.line(O[0], O[1], B[0], B[1], w=2)
    s.dot(A[0], A[1], "A", dx=-10, dy=24, size=12)
    s.dot(B[0], B[1], "B", dx=10, dy=24, size=12)
    s.line(O[0], O[1] - 82, O[0], O[1], c=GRIS, w=1, dash="4,4")
    s.text(O[0] - 14, O[1] - 50, "60°", 11, c=GRIS)
    s.text(O[0] + 16, O[1] - 50, "60°", 11, c=GRIS)
    s.circle(O[0], O[1] + 14, 14, c=ENCRE, w=2, fill="#FCEBC2")
    s.dot(O[0], O[1], "", size=12)
    u1 = ((A[0] - O[0]) / L, (A[1] - O[1]) / L)
    u2 = ((B[0] - O[0]) / L, (B[1] - O[1]) / L)
    k = 80                                     # T1 = T2 = P : trois flèches de même longueur
    s.arrow(O[0], O[1], O[0] + k * u1[0], O[1] + k * u1[1], c=BLEU, w=3)
    s.text(O[0] + k * u1[0] + 4, O[1] + k * u1[1] + 26, "T1", 14, c=BLEU, bold=True)
    s.arrow(O[0], O[1], O[0] + k * u2[0], O[1] + k * u2[1], c=VERT, w=3)
    s.text(O[0] + k * u2[0] - 4, O[1] + k * u2[1] + 26, "T2", 14, c=VERT, bold=True)
    s.arrow(O[0], O[1], O[0], O[1] + k, c=ORANGE, w=3)
    s.text(O[0] + 16, O[1] + k - 3, "P", 15, c=ORANGE, bold=True)
    s.text(170, 255, "Lampe suspendue à deux fils", 12, c=BRUN, bold=True)
    # polygone des forces
    q = 110
    P0 = (440, 70)
    P1 = (P0[0], P0[1] + q)
    P2 = (P1[0] + q * u1[0], P1[1] + q * u1[1])
    s.arrow(P0[0], P0[1], P1[0], P1[1], c=ORANGE, w=3)
    s.text(P0[0] + 14, (P0[1] + P1[1]) / 2, "P", 14, c=ORANGE, bold=True)
    s.arrow(P1[0], P1[1], P2[0], P2[1], c=BLEU, w=3)
    s.text((P1[0] + P2[0]) / 2 - 4, (P1[1] + P2[1]) / 2 + 22, "T1", 14, c=BLEU, bold=True)
    s.arrow(P2[0], P2[1], P0[0], P0[1], c=VERT, w=3)
    s.text((P2[0] + P0[0]) / 2 - 14, (P2[1] + P0[1]) / 2 - 8, "T2", 14, c=VERT, bold=True)
    s.text(395, 225, "Ligne polygonale fermée :", 11, c=BRUN)
    s.text(395, 243, "P + T1 + T2 = 0", 13, c=BRUN, bold=True)
    return s
