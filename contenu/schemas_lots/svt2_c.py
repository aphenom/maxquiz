# Schémas SVT 2nde C (préfixe sv2c_)


@schema
def sv2c_carte_geologique_ci():
    s = S(440, 340)

    def P(lon, lat):
        return 30 + (lon + 8.8) * 55, 300 - (lat - 4.2) * 40

    contour = [(-7.5, 4.4), (-6.8, 4.6), (-6.1, 4.95), (-5.6, 5.1), (-4.8, 5.2), (-4.0, 5.25), (-3.3, 5.15),
               (-2.9, 5.1), (-3.1, 6.0), (-3.2, 7.0), (-2.8, 8.0), (-2.7, 9.5), (-3.6, 9.9), (-4.6, 9.7),
               (-5.5, 10.4), (-6.2, 10.2), (-6.9, 10.3), (-7.6, 10.4), (-8.2, 10.1), (-8.0, 9.4),
               (-8.5, 8.3), (-7.9, 8.0), (-8.5, 7.6), (-8.3, 6.9), (-7.6, 5.8)]
    pts = [P(*p) for p in contour]
    # socle birimien (tout le contour en fond)
    s.poly(pts, c=ENCRE, w=2, fill="#E2F4EB")
    # domaine archéen : à l'ouest de la faille de Sassandra
    arch = [(-7.5, 4.4), (-6.8, 4.6), (-6.4, 4.75), (-6.6, 6.0), (-6.8, 7.5), (-7.0, 9.0), (-7.2, 10.35),
            (-7.6, 10.4), (-8.2, 10.1), (-8.0, 9.4), (-8.5, 8.3), (-7.9, 8.0), (-8.5, 7.6), (-8.3, 6.9),
            (-7.6, 5.8)]
    s.poly([P(*p) for p in arch], c=ENCRE, w=1, fill="#FDE3CC")
    # bassin sédimentaire côtier
    sed = [(-5.6, 5.1), (-4.8, 5.2), (-4.0, 5.25), (-3.3, 5.15), (-2.9, 5.1), (-3.0, 5.5), (-4.0, 5.55),
           (-5.0, 5.45)]
    s.poly([P(*p) for p in sed], c=BRUN, w=1, fill="#F5C431")
    s.poly(pts, c=ENCRE, w=2)
    # faille
    s.line(*P(-6.4, 4.75), *P(-7.2, 10.35), c=ROUGE, w=3, dash="8,5")
    s.text(*P(-7.75, 7.2), "archéen", 13, c=ORANGE, bold=True)
    s.text(*P(-4.9, 8.0), "birimien", 14, c=VERT, bold=True)
    s.text(*P(-4.9, 7.6), "(protérozoïque)", 12, c=VERT)
    x, y = P(-6.55, 6.3)
    s.text(x + 6, y, "faille de Sassandra", 12, c=ROUGE, bold=True, anchor="start")
    x, y = P(-4.2, 5.1)
    s.text(x, y + 30, "bassin sédimentaire côtier", 12, c=BRUN, bold=True)
    s.text(220, 22, "Côte d'Ivoire : schéma géologique simplifié", 13, c=ENCRE, bold=True)
    return s


@schema
def sv2c_granoclassement():
    s = S(380, 300)
    x, w, top, bot = 120, 90, 40, 270
    s.line(x, top, x, bot, w=2.5)
    s.line(x + w, top, x + w, bot, w=2.5)
    s.line(x, bot, x + w, bot, w=2.5)
    s.rect(x + 2, 90, w - 4, 70, c="#D9ECF7", sw=0, fill="#D9ECF7")
    s.rect(x + 2, 160, w - 4, 35, c=GRIS, sw=0, fill="#CFC6BB")
    s.rect(x + 2, 195, w - 4, 35, c=JAUNE, sw=0, fill="#F7DE8A")
    s.rect(x + 2, 230, w - 4, 38, c=BRUN, sw=0, fill="#B9A58C")
    for i in range(7):
        s.circle(x + 12 + i * 11, 252 - (i % 2) * 10, 5, c=BRUN, w=1.5, fill="#8C7A64")
    for i in range(14):
        s.circle(x + 8 + i * 5.6, 212 + (i % 3) * 5, 1.6, c=BRUN, w=1, fill=BRUN)
    s.line(x + 2, 90, x + w - 2, 90, c=BLEU, w=2)
    lx = x + w + 14
    s.text(lx, 128, "eau", 13, c=BLEU, anchor="start")
    s.text(lx, 182, "argile (fines)", 13, c=ENCRE, anchor="start")
    s.text(lx, 217, "sable", 13, c=BRUN, anchor="start")
    s.text(lx, 253, "graviers", 13, c=BRUN, bold=True, anchor="start")
    s.arrow(70, 150, 70, 255, c=ORANGE, w=2.5)
    s.text(62, 140, "taille", 12, c=ORANGE, bold=True, anchor="middle")
    s.text(62, 280, "croissante", 12, c=ORANGE, bold=True, anchor="middle")
    s.text(190, 24, "Arène granitique agitée puis laissée au repos", 13, c=ENCRE, bold=True)
    return s


