# Schémas du lot Mathématiques 2nde C (préfixe m2c_)


@schema
def m2c_valeur_absolue():
    s = S(440, 170)
    ox, u, y = 40, 36, 80
    s.arrow(20, y, 425, y, w=1.8, head=8)
    for i in range(-1, 10):
        x = ox + (i + 1) * u
        s.line(x, y - 5, x, y + 5, w=1.5)
        s.text(x, y + 22, str(i) if i >= 0 else "−1", 12, c=BRUN)
    a, r = 4, 3
    xa, x1, x2 = ox + (a + 1) * u, ox + (a - r + 1) * u, ox + (a + r + 1) * u
    s.line(x1, y, x2, y, c=ORANGE, w=6)
    s.text(x1, y - 7, "[", 22, c=ORANGE, bold=True)
    s.text(x2, y - 7, "]", 22, c=ORANGE, bold=True)
    s.dot(xa, y, "a = 4", 0, -16, c=VERT, size=13)
    s.text((x1 + xa) / 2, y - 34, "r = 3", 13, c=BLEU, bold=True)
    s.text((xa + x2) / 2, y - 34, "r = 3", 13, c=BLEU, bold=True)
    s.text(220, 140, "|x − 4| ≤ 3  ⇔  1 ≤ x ≤ 7", 15, c=ENCRE, bold=True)
    return s


@schema
def m2c_demi_plan():
    s = S(360, 290)
    ox, oy, u = 110, 200, 40
    # demi-plan 3x + 2y < 6 (contient O), fenêtre x ∈ [−2 ; 5], y ∈ [−1 ; 4]
    poly = [(ox - 2 * u, oy + u), (ox + 8 / 3 * u, oy + u), (ox - 2 / 3 * u, oy - 4 * u), (ox - 2 * u, oy - 4 * u)]
    s.poly(poly, c="none", w=0, fill="#FDE3CC")
    _repere(s, ox, oy, u, -2, 5, -1, 4)
    s.line(ox - 2 / 3 * u, oy - 4 * u, ox + 8 / 3 * u, oy + u, c=ORANGE, w=3, dash="7,5")
    s.dot(ox + 2 * u, oy, "", c=VERT)
    s.dot(ox, oy - 3 * u, "", c=VERT)
    s.text(ox + 2 * u + 6, oy - 8, "(2 ; 0)", 12, c=VERT, anchor="start", bold=True)
    s.text(ox + 8, oy - 3 * u - 6, "(0 ; 3)", 12, c=VERT, anchor="start", bold=True)
    s.text(ox + 2.2 * u, oy - 2.6 * u, "3x + 2y = 6", 14, c=ORANGE, anchor="start", bold=True)
    s.text(ox - 1.9 * u, oy - 1.6 * u, "3x + 2y", 13, c=BRUN, anchor="start", bold=True)
    s.text(ox - 1.9 * u, oy - 1.1 * u, "< 6", 13, c=BRUN, anchor="start", bold=True)
    return s


@schema
def m2c_fonctions_ref():
    s = S(440, 300)
    ox, oy, u = 210, 170, 40
    _repere(s, ox, oy, u, -4, 5, -3, 3)

    def courbe(f, x1, x2, c, n=80):
        pts = []
        for k in range(n + 1):
            x = x1 + (x2 - x1) * k / n
            pts.append((ox + x * u, oy - f(x) * u))
        s.poly(pts, c=c, w=2.6, closed=False)
    courbe(lambda x: x * x, -1.73, 1.73, ORANGE)
    courbe(lambda x: 1 / x, 0.34, 5, BLEU)
    courbe(lambda x: 1 / x, -4, -0.34, BLEU)
    courbe(lambda x: math.sqrt(x), 0, 5, VERT)
    s.text(ox - 1.9 * u, oy - 2.6 * u, "y = x²", 14, c=ORANGE, anchor="end", bold=True)
    s.text(ox + 3.6 * u, oy - 0.29 * u - 14, "y = 1/x", 14, c=BLEU, anchor="end", bold=True)
    s.text(ox + 4.2 * u, oy - 2.25 * u - 8, "y = √x", 14, c=VERT, anchor="middle", bold=True)
    return s


