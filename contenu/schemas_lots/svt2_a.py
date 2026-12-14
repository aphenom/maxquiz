# Schémas SVT 2nde A (préfixe sv2a_)


@schema
def sv2a_cellules():
    s = S(500, 290)
    # cellule animale
    s.ellipse(125, 140, 100, 82, c=VERT, w=2.5, fill="#E2F4EB")
    s.circle(115, 135, 28, c=BRUN, w=2, fill="#F3E6D3")
    s.circle(120, 130, 7, c=BRUN, w=1, fill=BRUN)
    for x, y in [(170, 105), (75, 185), (180, 175)]:
        s.ellipse(x, y, 12, 6, c=ORANGE, w=1.5, fill="#FDE3CC")
    s.text(125, 22, "Cellule animale", 15, c=ENCRE, bold=True)
    s.text(125, 248, "membrane plasmique", 12, c=VERT, bold=True)
    s.line(125, 236, 125, 222, c=VERT, w=1)
    s.text(125, 268, "noyau · cytoplasme · mitochondries", 12, c=BRUN)
    # cellule végétale
    x0, y0, W, H = 290, 45, 180, 190
    s.rect(x0, y0, W, H, c=BRUN, sw=4, fill="#F7F1E6", r=4)
    s.rect(x0 + 6, y0 + 6, W - 12, H - 12, c=VERT, sw=1.5, fill="#E2F4EB", r=3)
    s.rect(x0 + 50, y0 + 40, 90, 110, c=BLEU, sw=1.5, fill="#DCE8F6", r=18)
    s.text(x0 + 95, y0 + 100, "vacuole", 12, c=BLEU, bold=True)
    s.circle(x0 + 28, y0 + 30, 15, c=BRUN, w=2, fill="#F3E6D3")
    s.circle(x0 + 28, y0 + 30, 4, c=BRUN, w=1, fill=BRUN)
    for x, y in [(x0 + 25, y0 + 120), (x0 + 160, y0 + 60), (x0 + 155, y0 + 165), (x0 + 30, y0 + 170)]:
        s.ellipse(x, y, 11, 6, c=VERT, w=1.5, fill="#6FC79A")
    s.text(380, 22, "Cellule végétale", 15, c=ENCRE, bold=True)
    s.text(380, 258, "paroi (cellulose) · chloroplastes", 12, c=BRUN, bold=True)
    s.text(380, 276, "grande vacuole · noyau", 12, c=BRUN)
    return s


@schema
def sv2a_mitose():
    s = S(520, 230)
    titres = ["Prophase", "Métaphase", "Anaphase", "Télophase"]
    for i, t in enumerate(titres):
        cx = 65 + i * 130
        s.text(cx, 24, t, 14, c=ENCRE, bold=True)
        if i < 3:
            s.ellipse(cx, 110, 52, 62, c=VERT, w=2, fill="#E2F4EB")
        if i == 0:
            s.circle(cx, 110, 30, c=BRUN, w=1.5, dash="4 3")
            for dx, dy in [(-12, -8), (8, -12), (-4, 10), (12, 8)]:
                s.line(cx + dx - 4, 110 + dy - 6, cx + dx + 4, 110 + dy + 6, c=ORANGE, w=3)
                s.line(cx + dx + 4, 110 + dy - 6, cx + dx - 4, 110 + dy + 6, c=ORANGE, w=3)
        elif i == 1:
            s.line(cx - 48, 110, cx + 48, 110, c=GRIS, w=1, dash="3 3")
            for dx in (-27, -9, 9, 27):
                s.line(cx + dx - 5, 104, cx + dx + 5, 116, c=ORANGE, w=3)
                s.line(cx + dx + 5, 104, cx + dx - 5, 116, c=ORANGE, w=3)
            s.text(cx, 195, "plaque équatoriale", 11, c=BRUN)
        elif i == 2:
            for dx in (-24, -8, 8, 24):
                s.path(f"M{cx + dx - 5},{92} L{cx + dx},{74} L{cx + dx + 5},{92}", c=ORANGE, w=3)
                s.path(f"M{cx + dx - 5},{128} L{cx + dx},{146} L{cx + dx + 5},{128}", c=ORANGE, w=3)
            s.arrow(cx + 40, 110, cx + 40, 62, c=ROUGE, w=1.5, head=7)
            s.arrow(cx + 40, 110, cx + 40, 158, c=ROUGE, w=1.5, head=7)
            s.text(cx, 195, "chromatides séparées", 11, c=BRUN)
        else:
            for cy in (75, 145):
                s.ellipse(cx, cy, 46, 32, c=VERT, w=2, fill="#E2F4EB")
                s.circle(cx, cy, 16, c=BRUN, w=1.5, fill="#F3E6D3")
            s.text(cx, 195, "2 cellules filles", 11, c=BRUN)
        if i < 3:
            s.arrow(cx + 55, 215, cx + 75, 215, c=GRIS, w=1.5, head=6)
    s.text(65, 195, "chromosomes visibles", 11, c=BRUN)
    return s


