# Schémas Histoire-Géographie 2nde (préfixe hg2_)


@schema
def hg2_periodes_histoire():
    s = S(500, 190)
    y = 105
    s.arrow(14, y, 488, y, w=3)
    blocs = [(30, 136, "#EADFCE", "Antiquité"), (136, 242, "#FDE3CC", "Moyen Âge"),
             (242, 360, "#F6C9A0", "Temps modernes"), (360, 476, "#CDEBDB", "Contemporaine")]
    for x1, x2, col, nom in blocs:
        s.rect(x1, y - 30, x2 - x1, 30, c="none", sw=0, fill=col)
        s.text((x1 + x2) / 2, y - 10, nom, 11, c=ENCRE, bold=True)
    for x, lab, ev in [(30, "−3000", "écriture"), (136, "476", "chute de Rome"),
                       (242, "1492", "Amérique"), (360, "1789", "Révolution fr.")]:
        s.line(x, y - 6, x, y + 8, w=2)
        s.text(x, y + 26, lab, 13, c=ORANGE, bold=True)
        s.text(x, y + 43, ev, 10.5, c=BRUN)
    s.text(450, y + 26, "nos jours", 11, c=VERT, bold=True)
    s.text(250, 34, "Les quatre grandes périodes de l'histoire", 13, c=ENCRE, bold=True)
    s.text(250, 52, "(frise simplifiée, pas à l'échelle)", 10.5, c=BRUN)
    return s


@schema
def hg2_demarche_historique():
    s = S(500, 200)
    etapes = [("1. Collecter", "les sources", BLEU), ("2. Critique", "externe", ORANGE),
              ("3. Critique", "interne", ORANGE), ("4. Interpréter", "et écrire", VERT)]
    x = 12
    for i, (a, b, col) in enumerate(etapes):
        s.rect(x, 64, 108, 58, c=col, sw=2, fill="#FFFFFF", r=8)
        s.text(x + 54, 88, a, 12, c=col, bold=True)
        s.text(x + 54, 107, b, 12, c=col, bold=True)
        if i < 3:
            s.arrow(x + 110, 93, x + 124, 93, c=ENCRE, w=2, head=8)
        x += 126
    s.text(192, 146, "authenticité :", 10.5, c=BRUN, bold=True)
    s.text(192, 161, "auteur, date,", 10.5, c=BRUN)
    s.text(192, 176, "origine", 10.5, c=BRUN)
    s.text(318, 146, "contenu :", 10.5, c=BRUN, bold=True)
    s.text(318, 161, "cohérence,", 10.5, c=BRUN)
    s.text(318, 176, "confrontation", 10.5, c=BRUN)
    s.text(250, 36, "La démarche de l'historien", 13, c=ENCRE, bold=True)
    return s


@schema
def hg2_frise_prehistoire():
    s = S(500, 210)
    y = 110
    s.arrow(14, y, 488, y, w=3)
    blocs = [(30, 300, "#EADFCE", "Paléolithique (pierre taillée)"), (300, 400, "#CDEBDB", "Néolithique"),
             (400, 476, "#F6C9A0", "Métaux")]
    for x1, x2, col, nom in blocs:
        s.rect(x1, y - 30, x2 - x1, 30, c="none", sw=0, fill=col)
        s.text((x1 + x2) / 2, y - 10, nom, 11, c=ENCRE, bold=True)
    for x, lab in [(30, "−2,5 Ma"), (300, "−10 000"), (400, "−3000")]:
        s.line(x, y - 6, x, y + 8, w=2)
        s.text(x + (12 if x == 30 else 0), y + 25, lab, 12, c=ORANGE, bold=True)
    for x, t1, t2 in [(78, "Homo habilis", "(Olduvai)"), (168, "Homo erectus", "(feu)"),
                      (258, "Neandertal,", "Homo sapiens")]:
        s.text(x, y + 46, t1, 10.5, c=BRUN, bold=True)
        s.text(x, y + 61, t2, 10.5, c=BRUN)
    s.text(350, y + 46, "agriculture,", 10.5, c=VERT)
    s.text(350, y + 61, "élevage, poterie", 10.5, c=VERT)
    s.text(250, 34, "Les grandes étapes de la préhistoire", 13, c=ENCRE, bold=True)
    s.text(250, 52, "(pas à l'échelle ; Ma = millions d'années)", 10.5, c=BRUN)
    return s


