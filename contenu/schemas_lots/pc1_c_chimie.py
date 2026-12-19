# Schémas de chimie de Première C et D (préfixe c1c_)


def _c1c_atome(s, x, y, t, c=ENCRE, size=17):
    s.text(x, y + 6, t, size, c=c, bold=True)


@schema
def c1c_methane_tetraedre():
    s = S(440, 280)
    C = (200, 140)
    H = [(200, 40), (110, 205), (300, 205), (245, 170)]
    # arêtes du tétraèdre (pointillés)
    for a, b in [(0, 1), (0, 2), (1, 2), (0, 3), (1, 3), (2, 3)]:
        s.line(H[a][0], H[a][1], H[b][0], H[b][1], c=GRIS, w=1.2, dash="4,4")
    for k, (x, y) in enumerate(H):
        s.line(C[0], C[1], x, y, c=ENCRE, w=3 if k != 3 else 2)
    for (x, y) in H:
        s.circle(x, y, 14, c=GRIS, w=1.5, fill="#FFFFFF")
        _c1c_atome(s, x, y, "H", c=BRUN, size=15)
    s.circle(C[0], C[1], 18, c=ENCRE, w=2, fill="#E8E8E8")
    _c1c_atome(s, C[0], C[1], "C")
    s.angle_at(C, H[0], H[1], r=30, c=ORANGE)
    s.text(150, 112, "109°28′", 13, c=ORANGE, bold=True, anchor="end")
    s.text(285, 60, "CH₄ : méthane", 15, c=BLEU, bold=True, anchor="start")
    s.text(285, 84, "carbone tétraédrique", 12, c=ENCRE, anchor="start")
    s.text(285, 104, "d(C–H) = 110 pm", 12, c=ENCRE, anchor="start")
    s.text(220, 262, "Les 4 atomes H occupent les sommets d'un tétraèdre régulier", 12, c=ENCRE)
    return s


@schema
def c1c_acetylene():
    s = S(440, 200)
    y = 85
    xs = [70, 170, 270, 370]
    labels = ["H", "C", "C", "H"]
    s.line(xs[0] + 14, y, xs[1] - 14, y, w=2.5)
    for dy in (-7, 0, 7):
        s.line(xs[1] + 16, y + dy, xs[2] - 16, y + dy, w=2.5)
    s.line(xs[2] + 14, y, xs[3] - 14, y, w=2.5)
    for x, t in zip(xs, labels):
        _c1c_atome(s, x, y, t, c=BRUN if t == "H" else ENCRE, size=20)
    s.text(220, 40, "triple liaison C≡C", 14, c=BLEU, bold=True)
    s.text(220, 125, "d(C≡C) = 120 pm", 13, c=ENCRE)
    s.text(220, 160, "C₂H₂ : molécule linéaire, angles de 180°", 13, c=ENCRE)
    return s


@schema
def c1c_formules_ecriture():
    s = S(480, 300)
    s.text(20, 34, "Exemple : 2-méthylbutane (C₅H₁₂)", 14, c=BLEU, bold=True, anchor="start")
    # semi-développée
    s.text(20, 78, "Semi-développée :", 13, c=BRUN, bold=True, anchor="start")
    y = 100
    xs = [70, 140, 210, 280]
    gs = ["CH₃", "CH", "CH₂", "CH₃"]
    for k, (x, g) in enumerate(zip(xs, gs)):
        s.text(x, y, g, 15, bold=True)
        if k:
            s.line(xs[k - 1] + 22, y - 5, x - 22, y - 5, w=2)
    s.line(140, y + 6, 140, y + 24, w=2)
    s.text(140, y + 44, "CH₃", 15, bold=True)
    # topologique
    s.text(20, 182, "Topologique :", 13, c=BRUN, bold=True, anchor="start")
    pts = [(60, 260), (110, 232), (160, 260), (210, 232)]
    s.poly(pts, c=ENCRE, w=3, closed=False)
    s.line(110, 232, 110, 196, c=ENCRE, w=3)
    s.text(270, 220, "• chaque sommet ou extrémité", 12, c=ENCRE, anchor="start")
    s.text(270, 238, "  = un atome de carbone", 12, c=ENCRE, anchor="start")
    s.text(270, 260, "• les H liés aux C", 12, c=ENCRE, anchor="start")
    s.text(270, 278, "  ne sont pas écrits", 12, c=ENCRE, anchor="start")
    s.text(330, 98, "Formule brute : C₅H₁₂", 13, c=ENCRE, anchor="start")
    return s


