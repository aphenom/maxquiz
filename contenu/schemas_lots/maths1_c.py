# Schémas du lot Mathématiques 1ère C (préfixe m1c_)


def _m1c_courbe(s, ox, oy, u, f, x1, x2, c, w=2.6, n=120, ymin=-99, ymax=99):
    """Trace f entre x1 et x2 en coupant les morceaux hors de [ymin ; ymax]."""
    pts = []
    for k in range(n + 1):
        x = x1 + (x2 - x1) * k / n
        y = f(x)
        if ymin <= y <= ymax:
            pts.append((ox + x * u, oy - y * u))
        else:
            if len(pts) > 1:
                s.poly(pts, c=c, w=w, closed=False)
            pts = []
    if len(pts) > 1:
        s.poly(pts, c=c, w=w, closed=False)


@schema
def m1c_reciproque():
    s = S(360, 320)
    ox, oy, u = 70, 260, 50
    _repere(s, ox, oy, u, -1, 5, -1, 4)
    s.line(ox - 1 * u, oy + 1 * u, ox + 4.4 * u, oy - 4.4 * u, c=GRIS, w=2, dash="6,5")
    _m1c_courbe(s, ox, oy, u, lambda x: x * x, 0, 2.05, ORANGE)
    _m1c_courbe(s, ox, oy, u, lambda x: math.sqrt(x), 0, 4.6, BLEU)
    s.dot(ox + 1.5 * u, oy - 2.25 * u, "M(a ; b)", -40, 0, c=ORANGE, size=13)
    s.dot(ox + 2.25 * u, oy - 1.5 * u, "M′(b ; a)", 12, 22, c=BLEU, size=13)
    s.line(ox + 1.5 * u, oy - 2.25 * u, ox + 2.25 * u, oy - 1.5 * u, c=VERT, w=1.5, dash="4,4")
    s.text(ox + 1.65 * u, oy - 3.3 * u, "y = x²", 14, c=ORANGE, anchor="end", bold=True)
    s.text(ox + 4.6 * u, oy - 2.4 * u, "y = √x", 14, c=BLEU, anchor="end", bold=True)
    s.text(ox + 4.3 * u, oy - 4.55 * u, "y = x", 13, c=GRIS, anchor="end", bold=True)
    return s


@schema
def m1c_asymptotes():
    s = S(400, 320)
    ox, oy, u = 150, 200, 30
    _repere(s, ox, oy, u, -4, 7, -3, 6)
    f = lambda x: (2 * x + 1) / (x - 1)  # noqa: E731
    s.line(ox + u, oy + 3 * u + 4, ox + u, oy - 6 * u - 4, c=VERT, w=2, dash="7,5")
    s.line(ox - 4 * u, oy - 2 * u, ox + 7 * u, oy - 2 * u, c=BLEU, w=2, dash="7,5")
    _m1c_courbe(s, ox, oy, u, f, -4, 0.98, ORANGE, ymin=-3, ymax=6)
    _m1c_courbe(s, ox, oy, u, f, 1.02, 7, ORANGE, ymin=-3, ymax=6)
    s.text(ox + u + 6, oy + 1.2 * u, "x = 1", 13, c=VERT, anchor="start", bold=True)
    s.text(ox - 3.9 * u, oy - 2 * u - 8, "y = 2", 13, c=BLEU, anchor="start", bold=True)
    s.text(ox + 6.8 * u, oy + 2.4 * u, "y = (2x + 1)/(x − 1)", 13, c=ORANGE, anchor="end", bold=True)
    return s


@schema
def m1c_tangente():
    s = S(360, 300)
    ox, oy, u = 150, 230, 40
    _repere(s, ox, oy, u, -3, 4, -1, 5)
    _m1c_courbe(s, ox, oy, u, lambda x: x * x, -2.2, 2.2, ORANGE, ymax=5)
    _m1c_courbe(s, ox, oy, u, lambda x: 2 * x - 1, -0.1, 3.0, BLEU, w=2.2, ymin=-1, ymax=5)
    s.dot(ox + u, oy - u, "A(1 ; 1)", 34, 8, c=ENCRE, size=13)
    s.text(ox - 2.1 * u, oy - 4.6 * u, "y = x²", 14, c=ORANGE, anchor="start", bold=True)
    s.text(ox + 1.7 * u, oy - 1.4 * u, "T : y = 2x − 1", 14, c=BLEU, anchor="start", bold=True)
    return s


