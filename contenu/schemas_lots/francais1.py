@schema
def fr1_demarche_lecture():
    s = S(500, 400)
    etapes = [
        ("1. Situation du texte", "auteur, œuvre, place de l'extrait", BLEU),
        ("2. Lecture expressive", "lire à haute voix, ton juste", VERT),
        ("3. Hypothèse générale", "thème + genre/type + tonalité", ORANGE),
        ("4. Vérification par axes", "entrées → repérages → analyses → interprétations", ROUGE),
        ("5. Bilan final", "hypothèse confirmée ou nuancée + jugement", BRUN),
    ]
    y = 10
    for i, (t, d, c) in enumerate(etapes):
        s.rect(40, y, 420, 60, c=c, sw=2, r=8)
        s.text(250, y + 25, t, 15, c=c, bold=True)
        s.text(250, y + 46, d, 12, c=ENCRE)
        if i < 4:
            s.arrow(250, y + 60, 250, y + 78, c=GRIS, w=2, head=7)
        y += 78
    return s


@schema
def fr1_tableau_lecture():
    s = S(520, 250)
    s.text(260, 22, "Axe de lecture : une idée à démontrer", 15, c=ENCRE, bold=True)
    cols = [
        ("Repérages", "Que dit le texte ?", "indices relevés", BLEU),
        ("Analyses", "Comment le dit-il ?", "procédés nommés", ORANGE),
        ("Interprétations", "Pourquoi le dit-il ?", "effets de sens", VERT),
    ]
    x = 15
    for t, q, d, c in cols:
        s.rect(x, 40, 155, 150, c=c, sw=2, r=8)
        s.text(x + 77, 66, t, 15, c=c, bold=True)
        s.line(x + 10, 80, x + 145, 80, c=c, w=1)
        s.text(x + 77, 112, q, 13, c=ENCRE, italic=True)
        s.text(x + 77, 145, d, 12, c=GRIS)
        x += 170
    s.arrow(170, 115, 184, 115, c=GRIS, w=2, head=6)
    s.arrow(340, 115, 354, 115, c=GRIS, w=2, head=6)
    s.text(260, 222, "Bilan partiel : ce que l'axe a démontré", 13, c=ROUGE, bold=True)
    return s


@schema
def fr1_schema_actantiel():
    s = S(520, 300)
    def boite(cx, cy, t, c):
        s.rect(cx - 75, cy - 22, 150, 44, c=c, sw=2, r=8)
        s.text(cx, cy + 5, t, 14, c=c, bold=True)
    boite(90, 50, "Destinateur", BLEU)
    boite(260, 50, "Objet", ORANGE)
    boite(430, 50, "Destinataire", BLEU)
    boite(90, 240, "Adjuvant", VERT)
    boite(260, 240, "Sujet", ORANGE)
    boite(430, 240, "Opposant", ROUGE)
    s.arrow(165, 50, 183, 50, c=ENCRE, w=2, head=7)
    s.arrow(335, 50, 353, 50, c=ENCRE, w=2, head=7)
    s.arrow(260, 218, 260, 74, c=ORANGE, w=2.5, head=9)
    s.arrow(165, 240, 183, 240, c=VERT, w=2, head=7)
    s.arrow(353, 240, 337, 240, c=ROUGE, w=2, head=7)
    s.text(272, 150, "quête", 13, c=ORANGE, anchor="start", italic=True)
    s.text(90, 92, "qui pousse à agir", 12, c=GRIS)
    s.text(430, 92, "qui en profite", 12, c=GRIS)
    s.text(90, 285, "qui aide", 12, c=GRIS)
    s.text(430, 285, "qui fait obstacle", 12, c=GRIS)
    return s


@schema
def fr1_focalisations():
    s = S(610, 260)
    data = [
        ("Focalisation zéro", "narrateur omniscient", "il sait TOUT :", "pensées, passé, avenir", "en sait plus", BLEU),
        ("Focalisation interne", "à travers un personnage", "seulement ce que", "CE personnage perçoit", "en sait autant", ORANGE),
        ("Focalisation externe", "comme une caméra", "gestes et paroles", "visibles, sans pensées", "en sait moins", VERT),
    ]
    x = 10
    for t, a, b, c2, cmp_, c in data:
        s.rect(x, 12, 190, 200, c=c, sw=2, r=8)
        s.text(x + 95, 40, t, 14, c=c, bold=True)
        s.text(x + 95, 72, a, 12, c=ENCRE, italic=True)
        s.text(x + 95, 110, b, 12, c=ENCRE)
        s.text(x + 95, 130, c2, 12, c=ENCRE)
        s.rect(x + 8, 160, 174, 32, c=c, sw=1.5, r=6)
        s.text(x + 95, 181, "narrateur " + cmp_, 12, c=c, bold=True)
        x += 198
    s.text(305, 245, "Question à se poser : qui voit ? que sait le narrateur ?", 13, c=GRIS, italic=True)
    return s


@schema
def fr1_plans_dissertation():
    s = S(520, 290)
    s.rect(10, 10, 240, 270, c=BLEU, sw=2, r=8)
    s.text(130, 36, "Plan explicatif", 15, c=BLEU, bold=True)
    s.text(130, 58, "expliquez, justifiez, montrez", 12, c=GRIS, italic=True)
    for i, t in enumerate(["Partie 1 : 1er aspect", "Partie 2 : 2e aspect", "(Partie 3 : 3e aspect)"]):
        s.rect(30, 80 + i * 62, 200, 44, c=BLEU, sw=1.5, r=6)
        s.text(130, 107 + i * 62, t, 13, c=ENCRE)
    s.rect(270, 10, 240, 270, c=ORANGE, sw=2, r=8)
    s.text(390, 36, "Plan dialectique", 15, c=ORANGE, bold=True)
    s.text(390, 58, "discutez, appréciez…", 12, c=GRIS, italic=True)
    s.rect(290, 80, 200, 44, c=VERT, sw=1.5, r=6)
    s.text(390, 107, "Thèse (oui, car…)", 13, c=ENCRE)
    s.arrow(390, 124, 390, 140, c=GRIS, w=2, head=6)
    s.text(390, 153, "transition", 12, c=GRIS, italic=True)
    s.arrow(390, 160, 390, 176, c=GRIS, w=2, head=6)
    s.rect(290, 178, 200, 44, c=ROUGE, sw=1.5, r=6)
    s.text(390, 205, "Antithèse (mais…)", 13, c=ENCRE)
    s.text(390, 254, "→ conclusion : bilan + avis", 12, c=ENCRE)
    return s