@schema
def sv2c_cycle_roches():
    s = S(460, 320)
    boites = {
        "mag": (160, 30, "Roches magmatiques", ROUGE),
        "sed": (330, 160, "Roches sédimentaires", BRUN),
        "met": (160, 280, "Roches métamorphiques", VERT),
        "magma": (55, 160, "Magma", ORANGE),
    }
    for cx, cy, t, c in boites.values():
        w = 195 if len(t) > 10 else 90
        s.rect(cx - w / 2, cy - 17, w, 34, c=c, sw=2, fill="#FFFFFF", r=8)
        s.text(cx, cy + 5, t, 13, c=c, bold=True)
    s.arrow(250, 47, 330, 140, c=ENCRE, w=2)
    s.text(320, 85, "altération, transport,", 11, c=ENCRE, anchor="start")
    s.text(320, 100, "dépôt, diagenèse", 11, c=ENCRE, anchor="start")
    s.arrow(330, 180, 250, 263, c=ENCRE, w=2)
    s.text(305, 235, "métamorphisme", 11, c=ENCRE, anchor="start")
    s.text(305, 250, "(pression, température)", 11, c=ENCRE, anchor="start")
    s.arrow(85, 263, 55, 180, c=ENCRE, w=2)
    s.text(78, 222, "fusion", 11, c=ENCRE, anchor="start")
    s.text(78, 237, "(anatexie)", 11, c=ENCRE, anchor="start")
    s.arrow(55, 143, 85, 49, c=ENCRE, w=2)
    s.text(76, 100, "refroidissement", 11, c=ENCRE, anchor="start")
    return s


@schema
def sv2c_cellules():
    s = S(460, 275)
    # cellule animale
    s.ellipse(115, 125, 90, 70, c=ORANGE, w=2.5, fill="#FFF3E6")
    s.circle(100, 120, 24, c=ENCRE, w=2, fill="#E8DDF2")
    s.circle(100, 120, 7, c=ENCRE, w=1, fill="#9C7DBF")
    s.ellipse(160, 95, 16, 8, c=ROUGE, w=1.5, fill="#F7C9C4")
    s.ellipse(150, 160, 16, 8, c=ROUGE, w=1.5, fill="#F7C9C4")
    s.rect(60, 160, 8, 14, c=ENCRE, sw=1.2, fill="#CCCCCC")
    s.rect(70, 163, 8, 14, c=ENCRE, sw=1.2, fill="#CCCCCC")
    s.text(115, 25, "Cellule animale", 14, c=ORANGE, bold=True)
    s.text(100, 85, "noyau", 11, c=ENCRE)
    s.text(175, 58, "mitochondrie", 11, c=ROUGE)
    s.text(66, 154, "centrioles", 11, c=ENCRE)
    s.text(115, 215, "membrane plasmique", 11, c=ORANGE)
    # cellule végétale
    s.rect(255, 45, 180, 160, c=VERT, sw=4, fill="#FFFFFF", r=6)
    s.rect(261, 51, 168, 148, c=ENCRE, sw=1.2, fill="#F1FAF4", r=4)
    s.rect(300, 80, 110, 90, c=BLEU, sw=1.5, fill="#DDEBF8", r=20)
    s.circle(280, 80, 15, c=ENCRE, w=1.5, fill="#E8DDF2")
    for (x, y) in ((278, 150), (283, 180), (360, 188), (410, 62)):
        s.ellipse(x, y, 12, 6, c=VERT, w=1.5, fill="#9AD7B8")
    s.text(345, 25, "Cellule végétale", 14, c=VERT, bold=True)
    s.text(355, 130, "vacuole", 12, c=BLEU, bold=True)
    s.text(345, 225, "paroi pectocellulosique", 11, c=VERT)
    s.text(345, 242, "chloroplastes (ovales verts)", 11, c=VERT)
    for (x, y) in ((340, 64), (318, 186)):
        s.ellipse(x, y, 12, 6, c=ROUGE, w=1.5, fill="#F7C9C4")
    s.text(345, 259, "mitochondries (ovales rouges)", 11, c=ROUGE)
    return s