@schema
def m1c_oblique():
    s = S(380, 320)
    ox, oy, u = 180, 160, 32
    _repere(s, ox, oy, u, -5, 5, -4, 4)
    f = lambda x: x + 1 / x  # noqa: E731
    s.line(ox - 4.3 * u, oy + 4.3 * u, ox + 4.3 * u, oy - 4.3 * u, c=BLEU, w=2, dash="7,5")
    _m1c_courbe(s, ox, oy, u, f, 0.2, 5, ORANGE, ymin=-4.3, ymax=4.3)
    _m1c_courbe(s, ox, oy, u, f, -5, -0.2, ORANGE, ymin=-4.3, ymax=4.3)
    s.text(ox + 4.4 * u, oy - 3.4 * u + 4, "y = x", 13, c=BLEU, anchor="start", bold=True)
    s.text(ox + 1.3 * u, oy - 4.1 * u, "y = x + 1/x", 13, c=ORANGE, anchor="start", bold=True)
    s.text(ox - 0.3 * u, oy - 3.4 * u, "asymptote x = 0", 12, c=VERT, anchor="end", bold=True)
    return s


@schema
def m1c_escalier():
    s = S(380, 320)
    ox, oy, u = 50, 280, 52
    _repere(s, ox, oy, u, 0, 6, 0, 5, grid=False)
    s.line(ox, oy, ox + 4.9 * u, oy - 4.9 * u, c=GRIS, w=2, dash="6,5")
    _m1c_courbe(s, ox, oy, u, lambda x: 0.5 * x + 2, 0, 6, ORANGE)
    x = 0.0
    for i in range(4):
        y = 0.5 * x + 2
        s.line(ox + x * u, oy - (x if i else 0) * u, ox + x * u, oy - y * u, c=VERT, w=1.6)
        s.line(ox + x * u, oy - y * u, ox + y * u, oy - y * u, c=VERT, w=1.6)
        s.line(ox + y * u, oy - y * u, ox + y * u, oy, c=GRIS, w=1, dash="3,4")
        x = y
    for i, v in enumerate([0, 2, 3, 3.5]):
        s.text(ox + v * u, oy + 32, f"u{['₀', '₁', '₂', '₃'][i]}", 12, c=VERT, bold=True)
    s.dot(ox + 4 * u, oy - 4 * u, "(4 ; 4)", 30, 16, c=BLEU, size=12)
    s.text(ox + 4.2 * u, oy - 3.0 * u, "y = 0,5x + 2", 13, c=ORANGE, anchor="start", bold=True)
    s.text(ox + 4.9 * u - 10, oy - 4.9 * u + 4, "y = x", 13, c=GRIS, anchor="end", bold=True)
    return s


@schema
def m1c_nuage():
    s = S(380, 300)
    ox, oy, u = 50, 250, 30
    _repere(s, ox, oy, u, 0, 10, 0, 7)
    pts = [(1, 1.5), (2, 2), (3, 3.2), (4, 3.4), (5, 4.1), (6, 4.6), (7, 5.6), (8, 5.9)]
    for x, y in pts:
        s.dot(ox + x * u, oy - y * u, "", c=BLEU)
    xm = sum(p[0] for p in pts) / len(pts)
    ym = sum(p[1] for p in pts) / len(pts)
    cov = sum(p[0] * p[1] for p in pts) / len(pts) - xm * ym
    vx = sum(p[0] ** 2 for p in pts) / len(pts) - xm ** 2
    a = cov / vx
    b = ym - a * xm
    s.line(ox + 0.3 * u, oy - (a * 0.3 + b) * u, ox + 9.5 * u, oy - (a * 9.5 + b) * u, c=ORANGE, w=2.4)
    s.dot(ox + xm * u, oy - ym * u, "G(x̄ ; ȳ)", -42, -12, c=ROUGE, size=13)
    s.text(ox + 9.5 * u, oy - (a * 9.5 + b) * u + 22, "droite de régression", 12, c=ORANGE, anchor="end",
           bold=True)
    return s


