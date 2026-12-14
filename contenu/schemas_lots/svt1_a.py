# Schémas SVT 1ère A (préfixe sv1a_)


@schema
def sv1a_arc_reflexe():
    s = S(520, 270)
    # moelle épinière (coupe)
    s.ellipse(420, 130, 70, 56, c=BRUN, w=2, fill="#F7F1E6")
    s.path("M398,98 Q420,128 398,162 M442,98 Q420,128 442,162", c=GRIS, w=2)
    s.text(420, 208, "3. centre nerveux", 13, c=BRUN, bold=True)
    s.text(420, 225, "(moelle épinière)", 12, c=BRUN)
    s.path("M400,105 Q418,132 430,160", c=GRIS, w=2, dash="3 3")
    # récepteur
    s.rect(18, 40, 110, 36, c=ROUGE, sw=2, fill="#F8DCD9", r=8)
    s.text(73, 63, "1. récepteur", 13, c=ROUGE, bold=True)
    s.text(73, 94, "(peau)", 12, c=ROUGE)
    # effecteur
    s.ellipse(78, 200, 60, 26, c=ORANGE, w=2, fill="#FDE3CC")
    s.text(78, 205, "5. effecteur", 13, c=ORANGE, bold=True)
    s.text(78, 245, "(muscle)", 12, c=ORANGE)
    # voies
    s.path("M128,58 Q270,40 400,105", c=BLEU, w=3)
    s.arrow(385, 96, 400, 105, c=BLEU, w=2, head=10)
    s.text(255, 32, "2. fibre sensitive (influx sensitif)", 13, c=BLEU, bold=True)
    s.path("M430,160 Q290,230 140,203", c=VERT, w=3)
    s.arrow(156, 206, 140, 203, c=VERT, w=2, head=10)
    s.text(300, 250, "4. fibre motrice (influx moteur)", 13, c=VERT, bold=True)
    return s


@schema
def sv1a_pavlov():
    s = S(520, 290)
    s.text(260, 22, "Réflexe conditionnel de Pavlov", 15, c=ENCRE, bold=True)
    s.ellipse(330, 100, 165, 58, c=BRUN, w=2, fill="#F7F1E6")
    s.text(330, 58, "cortex cérébral", 12, c=BRUN, italic=True)
    s.rect(195, 80, 100, 40, c=BLEU, sw=2, fill="#DCE8F6", r=8)
    s.text(245, 97, "aire", 12, c=BLEU, bold=True)
    s.text(245, 112, "visuelle", 12, c=BLEU, bold=True)
    s.rect(370, 80, 110, 40, c=VERT, sw=2, fill="#E2F4EB", r=8)
    s.text(425, 97, "aire", 12, c=VERT, bold=True)
    s.text(425, 112, "gustative", 12, c=VERT, bold=True)
    s.arrow(295, 100, 368, 100, c=ROUGE, w=3, head=10)
    s.text(332, 142, "nouvelle liaison", 11, c=ROUGE, bold=True)
    s.circle(50, 70, 18, c=ORANGE, w=2, fill="#FDE3CC")
    s.text(50, 104, "lumière", 12, c=ORANGE, bold=True)
    s.text(50, 119, "(excitant", 11, c=ORANGE)
    s.text(50, 133, "conditionnel)", 11, c=ORANGE)
    s.arrow(72, 72, 193, 98, c=BLEU, w=2, head=9)
    s.text(130, 72, "œil", 12, c=BLEU)
    s.rect(240, 200, 130, 40, c=BRUN, sw=2, fill="#F7F1E6", r=8)
    s.text(305, 217, "bulbe rachidien", 12, c=BRUN, bold=True)
    s.text(305, 232, "(centre salivaire)", 11, c=BRUN)
    s.arrow(420, 122, 350, 198, c=ROUGE, w=2, head=9)
    s.rect(18, 205, 90, 32, c=ORANGE, sw=2, fill="#FDE3CC", r=8)
    s.text(63, 226, "viande", 12, c=ORANGE, bold=True)
    s.text(63, 255, "(excitant absolu)", 11, c=ORANGE)
    s.arrow(108, 221, 238, 221, c=VERT, w=2, head=9)
    s.text(173, 212, "langue", 12, c=VERT)
    s.rect(390, 235, 120, 36, c=VERT, sw=2, fill="#E2F4EB", r=8)
    s.text(450, 258, "glandes salivaires", 11, c=VERT, bold=True)
    s.arrow(370, 230, 388, 245, c=VERT, w=2, head=9)
    s.text(372, 272, "salive", 11, c=VERT)
    return s


