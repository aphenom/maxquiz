# Schémas de Physique-Chimie de Première A (préfixe pc1a_)


@schema
def pc1a_code_couleurs():
    s = S(480, 300)
    s.line(40, 90, 120, 90, w=3)
    s.line(360, 90, 440, 90, w=3)
    s.rect(120, 62, 240, 56, sw=2, fill="#F3E2C0", r=20)
    bandes = [(165, "#D7263D"), (205, "#F58E2A"), (245, "#8B5A2B"), (315, "#C9A227")]
    for x, col in bandes:
        s.rect(x - 8, 62, 16, 56, c=col, sw=0, fill=col)
    s.line(165, 28, 165, 62, c=GRIS, w=1.2)
    s.text(165, 22, "1er chiffre : 2", 12, c=ENCRE, bold=True)
    s.line(245, 50, 245, 62, c=GRIS, w=1.2)
    s.text(255, 46, "multiplicateur : × 10", 12, c=ENCRE, bold=True)
    s.line(205, 118, 205, 128, c=GRIS, w=1.2)
    s.text(205, 142, "2e chiffre : 3", 12, c=ENCRE, bold=True)
    s.line(315, 118, 315, 128, c=GRIS, w=1.2)
    s.text(330, 142, "tolérance : ± 5 %", 12, c=ENCRE, bold=True)
    couleurs = [("#111111", "noir"), ("#8B5A2B", "marron"), ("#D7263D", "rouge"), ("#F58E2A", "orange"),
                ("#F2D23A", "jaune"), ("#3FA34D", "vert"), ("#3A6FC0", "bleu"), ("#7B3FA0", "violet"),
                ("#9A9A9A", "gris"), ("#FFFFFF", "blanc")]
    for k, (col, nom) in enumerate(couleurs):
        x = 30 + k * 42
        s.rect(x, 198, 38, 26, c=ENCRE, sw=1, fill=col)
        s.text(x + 19, 216, str(k), 13, c=ENCRE if k in (3, 4, 8, 9) else "#FFFFFF", bold=True)
        s.text(x + 19, 240, nom, 10, c=BRUN)
    s.text(240, 272, "Or : × 0,1 et ± 5 %   ·   Argent : × 0,01 et ± 10 %", 12, c=ENCRE)
    return s


@schema
def pc1a_point_fonctionnement():
    s = S(420, 300)
    ox, oy, ui, uu = 60, 250, 100, 30
    X = lambda i: ox + i * ui
    Y = lambda u: oy - u * uu
    s.arrow(ox, oy, 395, oy, w=1.6, head=8)
    s.arrow(ox, oy, ox, 35, w=1.6, head=8)
    for i in (1, 2, 3):
        s.line(X(i), oy - 4, X(i), oy + 4)
        s.text(X(i), oy + 18, str(i), 11, c=BRUN)
    for u in range(1, 7):
        s.line(ox - 4, Y(u), ox + 4, Y(u))
        s.text(ox - 10, Y(u) + 4, str(u), 11, c=BRUN, anchor="end")
    s.text(395, oy - 8, "I (A)", 12, anchor="end", bold=True)
    s.text(ox + 8, 42, "U (V)", 12, anchor="start", bold=True)
    s.line(X(0), Y(6), X(3), Y(0), c=BLEU, w=3)
    s.line(X(0), Y(0), X(1.5), Y(6), c=ORANGE, w=3)
    s.line(ox, Y(4), X(1), Y(4), c=GRIS, w=1.2, dash="4,4")
    s.line(X(1), Y(4), X(1), oy, c=GRIS, w=1.2, dash="4,4")
    s.dot(X(1), Y(4), "P", dx=15, dy=28, c=VERT)
    s.text(250, 175, "pile : U = 6 − 2 I", 13, c=BLEU, bold=True, anchor="start")
    s.text(215, 84, "résistor : U = 4 I", 13, c=ORANGE, bold=True, anchor="start")
    s.text(210, 292, "P : intersection des deux caractéristiques", 12, c=ENCRE)
    return s