@schema
def hg2_institutions_athenes():
    s = S(500, 290)
    s.rect(150, 40, 200, 56, c=VERT, sw=2.5, fill="#EAF7F0", r=10)
    s.text(250, 64, "ECCLÉSIA", 14, c=VERT, bold=True)
    s.text(250, 82, "tous les citoyens : votent les lois", 10.5, c=ENCRE)
    boites = [(20, "BOULÈ", "500 citoyens", "tirés au sort", "prépare les lois", BLEU),
              (180, "STRATÈGES", "10 élus pour 1 an", "armée, diplomatie", "", ORANGE),
              (340, "HÉLIÉE", "6 000 jurés", "tirés au sort", "tribunal", ROUGE)]
    for x, t, a, b, d, col in boites:
        s.rect(x, 160, 140, 84, c=col, sw=2, fill="#FFFFFF", r=8)
        s.text(x + 70, 182, t, 13, c=col, bold=True)
        s.text(x + 70, 201, a, 10.5, c=ENCRE)
        s.text(x + 70, 216, b, 10.5, c=ENCRE)
        if d:
            s.text(x + 70, 231, d, 10.5, c=ENCRE)
    s.arrow(110, 158, 175, 99, c=BLEU, w=2)
    s.text(108, 124, "propose", 10.5, c=BLEU, anchor="end")
    s.arrow(250, 99, 250, 157, c=ORANGE, w=2)
    s.text(256, 132, "élit", 10.5, c=ORANGE, anchor="start")
    s.arrow(325, 99, 400, 157, c=ROUGE, w=2)
    s.text(368, 120, "jurés tirés au sort", 10.5, c=ROUGE, anchor="start")
    s.text(250, 272, "Exclus : femmes, métèques, esclaves", 12, c=BRUN, bold=True)
    s.text(250, 24, "Les institutions de la démocratie athénienne (Ve s. av. J.-C.)", 12, c=ENCRE, bold=True)
    return s


@schema
def hg2_structure_terre():
    s = S(460, 320)
    cx, cy = 145, 165
    for r, col, fill in [(125, BRUN, "#EADFCE"), (118, ORANGE, "#F6C9A0"), (80, ORANGE, "#F9B27A"),
                         (50, ROUGE, "#F3A08F"), (24, ROUGE, "#E06B5A")]:
        s.circle(cx, cy, r, c=col, w=1.5, fill=fill)
    labels = [(cy - 122, "croûte : 5 à 70 km", BRUN),
              (cy - 100, "manteau supérieur", ORANGE),
              (cy - 65, "manteau inférieur", ORANGE),
              (cy - 37, "noyau externe (liquide)", ROUGE),
              (cy - 10, "noyau interne (solide)", ROUGE)]
    for y, t, col in labels:
        s.line(cx, y, 278, y, c=GRIS, w=1, dash="2,3")
        s.text(282, y + 4, t, 11, c=col, bold=True, anchor="start")
    s.text(cx, 310, "rayon moyen : environ 6 371 km", 11.5, c=ENCRE)
    s.text(230, 22, "La structure interne de la Terre (pas à l'échelle)", 12.5, c=ENCRE, bold=True)
    return s