@schema
def sv1a_meiose():
    s = S(570, 260)

    def cellule(cx, cy, rx, ry):
        s.ellipse(cx, cy, rx, ry, c=VERT, w=2, fill="#E2F4EB")

    def chrom(x, y, c, double=True, h=22):
        if double:
            s.line(x - 3, y - h / 2, x - 3, y + h / 2, c=c, w=3)
            s.line(x + 3, y - h / 2, x + 3, y + h / 2, c=c, w=3)
            s.line(x - 3, y, x + 3, y, c=c, w=2)
        else:
            s.line(x, y - h / 2, x, y + h / 2, c=c, w=3)

    # cellule mère 2n = 4
    cellule(75, 120, 60, 58)
    chrom(55, 105, ORANGE); chrom(70, 105, BLEU)
    chrom(85, 140, ORANGE, h=14); chrom(100, 140, BLEU, h=14)
    s.text(75, 30, "Cellule mère", 13, c=ENCRE, bold=True)
    s.text(75, 200, "2n = 4", 13, c=BRUN, bold=True)
    s.text(75, 218, "(diploïde)", 12, c=BRUN)
    # méiose I
    s.arrow(140, 120, 185, 85, c=GRIS, w=2)
    s.arrow(140, 120, 185, 160, c=GRIS, w=2)
    s.text(170, 30, "Division I", 13, c=ROUGE, bold=True)
    s.text(170, 46, "réductionnelle", 11, c=ROUGE)
    for cy, col1, col2 in [(75, ORANGE, BLEU), (170, BLEU, ORANGE)]:
        cellule(230, cy, 40, 36)
        chrom(220, cy, col1); chrom(242, cy, col2, h=14)
    s.text(230, 225, "2 cellules à n = 2", 12, c=BRUN, bold=True)
    s.text(230, 241, "(chromosomes doubles)", 11, c=BRUN)
    # méiose II
    s.text(330, 30, "Division II", 13, c=ROUGE, bold=True)
    s.text(330, 46, "équationnelle", 11, c=ROUGE)
    ys = [58, 108, 150, 200]
    for i, cy in enumerate(ys):
        src = 75 if i < 2 else 170
        s.arrow(272, src, 400, cy, c=GRIS, w=1.5, head=7)
        cellule(430, cy, 28, 22)
        c1, c2 = (ORANGE, BLEU) if i < 2 else (BLEU, ORANGE)
        chrom(422, cy, c1, double=False, h=18); chrom(438, cy, c2, double=False, h=12)
    s.text(515, 120, "4 cellules", 12, c=BRUN, bold=True)
    s.text(515, 136, "n = 2", 12, c=BRUN, bold=True)
    s.text(515, 152, "(haploïdes)", 11, c=BRUN)
    return s