@schema
def sv2c_mitose():
    s = S(460, 230)
    titres = ["Prophase", "Métaphase", "Anaphase", "Télophase"]
    for k, t in enumerate(titres):
        cx = 60 + k * 113
        cy = 110
        s.text(cx, 30, t, 13, c=ORANGE, bold=True)
        if k < 3:
            s.ellipse(cx, cy, 48, 58, c=ENCRE, w=2)
        if k == 0:
            s.circle(cx, cy, 30, c=GRIS, w=1.5, dash="4,3")
            for dx, dy, a in ((-10, -8, 20), (8, 6, -30), (-4, 12, 70)):
                s.line(cx + dx - 6, cy + dy - 6 * math.tan(math.radians(a)) / 2, cx + dx + 6,
                       cy + dy + 6 * math.tan(math.radians(a)) / 2, c=BLEU, w=4)
        if k == 1:
            s.line(cx - 44, cy, cx + 44, cy, c=GRIS, w=1, dash="3,3")
            for dx in (-22, 0, 22):
                s.line(cx, cy - 52, cx + dx, cy - 3, c=GRIS, w=0.8)
                s.line(cx, cy + 52, cx + dx, cy + 3, c=GRIS, w=0.8)
                s.line(cx + dx, cy - 11, cx + dx, cy + 11, c=BLEU, w=4)
        if k == 2:
            for dx in (-16, 0, 16):
                s.line(cx, cy - 52, cx + dx, cy - 26, c=GRIS, w=0.8)
                s.line(cx, cy + 52, cx + dx, cy + 26, c=GRIS, w=0.8)
                s.line(cx + dx, cy - 36, cx + dx, cy - 22, c=BLEU, w=4)
                s.line(cx + dx, cy + 22, cx + dx, cy + 36, c=BLEU, w=4)
            s.arrow(cx + 32, cy - 8, cx + 32, cy - 36, c=ROUGE, w=1.5, head=6)
            s.arrow(cx + 32, cy + 8, cx + 32, cy + 36, c=ROUGE, w=1.5, head=6)
        if k == 3:
            s.ellipse(cx, cy - 30, 44, 30, c=ENCRE, w=2)
            s.ellipse(cx, cy + 30, 44, 30, c=ENCRE, w=2)
            s.circle(cx, cy - 30, 14, c=ENCRE, w=1.5, fill="#E8DDF2")
            s.circle(cx, cy + 30, 14, c=ENCRE, w=1.5, fill="#E8DDF2")
    s.text(230, 200, "Chromosomes en bleu · la plaque équatoriale est au centre en métaphase", 11, c=ENCRE)
    s.text(230, 218, "En anaphase, les chromatides sœurs migrent vers les pôles opposés", 11, c=ENCRE)
    return s


@schema
def sv2c_chromosome():
    s = S(380, 260)
    cx, cy = 150, 130
    # deux chromatides en X
    s.path(f"M{cx-30},{cy-95} Q{cx-6},{cy} {cx-30},{cy+95}", c=BLEU, w=16)
    s.path(f"M{cx+30},{cy-95} Q{cx+6},{cy} {cx+30},{cy+95}", c=BLEU, w=16)
    s.circle(cx, cy, 12, c=ORANGE, w=2, fill=ORANGE)
    for (x, y) in ((cx - 30, cy - 95), (cx + 30, cy - 95), (cx - 30, cy + 95), (cx + 30, cy + 95)):
        s.circle(x, y, 7, c=ROUGE, w=1, fill=ROUGE)
    s.line(cx + 15, cy, 250, cy, c=ORANGE, w=1.2)
    s.text(255, cy + 5, "centromère", 13, c=ORANGE, bold=True, anchor="start")
    s.line(cx + 37, cy - 95, 250, 35, c=ROUGE, w=1.2)
    s.text(255, 40, "télomère", 13, c=ROUGE, bold=True, anchor="start")
    s.line(cx + 25, cy + 55, 250, 195, c=BLEU, w=1.2)
    s.text(255, 200, "chromatide", 13, c=BLEU, bold=True, anchor="start")
    s.text(40, cy - 50, "bras", 12, c=ENCRE, anchor="middle")
    s.text(40, cy + 55, "bras", 12, c=ENCRE, anchor="middle")
    s.text(190, 248, "Chromosome métaphasique : 2 chromatides sœurs", 12, c=ENCRE, bold=True)
    return s


@schema
def sv2c_courbe_adn():
    s = S(440, 260)
    ox, oy = 60, 200
    s.arrow(ox, oy, 420, oy, w=1.6, head=8)
    s.arrow(ox, oy, ox, 30, w=1.6, head=8)
    s.text(ox + 8, 38, "quantité d'ADN par cellule", 12, anchor="start")
    yQ, y2Q = 150, 80
    s.text(ox - 8, yQ + 5, "Q", 13, anchor="end", bold=True)
    s.text(ox - 8, y2Q + 5, "2Q", 13, anchor="end", bold=True)
    s.line(ox, y2Q, 400, y2Q, c=GRIS, w=1, dash="3,4")
    pts = [(ox, yQ), (140, yQ), (220, y2Q), (330, y2Q), (330, yQ), (400, yQ)]
    s.poly(pts, c=ORANGE, w=3, closed=False)
    for x in (140, 220, 280, 330):
        s.line(x, oy - 4, x, oy + 4)
    s.text(100, 222, "G1", 13, c=BLEU, bold=True)
    s.text(180, 222, "S", 13, c=BLEU, bold=True)
    s.text(250, 222, "G2", 13, c=BLEU, bold=True)
    s.text(305, 222, "mitose", 13, c=ROUGE, bold=True)
    s.text(365, 222, "G1", 13, c=BLEU, bold=True)
    s.text(170, 245, "interphase", 12, c=BLEU)
    s.text(185, 70, "réplication", 11, c=ORANGE, anchor="end")
    s.text(338, 120, "partage en", 11, c=ROUGE, anchor="start")
    s.text(338, 134, "2 cellules", 11, c=ROUGE, anchor="start")
    return s