@schema
def pc1a_oscillogramme():
    s = S(420, 330)
    x0, y0, d = 50, 20, 32
    for k in range(11):
        s.line(x0 + k * d, y0, x0 + k * d, y0 + 8 * d, c="#C8C8C8", w=0.8)
    for k in range(9):
        s.line(x0, y0 + k * d, x0 + 10 * d, y0 + k * d, c="#C8C8C8", w=0.8)
    yc = y0 + 4 * d
    s.line(x0, yc, x0 + 10 * d, yc, c=GRIS, w=1.4)
    s.rect(x0, y0, 10 * d, 8 * d, c=ENCRE, sw=2)
    A, per = 3 * d, 4 * d
    pts = [(x0 + t, yc - A * math.sin(2 * math.pi * t / per)) for t in range(0, 10 * d + 1, 2)]
    s.poly(pts, c=ORANGE, w=3, closed=False)
    s.text(210, 302, "Sensibilité verticale : 2 V/div", 13, c=ENCRE, bold=True)
    s.text(210, 322, "Balayage horizontal : 5 ms/div", 13, c=ENCRE, bold=True)
    return s


@schema
def pc1a_plan_incline():
    s = S(440, 280)
    s.poly([(40, 240), (400, 240), (400, 90)], c=ENCRE, w=2, fill="#EFE6D6")
    ux, uy = 360 / 390, -150 / 390
    ox_, oy_ = -150 / 390, -360 / 390
    A = (40 + ux * 120, 240 + uy * 120)
    B = (A[0] + 60 * ux, A[1] + 60 * uy)
    s.poly([A, B, (B[0] + 40 * ox_, B[1] + 40 * oy_), (A[0] + 40 * ox_, A[1] + 40 * oy_)],
           c=ENCRE, w=2, fill="#BFD9F2")
    C = (A[0] + 30 * ux + 20 * ox_, A[1] + 30 * uy + 20 * oy_)
    a = math.radians(math.degrees(math.atan2(150, 360)) + 30)
    F = (C[0] + 95 * math.cos(a), C[1] - 95 * math.sin(a))
    D = (C[0] + 105 * ux, C[1] + 105 * uy)
    s.line(C[0], C[1], D[0], D[1], c=GRIS, w=1.5, dash="5,4")
    s.arrow(C[0], C[1], F[0], F[1], c=ORANGE, w=3)
    s.text(F[0] + 8, F[1] - 2, "F", 15, c=ORANGE, bold=True, anchor="start")
    s.angle_at(C, F, D, r=34, c=VERT, label="α")
    s.arrow(C[0], C[1], C[0], C[1] + 70, c=ROUGE, w=3)
    s.text(C[0] + 10, C[1] + 70, "P", 15, c=ROUGE, bold=True, anchor="start")
    p1 = (40 + ux * 60, 240 + uy * 60)
    p2 = (40 + ux * 330, 240 + uy * 330)
    s.dot(p1[0], p1[1], "A", dx=-4, dy=-10)
    s.dot(p2[0], p2[1], "B", dx=-4, dy=-10)
    n = (150 / 390 * 22, 360 / 390 * 22)
    s.arrow(p1[0] + n[0], p1[1] + n[1], p2[0] + n[0], p2[1] + n[1], c=BLEU, w=2)
    s.text(285, 205, "déplacement AB", 12, c=BLEU, italic=True)
    s.line(p1[0], p1[1], 412, p1[1], c=GRIS, w=1, dash="3,3")
    s.line(p2[0], p2[1], 412, p2[1], c=GRIS, w=1, dash="3,3")
    s.arrow(412, p1[1], 412, p2[1], c=BRUN, w=1.2, head=6)
    s.text(420, (p1[1] + p2[1]) / 2 + 5, "h", 15, c=BRUN, bold=True, anchor="start")
    s.text(30, 36, "W(F) = F × AB × cos α", 15, c=ENCRE, bold=True, anchor="start")
    s.text(30, 60, "W(P) = − m × g × h (le solide monte)", 13, c=ROUGE, anchor="start")
    return s