@schema
def m1c_barycentre():
    s = S(420, 140)
    xa, xb, y = 50, 370, 70
    s.line(xa, y, xb, y, c=ENCRE, w=2)
    xg = xa + 3 / 4 * (xb - xa)
    s.dot(xa, y, "A (1)", 0, -16, c=BLEU)
    s.dot(xb, y, "B (3)", 0, -16, c=BLEU)
    s.dot(xg, y, "G", 0, -16, c=ORANGE)
    for k in range(1, 4):
        x = xa + k * (xb - xa) / 4
        s.line(x, y - 5, x, y + 5, c=GRIS, w=1.5)
    s.text((xa + xg) / 2, y + 28, "AG = (3/4) AB", 14, c=ORANGE, bold=True)
    s.text(210, y + 58, "GA⃗ + 3 GB⃗ = 0⃗ : G est plus près de B", 13, c=ENCRE)
    return s


@schema
def m1c_angles_associes():
    s = S(380, 330)
    cx, cy, r = 190, 165, 120
    s.line(cx - r - 25, cy, cx + r + 25, cy, c=ENCRE, w=1.5)
    s.line(cx, cy + r + 20, cx, cy - r - 20, c=ENCRE, w=1.5)
    s.circle(cx, cy, r, c=ENCRE, w=2)
    t = math.radians(35)
    pts = [(t, "M (x)", BLEU, 14, -6), (math.pi - t, "(π − x)", VERT, -18, -6),
           (-t, "(−x)", ORANGE, 14, 18), (math.pi + t, "(π + x)", ROUGE, -22, 18)]
    for a, lab, c, dx, dy in pts:
        x, y = cx + r * math.cos(a), cy - r * math.sin(a)
        s.line(cx, cy, x, y, c=c, w=1.6)
        s.dot(x, y, "", c=c)
        s.text(x + dx, y + dy, lab, 13, c=c, anchor="start" if dx > 0 else "end", bold=True)
    s.arc(cx, cy, 34, 0, 35, c=BLEU, w=2)
    s.text(cx + 48, cy - 10, "x", 14, c=BLEU, bold=True, italic=True)
    s.text(cx + r + 8, cy + 18, "1", 12, c=BRUN)
    s.text(cx - 10, cy + 18, "O", 12, c=BRUN)
    return s


@schema
def m1c_angle_oriente():
    s = S(360, 230)
    o = (70, 170)
    a = (300, 170)
    b = (70 + 175 * math.cos(math.radians(55)), 170 - 175 * math.sin(math.radians(55)))
    s.arrow(o[0], o[1], a[0], a[1], c=BLEU, w=2.4)
    s.arrow(o[0], o[1], b[0], b[1], c=VERT, w=2.4)
    s.arc(o[0], o[1], 60, 2, 53, c=ORANGE, w=2.2)
    ax = o[0] + 60 * math.cos(math.radians(53))
    ay = o[1] - 60 * math.sin(math.radians(53))
    s.arrow(ax + 4, ay + 4, ax, ay, c=ORANGE, w=2, head=9)
    s.text(a[0] - 10, a[1] + 22, "u⃗", 16, c=BLEU, bold=True)
    s.text(b[0] + 16, b[1] + 6, "v⃗", 16, c=VERT, bold=True)
    s.text(o[0] + 95, o[1] - 40, "(u⃗ , v⃗) = π/3 + 2kπ", 14, c=ORANGE, anchor="start", bold=True)
    s.text(o[0] + 95, o[1] - 18, "(sens direct)", 12, c=GRIS, anchor="start")
    s.dot(o[0], o[1], "O", -12, 16, c=ENCRE, size=13)
    return s


@schema
def m1c_compo_symetries():
    s = S(400, 300)
    o = (90, 245)
    t1, t2 = 15, 50
    for t, lab, c in [(t1, "(D₁)", BLEU), (t2, "(D₂)", VERT)]:
        x = o[0] + 270 * math.cos(math.radians(t))
        y = o[1] - 270 * math.sin(math.radians(t))
        s.line(o[0] - 40 * math.cos(math.radians(t)), o[1] + 40 * math.sin(math.radians(t)), x, y, c=c, w=2)
        s.text(x - 6, y + (18 if t == t1 else 4), lab, 13, c=c, anchor="end", bold=True)
    s.arc(o[0], o[1], 70, t1, t2, c=ORANGE, w=2)
    s.text(o[0] + 82, o[1] - 42, "θ", 15, c=ORANGE, bold=True)
    s.dot(o[0], o[1], "O", -12, 18, c=ENCRE, size=13)
    s.text(200, 285, "s(D₂) ∘ s(D₁) = rotation de centre O et d'angle 2θ", 13, c=ENCRE, bold=True)
    return s