@schema
def sv2c_adn():
    s = S(420, 250)
    paires = [("A", "T"), ("G", "C"), ("T", "A"), ("C", "G"), ("A", "T"), ("G", "C")]
    x1, x2 = 120, 300
    s.line(x1, 30, x1, 220, c=BLEU, w=4)
    s.line(x2, 30, x2, 220, c=BLEU, w=4)
    for i, (a, b) in enumerate(paires):
        y = 45 + i * 33
        s.line(x1, y, 205, y, c=ORANGE, w=3)
        s.line(215, y, x2, y, c=VERT, w=3)
        s.text(160, y - 5, a, 13, c=ORANGE, bold=True)
        s.text(258, y - 5, b, 13, c=VERT, bold=True)
        s.line(205, y, 215, y, c=GRIS, w=1, dash="2,2")
    s.text(60, 120, "brin 1", 12, c=BLEU, bold=True)
    s.text(360, 120, "brin 2", 12, c=BLEU, bold=True)
    s.text(60, 140, "(sucre +", 11, c=BLEU)
    s.text(60, 155, "phosphate)", 11, c=BLEU)
    s.text(210, 242, "Complémentarité : A face à T, G face à C", 13, c=ENCRE, bold=True)
    return s


@schema
def sv2c_pyramide_energie():
    s = S(440, 260)
    niveaux = [("Producteurs (herbe)", "10 000 kcal", VERT, 400),
               ("Consommateurs I (criquets)", "1 000 kcal", BLEU, 320),
               ("Consommateurs II (oiseaux)", "100 kcal", ORANGE, 250),
               ("Consommateurs III (rapace)", "10 kcal", ROUGE, 190)]
    for i, (t, e, c, w) in enumerate(niveaux):
        y = 200 - i * 45
        s.rect(220 - w / 2, y, w, 40, c=c, sw=2, fill="#FFFFFF", r=4)
        s.text(220, y + 18, t, 11, c=c, bold=True)
        s.text(220, y + 33, e, 11, c=ENCRE)
    s.text(220, 25, "Environ 10 % de l'énergie passe au niveau suivant", 13, c=ENCRE, bold=True)
    return s


@schema
def sv2c_effet_serre():
    s = S(440, 280)
    s.rect(10, 230, 420, 40, c=BRUN, sw=0, fill="#CBB89C", r=0)
    s.text(220, 255, "Surface de la Terre (≈ +15 °C en moyenne)", 12, c=ENCRE, bold=True)
    s.rect(10, 85, 420, 30, c=GRIS, sw=0, fill="#E4E1DC")
    s.text(330, 105, "gaz à effet de serre (CO₂, CH₄…)", 11, c=ENCRE)
    s.circle(45, 40, 22, c=JAUNE, w=2, fill=JAUNE)
    s.text(45, 75, "Soleil", 11, c=BRUN)
    s.arrow(70, 45, 150, 228, c=ORANGE, w=3)
    s.text(105, 165, "lumière", 11, c=ORANGE, anchor="end")
    s.arrow(190, 228, 220, 30, c=ROUGE, w=2)
    s.text(228, 40, "chaleur vers l'espace", 11, c=ROUGE, anchor="start")
    s.arrow(250, 228, 285, 118, c=ROUGE, w=2.5)
    s.arrow(285, 118, 320, 228, c=ROUGE, w=2.5)
    s.text(318, 175, "chaleur renvoyée", 11, c=ROUGE, bold=True, anchor="start")
    s.text(318, 190, "vers le sol", 11, c=ROUGE, bold=True, anchor="start")
    return s


