# Schémas de physique de 2nde C (préfixe pc2c_)


def _pc2c_resistor(s, x, y, vertical=False, lw=46, lh=16):
    """Symbole normalisé du résistor (rectangle blanc) centré en (x, y)."""
    if vertical:
        s.rect(x - lh / 2, y - lw / 2, lh, lw, sw=2, fill="#FFFFFF")
    else:
        s.rect(x - lw / 2, y - lh / 2, lw, lh, sw=2, fill="#FFFFFF")


@schema
def pc2c_chronophotographie():
    s = S(460, 230)
    s.text(20, 34, "Enregistrement 1", 13, c=BLEU, bold=True, anchor="start")
    y1 = 70
    s.line(30, y1, 430, y1, c=GRIS, w=1, dash="3,4")
    for k in range(8):
        x = 45 + 52 * k
        s.dot(x, y1, f"M{k}", dy=-12, c=BLEU, size=12)
    s.text(20, 124, "Enregistrement 2", 13, c=ORANGE, bold=True, anchor="start")
    y2 = 160
    s.line(30, y2, 430, y2, c=GRIS, w=1, dash="3,4")
    for k in range(8):
        x = 45 + 10 * k + 5.5 * k * k
        s.dot(x, y2, "", c=ORANGE)
    s.text(45, y2 - 12, "M0", 12, c=ORANGE, bold=True)
    s.text(45 + 70 + 5.5 * 49, y2 - 12, "M7", 12, c=ORANGE, bold=True)
    s.text(230, 212, "Positions notées à intervalles de temps égaux τ", 13, c=ENCRE)
    return s


@schema
def pc2c_vecteur_vitesse():
    s = S(420, 260)
    cx, cy, R = 210, 260, 200
    pts = [(cx + R * math.cos(math.radians(a)), cy - R * math.sin(math.radians(a))) for a in range(165, 14, -3)]
    s.poly(pts, c=GRIS, w=1.5, closed=False, dash="5,4")
    M = {}
    for k, a in enumerate([150, 120, 90, 60, 30]):
        M[k] = (cx + R * math.cos(math.radians(a)), cy - R * math.sin(math.radians(a)))
    s.line(M[1][0], M[1][1], M[3][0], M[3][1], c=VERT, w=1.5, dash="6,4")
    for k, (x, y) in M.items():
        s.dot(x, y, f"M{k}", dy=22, c=ENCRE, size=13)
    s.arrow(M[2][0], M[2][1], M[2][0] + 85, M[2][1], c=ORANGE, w=3)
    s.text(M[2][0] + 45, M[2][1] - 12, "v2", 15, c=ORANGE, bold=True)
    s.text(210, 186, "v2 = M1M3 / 2τ", 15, c=VERT, bold=True)
    s.text(210, 210, "Le vecteur vitesse en M2 est tangent", 12, c=BRUN)
    s.text(210, 226, "à la trajectoire et a le sens du mouvement", 12, c=BRUN)
    return s


@schema
def pc2c_vecteur_force():
    s = S(440, 240)
    A = (90, 170)
    B = (290, 70)
    # droite d'action
    s.line(40, 195, 380, 25, c=GRIS, w=1.5, dash="6,5")
    s.arrow(A[0], A[1], B[0], B[1], c=ORANGE, w=3.5, head=14)
    s.dot(A[0], A[1], "A", dx=-4, dy=24)
    s.text(200, 106, "F", 18, c=ORANGE, bold=True)
    s.text(250, 44, "droite d'action", 12, c=GRIS, italic=True)
    s.text(235, 160, "• point d'application : A", 12, c=ENCRE, anchor="start")
    s.text(235, 178, "• droite d'action : pointillés", 12, c=ENCRE, anchor="start")
    s.text(235, 196, "• sens : celui de la flèche", 12, c=ENCRE, anchor="start")
    s.text(235, 214, "• intensité : longueur (échelle)", 12, c=ENCRE, anchor="start")
    return s


@schema
def pc2c_equilibre_deux_forces():
    s = S(440, 270)
    # support
    s.rect(30, 22, 380, 12, c=BRUN, sw=0, fill=BRUN)
    # --- fil
    x = 120
    s.line(x, 34, x, 130, c=ENCRE, w=2)
    s.rect(x - 30, 130, 60, 50, sw=2, fill="#F7F1E6")
    s.dot(x, 130, "A", dx=-14, dy=-6, size=13)
    s.dot(x, 155, "G", dx=14, dy=4, size=13)
    s.arrow(x, 130, x, 60, c=BLEU, w=3)
    s.text(x + 14, 78, "T", 16, c=BLEU, bold=True)
    s.arrow(x, 155, x, 225, c=ORANGE, w=3)
    s.text(x + 14, 220, "P", 16, c=ORANGE, bold=True)
    s.text(x, 256, "Solide suspendu à un fil", 12, c=BRUN, bold=True)
    # --- ressort
    x = 320
    pts = [(x, 34), (x, 44)]
    for k in range(8):
        pts.append((x + (12 if k % 2 == 0 else -12), 50 + k * 9))
    pts += [(x, 122), (x, 132)]
    s.poly(pts, c=ENCRE, w=2, closed=False)
    s.circle(x, 160, 28, w=2, fill="#F7F1E6")
    s.dot(x, 132, "A", dx=-16, dy=-6, size=13)
    s.dot(x, 160, "G", dx=14, dy=4, size=13)
    s.arrow(x, 132, x, 64, c=BLEU, w=3)
    s.text(x + 18, 86, "T", 16, c=BLEU, bold=True)
    s.arrow(x, 160, x, 228, c=ORANGE, w=3)
    s.text(x + 14, 222, "P", 16, c=ORANGE, bold=True)
    s.text(x, 256, "Solide suspendu à un ressort", 12, c=BRUN, bold=True)
    return s