@schema
def sv1a_gametogenese():
    s = S(540, 312)
    s.text(140, 24, "Spermatogenèse (testicule)", 14, c=BLEU, bold=True)
    s.text(400, 24, "Ovogenèse (ovaire)", 14, c=ROUGE, bold=True)
    etapes = [("multiplication", 62), ("accroissement", 122), ("maturation", 192), ("(méiose)", 208), ("différenciation", 250), ("(mâle seulement)", 264)]
    for t, y in etapes:
        s.text(270, y, t, 11, c=GRIS, italic=True)
    # spermatogenèse
    s.circle(140, 60, 15, c=BLEU, w=2, fill="#DCE8F6")
    s.text(140, 92, "spermatogonie (2n)", 11, c=BLEU)
    s.arrow(140, 96, 140, 108, c=GRIS, w=1.5, head=6)
    s.circle(140, 128, 20, c=BLEU, w=2, fill="#DCE8F6")
    s.text(140, 163, "spermatocyte I (2n)", 11, c=BLEU)
    for x in (80, 120, 160, 200):
        s.arrow(140, 167, x, 190, c=GRIS, w=1.2, head=6)
        s.circle(x, 200, 9, c=BLEU, w=2, fill="#DCE8F6")
        s.circle(x, 248, 5, c=BLEU, w=1.5, fill=BLEU)
        s.path(f"M{x},{253} q-6,10 0,18 q6,8 0,16", c=BLEU, w=1.5)
        s.arrow(x, 211, x, 240, c=GRIS, w=1, head=5)
    s.text(140, 228, "spermatides (n)", 11, c=BLEU)
    s.text(140, 302, "4 spermatozoïdes (n)", 12, c=BLEU, bold=True)
    # ovogenèse
    s.circle(400, 60, 15, c=ROUGE, w=2, fill="#F8DCD9")
    s.text(400, 92, "ovogonie (2n)", 11, c=ROUGE)
    s.arrow(400, 96, 400, 106, c=GRIS, w=1.5, head=6)
    s.circle(400, 130, 24, c=ROUGE, w=2, fill="#F8DCD9")
    s.text(400, 168, "ovocyte I (2n)", 11, c=ROUGE)
    s.arrow(400, 172, 380, 190, c=GRIS, w=1.2, head=6)
    s.arrow(400, 172, 470, 190, c=GRIS, w=1.2, head=6)
    s.circle(375, 210, 20, c=ROUGE, w=2, fill="#F8DCD9")
    s.circle(475, 198, 6, c=ROUGE, w=1.5, fill="#F8DCD9")
    s.text(490, 216, "globule polaire", 10, c=ROUGE, anchor="middle")
    s.text(375, 244, "ovocyte II (n)", 11, c=ROUGE)
    s.arrow(375, 250, 375, 262, c=GRIS, w=1.2, head=6)
    s.text(375, 278, "ovule (n) : 1 seul gamète", 12, c=ROUGE, bold=True)
    s.text(375, 294, "(division II achevée à la fécondation)", 10, c=ROUGE)
    return s


@schema
def sv1a_transcription_traduction():
    s = S(540, 270)
    # noyau
    s.ellipse(120, 135, 105, 105, c=BRUN, w=2, fill="#F7F1E6", dash="6 4")
    s.text(120, 24, "NOYAU", 13, c=BRUN, bold=True)
    s.text(400, 24, "CYTOPLASME", 13, c=VERT, bold=True)
    # ADN double brin
    s.path("M50,90 Q85,70 120,90 T190,90", c=BLEU, w=3)
    s.path("M50,110 Q85,130 120,110 T190,110", c=BLEU, w=3)
    s.text(120, 66, "ADN (gène)", 12, c=BLEU, bold=True)
    s.arrow(120, 120, 120, 158, c=ROUGE, w=2, head=8)
    s.text(112, 150, "1. transcription", 12, c=ROUGE, bold=True, anchor="end")
    s.line(60, 175, 180, 175, c=ORANGE, w=3)
    s.text(120, 196, "ARNm", 12, c=ORANGE, bold=True)
    # sortie de l'ARNm
    s.arrow(185, 175, 280, 175, c=ORANGE, w=2, head=8)
    s.text(232, 166, "pore", 10, c=GRIS)
    # ribosome et ARNm
    s.line(290, 190, 520, 190, c=ORANGE, w=3)
    s.text(372, 214, "ARNm : AUG GCU GGC … UAA", 10, c=ORANGE, anchor="start")
    s.ellipse(350, 172, 34, 22, c=VERT, w=2, fill="#E2F4EB")
    s.ellipse(350, 198, 26, 12, c=VERT, w=2, fill="#E2F4EB")
    s.text(350, 238, "ribosome", 12, c=VERT, bold=True)
    # chaîne d'acides aminés
    pts = [(350, 150), (365, 122), (390, 105), (420, 95), (452, 90)]
    for (x1, y1), (x2, y2) in zip(pts, pts[1:]):
        s.line(x1, y1, x2, y2, c=ENCRE, w=2)
    for x, y in pts[1:]:
        s.circle(x, y, 9, c=ROUGE, w=1.5, fill="#F8DCD9")
    s.text(450, 68, "protéine en formation", 12, c=ROUGE, bold=True)
    s.text(450, 120, "(acides aminés)", 11, c=ROUGE)
    s.text(400, 258, "2. traduction (code génétique)", 12, c=ROUGE, bold=True)
    return s