@schema
def sv2c_osmometre():
    s = S(470, 290)
    # bécher d'eau distillée
    s.poly([(60, 120), (60, 270), (300, 270), (300, 120)], c=ENCRE, w=2.5, closed=False)
    s.rect(62, 150, 236, 118, c=BLEU, sw=0, fill="#D9ECF7")
    # osmomètre : entonnoir renversé + tube
    s.poly([(130, 230), (230, 230), (190, 170), (190, 40), (170, 40), (170, 170)], c=ENCRE, w=2, fill="none")
    s.poly([(132, 228), (228, 228), (188, 172), (188, 75), (172, 75), (172, 172)], c=BLEU, w=0,
           fill="#9CC7E8")
    s.line(130, 230, 230, 230, c=ORANGE, w=4, dash="6,3")
    s.line(166, 110, 194, 110, c=ENCRE, w=1.5)
    s.arrow(250, 105, 202, 76, c=ROUGE, w=2, head=8)
    s.text(255, 100, "le niveau monte", 12, c=ROUGE, bold=True, anchor="start")
    s.text(310, 185, "solution concentrée", 11, c=BLEU, anchor="start")
    s.text(310, 200, "(hypertonique)", 11, c=BLEU, anchor="start")
    s.line(305, 190, 205, 205, c=BLEU, w=1)
    s.text(66, 168, "eau", 11, c=BLEU, anchor="start")
    s.text(66, 182, "distillée", 11, c=BLEU, anchor="start")
    s.text(66, 196, "(hypotonique)", 10, c=BLEU, anchor="start")
    s.text(310, 240, "membrane", 11, c=ORANGE, bold=True, anchor="start")
    s.text(310, 255, "semi-perméable", 11, c=ORANGE, bold=True, anchor="start")
    s.line(305, 244, 232, 231, c=ORANGE, w=1)
    s.arrow(160, 262, 160, 236, c=VERT, w=2.5, head=8)
    s.arrow(200, 262, 200, 236, c=VERT, w=2.5, head=8)
    s.text(235, 22, "Osmomètre de Dutrochet : l'eau entre", 13, c=ENCRE, bold=True)
    return s


@schema
def sv2c_plasmolyse():
    s = S(440, 230)
    for k, (titre, sous, c) in enumerate([("Turgescence", "eau pure (hypotonique)", BLEU),
                                         ("Plasmolyse", "eau salée (hypertonique)", ROUGE)]):
        x = 40 + k * 215
        s.rect(x, 50, 150, 110, c=VERT, sw=4, fill="#FFFFFF", r=4)
        if k == 0:
            s.rect(x + 6, 56, 138, 98, c=ENCRE, sw=1.2, fill="#F1FAF4", r=4)
            s.rect(x + 14, 64, 122, 82, c=BLEU, sw=1.5, fill="#C7B3E0", r=14)
        else:
            s.rect(x + 30, 75, 90, 60, c=ENCRE, sw=1.2, fill="#F1FAF4", r=18)
            s.rect(x + 40, 83, 70, 44, c=BLEU, sw=1.5, fill="#8E6BBF", r=14)
        s.text(x + 75, 35, titre, 14, c=c, bold=True)
        s.text(x + 75, 185, sous, 12, c=ENCRE)
    s.arrow(205, 105, 245, 105, c=ROUGE, w=2)
    s.text(220, 215, "La vacuole perd son eau en milieu plus concentré", 12, c=ENCRE)
    return s


@schema
def sv2c_courbe_potassium():
    s = S(440, 300)
    ox, oy = 60, 250
    sx, sy = 120, 400  # px par g/L, px par g
    s.arrow(ox, oy, 420, oy, w=1.6, head=8)
    s.arrow(ox, oy, ox, 25, w=1.6, head=8)
    data = [(0.5, 0.17), (1.0, 0.40), (1.5, 0.64), (2.0, 0.64), (2.5, 0.48)]
    pts = [(ox + (c - 0.25) * sx, oy - m * 300) for c, m in data]
    s.poly(pts, c=ORANGE, w=3, closed=False)
    for (c, m), p in zip(data, pts):
        s.dot(*p)
        s.line(p[0], oy - 4, p[0], oy + 4)
        s.text(p[0], oy + 18, f"{c}".replace(".", ","), 11)
    for m in (0.2, 0.4, 0.6):
        y = oy - m * 300
        s.line(ox - 4, y, ox + 4, y)
        s.text(ox - 8, y + 4, f"{m}".replace(".", ","), 11, anchor="end")
    s.text(400, oy + 18, "K (g/L)", 11, anchor="end")
    s.text(ox + 8, 22, "matière sèche (g)", 11, anchor="start")
    s.text(ox + 0.75 * sx + 30, 200, "carence", 12, c=ROUGE, bold=True)
    s.text(ox + 1.75 * sx, 48, "consommation de luxe", 12, c=VERT, bold=True)
    s.text(ox + 2.25 * sx - 10, 140, "toxicité", 12, c=ROUGE, bold=True, anchor="start")
    p15 = pts[2]
    s.line(p15[0], p15[1], p15[0], oy, c=GRIS, w=1, dash="3,3")
    s.text(p15[0] + 5, oy - 8, "point critique", 10, c=BRUN, anchor="start")
    return s