@schema
def hg2_saisons_orbite():
    s = S(500, 320)
    cx, cy = 250, 172
    s.ellipse(cx, cy, 185, 85, c=GRIS, w=1.5, dash="5,4")
    s.circle(cx, cy, 26, c=ORANGE, w=2, fill=JAUNE)
    s.text(cx, cy + 5, "Soleil", 11, c=ENCRE, bold=True)
    pos = [(cx + 185, cy, "21 juin", ""), (cx - 185, cy, "21 déc.", ""),
           (cx, cy + 85, "21 mars", "équinoxe"), (cx, cy - 85, "23 sept.", "équinoxe")]
    for x, y, d, t in pos:
        s.circle(x, y, 13, c=BLEU, w=2, fill="#E8F1FB")
        a = math.radians(23.4)
        s.line(x - 20 * math.sin(a), y - 20 * math.cos(a), x + 20 * math.sin(a), y + 20 * math.cos(a), c=BLEU, w=1.5)
    for x, y, d, t, dy, anc in [(cx + 185, cy, "21 juin", "solstice", -34, "middle"),
                                (cx - 185, cy, "21 déc.", "solstice", -34, "middle")]:
        s.text(x, y + dy - 14, d, 11.5, c=VERT, bold=True, anchor=anc)
        s.text(x, y + dy, t, 10.5, c=BRUN, anchor=anc)
    s.text(cx, cy - 85 - 24, "23 sept. : équinoxe", 11.5, c=VERT, bold=True)
    s.text(cx, cy + 85 + 34, "21 mars : équinoxe", 11.5, c=VERT, bold=True)
    s.text(250, 24, "La révolution de la Terre et les saisons", 12.5, c=ENCRE, bold=True)
    s.text(250, 308, "1 tour en 365 j 6 h · axe incliné d'environ 23°26'", 11.5, c=ENCRE)
    return s


@schema
def hg2_projections():
    s = S(500, 230)
    # cylindrique
    s.circle(85, 110, 42, c=BLEU, w=2, fill="#E8F1FB")
    s.rect(43, 55, 84, 110, c=ORANGE, sw=2)
    s.text(85, 192, "cylindrique", 12, c=ORANGE, bold=True)
    s.text(85, 208, "(Mercator)", 10.5, c=BRUN)
    # conique
    s.circle(250, 125, 42, c=BLEU, w=2, fill="#E8F1FB")
    s.poly([(250, 45), (195, 165), (305, 165)], c=ORANGE, w=2, closed=False)
    s.text(250, 192, "conique", 12, c=ORANGE, bold=True)
    s.text(250, 208, "(Lambert)", 10.5, c=BRUN)
    # azimutale
    s.circle(415, 125, 42, c=BLEU, w=2, fill="#E8F1FB")
    s.line(355, 83, 475, 83, c=ORANGE, w=3)
    s.dot(415, 83, "")
    s.text(415, 192, "azimutale", 12, c=ORANGE, bold=True)
    s.text(415, 208, "(plan tangent)", 10.5, c=BRUN)
    s.text(250, 26, "Trois familles de projections", 12.5, c=ENCRE, bold=True)
    return s


@schema
def hg2_elements_carte():
    s = S(480, 290)
    s.rect(30, 50, 300, 210, c=ENCRE, sw=2)
    s.text(180, 40, "TITRE", 13, c=ORANGE, bold=True)
    s.path("M60,230 Q120,120 200,150 T300,90", c=BLEU, w=2.5)
    s.circle(150, 140, 5, c=ENCRE, w=1, fill=ROUGE)
    s.rect(220, 170, 60, 40, c=VERT, sw=1.5, fill="#CDEBDB")
    # orientation
    s.arrow(300, 110, 300, 70, c=ENCRE, w=2)
    s.text(312, 80, "N", 13, c=ENCRE, bold=True, anchor="start")
    # échelle
    s.line(50, 245, 130, 245, w=3)
    s.line(50, 240, 50, 250, w=2)
    s.line(130, 240, 130, 250, w=2)
    s.text(50, 236, "0", 10, c=ENCRE)
    s.text(130, 236, "10 km", 10, c=ENCRE)
    # légende
    s.rect(345, 50, 125, 130, c=BRUN, sw=1.5)
    s.text(407, 70, "LÉGENDE", 12, c=BRUN, bold=True)
    s.line(355, 92, 380, 92, c=BLEU, w=2.5)
    s.text(386, 96, "cours d'eau", 10.5, anchor="start")
    s.circle(367, 118, 5, c=ENCRE, w=1, fill=ROUGE)
    s.text(386, 122, "ville", 10.5, anchor="start")
    s.rect(355, 138, 25, 16, c=VERT, sw=1.5, fill="#CDEBDB")
    s.text(386, 150, "forêt", 10.5, anchor="start")
    s.text(407, 210, "titre · légende ·", 11, c=ENCRE, bold=True)
    s.text(407, 226, "échelle · orientation", 11, c=ENCRE, bold=True)
    s.text(407, 248, "= habillage", 11, c=ORANGE, bold=True)
    return s