@schema
def sv1a_echiquier():
    s = S(440, 290)
    s.text(220, 24, "Croisement Aa × Aa (A dominant, a récessif)", 13, c=ENCRE, bold=True)
    x0, y0, c = 150, 70, 90
    s.text(x0 + c, 44, "gamètes du père", 12, c=BLEU, bold=True)
    s.text(70, y0 + c + 5, "gamètes", 12, c=ROUGE, bold=True, anchor="middle")
    s.text(70, y0 + c + 21, "de la mère", 12, c=ROUGE, bold=True, anchor="middle")
    for i, g in enumerate(["A", "a"]):
        s.text(x0 + c / 2 + i * c, y0 - 6, g + "  (1/2)", 13, c=BLEU, bold=True)
        s.text(x0 - 26, y0 + c / 2 + 5 + i * c, g, 15, c=ROUGE, bold=True)
    geno = [["AA", "Aa"], ["Aa", "aa"]]
    for i in range(2):
        for j in range(2):
            gt = geno[i][j]
            fill = "#E2F4EB" if "A" in gt else "#FDE3CC"
            s.rect(x0 + j * c, y0 + i * c, c, c, c=ENCRE, sw=2, fill=fill)
            s.text(x0 + j * c + c / 2, y0 + i * c + c / 2, gt, 18, c=ENCRE, bold=True)
            s.text(x0 + j * c + c / 2, y0 + i * c + c / 2 + 20, "[A]" if "A" in gt else "[a]", 13,
                   c=VERT if "A" in gt else ORANGE, bold=True)
    s.text(220, 270, "Résultat : 3/4 [A] et 1/4 [a]", 14, c=ENCRE, bold=True)
    return s


