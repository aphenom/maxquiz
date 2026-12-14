# Schémas — Mathématiques 2nde A (préfixe m2a_)


@schema
def m2a_intervalles():
    s = S(440, 230)
    x0, u = 230, 40          # abscisse du 0, pixels par unité

    def axe(y):
        s.arrow(30, y, 420, y, c=GRIS, w=1.5, head=8)
        for k in range(-4, 5):
            s.line(x0 + k * u, y - 5, x0 + k * u, y + 5, c=GRIS, w=1.2)
            s.text(x0 + k * u, y + 20, str(k).replace("-", "−"), 11, c=BRUN)

    def crochet(x, y, ouvert_vers, c):
        # ouvert_vers = +1 : le crochet « [ » regarde vers la droite ; −1 : « ] »
        d = 7 * ouvert_vers
        s.poly([(x + d, y - 10), (x, y - 10), (x, y + 10), (x + d, y + 10)], c=c, w=3, closed=False)

    # [−2 ; 3[
    y = 45
    axe(y)
    s.line(x0 - 2 * u, y, x0 + 3 * u, y, c=ORANGE, w=5)
    crochet(x0 - 2 * u, y, +1, ORANGE)
    crochet(x0 + 3 * u, y, +1, ORANGE)
    s.text(20, y - 14, "[−2 ; 3[", 13, c=ORANGE, bold=True, anchor="start")
    # ]−∞ ; 1]
    y = 115
    axe(y)
    s.line(30, y, x0 + 1 * u, y, c=VERT, w=5)
    crochet(x0 + 1 * u, y, -1, VERT)
    s.text(20, y - 14, "]−∞ ; 1]", 13, c=VERT, bold=True, anchor="start")
    # ]0 ; +∞[
    y = 185
    axe(y)
    s.line(x0, y, 412, y, c=BLEU, w=5)
    crochet(x0, y, -1, BLEU)
    s.text(20, y - 14, "]0 ; +∞[", 13, c=BLEU, bold=True, anchor="start")
    s.text(430, 222, "crochet tourné vers l'intervalle : borne comprise", 11, c=ENCRE, anchor="end", italic=True)
    return s


@schema
def m2a_systeme_graphique():
    s = S(360, 290)
    ox, oy, u = 50, 240, 34
    _repere(s, ox, oy, u, -1, 8, -1, 6)
    # d1 : y = 5 − x ; d2 : y = x − 1
    s.line(ox + 0 * u, oy - 5 * u, ox + 6 * u, oy + 1 * u, c=ORANGE, w=3)
    s.line(ox + 0 * u, oy + 1 * u, ox + 7 * u, oy - 6 * u, c=BLEU, w=3)
    P = (ox + 3 * u, oy - 2 * u)
    s.line(P[0], P[1], P[0], oy, c=VERT, w=1.3, dash="4,4")
    s.line(ox, P[1], P[0], P[1], c=VERT, w=1.3, dash="4,4")
    s.dot(*P, "", c=VERT)
    s.text(P[0] + 18, P[1] + 5, "(3 ; 2)", 14, c=VERT, bold=True, anchor="start")
    s.text(ox + 0.3 * u, oy - 5.3 * u, "d1 : x + y = 5", 13, c=ORANGE, bold=True, anchor="start")
    s.text(ox + 7.6 * u, oy - 3.0 * u, "d2 : x − y = 1", 13, c=BLEU, bold=True, anchor="end")
    return s


@schema
def m2a_courbe_variations():
    s = S(340, 260)
    ox, oy, u = 130, 125, 30
    _repere(s, ox, oy, u, -3, 5, -3, 3)
    pts = [(-3, -1), (1, 3), (4, -3)]
    s.poly([(ox + x * u, oy - y * u) for x, y in pts], c=ORANGE, w=3, closed=False)
    s.dot(ox - 3 * u, oy + 1 * u, "", c=ORANGE)
    s.dot(ox + 4 * u, oy + 3 * u, "", c=ORANGE)
    s.text(ox + 2.4 * u, oy - 2.6 * u, "Cf", 15, c=ORANGE, bold=True, anchor="start")
    s.text(325, 245, "f définie sur [−3 ; 4]", 12, c=ENCRE, anchor="end", italic=True)
    return s