def _m1c_cube(s, x0, y0, a, d):
    """Cube ABCDEFGH en perspective cavalière ; renvoie le dictionnaire des sommets."""
    A = (x0, y0)
    B = (x0 + a, y0)
    C = (x0 + a + d, y0 - d)
    D = (x0 + d, y0 - d)
    E, F, G, H = [(p[0], p[1] - a) for p in (A, B, C, D)]
    P = dict(A=A, B=B, C=C, D=D, E=E, F=F, G=G, H=H)
    for p, q in ["AB", "BC", "EF", "FG", "GH", "HE", "AE", "BF", "CG"]:
        s.line(*P[p], *P[q], c=ENCRE, w=2)
    for p, q in ["AD", "DC", "DH"]:
        s.line(*P[p], *P[q], c=GRIS, w=1.6, dash="6,5")
    off = dict(A=(-12, 16), B=(10, 16), C=(14, 6), D=(-14, -4), E=(-14, -4), F=(4, -10), G=(14, -4), H=(-6, -10))
    for k, (dx, dy) in off.items():
        s.text(P[k][0] + dx, P[k][1] + dy, k, 15, c=BRUN, bold=True)
    return P


@schema
def m1c_cube_ortho():
    s = S(360, 320)
    x0, y0, a, d = 60, 285, 150, 75
    s.poly([(x0, y0), (x0 + a + d, y0 - d), (x0 + a + d, y0 - d - a), (x0, y0 - a)], c="none", w=0,
           fill="#FDE3CC")
    P = _m1c_cube(s, x0, y0, a, d)
    s.line(*P["A"], *P["C"], c=ORANGE, w=2, dash="6,5")
    s.line(*P["E"], *P["G"], c=ORANGE, w=2)
    s.line(*P["B"], *P["D"], c=BLEU, w=2.6, dash="6,5")
    s.line(*P["A"], *P["G"], c=VERT, w=2, dash="6,5")
    s.text(180, 32, "(BD) ⊥ plan (ACG)", 14, c=BLEU, bold=True)
    return s


@schema
def m1c_repere_espace():
    s = S(380, 320)
    o = (150, 210)
    ux, uy, uz = (-55 * 0.75, 55 * 0.6), (60, 0), (0, -55)
    s.arrow(o[0], o[1], o[0] + 2.6 * ux[0], o[1] + 2.6 * ux[1], c=ENCRE, w=1.6, head=8)
    s.arrow(o[0], o[1], o[0] + 3.6 * uy[0], o[1], c=ENCRE, w=1.6, head=8)
    s.arrow(o[0], o[1], o[0], o[1] + 3.4 * uz[1], c=ENCRE, w=1.6, head=8)
    s.text(o[0] + 2.6 * ux[0] - 6, o[1] + 2.6 * ux[1] + 16, "x", 14, c=BRUN, bold=True)
    s.text(o[0] + 3.6 * uy[0] + 6, o[1] + 18, "y", 14, c=BRUN, bold=True)
    s.text(o[0] - 12, o[1] + 3.4 * uz[1] + 6, "z", 14, c=BRUN, bold=True)
    s.text(o[0] - 12, o[1] - 6, "O", 13, c=BRUN)

    def pt(x, y, z):
        return (o[0] + x * ux[0] + y * uy[0], o[1] + x * ux[1] + z * uz[1])
    M, m = pt(2, 3, 2), pt(2, 3, 0)
    px, py = pt(2, 0, 0), pt(0, 3, 0)
    s.line(*px, *m, c=GRIS, w=1.4, dash="4,4")
    s.line(*py, *m, c=GRIS, w=1.4, dash="4,4")
    s.line(*m, *M, c=GRIS, w=1.4, dash="4,4")
    s.line(*pt(0, 0, 2), *M, c=GRIS, w=1.4, dash="4,4")
    s.dot(*M, "M(2 ; 3 ; 2)", 10, -10, c=ORANGE, size=14)
    s.dot(*m, "", c=GRIS)
    s.text(px[0] - 8, px[1] + 16, "2", 12, c=BRUN)
    s.text(py[0], py[1] + 18, "3", 12, c=BRUN)
    s.text(o[0] - 12, pt(0, 0, 2)[1] + 4, "2", 12, c=BRUN)
    s.arrow(o[0], o[1], o[0] + ux[0], o[1] + ux[1], c=BLEU, w=2.4, head=8)
    s.arrow(o[0], o[1], o[0] + uy[0], o[1], c=BLEU, w=2.4, head=8)
    s.arrow(o[0], o[1], o[0], o[1] + uz[1], c=BLEU, w=2.4, head=8)
    s.text(o[0] + ux[0] + 14, o[1] + ux[1] + 4, "i⃗", 14, c=BLEU, bold=True)
    s.text(o[0] + uy[0] - 6, o[1] + 18, "j⃗", 14, c=BLEU, bold=True)
    s.text(o[0] + 12, o[1] + uz[1] + 8, "k⃗", 14, c=BLEU, bold=True)
    return s