@schema
def m2c_ecc_mediane():
    s = S(420, 300)
    ox, oy = 60, 250
    ux, uy = 10.5, 5  # 1 unité de valeur = 10,5 px ; 1 élève = 5 px
    for j in range(0, 41, 10):
        s.line(ox, oy - j * uy, ox + 30 * ux + 10, oy - j * uy, c=SABLE, w=1)
        s.text(ox - 8, oy - j * uy + 4, str(j), 11, c=BRUN, anchor="end")
    for v in (0, 10, 20, 30):
        s.text(ox + v * ux, oy + 18, str(v), 12, c=BRUN)
    s.arrow(ox, oy, ox + 30 * ux + 30, oy, w=1.6, head=8)
    s.arrow(ox, oy, ox, oy - 40 * uy - 22, w=1.6, head=8)
    pts = [(ox, oy), (ox + 10 * ux, oy - 12 * uy), (ox + 20 * ux, oy - 30 * uy), (ox + 30 * ux, oy - 40 * uy)]
    s.poly(pts, c=ORANGE, w=3, closed=False)
    for p in pts:
        s.dot(*p, "", c=ORANGE)
    me = 10 + 10 * 8 / 18
    xm, ym = ox + me * ux, oy - 20 * uy
    s.line(ox, ym, xm, ym, c=BLEU, w=2, dash="5,4")
    s.line(xm, ym, xm, oy, c=BLEU, w=2, dash="5,4")
    s.text(ox + 6, ym - 7, "N/2 = 20", 12, c=BLEU, anchor="start", bold=True)
    s.text(xm + 4, oy - 8, "Me ≈ 14,4", 12, c=BLEU, anchor="start", bold=True)
    s.text(ox + 30 * ux - 8, oy - 40 * uy + 4, "40", 12, c=ORANGE, anchor="end", bold=True)
    s.text(ox + 20 * ux - 8, oy - 30 * uy, "30", 12, c=ORANGE, anchor="end", bold=True)
    s.text(ox + 10 * ux - 4, oy - 12 * uy - 10, "12", 12, c=ORANGE, anchor="end", bold=True)
    s.text(230, 26, "Polygone des effectifs cumulés croissants", 14, c=ENCRE, bold=True)
    return s


@schema
def m2c_projection():
    s = S(420, 262)
    A, B = (50, 170), (380, 170)
    H = _lerp(A, B, 2 / 6)
    C = (H[0], 50)
    s.line(*A, *B, c=ENCRE, w=2)
    s.line(*A, *C, c=BLEU, w=2.5)
    s.line(*C, *H, c=GRIS, w=2, dash="5,4")
    s.right_angle(H, B, C)
    s.arrow(*A, *B, c=ORANGE, w=3)
    s.arrow(A[0], A[1] + 28, H[0], H[1] + 28, c=VERT, w=2.5)
    s.dot(*A, "A", -12, 6)
    s.dot(*B, "B", 12, 6)
    s.dot(*C, "C", 0, -12)
    s.dot(*H, "H", -13, -8)
    s.text((A[0] + H[0]) / 2, A[1] + 50, "AH = 2", 13, c=VERT, bold=True)
    s.text((H[0] + B[0]) / 2, A[1] - 10, "AB = 6", 13, c=ORANGE, bold=True)
    s.text(210, 250, "AB⃗ · AC⃗ = AB⃗ · AH⃗ = AB × AH", 14, c=ENCRE, bold=True)
    return s


