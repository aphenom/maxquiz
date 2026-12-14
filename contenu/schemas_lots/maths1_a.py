# Schémas — Mathématiques 1ère A (préfixe m1a_)


@schema
def m1a_signe_trinome():
    s = S(500, 330)
    ox, oy, u = 100, 175, 26
    _repere(s, ox, oy, u, -3, 5, -5, 5)
    f = lambda x: x * x - 2 * x - 3  # noqa: E731
    xs = [-2 + i * 0.05 for i in range(121)]
    neg = [(ox + x * u, oy - f(x) * u) for x in xs if -1 <= x <= 3]
    gauche = [(ox + x * u, oy - f(x) * u) for x in xs if x <= -1]
    droite = [(ox + x * u, oy - f(x) * u) for x in xs if x >= 3]
    s.poly(gauche, c=ORANGE, w=3.5, closed=False)
    s.poly(droite, c=ORANGE, w=3.5, closed=False)
    s.poly(neg, c=BLEU, w=3.5, closed=False)
    s.dot(ox - u, oy, "", c=VERT)
    s.dot(ox + 3 * u, oy, "", c=VERT)
    s.text(ox - u - 6, oy + 18, "−1", 13, c=VERT, bold=True, anchor="end")
    s.text(ox + 3 * u + 6, oy + 18, "3", 13, c=VERT, bold=True, anchor="start")
    s.text(ox - 2.6 * u, oy - 3.2 * u, "+", 22, c=ORANGE, bold=True)
    s.text(ox + 4.6 * u, oy - 3.2 * u, "+", 22, c=ORANGE, bold=True)
    s.text(ox + 1 * u, oy + 2.4 * u, "−", 24, c=BLEU, bold=True)
    s.text(490, 120, "y = x² − 2x − 3", 14, c=ENCRE, bold=True, anchor="end")
    s.text(490, 145, "a = 1 > 0 : signe de a à", 12, c=ORANGE, anchor="end")
    s.text(490, 163, "l'extérieur des racines", 12, c=ORANGE, anchor="end")
    s.text(490, 188, "signe contraire entre les racines", 12, c=BLEU, anchor="end")
    return s


@schema
def m1a_paire_impaire():
    s = S(480, 250)
    # gauche : fonction paire y = x²/2 − 1 (symétrie par rapport à l'axe des ordonnées)
    ox, oy, u = 120, 150, 30
    _repere(s, ox, oy, u, -3, 3, -2, 3, grid=False)
    pts = [(ox + x / 10 * u, oy - ((x / 10) ** 2 / 2 - 1) * u) for x in range(-28, 29)]
    s.poly(pts, c=ORANGE, w=3, closed=False)
    s.line(ox, oy - 3 * u - 5, ox, oy + 2 * u, c=VERT, w=2, dash="5,4")
    s.text(ox, 238, "Courbe 1", 14, c=ORANGE, bold=True)
    # droite : fonction impaire y = x³/4 − x (symétrie par rapport à O)
    ox, oy, u = 360, 130, 30
    _repere(s, ox, oy, u, -3, 3, -3, 3, grid=False)
    pts = [(ox + x / 10 * u, oy - ((x / 10) ** 3 / 4 - x / 10) * u) for x in range(-29, 30)]
    pts = [p for p in pts if 20 <= p[1] <= 222]
    s.poly(pts, c=BLEU, w=3, closed=False)
    s.dot(ox, oy, "", c=VERT)
    s.text(ox, 238, "Courbe 2", 14, c=BLEU, bold=True)
    return s


@schema
def m1a_tangente():
    s = S(360, 300)
    ox, oy, u = 120, 250, 32
    _repere(s, ox, oy, u, -3, 6, -1, 7)
    pts = [(ox + x / 20 * u, oy - ((x / 20) ** 2 + 1) * u) for x in range(-48, 50)]
    s.poly(pts, c=ORANGE, w=3, closed=False)
    s.line(ox - 0.5 * u, oy + 1 * u, ox + 3.4 * u, oy - 6.8 * u, c=BLEU, w=2.5)
    A, B = (ox + u, oy - 2 * u), (ox + 3 * u, oy - 6 * u)
    s.dot(*A, "A", 16, 6)
    s.dot(*B, "B", 16, 6)
    s.line(A[0], A[1], B[0], A[1], c=VERT, w=1.5, dash="4,4")
    s.line(B[0], A[1], B[0], B[1], c=VERT, w=1.5, dash="4,4")
    s.text(ox - 2.95 * u, oy - 4.4 * u, "Cf", 15, c=ORANGE, bold=True, anchor="start")
    s.text(ox + 3.6 * u, oy - 6.6 * u, "(T)", 15, c=BLEU, bold=True, anchor="start")
    return s


@schema
def m1a_histogramme():
    s = S(420, 270)
    ox, oy = 60, 220
    kx, ky = 8, 20          # px par minute ; px par élève
    for v in range(0, 10, 2):
        s.line(ox, oy - v * ky, ox + 40 * kx, oy - v * ky, c=SABLE, w=1)
        s.text(ox - 8, oy - v * ky + 4, str(v), 11, c=BRUN, anchor="end")
    for i, n in enumerate([4, 8, 6, 2]):
        s.rect(ox + i * 10 * kx, oy - n * ky, 10 * kx, n * ky, c=ENCRE, sw=1.5,
               fill="#FDE3CC" if n != 8 else "#F9C08F")
    for v in range(0, 41, 10):
        s.text(ox + v * kx, oy + 17, str(v), 11, c=BRUN)
    s.arrow(ox, oy, ox + 40 * kx + 22, oy, w=1.6, head=8)
    s.arrow(ox, oy, ox, oy - 9 * ky - 12, w=1.6, head=8)
    s.text(ox + 6, 22, "effectif", 12, c=ENCRE, anchor="start")
    s.text(410, 258, "durée du trajet (min)", 12, c=ENCRE, anchor="end")
    return s


@schema
def m1a_systeme_zone():
    s = S(400, 340)
    ox, oy, u = 60, 290, 30
    _repere(s, ox, oy, u, -1, 9, -1, 9)
    zone = [(ox, oy), (ox + 3 * u, oy), (ox + 2 * u, oy - 3 * u), (ox, oy - 4 * u)]
    s.poly(zone, c=VERT, w=1, fill="#CFEBDD")
    # D1 : x + 2y = 8 ; D2 : 3x + y = 9
    s.line(ox - 0.5 * u, oy - 4.25 * u, ox + 9 * u, oy + 0.5 * u, c=ORANGE, w=2.5)
    s.line(ox + 0.1 * u, oy - 8.7 * u, ox + 3.2 * u, oy + 0.6 * u, c=BLEU, w=2.5)
    s.dot(ox + 2 * u, oy - 3 * u, "", c=ENCRE)
    s.text(ox + 2 * u + 8, oy - 3 * u - 6, "(2 ; 3)", 12, c=ENCRE, bold=True, anchor="start")
    s.text(ox + 9 * u, oy - 0.9 * u, "x + 2y = 8", 13, c=ORANGE, bold=True, anchor="end")
    s.text(ox + 0.6 * u, oy - 8.5 * u, "3x + y = 9", 13, c=BLEU, bold=True, anchor="start")
    s.text(ox + 1.1 * u, oy - 1.3 * u, "zone", 12, c=VERT, bold=True)
    s.text(ox + 1.1 * u, oy - 0.6 * u, "solution", 12, c=VERT, bold=True)
    return s