@schema
def hg2_carte_milieux_ci():
    s = S(400, 340)
    P = _ci(s, x0=40, y0=40, k=42, fill="#CDEBDB")
    # zone tropicale (au nord du 8e parallèle environ) recouverte
    x1, y8 = P(-8.6, 8.0)
    x2, _ = P(-2.3, 8.0)
    pts = [P(*c) for c in CI if c[1] >= 8.0]
    nord = [P(-2.72, 8.0)] + pts + [P(-8.28, 8.0)]
    s.poly(nord, c="none", w=0, fill="#F6D776")
    s.poly([P(-6.0, 8.05), P(-4.2, 8.05), P(-5.0, 6.55)], c="none", w=0, fill="#F6D776")   # V baoulé
    _ci(s, x0=40, y0=40, k=42, fill="none")
    s.line(x1 - 10, y8, x2 + 10, y8, c=ROUGE, w=2, dash="6,4")
    s.text(x2 + 12, y8 - 4, "8° N", 11, c=ROUGE, bold=True, anchor="start")
    x, y = P(-5.2, 8.7)
    s.text(x, y, "milieu tropical", 13, c=ENCRE, bold=True)
    s.text(x, y + 16, "(savane)", 11, c=BRUN)
    x, y = P(-5.6, 6.3)
    s.text(x, y, "milieu subéquatorial", 13, c=ENCRE, bold=True)
    s.text(x, y + 16, "(forêt)", 11, c=VERT)
    _villes(s, P, ("Abidjan", "Bouaké", "Korhogo"))
    x, y = P(-4.25, 7.0)
    s.text(x, y, "V baoulé", 10.5, c=BRUN, italic=True, bold=True, anchor="start")
    _ocean(s, P)
    s.text(200, 22, "Les deux grands milieux de la Côte d'Ivoire (simplifié)", 12, c=ENCRE, bold=True)
    return s


@schema
def hg2_carte_fleuves_ci():
    s = S(400, 360)
    P = _ci(s, x0=40, y0=40, k=42)
    fleuves = [("Cavally", [(-8.25, 7.4), (-7.95, 6.6), (-7.65, 5.7), (-7.53, 4.45)], (-8.0, 6.0), "end"),
               ("Sassandra", [(-7.3, 9.7), (-6.95, 8.4), (-6.7, 7.1), (-6.4, 6.0), (-6.08, 4.98)], (-7.35, 8.9), "end"),
               ("Bandama", [(-5.6, 9.9), (-5.45, 8.5), (-5.35, 7.4), (-5.1, 6.3), (-5.0, 5.15)], (-5.3, 8.2), "start"),
               ("Comoé", [(-4.2, 10.1), (-3.85, 8.8), (-3.6, 7.5), (-3.5, 6.3), (-3.74, 5.22)], (-3.45, 7.9), "start")]
    for nom, pts, (lx, ly), anc in fleuves:
        s.poly([P(*p) for p in pts], c=BLEU, w=2.5, closed=False)
        x, y = P(lx, ly)
        s.text(x, y, nom, 10.5 if nom == "Bandama" else 11.5, c=BLEU, bold=True, anchor=anc)
    x, y = P(-5.4, 7.1)
    s.ellipse(x, y, 10, 14, c=BLEU, w=1.5, fill="#BFDDF5")
    s.text(x + 14, y - 2, "lac de", 10.5, c=BLEU, anchor="start", italic=True)
    s.text(x + 14, y + 11, "Kossou", 10.5, c=BLEU, anchor="start", italic=True)
    _villes(s, P, ("Abidjan", "San-Pédro"))
    _ocean(s, P)
    s.text(200, 22, "Les quatre grands fleuves de la Côte d'Ivoire (simplifié)", 12, c=ENCRE, bold=True)
    return s