@schema
def m2c_cercle_trigo():
    s = S(380, 320)
    O, r = (190, 160), 115
    s.arrow(O[0] - r - 25, O[1], O[0] + r + 30, O[1], w=1.6, head=8)
    s.arrow(O[0], O[1] + r + 20, O[0], O[1] - r - 25, w=1.6, head=8)
    s.circle(*O, r, c=ENCRE, w=2)
    t = 2 * math.pi / 3
    M = (O[0] + r * math.cos(t), O[1] - r * math.sin(t))
    s.line(*O, *M, c=ORANGE, w=2.5)
    s.line(M[0], M[1], M[0], O[1], c=BLEU, w=2, dash="5,4")
    s.line(M[0], M[1], O[0], M[1], c=VERT, w=2, dash="5,4")
    s.angle_at(O, (O[0] + r, O[1]), M, r=26, c=ORANGE)
    s.text(O[0] + 30, O[1] - 32, "2π/3", 13, c=ORANGE, anchor="start", bold=True)
    s.dot(*M, "M", -14, -8)
    s.dot(O[0] + r, O[1], "I", 12, 16)
    s.dot(O[0], O[1] - r, "J", 12, -6)
    s.text(M[0], O[1] + 20, "−1/2", 13, c=BLEU, bold=True)
    s.text(O[0] + 8, M[1] + 5, "√3/2", 13, c=VERT, anchor="start", bold=True)
    s.text(O[0] - 10, O[1] + 18, "O", 12, c=BRUN)
    s.text(190, 308, "M(cos 2π/3 ; sin 2π/3) = M(−1/2 ; √3/2)", 13, c=ENCRE, bold=True)
    return s


@schema
def m2c_cube():
    s = S(360, 300)
    a, dx, dy = 150, 70, -55
    A, B = (60, 250), (60 + a, 250)
    C, D = (B[0] + dx, B[1] + dy), (A[0] + dx, A[1] + dy)
    E, F = (A[0], A[1] - a), (B[0], B[1] - a)
    G, H = (C[0], C[1] - a), (D[0], D[1] - a)
    s.poly([A, B, F, E])
    s.poly([E, F, G, H])
    s.line(*B, *C)
    s.line(*C, *G)
    s.line(*A, *D, dash="5,5")
    s.line(*D, *C, dash="5,5")
    s.line(*D, *H, dash="5,5")
    s.line(*A, *C, c=ORANGE, w=2, dash="6,4")
    s.line(*E, *G, c=ORANGE, w=2.5)
    for p, l, ddx, ddy in [(A, "A", -12, 14), (B, "B", 10, 16), (C, "C", 14, 6), (D, "D", -14, -4),
                           (E, "E", -14, -4), (F, "F", -6, 18), (G, "G", 12, -6), (H, "H", -6, -10)]:
        s.dot(*p, l, ddx, ddy)
    s.text(300, 285, "(EG) // (AC)", 13, c=ORANGE, bold=True)
    return s


@schema
def m2c_homothetie():
    s = S(440, 250)
    O = (40, 200)
    A, B, C = (130, 170), (180, 120), (110, 110)
    k = 1.9
    img = lambda p: (O[0] + k * (p[0] - O[0]), O[1] + k * (p[1] - O[1]))  # noqa: E731
    A2, B2, C2 = img(A), img(B), img(C)
    for p in (A2, B2, C2):
        s.line(*O, *p, c=GRIS, w=1.5, dash="4,4")
    s.poly([A, B, C], c=BLEU, w=2.5, fill="#DCE8F5")
    s.poly([A2, B2, C2], c=ORANGE, w=2.5, fill="#FDE3CC")
    s.dot(*O, "O", -10, 16)
    s.dot(*A, "A", 4, 18, size=13)
    s.dot(*B, "B", 13, -6, size=13)
    s.dot(*C, "C", -10, -6, size=13)
    s.dot(*A2, "A′", 6, 18, size=13)
    s.dot(*B2, "B′", 14, 4, size=13)
    s.dot(*C2, "C′", -12, -6, size=13)
    s.text(290, 232, "homothétie h(O ; k) avec k > 1", 14, c=ENCRE, bold=True)
    return s


@schema
def m2c_rotation():
    s = S(380, 280)
    O, r = (190, 170), 90
    t1 = math.radians(10)
    t2 = t1 + math.pi / 2
    M = (O[0] + r * math.cos(t1), O[1] - r * math.sin(t1))
    M2 = (O[0] + r * math.cos(t2), O[1] - r * math.sin(t2))
    s.circle(*O, r, c=SABLE, w=1.5, dash="4,4")
    s.line(*O, *M, c=BLEU, w=2.5)
    s.line(*O, *M2, c=ORANGE, w=2.5)
    s.arc(O[0], O[1], 34, 10, 100, c=VERT, w=2.5)
    s.arrow(O[0] + 34 * math.cos(math.radians(92)), O[1] - 34 * math.sin(math.radians(92)),
            O[0] + 34 * math.cos(math.radians(100)), O[1] - 34 * math.sin(math.radians(100)), c=VERT, head=8)
    s.text(O[0] + 30, O[1] - 38, "θ", 16, c=VERT, bold=True)
    s.dot(*O, "O", -6, 18)
    s.dot(*M, "M", 14, 6)
    s.dot(*M2, "M′", 16, -6)
    s.text(190, 26, "OM′ = OM  et  (OM⃗ , OM′⃗) = θ", 14, c=ENCRE, bold=True)
    return s