@schema
def c1c_isomerie_ze():
    s = S(460, 240)
    def iso(cx, haut_droite, titre):
        y = 120
        s.line(cx - 30, y - 4, cx + 30, y - 4, w=2.5)
        s.line(cx - 30, y + 4, cx + 30, y + 4, w=2.5)
        _c1c_atome(s, cx - 42, y, "C", size=17)
        _c1c_atome(s, cx + 42, y, "C", size=17)
        # gauche : CH3 en haut, H en bas
        s.line(cx - 50, y - 12, cx - 70, y - 42, w=2)
        s.text(cx - 80, y - 50, "CH₃", 15, c=ORANGE, bold=True)
        s.line(cx - 50, y + 12, cx - 70, y + 42, w=2)
        s.text(cx - 76, y + 62, "H", 15, c=BRUN, bold=True)
        hd, bd = ("CH₃", "H") if haut_droite else ("H", "CH₃")
        s.line(cx + 50, y - 12, cx + 70, y - 42, w=2)
        s.text(cx + 80, y - 50, hd, 15, c=ORANGE if hd == "CH₃" else BRUN, bold=True)
        s.line(cx + 50, y + 12, cx + 70, y + 42, w=2)
        s.text(cx + 78, y + 62, bd, 15, c=ORANGE if bd == "CH₃" else BRUN, bold=True)
        s.text(cx, 222, titre, 14, c=BLEU, bold=True)
    iso(115, True, "(Z)-but-2-ène")
    iso(345, False, "(E)-but-2-ène")
    s.line(230, 30, 230, 200, c=GRIS, w=1, dash="4,4")
    s.text(115, 30, "CH₃ du même côté", 12, c=ENCRE)
    s.text(345, 30, "CH₃ de part et d'autre", 12, c=ENCRE)
    return s


@schema
def c1c_benzene():
    s = S(480, 250)
    def hexa(cx, cy, r=55):
        return [(cx + r * math.cos(math.radians(90 + 60 * k)), cy - r * math.sin(math.radians(90 + 60 * k)))
                for k in range(6)]
    def kekule(cx, cy, decal):
        p = hexa(cx, cy)
        s.poly(p, c=ENCRE, w=2.5)
        for k in range(decal, 6, 2):
            a, b = p[k], p[(k + 1) % 6]
            m = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
            ia = (a[0] + (cx - a[0]) * 0.2, a[1] + (cy - a[1]) * 0.2)
            ib = (b[0] + (cx - b[0]) * 0.2, b[1] + (cy - b[1]) * 0.2)
            s.line(ia[0], ia[1], ib[0], ib[1], w=2.5)
    kekule(85, 115, 0)
    s.text(170, 122, "↔", 22, c=GRIS, bold=True)
    kekule(255, 115, 1)
    p = hexa(395, 115)
    s.poly(p, c=ENCRE, w=2.5)
    s.circle(395, 115, 33, c=ORANGE, w=2.5)
    s.text(170, 210, "formules de Kekulé", 13, c=BRUN, bold=True)
    s.text(395, 210, "électrons délocalisés", 13, c=ORANGE, bold=True)
    s.text(240, 238, "C₆H₆ : molécule plane, hexagone régulier, C–C = 140 pm", 13, c=ENCRE)
    return s


@schema
def c1c_colonne_distillation():
    s = S(460, 330)
    s.rect(150, 30, 90, 270, c=ENCRE, sw=2, fill="#F2EEE6")
    fractions = [(55, "< 40 °C", "gaz (C1 à C4)"), (100, "40 à 180 °C", "essences"),
                 (145, "180 à 250 °C", "kérosène"), (190, "250 à 350 °C", "gazole"),
                 (240, "> 350 °C", "fioul, bitume")]
    for y, t, nom in fractions:
        s.line(150, y + 12, 240, y + 12, c=GRIS, w=1.2)
        s.arrow(240, y, 290, y, c=BLEU, w=2, head=8)
        s.text(298, y + 5, nom, 13, c=BLEU, bold=True, anchor="start")
        s.text(195, y + 5, t, 11, c=BRUN)
    s.rect(30, 268, 80, 34, c=ROUGE, sw=2, fill="#FBE3D9", r=6)
    s.text(70, 290, "four", 13, c=ROUGE, bold=True)
    s.arrow(110, 285, 150, 285, c=ROUGE, w=2.5)
    s.text(70, 238, "pétrole brut", 12, c=ENCRE)
    s.text(70, 254, "chauffé", 12, c=ENCRE)
    s.arrow(115, 250, 115, 60, c=ORANGE, w=1.5, head=7)
    s.text(105, 160, "T décroît", 11, c=ORANGE, anchor="end", italic=True)
    s.text(105, 176, "vers le haut", 11, c=ORANGE, anchor="end", italic=True)
    s.text(230, 322, "Distillation fractionnée du pétrole", 13, c=ENCRE, bold=True)
    return s