@schema
def sv2a_arc_reflexe():
    s = S(500, 260)
    # moelle épinière (coupe)
    s.ellipse(390, 120, 70, 55, c=BRUN, w=2, fill="#F7F1E6")
    s.path("M370,90 Q390,115 370,150 M410,90 Q390,115 410,150", c=GRIS, w=2)
    s.text(390, 195, "moelle épinière", 13, c=BRUN, bold=True)
    s.text(390, 212, "(centre nerveux)", 12, c=BRUN)
    # récepteur (peau) et effecteur (muscle)
    s.rect(20, 40, 84, 34, c=ROUGE, sw=2, fill="#F8DCD9", r=8)
    s.text(62, 62, "récepteur", 12, c=ROUGE, bold=True)
    s.text(62, 92, "(peau)", 11, c=ROUGE)
    s.ellipse(70, 185, 48, 24, c=ORANGE, w=2, fill="#FDE3CC")
    s.text(70, 190, "muscle", 12, c=ORANGE, bold=True)
    # neurones
    s.path("M100,57 Q250,40 375,100", c=BLEU, w=3)
    s.arrow(360, 90, 375, 100, c=BLEU, w=2, head=10)
    s.text(235, 30, "neurone sensitif", 13, c=BLEU, bold=True)
    s.path("M405,135 Q260,200 118,185", c=VERT, w=3)
    s.arrow(134, 187, 118, 185, c=VERT, w=2, head=10)
    s.text(250, 225, "neurone moteur", 13, c=VERT, bold=True)
    s.text(70, 245, "effecteur", 12, c=BRUN)
    return s


@schema
def sv2a_glycemie():
    s = S(500, 260)
    s.rect(160, 105, 180, 50, c=ENCRE, sw=2, fill="#F7F1E6", r=10)
    s.text(250, 127, "Glycémie normale", 14, c=ENCRE, bold=True)
    s.text(250, 145, "≈ 1 g/L", 13, c=ENCRE)
    # hausse
    s.rect(20, 20, 150, 46, c=ROUGE, sw=2, fill="#F8DCD9", r=8)
    s.text(95, 40, "Glycémie trop", 12, c=ROUGE, bold=True)
    s.text(95, 56, "haute (repas)", 12, c=ROUGE, bold=True)
    s.arrow(170, 43, 300, 43, c=ROUGE, w=2)
    s.rect(300, 20, 180, 46, c=BLEU, sw=2, fill="#DCE8F6", r=8)
    s.text(390, 40, "pancréas → insuline", 12, c=BLEU, bold=True)
    s.text(390, 56, "(hypoglycémiante)", 12, c=BLEU)
    s.arrow(390, 66, 300, 105, c=BLEU, w=2)
    # baisse
    s.rect(20, 194, 150, 46, c=ORANGE, sw=2, fill="#FDE3CC", r=8)
    s.text(95, 214, "Glycémie trop", 12, c=ORANGE, bold=True)
    s.text(95, 230, "basse (jeûne)", 12, c=ORANGE, bold=True)
    s.arrow(170, 217, 300, 217, c=ORANGE, w=2)
    s.rect(300, 194, 180, 46, c=VERT, sw=2, fill="#E2F4EB", r=8)
    s.text(390, 214, "pancréas → glucagon", 12, c=VERT, bold=True)
    s.text(390, 230, "(hyperglycémiante)", 12, c=VERT)
    s.arrow(390, 194, 300, 155, c=VERT, w=2)
    return s


@schema
def sv2a_spheres():
    s = S(440, 280)
    cx, cy = 220, 145
    items = [("Atmosphère", "air", 0, -88, BLEU, "#DCE8F6"),
             ("Hydrosphère", "eau", 125, 0, BLEU, "#CFE3F7"),
             ("Lithosphère", "roches, sols", 0, 88, BRUN, "#EADFCE"),
             ("Biosphère", "êtres vivants", -125, 0, VERT, "#E2F4EB")]
    for (t, st, dx, dy, c, f) in items:
        s.rect(cx + dx - 70, cy + dy - 26, 140, 52, c=c, sw=2, fill=f, r=10)
        s.text(cx + dx, cy + dy - 4, t, 14, c=c, bold=True)
        s.text(cx + dx, cy + dy + 15, st, 12, c=ENCRE)
    for (_, _, dx, dy, c, _) in items:
        k = 0.30
        s.line(cx + dx * k * 0.7, cy + dy * k * 0.7, cx + dx * 0.42, cy + dy * 0.6, c=GRIS, w=1.5, dash="4 3")
    s.circle(cx, cy, 38, c=ORANGE, w=2, fill="#FDE3CC")
    s.text(cx, cy + 4, "échanges", 11, c=ORANGE, bold=True)
    return s