@schema
def hg2_deforestation_ci():
    s = S(460, 280)
    data = [("1900", 16), ("1960", 12.5), ("1974", 6.2), ("1980", 4.5), ("2021", 2.97)]
    base, top = 230, 60
    sc = (base - top) / 16
    s.line(50, base, 440, base, w=2)
    for i, (an, v) in enumerate(data):
        x = 70 + i * 75
        h = v * sc
        s.rect(x, base - h, 46, h, c="none", sw=0, fill=VERT if i < 2 else ORANGE)
        s.text(x + 23, base - h - 6, f"{v:g}".replace(".", ","), 12, c=ENCRE, bold=True)
        s.text(x + 23, base + 18, an, 12, c=ENCRE)
    s.text(230, 30, "Couvert forestier de la Côte d'Ivoire", 13, c=ENCRE, bold=True)
    s.text(230, 48, "(millions d'hectares, estimations)", 11, c=BRUN)
    s.text(230, 268, "Moins de 10 % du territoire est encore couvert de forêt", 11.5, c=ROUGE, bold=True)
    return s


@schema
def hg2_coordonnees():
    s = S(460, 300)
    cx, cy, R = 170, 160, 115
    s.circle(cx, cy, R, c=BLEU, w=2, fill="#E8F1FB")
    for lat in (-60, -30, 30, 60):
        y = cy - R * math.sin(math.radians(lat))
        rx = R * math.cos(math.radians(lat))
        s.line(cx - rx, y, cx + rx, y, c=GRIS, w=1, dash="3,3")
    s.line(cx - R, cy, cx + R, cy, c=ROUGE, w=2.5)
    for lon in (-60, -30, 30, 60):
        s.ellipse(cx, cy, abs(R * math.sin(math.radians(lon))), R, c=GRIS, w=1, dash="3,3")
    s.line(cx, cy - R, cx, cy + R, c=VERT, w=2.5)
    s.dot(cx, cy - R, "")
    s.text(cx, cy - R - 8, "pôle Nord", 11, c=ENCRE)
    s.text(cx, cy + R + 18, "pôle Sud", 11, c=ENCRE)
    s.text(300, 120, "parallèles : latitude", 11.5, c=GRIS, bold=True, anchor="start")
    s.text(300, 136, "(0° à 90° N ou S)", 10.5, c=BRUN, anchor="start")
    s.text(300, 166, "Équateur = 0°", 11.5, c=ROUGE, bold=True, anchor="start")
    s.text(300, 200, "méridien de Greenwich", 11.5, c=VERT, bold=True, anchor="start")
    s.text(300, 216, "= 0° de longitude", 10.5, c=VERT, anchor="start")
    s.text(300, 232, "(0° à 180° E ou O)", 10.5, c=BRUN, anchor="start")
    s.line(cx + R + 2, cy, 296, 162, c=ROUGE, w=1, dash="2,3")
    s.line(cx + 4, cy + 40, 296, 205, c=VERT, w=1, dash="2,3")
    s.text(330, 40, "Les coordonnées géographiques", 13, c=ENCRE, bold=True)
    return s