@schema
def sv2c_transports_membranaires():
    s = S(460, 260)
    s.rect(10, 100, 440, 50, c=ORANGE, sw=0, fill="#FDE3CC")
    s.text(128, 92, "milieu extérieur", 11, c=ENCRE, anchor="start")
    s.text(128, 170, "cytoplasme", 11, c=ENCRE, anchor="start")
    # canal
    s.rect(70, 95, 18, 60, c=BLEU, sw=1.5, fill="#9CC7E8", r=4)
    s.rect(102, 95, 18, 60, c=BLEU, sw=1.5, fill="#9CC7E8", r=4)
    s.arrow(95, 70, 95, 180, c=VERT, w=2.5, head=8)
    s.text(95, 205, "canal", 12, c=BLEU, bold=True)
    s.text(95, 220, "diffusion simple", 11, c=ENCRE)
    # porteur
    s.rect(200, 95, 60, 60, c=BLEU, sw=1.5, fill="#9CC7E8", r=18)
    s.arrow(230, 70, 230, 180, c=VERT, w=2.5, head=8)
    s.text(230, 205, "protéine porteuse", 12, c=BLEU, bold=True)
    s.text(230, 220, "diffusion facilitée", 11, c=ENCRE)
    # pompe
    s.rect(340, 95, 60, 60, c=ROUGE, sw=1.5, fill="#F7C9C4", r=6)
    s.arrow(355, 180, 355, 70, c=ROUGE, w=2.5, head=8)
    s.arrow(385, 70, 385, 180, c=ROUGE, w=2.5, head=8)
    s.text(355, 62, "Na⁺ sort", 11, c=ROUGE, bold=True, anchor="end")
    s.text(390, 195, "K⁺ entre", 11, c=ROUGE, bold=True, anchor="start")
    s.text(370, 128, "ATP", 12, c=ENCRE, bold=True)
    s.text(370, 220, "pompe : transport actif", 11, c=ENCRE)
    s.text(160, 245, "Vert : dans le sens du gradient (sans énergie)", 11, c=VERT)
    s.text(375, 245, "Rouge : contre le gradient", 11, c=ROUGE)
    return s


@schema
def sv2c_stomate():
    s = S(400, 250)
    cx, cy = 160, 125
    s.ellipse(cx, cy, 90, 100, c=ENCRE, w=1.5, fill="#F1FAF4")
    s.path(f"M{cx},{cy-85} Q{cx-75},{cy} {cx},{cy+85} Q{cx-25},{cy} {cx},{cy-85} Z", c=VERT, w=2,
           fill="#9AD7B8")
    s.path(f"M{cx},{cy-85} Q{cx+75},{cy} {cx},{cy+85} Q{cx+25},{cy} {cx},{cy-85} Z", c=VERT, w=2,
           fill="#9AD7B8")
    for x in (cx - 25, cx + 25):
        s.ellipse(x, cy, 6, 10, c=ENCRE, w=1, fill="#E8DDF2")
    s.line(cx + 2, cy, 280, 70, c=ENCRE, w=1.2)
    s.text(285, 75, "ostiole", 13, c=ENCRE, bold=True, anchor="start")
    s.line(cx + 22, cy + 30, 280, 170, c=VERT, w=1.2)
    s.text(285, 168, "cellule de garde", 12, c=VERT, bold=True, anchor="start")
    s.text(285, 183, "(réniforme)", 12, c=VERT, anchor="start")
    s.text(200, 240, "Cellules de garde turgescentes → ostiole ouvert", 12, c=ENCRE)
    return s


@schema
def sv2c_poil_absorbant():
    s = S(440, 220)
    # sol
    s.rect(10, 10, 420, 200, c=BRUN, sw=0, fill="#EFE6D8", r=10)
    for i in range(30):
        x, y = 20 + (i * 53) % 400, 20 + (i * 37) % 180
        if 55 < y < 160 or (x < 140 and y > 170):
            continue
        s.circle(x, y, 6 + i % 4, c=BRUN, w=1, fill="#D8C7AE")
    # cellule allongée
    s.path("M40,90 L330,90 Q385,90 385,115 Q385,140 330,140 L40,140 Z", c=VERT, w=3, fill="#F1FAF4")
    s.path("M60,98 L290,98 Q310,98 310,115 Q310,132 290,132 L60,132 Z", c=BLEU, w=1.5, fill="#D9ECF7")
    s.circle(345, 115, 9, c=ENCRE, w=1.5, fill="#E8DDF2")
    s.text(190, 120, "vacuole", 12, c=BLEU, bold=True)
    s.text(330, 165, "noyau", 11, c=ENCRE)
    s.line(343, 124, 335, 155, c=ENCRE, w=1)
    s.text(120, 75, "paroi (membrane squelettique)", 11, c=VERT, bold=True)
    s.text(70, 195, "côté racine", 11, c=ENCRE)
    s.arrow(400, 60, 375, 95, c=BLEU, w=2.5)
    s.text(395, 48, "eau + sels", 11, c=BLEU, bold=True, anchor="end")
    return s