@schema
def m2a_carre_inverse():
    s = S(470, 260)
    # x ↦ x²
    ox, oy, u = 115, 215, 40
    _repere(s, ox, oy, u, -2, 2, 0, 4, grid=False)
    pts = [(ox + x / 20 * u, oy - (x / 20) ** 2 * u) for x in range(-40, 41)]
    s.poly(pts, c=ORANGE, w=3, closed=False)
    s.text(ox + 2.2 * u, 40, "y = x²", 14, c=ORANGE, bold=True, anchor="start")
    s.text(ox, 248, "parabole : minimum 0 en x = 0", 12, c=ENCRE)
    # x ↦ 1/x
    ox, oy, u = 345, 125, 33
    _repere(s, ox, oy, u, -3, 3, -3, 3, grid=False)
    for sg in (1, -1):
        pts = [(ox + sg * x / 10 * u, oy - sg * (10 / x) * u) for x in range(4, 31)]
        s.poly(pts, c=BLEU, w=3, closed=False)
    s.text(ox + 1.2 * u, oy - 2.6 * u, "y = 1/x", 14, c=BLEU, bold=True, anchor="start")
    s.text(ox, 248, "hyperbole : pas d'image pour x = 0", 12, c=ENCRE)
    return s


@schema
def m2a_ecd_revenus():
    s = S(440, 280)
    ox, oy = 60, 225
    kx, ky = 2.2, 1.8          # px par millier de F ; px par ménage
    for v in range(0, 101, 20):
        s.line(ox, oy - v * ky, ox + 150 * kx, oy - v * ky, c=SABLE, w=1)
        s.text(ox - 8, oy - v * ky + 4, str(v), 11, c=BRUN, anchor="end")
    for v in range(0, 151, 30):
        s.line(ox + v * kx, oy, ox + v * kx, oy - 100 * ky, c=SABLE, w=1)
        s.text(ox + v * kx, oy + 17, str(v), 11, c=BRUN)
    s.arrow(ox, oy, ox + 150 * kx + 20, oy, w=1.6, head=8)
    s.arrow(ox, oy, ox, oy - 100 * ky - 22, w=1.6, head=8)
    pts = [(0, 100), (30, 90), (60, 70), (90, 40), (120, 15), (150, 0)]
    s.poly([(ox + x * kx, oy - y * ky) for x, y in pts], c=ORANGE, w=3, closed=False)
    for x, y in pts:
        s.dot(ox + x * kx, oy - y * ky, "", c=ORANGE)
    # médiane : ECD = 50 pour x = 80
    s.line(ox, oy - 50 * ky, ox + 80 * kx, oy - 50 * ky, c=VERT, w=1.5, dash="5,4")
    s.line(ox + 80 * kx, oy - 50 * ky, ox + 80 * kx, oy, c=VERT, w=1.5, dash="5,4")
    s.text(ox + 80 * kx + 6, oy - 6, "Me = 80", 12, c=VERT, bold=True, anchor="start")
    s.text(ox + 6, oy - 50 * ky - 6, "N/2 = 50", 11, c=VERT, bold=True, anchor="start")
    s.text(ox + 4, 22, "effectifs cumulés décroissants", 12, c=ENCRE, anchor="start")
    s.text(430, 268, "revenu mensuel (milliers de F CFA)", 12, c=ENCRE, anchor="end")
    return s


@schema
def m2a_venn_langues():
    s = S(420, 275)
    s.rect(15, 15, 390, 220, c=BRUN, sw=1.5, r=8)
    s.text(28, 224, "E : 150 élèves", 13, c=BRUN, anchor="start", bold=True)
    s.circle(165, 130, 74, c=ORANGE, w=3, fill="#FDE3CC")
    s.circle(260, 130, 70, c=BLEU, w=3, fill="none")
    s.text(128, 136, "83", 20, c=ORANGE, bold=True)
    s.text(212, 136, "12", 20, c=ENCRE, bold=True)
    s.text(296, 136, "55", 20, c=BLEU, bold=True)
    s.text(130, 44, "Espagnol (95)", 13, c=ORANGE, bold=True)
    s.text(300, 44, "Allemand (67)", 13, c=BLEU, bold=True)
    s.text(210, 260, "95 + 67 − 12 = 150 élèves", 14, c=VERT, bold=True)
    return s