@schema
def pc2c_equilibre_trois_forces():
    s = S(440, 270)
    a = math.radians(30)
    x0, y0 = 40, 240
    top = (400, y0 - 360 * math.tan(a))
    s.poly([(x0, y0), (400, y0), top], c=ENCRE, w=2, fill="#F7F1E6")
    u = (math.cos(a), -math.sin(a))          # vers le haut de la pente
    n = (-math.sin(a), -math.cos(a))         # normale sortante
    r = 30
    sC = 200
    C = (x0 + sC * u[0], y0 + sC * u[1])
    O = (C[0] + r * n[0], C[1] + r * n[1])
    A = (O[0] + r * u[0], O[1] + r * u[1])
    peg = (O[0] + 170 * u[0], O[1] + 170 * u[1])
    s.line(A[0], A[1], peg[0], peg[1], c=ENCRE, w=2)
    s.rect(peg[0] - 4, peg[1] - 16, 8, 32, c=BRUN, sw=0, fill=BRUN)
    s.circle(O[0], O[1], r, w=2, fill="#FFFFFF")
    s.dot(O[0], O[1], "", size=12)
    # forces
    s.arrow(O[0], O[1], O[0], O[1] + 85, c=ORANGE, w=3)
    s.text(O[0] - 14, O[1] + 80, "P", 16, c=ORANGE, bold=True)
    s.arrow(C[0], C[1], C[0] + 80 * n[0], C[1] + 80 * n[1], c=VERT, w=3)
    s.text(C[0] + 80 * n[0] - 14, C[1] + 80 * n[1] + 4, "R", 16, c=VERT, bold=True)
    s.arrow(A[0], A[1], A[0] + 70 * u[0], A[1] + 70 * u[1], c=BLEU, w=3)
    s.text(A[0] + 50 * u[0] + 4, A[1] + 50 * u[1] + 22, "T", 16, c=BLEU, bold=True)
    s.angle_at((x0, y0), (400, y0), top, r=40, c=ENCRE, label="α", lsize=14)
    s.text(220, 262, "Les trois droites d'action se coupent au centre", 12, c=BRUN)
    return s


@schema
def pc2c_moment_force():
    s = S(440, 300)
    O = (90, 140)
    A = (320, 140)
    s.rect(70, 132, 320, 16, sw=2, fill="#F7F1E6", r=4)
    s.circle(O[0], O[1], 8, w=2, fill="#FFFFFF")
    s.dot(O[0], O[1], "", size=10)
    s.text(O[0] - 4, O[1] - 18, "O (axe Δ)", 12, bold=True, anchor="end")
    f = (0.5, -math.sqrt(3) / 2)
    lam = -((A[0] - O[0]) * f[0] + (A[1] - O[1]) * f[1])
    H = (A[0] + lam * f[0], A[1] + lam * f[1])
    s.line(H[0] - 20 * f[0], H[1] - 20 * f[1], A[0] + 130 * f[0], A[1] + 130 * f[1], c=GRIS, w=1.5, dash="6,5")
    s.arrow(A[0], A[1], A[0] + 95 * f[0], A[1] + 95 * f[1], c=ORANGE, w=3.5, head=13)
    s.text(A[0] + 95 * f[0] + 16, A[1] + 95 * f[1] + 10, "F", 17, c=ORANGE, bold=True)
    s.dot(A[0], A[1], "A", dx=14, dy=22, size=13)
    s.line(O[0], O[1], H[0], H[1], c=BLEU, w=2, dash="5,4")
    s.right_angle(H, O, A, s=11, c=BLEU)
    s.dot(H[0], H[1], "H", dx=14, dy=10, c=BLEU, size=13)
    s.text((O[0] + H[0]) / 2 - 14, (O[1] + H[1]) / 2 + 6, "d", 16, c=BLEU, bold=True, anchor="end")
    s.text(150, 268, "M(F) = F × d", 16, c=VERT, bold=True)
    s.text(150, 288, "d = OH (bras de levier)", 12, c=BRUN)
    return s