@schema
def sv2c_accidents():
    s = S(480, 245)
    couches = ["#F7DE8A", "#CFC6BB", "#B9A58C"]
    # 1. faille
    x0, w = 15, 140
    for i, col in enumerate(couches):
        s.poly([(x0, 70 + i * 35), (x0 + 60, 70 + i * 35), (x0 + 75, 105 + i * 35), (x0, 105 + i * 35)],
               c=ENCRE, w=1, fill=col)
        s.poly([(x0 + 60, 95 + i * 35), (x0 + w, 95 + i * 35), (x0 + w, 130 + i * 35), (x0 + 75, 130 + i * 35)],
               c=ENCRE, w=1, fill=col)
    s.line(x0 + 52, 55, x0 + 92, 195, c=ROUGE, w=3)
    s.arrow(x0 + 105, 80, x0 + 105, 105, c=ROUGE, w=2, head=7)
    s.text(x0 + w / 2, 35, "Faille", 14, c=ROUGE, bold=True)
    s.text(x0 + w / 2, 215, "cassure + décalage", 11)
    # 2. pli
    x0 = 170
    for i, col in enumerate(couches):
        y = 85 + i * 30
        s.path(f"M{x0},{y + 40} Q{x0 + 70},{y - 60} {x0 + 140},{y + 40} L{x0 + 140},{y + 70} "
               f"Q{x0 + 70},{y - 30} {x0},{y + 70} Z", c=ENCRE, w=1, fill=col)
    s.text(x0 + 70, 35, "Pli", 14, c=ORANGE, bold=True)
    s.text(x0 + 70, 215, "couches courbées", 11)
    # 3. discordance
    x0 = 325
    for i, col in enumerate(couches):
        s.poly([(x0, 100 + i * 30), (x0 + 140, 55 + i * 30), (x0 + 140, 85 + i * 30), (x0, 130 + i * 30)],
               c=ENCRE, w=1, fill=col)
    s.rect(x0, 55, 140, 45, c=ENCRE, sw=1, fill="#E2F4EB")
    s.line(x0, 100, x0 + 140, 100, c=VERT, w=3)
    s.text(x0 + 70, 35, "Discordance", 14, c=VERT, bold=True)
    s.text(x0 + 70, 215, "couches récentes sur", 11)
    s.text(x0 + 70, 230, "couches anciennes", 11)
    return s


@schema
def sv2c_reseau_trophique():
    s = S(460, 280)
    noeuds = {
        "herbe": (110, 245, "Herbe", VERT),
        "mais": (330, 245, "Maïs", VERT),
        "criquet": (70, 160, "Criquet", BLEU),
        "rat": (230, 160, "Rat", BLEU),
        "poule": (390, 105, "Poule", BLEU),
        "serpent": (150, 80, "Serpent", ORANGE),
        "rapace": (300, 30, "Rapace", ROUGE),
    }
    liens = [("herbe", "criquet"), ("herbe", "rat"), ("mais", "rat"), ("mais", "poule"),
             ("criquet", "poule"), ("criquet", "serpent"), ("rat", "serpent"), ("rat", "rapace"),
             ("serpent", "rapace"), ("poule", "rapace")]
    for a, b in liens:
        xa, ya = noeuds[a][:2]
        xb, yb = noeuds[b][:2]
        dx, dy = xb - xa, yb - ya
        k = min(43 / abs(dx) if dx else 9, 17 / abs(dy) if dy else 9)
        s.arrow(xa + dx * k, ya + dy * k, xb - dx * k, yb - dy * k, c=GRIS, w=1.6, head=7)
    for x, y, t, c in noeuds.values():
        s.rect(x - 40, y - 14, 80, 28, c=c, sw=2, fill="#FFFFFF", r=8)
        s.text(x, y + 5, t, 12, c=c, bold=True)
    s.text(440, 275, "La flèche signifie « est mangé par »", 11, c=ENCRE, anchor="end")
    return s


@schema
def sv2c_seve_brute():
    s = S(440, 320)
    s.rect(0, 230, 440, 90, c=BRUN, sw=0, fill="#EFE6D8")
    s.line(150, 230, 150, 70, c=VERT, w=8)
    for dx, dy in ((-60, -20), (60, -40), (-50, -90), (55, -110)):
        y = 200 + dy
        s.line(150, y, 150 + dx * 0.6, y - 15, c=VERT, w=4)
        s.ellipse(150 + dx, y - 22, 32, 12, c=VERT, w=2, fill="#9AD7B8")
    for dx in (-50, -20, 20, 55):
        s.path(f"M150,232 Q{150 + dx * 0.5},260 {150 + dx},300", c=BRUN, w=3)
    s.arrow(165, 280, 165, 90, c=BLEU, w=3, head=9)
    s.text(180, 180, "sève brute", 12, c=BLEU, bold=True, anchor="start")
    s.text(180, 195, "dans le xylème", 12, c=BLEU, anchor="start")
    for x, y in ((205, 100), (95, 120), (210, 165)):
        s.path(f"M{x},{y} q6,-8 0,-16 q-6,-8 0,-16", c=BLEU, w=1.5)
    s.text(260, 75, "transpiration (stomates)", 11, c=BLEU, anchor="start")
    s.text(260, 90, "→ aspiration foliaire", 11, c=ROUGE, bold=True, anchor="start")
    s.text(260, 290, "absorption (poils absorbants)", 11, c=BRUN, anchor="start")
    s.text(260, 305, "→ poussée racinaire", 11, c=ROUGE, bold=True, anchor="start")
    s.arrow(255, 300, 200, 285, c=BRUN, w=1.5, head=7)
    return s