@schema
def m1c_distance_droite():
    s = S(380, 260)
    p1, p2 = (30, 210), (350, 90)
    s.line(*p1, *p2, c=ENCRE, w=2.4)
    s.text(360, 175, "(D) : ax + by + c = 0", 13, c=ENCRE, anchor="end", bold=True)
    M = (130, 60)
    dx, dy = p2[0] - p1[0], p2[1] - p1[1]
    t = ((M[0] - p1[0]) * dx + (M[1] - p1[1]) * dy) / (dx * dx + dy * dy)
    H = (p1[0] + t * dx, p1[1] + t * dy)
    s.line(*M, *H, c=ORANGE, w=2, dash="6,4")
    s.right_angle(H, p2, M, s=12)
    s.dot(*M, "M(x₀ ; y₀)", 0, -12, c=ORANGE, size=14)
    s.dot(*H, "H", 6, 22, c=ENCRE, size=14)
    n = (-dy, dx)
    ln = math.hypot(*n)
    q = (250, p1[1] + (250 - p1[0]) * dy / dx)
    s.arrow(q[0], q[1], q[0] + 55 * n[0] / ln * -1, q[1] + 55 * n[1] / ln * -1, c=BLEU, w=2.4)
    s.text(q[0] - 55 * n[0] / ln + 18, q[1] - 55 * n[1] / ln - 2, "n⃗(a ; b)", 13, c=BLEU, anchor="start",
           bold=True)
    s.text(190, 245, "d(M, D) = MH = |ax₀ + by₀ + c| / √(a² + b²)", 13, c=ORANGE, bold=True)
    return s


@schema
def m1c_pascal():
    s = S(380, 275)
    rows = [[math.comb(n, p) for p in range(n + 1)] for n in range(6)]
    for n, row in enumerate(rows):
        for p, v in enumerate(row):
            x = 210 + (p - n / 2) * 50
            y = 40 + n * 36
            col = ORANGE if (n == 4 and p == 2) else (BLEU if (n == 3 and p in (1, 2)) else ENCRE)
            s.text(x, y, str(v), 16, c=col, bold=(col != ENCRE))
        s.text(22, 40 + n * 36, f"n={n}", 12, c=GRIS, anchor="start")
    s.text(190, 262, "C(3,1) + C(3,2) = 3 + 3 = 6 = C(4,2)", 13, c=ORANGE, bold=True)
    return s


@schema
def m1c_cercle_diametre():
    s = S(340, 280)
    cx, cy, r = 170, 140, 105
    s.circle(cx, cy, r, c=ENCRE, w=2)
    A, B = (cx - r, cy), (cx + r, cy)
    t = math.radians(118)
    M = (cx + r * math.cos(t), cy - r * math.sin(t))
    s.line(*A, *B, c=GRIS, w=1.6)
    s.line(*M, *A, c=BLEU, w=2)
    s.line(*M, *B, c=BLEU, w=2)
    s.right_angle(M, A, B, s=13, c=ORANGE)
    s.dot(*A, "A", -12, 6, c=ENCRE)
    s.dot(*B, "B", 12, 6, c=ENCRE)
    s.dot(*M, "M", -6, -10, c=ENCRE)
    s.dot(cx, cy, "", c=GRIS)
    s.text(170, 272, "(MA⃗ , MB⃗) = π/2 + kπ", 14, c=ORANGE, bold=True)
    return s