@schema
def pc1a_echanges_energie():
    s = S(440, 290)
    base, H, w = 215, 150, 56
    pos = [(90, 1.0, "départ (v = 0)"), (220, 0.5, "à mi-hauteur"), (350, 0.0, "au sol")]
    for x, f, lab in pos:
        hp = H * f
        if hp:
            s.rect(x - w / 2, base - hp, w, hp, c=ENCRE, sw=1.5, fill="#7FB0E0")
            s.text(x, base - hp / 2 + 5, "Ep", 13, c=ENCRE, bold=True)
        hc = H - hp
        if hc:
            s.rect(x - w / 2, base - H, w, hc, c=ENCRE, sw=1.5, fill="#F5B15A")
            s.text(x, base - H + hc / 2 + 5, "Ec", 13, c=ENCRE, bold=True)
        s.text(x, base + 20, lab, 12, c=BRUN)
    s.line(30, base, 410, base, w=1.5)
    s.line(30, base - H, 410, base - H, c=VERT, w=1.5, dash="5,4")
    s.text(220, base - H - 12, "Em = Ec + Ep reste constante (sans frottements)", 13, c=VERT, bold=True)
    s.text(220, 275, "Chute libre : l'énergie potentielle se transforme en énergie cinétique", 12, c=ENCRE)
    return s


@schema
def pc1a_isomeres_c5h12():
    s = S(480, 325)
    def chaine(groupes, y, x0=170, dx=62):
        xs = []
        for k, g in enumerate(groupes):
            x = x0 + k * dx
            xs.append(x)
            s.text(x, y, g, 15, c=ENCRE, bold=True)
            if k:
                s.line(x - dx + 22, y - 5, x - 22, y - 5, w=2)
        return xs
    chaine(["CH₃", "CH₂", "CH₂", "CH₂", "CH₃"], 55)
    s.text(20, 55, "pentane", 13, c=BLEU, bold=True, anchor="start")
    xs = chaine(["CH₃", "CH", "CH₂", "CH₃"], 140)
    s.line(xs[1], 147, xs[1], 164, w=2)
    s.text(xs[1], 181, "CH₃", 15, c=ORANGE, bold=True)
    s.text(20, 140, "2-méthylbutane", 13, c=BLEU, bold=True, anchor="start")
    xs = chaine(["CH₃", "C", "CH₃"], 270)
    s.text(xs[1], 232, "CH₃", 15, c=ORANGE, bold=True)
    s.line(xs[1], 237, xs[1], 255, w=2)
    s.line(xs[1], 276, xs[1], 293, w=2)
    s.text(xs[1], 310, "CH₃", 15, c=ORANGE, bold=True)
    s.text(20, 263, "2,2-diméthyl-", 13, c=BLEU, bold=True, anchor="start")
    s.text(20, 281, "propane", 13, c=BLEU, bold=True, anchor="start")
    s.text(400, 270, "même formule", 12, c=BRUN, italic=True)
    s.text(400, 288, "brute C₅H₁₂", 12, c=BRUN, italic=True)
    return s


@schema
def pc1a_ethylene():
    s = S(360, 220)
    c1, c2 = (140, 110), (220, 110)
    s.line(154, 104, 206, 104, w=2.5)
    s.line(154, 116, 206, 116, w=2.5)
    for c, sgn in ((c1, -1), (c2, 1)):
        for dy in (-1, 1):
            hx, hy = c[0] + sgn * 30, c[1] + dy * 52
            s.line(c[0] + sgn * 7, c[1] + dy * 12, hx - sgn * 5, hy - dy * 9, w=2.5)
            s.text(hx + sgn * 2, hy + (6 if dy > 0 else 0) + 4, "H", 16, c=GRIS, bold=True)
        s.text(c[0], c[1] + 6, "C", 18, c=ENCRE, bold=True)
    s.angle_at(c1, (110, 58), (110, 162), r=18, c=ORANGE)
    s.text(78, 115, "120°", 13, c=ORANGE, bold=True, anchor="middle")
    s.text(180, 24, "liaison double C=C", 13, c=BLEU, bold=True)
    s.text(180, 205, "C₂H₄ : tous les atomes dans un même plan", 13, c=ENCRE)
    return s


@schema
def pc1a_distillation():
    s = S(520, 340)
    s.rect(150, 40, 80, 270, sw=2.5, fill="#F4F1EA", r=8)
    for y in (85, 135, 185, 235):
        s.line(150, y, 230, y, c=GRIS, w=1.2, dash="4,4")
    sorties = [(60, "gaz (C1 à C4) : < 40 °C"), (110, "essences (C5 à C10) : 40-180 °C"),
               (160, "kérosène (C10 à C14) : 180-250 °C"), (210, "gazole (C14 à C20) : 250-350 °C"),
               (285, "résidus : fioul lourd, bitume")]
    for y, t in sorties:
        s.arrow(230, y, 268, y, c=BLEU, w=2, head=8)
        s.text(276, y + 5, t, 12, c=ENCRE, anchor="start")
    s.arrow(20, 268, 150, 268, c=ROUGE, w=3)
    s.text(80, 292, "pétrole brut", 12, c=ROUGE, bold=True)
    s.text(80, 308, "chauffé (≈ 400 °C)", 12, c=ROUGE, bold=True)
    s.arrow(95, 225, 95, 62, c=VERT, w=2)
    s.text(95, 50, "plus froid", 12, c=VERT, bold=True)
    s.text(95, 242, "plus chaud", 12, c=VERT, bold=True)
    s.text(190, 30, "colonne", 12, c=BRUN, italic=True)
    s.text(260, 332, "Les constituants les plus légers sortent en haut de la colonne", 12, c=ENCRE)
    return s