@schema
def sv2c_triangle_textures():
    s = S(460, 350)
    A, Sb, L = (230, 55), (70, 300), (390, 300)

    def P(a, l, sa):
        return (a * A[0] + l * L[0] + sa * Sb[0], a * A[1] + l * L[1] + sa * Sb[1])

    # zones
    s.poly([A, P(.4, .6, 0), P(.4, 0, .6)], c=BRUN, w=1, fill="#E8C9A9")
    s.poly([P(.4, 0, .6), P(0, 0, 1), P(0, .5, .5), P(.4, .1, .5)], c=BRUN, w=1, fill="#F7DE8A")
    s.poly([P(.4, .6, 0), P(0, 1, 0), P(0, .5, .5), P(.4, .5, .1)], c=BRUN, w=1, fill="#D9ECF7")
    s.poly([P(.4, .1, .5), P(0, .5, .5), P(.4, .5, .1)], c=BRUN, w=1, fill="#E2F4EB")
    s.poly([A, Sb, L], c=ENCRE, w=2.5)
    s.text(A[0], A[1] - 12, "100 % argile", 12, c=ENCRE, bold=True)
    s.text(Sb[0] - 5, Sb[1] + 20, "100 % sable", 12, c=ENCRE, bold=True)
    s.text(L[0] + 5, L[1] + 20, "100 % limon", 12, c=ENCRE, bold=True)
    x, y = P(.6, .2, .2)
    s.text(x, y + 4, "argileux", 13, c=BRUN, bold=True)
    x, y = P(.28, .08, .64)
    s.text(x + 14, y + 12, "sableux", 13, c=BRUN, bold=True)
    x, y = P(.15, .73, .12)
    s.text(x - 10, y + 16, "limoneux", 13, c=BLEU, bold=True)
    x, y = P(.27, .365, .365)
    s.text(x, y + 2, "équilibré", 10.5, c=VERT, bold=True)
    x, y = P(.08, .12, .80)
    s.circle(x, y, 5, c=ROUGE, w=2, fill=ROUGE)
    s.text(x + 9, y + 5, "X", 13, c=ROUGE, bold=True, anchor="start")
    s.text(230, 340, "Triangle des textures simplifié", 13, c=VERT, bold=True)
    return s


@schema
def sv2c_complexe_argilo_humique():
    s = S(460, 320)
    s.ellipse(170, 150, 105, 62, c=BRUN, w=2.5, fill="#E8D7C2")
    s.text(170, 140, "argile + humus", 14, c=BRUN, bold=True)
    s.text(170, 160, "(charges négatives – – –)", 11.5, c=BRUN)
    cations = [(170, 70, "Ca²⁺"), (270, 105, "K⁺"), (275, 200, "Mg²⁺"), (170, 233, "NH₄⁺"),
               (65, 200, "H⁺"), (62, 105, "Na⁺")]
    for x, y, t in cations:
        s.circle(x, y, 19, c=ORANGE, w=2, fill="#FFF3E6")
        s.text(x, y + 5, t, 12, c=ORANGE, bold=True)
    s.text(345, 40, "solution du sol", 12, c=BLEU, bold=True)
    s.arrow(292, 100, 345, 75, c=BLEU, w=1.8, head=8)
    s.arrow(345, 85, 295, 112, c=BLEU, w=1.8, head=8)
    s.text(345, 125, "échange", 11, c=BLEU, anchor="middle")
    s.text(345, 140, "d'ions", 11, c=BLEU, anchor="middle")
    s.rect(303, 218, 150, 48, c=GRIS, sw=1.5, fill="#FFFFFF", r=8)
    s.text(378, 238, "NO₃⁻ (anions) :", 11.5, c=ROUGE, bold=True)
    s.text(378, 256, "non retenus → lessivés", 11.5, c=ROUGE)
    s.text(230, 288, "Les cations sont retenus puis cédés aux racines", 12, c=ENCRE)
    s.text(230, 310, "Complexe argilo-humique (CAH)", 13, c=VERT, bold=True)
    return s