@schema
def sv1a_cycle_sexuel():
    s = S(540, 440)
    X0, X1 = 90, 520

    def xj(j):
        return X0 + (X1 - X0) * j / 28

    # axe des jours
    for j in (1, 7, 14, 21, 28):
        s.line(xj(j), 40, xj(j), 400, c=GRIS, w=1, dash="3 4")
        s.text(xj(j), 420, f"J{j}", 11, c=GRIS)
    s.line(xj(14), 40, xj(14), 400, c=ROUGE, w=1.5, dash="5 4")
    s.text(xj(14), 434, "ovulation", 11, c=ROUGE, bold=True)
    # 1. hormones hypophysaires
    s.text(45, 70, "FSH", 12, c=BLEU, bold=True)
    s.text(45, 86, "LH", 12, c=ROUGE, bold=True)
    base = 120
    s.line(X0, base, X1, base, c=ENCRE, w=1)
    s.path(f"M{xj(1)},{base-20} Q{xj(5)},{base-32} {xj(9)},{base-22} L{xj(12.5)},{base-24} "
           f"L{xj(14)},{base-50} L{xj(15.5)},{base-22} Q{xj(22)},{base-12} {xj(28)},{base-20}", c=BLEU, w=2)
    s.path(f"M{xj(1)},{base-15} L{xj(12.5)},{base-18} L{xj(14)},{base-85} L{xj(15.5)},{base-20} "
           f"Q{xj(22)},{base-16} {xj(28)},{base-12}", c=ROUGE, w=2.5)
    s.text(xj(16.5), base - 72, "pic de LH", 11, c=ROUGE, anchor="start")
    # 2. cycle ovarien
    y2 = 160
    s.text(45, y2 + 5, "ovaire", 12, c=BRUN, bold=True)
    for j, r in [(3, 6), (7, 9), (11, 13)]:
        s.circle(xj(j), y2, r, c=BRUN, w=1.5, fill="#F7F1E6")
    s.circle(xj(14), y2, 14, c=BRUN, w=1.5, fill="#F7F1E6", dash="3 2")
    s.circle(xj(14) + 14, y2 - 12, 4, c=ROUGE, w=1, fill=ROUGE)
    s.circle(xj(19), y2, 13, c=ORANGE, w=1.5, fill="#FFE7A8")
    s.circle(xj(24), y2, 11, c=ORANGE, w=1.5, fill="#FFE7A8")
    s.circle(xj(27.3), y2, 6, c=GRIS, w=1.5, fill="#EEEEEE")
    s.text(xj(7), y2 + 30, "phase folliculaire", 11, c=BRUN, bold=True)
    s.text(xj(21), y2 + 30, "phase lutéale (corps jaune)", 11, c=ORANGE, bold=True)
    # 3. hormones ovariennes
    base3 = 290
    s.text(45, 232, "œstradiol", 11, c=VERT, bold=True)
    s.text(45, 248, "progest.", 11, c=ORANGE, bold=True)
    s.line(X0, base3, X1, base3, c=ENCRE, w=1)
    s.path(f"M{xj(1)},{base3-10} Q{xj(9)},{base3-14} {xj(13)},{base3-75} L{xj(15)},{base3-25} "
           f"Q{xj(21)},{base3-55} {xj(26)},{base3-20} L{xj(28)},{base3-10}", c=VERT, w=2.5)
    s.path(f"M{xj(1)},{base3-5} L{xj(14)},{base3-7} Q{xj(21)},{base3-80} {xj(27)},{base3-10} "
           f"L{xj(28)},{base3-5}", c=ORANGE, w=2.5)
    # 4. cycle utérin (épaisseur de l'endomètre)
    base4 = 390
    s.text(45, 360, "utérus", 12, c=ROUGE, bold=True)
    s.path(f"M{xj(1)},{base4} L{xj(1)},{base4-25} L{xj(5)},{base4-8} Q{xj(14)},{base4-30} {xj(21)},{base4-58} "
           f"L{xj(27)},{base4-58} L{xj(28)},{base4-25} L{xj(28)},{base4} Z", c=ROUGE, w=1.5, fill="#F8DCD9")
    s.text(xj(3), base4 - 34, "règles", 10, c=ROUGE, bold=True)
    s.text(xj(24), base4 - 66, "dentelle utérine", 10, c=ROUGE, bold=True)
    return s


@schema
def sv1a_axe_hormonal():
    s = S(500, 300)
    boites = [("Hypothalamus", 40, BRUN, "#F7F1E6"), ("Hypophyse", 125, BLEU, "#DCE8F6"),
              ("Ovaire", 210, VERT, "#E2F4EB")]
    for t, y, c, f in boites:
        s.rect(150, y, 160, 44, c=c, sw=2, fill=f, r=10)
        s.text(230, y + 28, t, 15, c=c, bold=True)
    s.arrow(230, 84, 230, 125, c=ENCRE, w=2)
    s.text(250, 110, "GnRH", 12, c=BRUN, bold=True, anchor="start")
    s.arrow(230, 169, 230, 210, c=ENCRE, w=2)
    s.text(250, 195, "FSH, LH", 12, c=BLEU, bold=True, anchor="start")
    s.text(230, 280, "sécrète œstradiol et progestérone", 12, c=VERT, bold=True)
    # rétrocontrôles
    s.path("M310,232 Q420,180 310,147", c=ROUGE, w=2, dash="6 4")
    s.arrow(325, 152, 310, 147, c=ROUGE, w=2, head=9)
    s.text(420, 140, "rétrocontrôle", 11, c=ROUGE, bold=True)
    s.text(420, 155, "(– en général,", 11, c=ROUGE)
    s.text(420, 170, "+ avant l'ovulation)", 11, c=ROUGE)
    s.text(75, 200, "commande", 11, c=GRIS, italic=True)
    s.text(75, 215, "descendante", 11, c=GRIS, italic=True)
    return s