@schema
def pc2c_circuit_mesures():
    s = S(420, 290)
    L, R, T, B = 60, 340, 100, 220
    s.line(L, T, R, T)
    s.line(R, T, R, B)
    s.line(R, B, L, B)
    s.line(L, B, L, T)
    s.rect(L - 18, 150, 36, 20, c="#FFFFFF", sw=0, fill="#FFFFFF")
    _pile(s, L, 160, vertical=True)
    s.text(L - 24, 166, "G", 14, bold=True, anchor="end")
    _pc2c_resistor(s, 200, T)
    s.text(200, T + 30, "R1", 13, bold=True)
    _pc2c_resistor(s, R, 160, vertical=True)
    s.text(R + 16, 165, "R2", 13, bold=True, anchor="start")
    s.rect(184, B - 16, 32, 32, c="#FFFFFF", sw=0, fill="#FFFFFF")
    _appareil(s, 200, B, "A")
    # voltmètre aux bornes de R1
    s.line(150, T, 150, 50, c=VERT)
    s.line(150, 50, 250, 50, c=VERT)
    s.line(250, 50, 250, T, c=VERT)
    s.dot(150, T, "", c=VERT)
    s.dot(250, T, "", c=VERT)
    s.rect(184, 34, 32, 32, c="#FFFFFF", sw=0, fill="#FFFFFF")
    _appareil(s, 200, 50, "V", c=VERT)
    s.arrow(L, 130, L, 112, c=ORANGE, w=2.5)
    s.text(L + 10, 126, "I", 15, c=ORANGE, bold=True, anchor="start")
    s.arrow(90, T, 120, T, c=ORANGE, w=2.5)
    s.text(105, T - 10, "I", 15, c=ORANGE, bold=True)
    s.text(210, 256, "Ampèremètre en série, voltmètre en dérivation", 12, c=BRUN, bold=True)
    s.text(210, 274, "(ici le voltmètre mesure la tension aux bornes de R1)", 11, c=BRUN)
    return s


@schema
def pc2c_loi_noeuds():
    s = S(400, 240)
    N = (190, 120)
    P1, P2, P3 = (40, 120), (350, 40), (350, 200)
    for P in (P1, P2, P3):
        s.line(N[0], N[1], P[0], P[1], w=2)
    s.dot(N[0], N[1], "N", dx=0, dy=-14)
    s.arrow(80, 120, 130, 120, c=ORANGE, w=3)
    s.text(105, 108, "I", 16, c=ORANGE, bold=True)
    m2 = (N[0] + 0.45 * (P2[0] - N[0]), N[1] + 0.45 * (P2[1] - N[1]))
    s.arrow(m2[0] - 22, m2[1] + 11.4, m2[0] + 22, m2[1] - 11.4, c=BLEU, w=3)
    s.text(m2[0] + 6, m2[1] - 22, "I1", 16, c=BLEU, bold=True)
    m3 = (N[0] + 0.45 * (P3[0] - N[0]), N[1] + 0.45 * (P3[1] - N[1]))
    s.arrow(m3[0] - 22, m3[1] - 11.4, m3[0] + 22, m3[1] + 11.4, c=VERT, w=3)
    s.text(m3[0] + 6, m3[1] + 32, "I2", 16, c=VERT, bold=True)
    s.text(200, 226, "Au nœud N : I = I1 + I2", 15, c=ENCRE, bold=True)
    return s


@schema
def pc2c_caracteristique_generateur():
    s = S(420, 300)
    ox, oy, kx, ky = 60, 250, 45, 30
    s.arrow(ox, oy, ox + 7.4 * kx, oy, w=1.8)
    s.arrow(ox, oy, ox, oy - 7.4 * ky, w=1.8)
    for i in range(1, 7):
        s.line(ox + i * kx, oy - 4, ox + i * kx, oy + 4)
        s.text(ox + i * kx, oy + 18, str(i), 11, c=BRUN)
        s.line(ox - 4, oy - i * ky, ox + 4, oy - i * ky)
        s.text(ox - 10, oy - i * ky + 4, str(i), 11, c=BRUN, anchor="end")
    s.text(ox - 10, oy + 18, "0", 11, c=BRUN, anchor="end")
    s.text(ox + 7.4 * kx, oy + 32, "I (A)", 12, anchor="end", bold=True)
    s.text(ox + 10, oy - 7.2 * ky, "U (V)", 12, anchor="start", bold=True)
    # générateur : U = 6 - I
    s.line(ox, oy - 6 * ky, ox + 6 * kx, oy, c=ORANGE, w=3)
    # résistor : U = 2 I
    s.line(ox, oy, ox + 3 * kx, oy - 6 * ky, c=BLEU, w=3)
    Px, Py = ox + 2 * kx, oy - 4 * ky
    s.line(Px, Py, Px, oy, c=GRIS, w=1.2, dash="4,4")
    s.line(Px, Py, ox, Py, c=GRIS, w=1.2, dash="4,4")
    s.dot(Px, Py, "P", dx=16, dy=0, c=ENCRE)
    s.text(ox + 4.2 * kx, oy - 3.2 * ky, "générateur", 12, c=ORANGE, bold=True, anchor="start")
    s.text(ox + 3.2 * kx, oy - 6.3 * ky, "résistor", 12, c=BLEU, bold=True, anchor="start")
    return s