@schema
def pc1a_classification_redox():
    s = S(520, 340)
    s.arrow(240, 320, 240, 40, w=2)
    s.text(170, 30, "Oxydants", 13, c=ROUGE, bold=True)
    s.text(300, 30, "Réducteurs", 13, c=BLEU, bold=True)
    s.text(375, 30, "E° (V)", 13, c=VERT, bold=True, anchor="start")
    couples = [(65, "Ag⁺", "Ag", "+0,80"), (110, "Cu²⁺", "Cu", "+0,34"), (155, "H⁺", "H₂", "0,00"),
               (200, "Pb²⁺", "Pb", "−0,13"), (245, "Fe²⁺", "Fe", "−0,44"), (290, "Zn²⁺", "Zn", "−0,76")]
    for y, ox, red, e in couples:
        s.line(234, y, 246, y, w=2)
        s.text(220, y + 5, ox, 15, c=ROUGE, bold=True, anchor="end")
        s.text(260, y + 5, red, 15, c=BLEU, bold=True, anchor="start")
        s.text(380, y + 5, e, 13, c=VERT, anchor="start")
    s.arrow(120, 300, 120, 60, c=ROUGE, w=2.5)
    for k, t in enumerate(("pouvoir", "oxydant", "croissant")):
        s.text(62, 160 + 16 * k, t, 12, c=ROUGE, bold=True)
    s.arrow(432, 60, 432, 300, c=BLEU, w=2.5)
    for k, t in enumerate(("pouvoir", "réducteur", "croissant")):
        s.text(482, 160 + 16 * k, t, 12, c=BLEU, bold=True)
    return s


@schema
def pc1a_pile_daniell():
    s = S(500, 330)
    for x0, fill in ((40, "#ECECEC"), (310, "#BFD9F2")):
        s.rect(x0 + 2, 170, 146, 118, c="none", sw=0, fill=fill)
        s.poly([(x0, 140), (x0, 290), (x0 + 150, 290), (x0 + 150, 140)], w=2.5, closed=False)
    s.path("M150,215 L150,124 L350,124 L350,215", c="#D9C9A0", w=16)
    s.path("M150,215 L150,124 L350,124 L350,215", c=BRUN, w=1)
    s.text(250, 111, "pont salin (K⁺ ; NO₃⁻)", 11, c=BRUN, bold=True)
    s.rect(95, 100, 16, 150, sw=1.5, fill="#9A9A9A")
    s.rect(389, 100, 16, 150, sw=1.5, fill="#C8743A")
    s.poly([(103, 100), (103, 50), (234, 50)], w=2, closed=False)
    s.poly([(266, 50), (397, 50), (397, 100)], w=2, closed=False)
    s.rect(234, 42, 32, 16, c=ENCRE, sw=2, fill="#FFFFFF")
    s.text(250, 84, "résistor R", 12, c=ENCRE, bold=True)
    s.arrow(130, 36, 190, 36, c=ORANGE, w=2, head=8)
    s.text(160, 28, "électrons", 11, c=ORANGE, bold=True)
    s.arrow(370, 36, 310, 36, c=VERT, w=2, head=8)
    s.text(340, 28, "courant I", 11, c=VERT, bold=True)
    s.text(115, 274, "Zn²⁺ + SO₄²⁻", 12, c=ENCRE)
    s.text(385, 274, "Cu²⁺ + SO₄²⁻", 12, c=ENCRE)
    s.text(115, 312, "zinc : pôle −", 13, c=ENCRE, bold=True)
    s.text(385, 312, "cuivre : pôle +", 13, c=ENCRE, bold=True)
    return s