@schema
def sv2a_photosynthese():
    s = S(480, 260)
    s.path("M120,200 Q160,60 330,70 Q300,200 120,200 Z", c=VERT, w=2.5, fill="#BFE6CF")
    s.path("M120,200 Q220,140 330,70", c=VERT, w=1.5)
    s.text(235, 150, "chlorophylle", 12, c=VERT, bold=True)
    # soleil
    s.circle(50, 45, 22, c=JAUNE, w=2, fill="#FBE79A")
    s.arrow(76, 58, 170, 100, c=JAUNE, w=2.5)
    s.text(50, 90, "lumière", 12, c=BRUN, bold=True)
    # entrées
    s.arrow(420, 45, 320, 95, c=GRIS, w=2)
    s.text(425, 38, "CO₂ (air)", 13, c=ENCRE, bold=True, anchor="end")
    s.arrow(60, 240, 140, 195, c=BLEU, w=2)
    s.text(20, 255, "eau + sels minéraux (sol)", 12, c=BLEU, bold=True, anchor="start")
    # sorties
    s.arrow(300, 170, 410, 200, c=BLEU, w=2)
    s.text(415, 205, "O₂", 14, c=BLEU, bold=True, anchor="start")
    s.arrow(260, 185, 330, 240, c=ORANGE, w=2)
    s.text(335, 248, "matière organique", 12, c=ORANGE, bold=True, anchor="start")
    return s


@schema
def sv2a_effet_serre():
    s = S(480, 270)
    s.rect(0, 225, 480, 45, c=BRUN, sw=0, fill="#EADFCE")
    s.text(240, 255, "Surface de la Terre (se réchauffe)", 13, c=BRUN, bold=True)
    s.path("M0,95 Q240,70 480,95", c=GRIS, w=2, dash="6 4")
    s.text(160, 58, "gaz à effet de serre", 12, c=BRUN, bold=True)
    s.text(160, 74, "(CO₂, CH₄, vapeur d'eau…)", 11, c=BRUN)
    s.circle(45, 35, 22, c=JAUNE, w=2, fill="#FBE79A")
    s.arrow(65, 50, 160, 222, c=ORANGE, w=2.5)
    s.text(148, 165, "rayonnement", 12, c=ORANGE, bold=True, anchor="start")
    s.text(148, 180, "solaire", 12, c=ORANGE, bold=True, anchor="start")
    s.arrow(220, 222, 250, 30, c=ROUGE, w=2)
    s.text(258, 30, "infrarouge vers l'espace", 11, c=ROUGE, anchor="start")
    s.path("M300,222 L330,92", c=ROUGE, w=2)
    s.arrow(330, 92, 370, 220, c=ROUGE, w=2)
    s.text(350, 160, "renvoyé", 11, c=ROUGE, bold=True, anchor="start")
    s.text(350, 175, "vers le sol", 11, c=ROUGE, bold=True, anchor="start")
    return s


@schema
def sv2a_groupes_aliments():
    s = S(480, 230)
    g = [("Énergétiques", "riz, igname, manioc,", "huile, sucre, banane", ORANGE, "#FDE3CC"),
         ("Bâtisseurs", "poisson, viande, œufs,", "lait, haricot, arachide", ROUGE, "#F8DCD9"),
         ("Protecteurs", "fruits, légumes,", "feuilles, gombo, eau", VERT, "#E2F4EB")]
    for i, (t, l1, l2, c, f) in enumerate(g):
        x = 15 + i * 155
        s.rect(x, 40, 145, 150, c=c, sw=2.5, fill=f, r=12)
        s.text(x + 72, 72, t, 15, c=c, bold=True)
        s.text(x + 72, 120, l1, 11, c=ENCRE)
        s.text(x + 72, 138, l2, 11, c=ENCRE)
    s.text(240, 24, "Les trois groupes d'aliments", 15, c=ENCRE, bold=True)
    s.text(240, 215, "Repas équilibré = un aliment de chaque groupe", 13, c=BRUN, bold=True)
    return s