@schema
def c1c_groupes_fonctionnels():
    s = S(480, 300)
    lignes = [("Famille", "Groupe", "Formule", "Nom"),
              ("alcool", "–OH", "CₙH₂ₙ₊₂O", "…-ol"),
              ("aldéhyde", "–CHO", "CₙH₂ₙO", "…-al"),
              ("cétone", "–CO–", "CₙH₂ₙO", "…-one"),
              ("acide carboxylique", "–COOH", "CₙH₂ₙO₂", "acide …-oïque"),
              ("ester", "–COO–", "CₙH₂ₙO₂", "…-oate de …-yle")]
    xs = [20, 175, 260, 360]
    for k, row in enumerate(lignes):
        y = 40 + 46 * k
        if k == 0:
            s.rect(12, y - 24, 456, 36, c=BLEU, sw=0, fill="#DCE9F7", r=6)
        elif k % 2 == 0:
            s.rect(12, y - 24, 456, 36, c=GRIS, sw=0, fill="#F5F2EC", r=6)
        for j, (x, t) in enumerate(zip(xs, row)):
            s.text(x, y, t, 13 if k else 13, c=(BLEU if k == 0 else (ORANGE if j == 1 else ENCRE)),
                   bold=(k == 0 or j == 1), anchor="start")
    return s


@schema
def c1c_echelle_potentiels():
    s = S(460, 400)
    couples = [("MnO₄⁻", "Mn²⁺", "+1,51"), ("Cl₂", "Cl⁻", "+1,36"), ("Cr₂O₇²⁻", "Cr³⁺", "+1,33"),
               ("Ag⁺", "Ag", "+0,80"), ("Fe³⁺", "Fe²⁺", "+0,77"), ("I₂", "I⁻", "+0,54"),
               ("Cu²⁺", "Cu", "+0,34"), ("H⁺", "H₂", "0,00"), ("Pb²⁺", "Pb", "−0,13"),
               ("Fe²⁺", "Fe", "−0,44"), ("Zn²⁺", "Zn", "−0,76"), ("Al³⁺", "Al", "−1,66")]
    x = 200
    s.arrow(x, 375, x, 22, w=2, head=9)
    s.text(x + 10, 26, "E° (V)", 12, c=VERT, bold=True, anchor="start")
    for k, (ox, red, e) in enumerate(couples):
        y = 48 + 27 * k
        s.line(x - 5, y, x + 5, y, w=1.5)
        s.text(x - 16, y + 5, ox, 13, c=ROUGE, bold=True, anchor="end")
        s.text(x + 16, y + 5, red, 13, c=BLEU, bold=True, anchor="start")
        s.text(x + 120, y + 5, e, 12, c=VERT, anchor="end")
    s.arrow(40, 360, 40, 50, c=ROUGE, w=2)
    s.text(50, 190, "oxydant", 12, c=ROUGE, bold=True, anchor="start")
    s.text(50, 206, "plus fort", 12, c=ROUGE, bold=True, anchor="start")
    s.arrow(350, 50, 350, 360, c=BLEU, w=2)
    s.text(360, 190, "réducteur", 12, c=BLEU, bold=True, anchor="start")
    s.text(360, 206, "plus fort", 12, c=BLEU, bold=True, anchor="start")
    s.text(230, 394, "Échelle des potentiels standard à 25 °C", 12, c=ENCRE, bold=True)
    return s