@schema
def m2c_centre_gravite():
    s = S(400, 290)
    A, B, C = (60, 240), (350, 240), (150, 45)
    s.poly([A, B, C], c=ENCRE, w=2.2)
    I, J, K = _lerp(B, C, 0.5), _lerp(A, C, 0.5), _lerp(A, B, 0.5)
    for P, M in ((A, I), (B, J), (C, K)):
        s.line(*P, *M, c=BLEU, w=1.6, dash="6,4")
    G = ((A[0] + B[0] + C[0]) / 3, (A[1] + B[1] + C[1]) / 3)
    s.tick(B, I, 1)
    s.tick(I, C, 1)
    s.tick(A, K, 2)
    s.tick(K, B, 2)
    s.dot(*A, "A", -12, 8)
    s.dot(*B, "B", 12, 8)
    s.dot(*C, "C", 0, -10)
    s.dot(*I, "I", 12, -6, c=BLEU, size=13)
    s.dot(*J, "J", -12, -4, c=BLEU, size=13)
    s.dot(*K, "K", 0, 22, c=BLEU, size=13)
    s.dot(*G, "G", 4, 22, c=ORANGE)
    s.text(200, 280, "GA⃗ + GB⃗ + GC⃗ = 0⃗   et   AG = (2/3) AI", 14, c=ENCRE, bold=True)
    return s


@schema
def m2c_angle_inscrit():
    s = S(380, 300)
    O, r = (190, 150), 110
    s.circle(*O, r, c=ENCRE, w=2)

    def pt(deg):
        return (O[0] + r * math.cos(math.radians(deg)), O[1] - r * math.sin(math.radians(deg)))
    A, B, M = pt(215), pt(325), pt(110)
    s.arc(O[0], O[1], r, 215, 325, c=VERT, w=5)
    s.line(*M, *A, c=BLEU, w=2.2)
    s.line(*M, *B, c=BLEU, w=2.2)
    s.line(*O, *A, c=ORANGE, w=2.2)
    s.line(*O, *B, c=ORANGE, w=2.2)
    s.angle_at(M, A, B, r=30, c=BLEU)
    s.angle_at(O, A, B, r=24, c=ORANGE)
    s.text(M[0] + 8, M[1] + 52, "α", 16, c=BLEU, bold=True)
    s.text(O[0], O[1] + 44, "2α", 15, c=ORANGE, bold=True)
    s.dot(*O, "O", 14, -6)
    s.dot(*A, "A", -14, 10)
    s.dot(*B, "B", 14, 10)
    s.dot(*M, "M", -8, -10)
    s.text(190, 290, "angle inscrit AMB = ½ angle au centre AOB", 13, c=ENCRE, bold=True)
    return s


@schema
def m2c_partie_entiere():
    s = S(400, 300)
    ox, oy, u = 200, 140, 40
    _repere(s, ox, oy, u, -4, 4, -3, 3)
    for n in range(-3, 3):
        x1, x2, y = ox + n * u, ox + (n + 1) * u, oy - n * u
        s.line(x1, y, x2, y, c=ORANGE, w=3)
        s.circle(x1, y, 4, c=ORANGE, w=2, fill=ORANGE)
        s.circle(x2, y, 4, c=ORANGE, w=2, fill="#FFFFFF")
    s.text(ox + 3.9 * u, oy - 2.4 * u, "y = E(x)", 15, c=ORANGE, anchor="end", bold=True)
    s.text(200, 290, "• point inclus   ○ point exclu", 13, c=ENCRE, bold=True)
    return s