@schema
def c1c_dosage_permanganate():
    s = S(440, 330)
    s.line(60, 300, 60, 30, c=BRUN, w=5)
    s.rect(30, 300, 130, 10, c=BRUN, sw=0, fill=BRUN)
    s.line(60, 60, 150, 60, c=BRUN, w=4)
    s.rect(145, 30, 18, 170, c=ENCRE, sw=2, fill="#FFFFFF")
    s.rect(147, 50, 14, 148, c=ENCRE, sw=0, fill="#9B4DA8")
    for k in range(8):
        s.line(145, 60 + 17 * k, 152, 60 + 17 * k, c=ENCRE, w=1)
    s.rect(146, 200, 16, 8, c=ENCRE, sw=1, fill=GRIS)
    s.line(154, 208, 154, 222, c=ENCRE, w=2)
    s.path("M118,230 L120,280 Q154,292 188,280 L190,230", c=ENCRE, w=2, fill="none")
    s.path("M120,252 L121,280 Q154,290 187,280 L188,252 Z", c="#E9D78A", w=0, fill="#F1E3A0")
    s.rect(110, 288, 88, 12, c=ENCRE, sw=1.5, fill="#EEE", r=3)
    s.line(175, 110, 235, 110, c=GRIS, w=1)
    s.text(242, 106, "burette : solution de", 13, c=ENCRE, bold=True, anchor="start")
    s.text(242, 124, "permanganate (MnO₄⁻, violet)", 12, c=ENCRE, anchor="start")
    s.line(195, 262, 235, 262, c=GRIS, w=1)
    s.text(242, 258, "bécher : ions Fe²⁺", 13, c=ENCRE, bold=True, anchor="start")
    s.text(242, 276, "+ acide sulfurique", 12, c=ENCRE, anchor="start")
    s.text(242, 170, "Équivalence : la teinte", 12, c=ORANGE, bold=True, anchor="start")
    s.text(242, 188, "violette persiste", 12, c=ORANGE, bold=True, anchor="start")
    s.text(220, 320, "Dosage des ions fer(II) par le permanganate", 12, c=ENCRE)
    return s


@schema
def c1c_electrolyse():
    s = S(440, 320)
    # générateur
    s.line(120, 50, 200, 50, w=2)
    s.line(240, 50, 320, 50, w=2)
    s.line(200, 34, 200, 66, w=3)
    s.line(212, 42, 212, 58, w=5)
    s.text(194, 30, "+", 15, c=ROUGE, bold=True)
    s.text(220, 30, "−", 15, c=BLEU, bold=True)
    s.line(212, 50, 240, 50, w=2)
    s.text(220, 86, "générateur", 12, c=BRUN)
    # fils
    s.line(120, 50, 120, 150, w=2)
    s.line(320, 50, 320, 150, w=2)
    # cuve
    s.path("M70,130 L70,290 L370,290 L370,130", c=ENCRE, w=2.5)
    s.rect(72, 160, 296, 128, c="#BFD9F2", sw=0, fill="#D6E8F7")
    s.rect(110, 140, 20, 120, c=ENCRE, sw=2, fill="#9A9A9A")
    s.rect(310, 140, 20, 120, c=ENCRE, sw=2, fill="#9A9A9A")
    s.text(110, 124, "anode (+)", 13, c=ROUGE, bold=True, anchor="end")
    s.text(330, 124, "cathode (−)", 13, c=BLEU, bold=True, anchor="start")
    s.text(140, 210, "oxydation", 12, c=ROUGE, bold=True, anchor="start")
    s.text(302, 210, "réduction", 12, c=BLEU, bold=True, anchor="end")
    s.arrow(200, 245, 140, 245, c=ROUGE, w=1.5, head=7)
    s.text(205, 249, "anions", 11, c=ROUGE, anchor="start")
    s.arrow(240, 270, 300, 270, c=BLEU, w=1.5, head=7)
    s.text(235, 274, "cations", 11, c=BLEU, anchor="end")
    s.text(220, 312, "Électrolyte : solution ionique", 12, c=ENCRE)
    return s


@schema
def c1c_esterification_courbe():
    s = S(440, 280)
    ox, oy = 60, 235
    s.arrow(ox, oy, 410, oy, w=1.6, head=8)
    s.arrow(ox, oy, ox, 25, w=1.6, head=8)
    s.text(405, oy + 20, "t", 13, bold=True, anchor="end")
    s.text(ox + 8, 34, "n(ester) en mol", 12, bold=True, anchor="start")
    H = 180
    s.text(ox - 8, oy - H + 4, "1", 11, c=BRUN, anchor="end")
    s.line(ox - 4, oy - H, ox + 4, oy - H)
    y67 = oy - 0.67 * H
    s.text(ox - 8, y67 + 4, "0,67", 11, c=BRUN, anchor="end")
    s.line(ox, y67, 400, y67, c=GRIS, w=1, dash="4,4")
    s.line(ox, oy - H, 400, oy - H, c=GRIS, w=1, dash="2,5")
    pts = [(ox + t, oy - 0.67 * H * (1 - math.exp(-t / 70))) for t in range(0, 341, 4)]
    s.poly(pts, c=ORANGE, w=3, closed=False)
    s.text(250, 82, "1 mol d'acide + 1 mol d'alcool primaire", 12, c=ENCRE)
    s.text(250, 104, "limite : 67 % (équilibre)", 13, c=ORANGE, bold=True)
    s.text(230, 268, "Réaction lente et limitée", 13, c=ENCRE, bold=True)
    return s
