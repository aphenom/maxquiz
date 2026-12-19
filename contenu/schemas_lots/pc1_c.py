# Schémas de Physique de Première C et D (préfixe p1c_)


@schema
def p1c_travail_force():
    s = S(460, 230)
    s.line(20, 160, 440, 160, c=BRUN, w=2)
    for x in range(30, 440, 20):
        s.line(x, 160, x - 10, 172, c=GRIS, w=1)
    s.rect(70, 110, 70, 50, c=ENCRE, sw=2, fill="#F3E2C0")
    s.rect(300, 110, 70, 50, c=GRIS, sw=1.5, fill="none", r=0)
    s.text(105, 190, "A", 15, bold=True)
    s.text(335, 190, "B", 15, bold=True)
    cx, cy = 105, 135
    a = math.radians(35)
    tx, ty = cx + 130 * math.cos(a), cy - 130 * math.sin(a)
    s.line(cx, cy, cx + 150, cy, c=GRIS, w=1.2, dash="5,4")
    s.arrow(cx, cy, tx, ty, c=ORANGE, w=3, head=12)
    s.text(tx + 12, ty - 4, "F", 17, c=ORANGE, bold=True, italic=True)
    s.angle_at((cx, cy), (cx + 100, cy), (tx, ty), r=40, c=ORANGE, label="α")
    s.arrow(105, 208, 335, 208, c=BLEU, w=2.5, head=10)
    s.text(220, 225, "déplacement AB", 13, c=BLEU, bold=True)
    s.text(230, 30, "W = F × AB × cos α", 15, c=ENCRE, bold=True)
    return s


@schema
def p1c_plan_incline():
    s = S(480, 300)
    x0, y0, L = 40, 260, 400
    a = math.radians(30)
    ux, uy = math.cos(a), -math.sin(a)
    nx, ny = -math.sin(a), -math.cos(a)
    top = (x0 + L * ux, y0 + L * uy)
    s.poly([(x0, y0), (x0 + L * ux, y0), top], c=ENCRE, w=2, fill="#EFE7D6")
    s.angle_at((x0, y0), (x0 + 100, y0), top, r=48, c=ORANGE, label="α")

    def bloc(d, col, fill):
        bx, by = x0 + d * ux, y0 + d * uy
        pts = [(bx - 22 * ux, by - 22 * uy), (bx + 22 * ux, by + 22 * uy),
               (bx + 22 * ux + 44 * nx, by + 22 * uy + 44 * ny), (bx - 22 * ux + 44 * nx, by - 22 * uy + 44 * ny)]
        s.poly(pts, c=col, w=2, fill=fill)
        return bx, by

    ax, ay = bloc(160, ENCRE, "#F3E2C0")
    bx, by = bloc(320, GRIS, "none")
    s.text(ax + 18, ay + 22, "A", 15, bold=True)
    s.text(bx + 18, by + 22, "B", 15, bold=True)
    gx, gy = ax + 22 * nx, ay + 22 * ny
    s.arrow(gx, gy, gx, gy + 80, c=ROUGE, w=2.5, head=10)
    s.text(gx + 8, gy + 78, "P", 16, c=ROUGE, bold=True, italic=True, anchor="start")
    s.arrow(gx, gy, gx + 62 * nx, gy + 62 * ny, c=VERT, w=2.5, head=10)
    s.text(gx + 62 * nx - 8, gy + 62 * ny - 4, "R", 16, c=VERT, bold=True, italic=True, anchor="end")
    s.line(ax, ay, 460, ay, c=GRIS, w=1, dash="4,4")
    s.line(bx, by, 460, by, c=GRIS, w=1, dash="4,4")
    s.arrow(455, ay, 455, by + 3, c=BLEU, w=1.8, head=7)
    s.text(462, (ay + by) / 2 + 5, "h", 16, c=BLEU, bold=True, italic=True, anchor="start")
    s.text(240, 292, "h = AB × sin α   ;   montée de A vers B : W(P) = − m g h", 13, c=ENCRE, bold=True)
    return s


@schema
def p1c_pendule():
    s = S(400, 310)
    ox, oy, l = 170, 30, 210
    th = math.radians(40)
    ax, ay = ox + l * math.sin(th), oy + l * math.cos(th)
    bx, by = ox, oy + l
    s.line(110, oy, 230, oy, c=BRUN, w=3)
    for x in range(115, 230, 12):
        s.line(x, oy, x + 8, oy - 10, c=GRIS, w=1)
    s.line(ox, oy, bx, by + 20, c=GRIS, w=1.2, dash="5,4")
    s.path(f"M{ox - l * math.sin(th):.1f},{ay:.1f} A{l},{l} 0 0,0 {ax:.1f},{ay:.1f}", c=GRIS, w=1.2,
           fill="none", dash="4,4")
    s.line(ox, oy, ax, ay, c=ENCRE, w=2)
    s.circle(ax, ay, 11, c=ENCRE, w=2, fill="#D7263D")
    s.circle(bx, by, 11, c=GRIS, w=1.5, fill="none")
    s.text(ox - 12, oy + 18, "O", 15, bold=True)
    s.text(ax + 20, ay + 5, "A", 15, bold=True, anchor="start")
    s.text(bx - 18, by + 22, "B", 15, bold=True)
    s.angle_at((ox, oy), (ox, oy + 100), (ax, ay), r=55, c=ORANGE, label="θ")
    s.text((ox + ax) / 2 + 14, (oy + ay) / 2 - 2, "ℓ", 17, c=ENCRE, italic=True, bold=True)
    s.line(ax, ay, 360, ay, c=GRIS, w=1, dash="4,4")
    s.line(bx, by, 360, by, c=GRIS, w=1, dash="4,4")
    s.arrow(350, by, 350, ay + 2, c=BLEU, w=1.8, head=7)
    s.text(356, (ay + by) / 2 + 5, "h", 15, c=BLEU, bold=True, italic=True, anchor="start")
    s.text(200, 300, "h = ℓ (1 − cos θ)", 14, c=BLEU, bold=True)
    return s


@schema
def p1c_calorimetre():
    s = S(440, 320)
    s.rect(90, 80, 200, 210, c=ENCRE, sw=2, fill="#E4DCCB", r=8)
    s.rect(120, 110, 140, 160, c=ENCRE, sw=2, fill="#FFFFFF", r=4)
    s.rect(122, 150, 136, 118, c=BLEU, sw=0, fill="#BFD8F2")
    s.line(122, 150, 258, 150, c=BLEU, w=1.5)
    s.rect(80, 64, 220, 18, c=ENCRE, sw=2, fill="#C9B79C", r=3)
    s.rect(156, 20, 10, 230, c=ENCRE, sw=1.5, fill="#FFFFFF", r=5)
    s.circle(161, 250, 9, c=ENCRE, w=1.5, fill="#D7263D")
    s.rect(158, 150, 6, 100, c=ROUGE, sw=0, fill="#D7263D")
    s.line(222, 30, 222, 240, c=ENCRE, w=2.5)
    s.line(206, 240, 238, 240, c=ENCRE, w=3)
    s.line(214, 30, 230, 30, c=ENCRE, w=3)
    s.line(166, 40, 330, 40, c=GRIS, w=1)
    s.text(334, 44, "thermomètre", 13, anchor="start")
    s.line(226, 60, 330, 72, c=GRIS, w=1)
    s.text(334, 76, "agitateur", 13, anchor="start")
    s.line(258, 120, 330, 118, c=GRIS, w=1)
    s.text(334, 116, "vase", 13, anchor="start")
    s.text(334, 132, "calorimétrique", 13, anchor="start")
    s.line(240, 200, 330, 190, c=GRIS, w=1)
    s.text(334, 194, "eau", 13, anchor="start", c=BLEU, bold=True)
    s.line(288, 260, 330, 250, c=GRIS, w=1)
    s.text(334, 248, "enceinte", 13, anchor="start")
    s.text(334, 264, "isolante", 13, anchor="start")
    s.line(90, 72, 40, 72, c=GRIS, w=1)
    s.text(40, 62, "couvercle", 13, anchor="start")
    s.text(190, 312, "Système isolé : Σ Q = 0", 14, bold=True)
    return s


@schema
def p1c_champ_charges():
    s = S(480, 270)
    for cx, signe in ((120, 1), (360, -1)):
        cy = 120
        for k in range(8):
            t = math.radians(k * 45 + 22.5)
            x1, y1 = cx + 24 * math.cos(t), cy - 24 * math.sin(t)
            x2, y2 = cx + 95 * math.cos(t), cy - 95 * math.sin(t)
            s.line(x1, y1, x2, y2, c=BLEU, w=1.6)
            mx, my = cx + 62 * math.cos(t), cy - 62 * math.sin(t)
            d = 9 * signe
            s.arrow(mx - d * math.cos(t), my + d * math.sin(t), mx + d * math.cos(t), my - d * math.sin(t),
                    c=BLEU, w=1.6, head=9)
        col = "#D7263D" if signe > 0 else "#3A6FC0"
        s.circle(cx, cy, 17, c=ENCRE, w=2, fill=col)
        s.text(cx, cy + 6, "+" if signe > 0 else "−", 20, c="#FFFFFF", bold=True)
    s.text(120, 245, "Q > 0 : lignes dirigées", 13, bold=True)
    s.text(120, 262, "vers l'extérieur", 13, bold=True)
    s.text(360, 245, "Q < 0 : lignes dirigées", 13, bold=True)
    s.text(360, 262, "vers la charge", 13, bold=True)
    return s


@schema
def p1c_condensateur_plan():
    s = S(440, 290)
    xa, xb = 110, 330
    s.rect(xa - 8, 50, 8, 170, c=ENCRE, sw=1.5, fill="#D7263D")
    s.rect(xb, 50, 8, 170, c=ENCRE, sw=1.5, fill="#3A6FC0")
    for y in range(62, 220, 22):
        s.text(xa - 18, y + 5, "+", 15, c=ROUGE, bold=True)
        s.text(xb + 20, y + 5, "−", 15, c=BLEU, bold=True)
    for y in (75, 105, 135, 165, 195):
        s.arrow(xa + 6, y, xb - 6, y, c=ORANGE, w=2, head=10)
    s.text(220, 40, "E (uniforme)", 15, c=ORANGE, bold=True)
    s.text(xa - 4, 30, "A (VA)", 14, bold=True)
    s.text(xb + 4, 30, "B (VB)", 14, bold=True)
    s.line(xa, 228, xa, 250, c=GRIS, w=1)
    s.line(xb, 228, xb, 250, c=GRIS, w=1)
    s.arrow(xa + 2, 244, xb - 2, 244, c=ENCRE, w=1.5, head=7)
    s.arrow(xb - 2, 244, xa + 2, 244, c=ENCRE, w=1.5, head=7)
    s.text(220, 238, "d", 15, italic=True, bold=True)
    s.text(220, 278, "E = U / d   avec   U = VA − VB > 0", 14, bold=True)
    return s


@schema
def p1c_circuit_moteur():
    s = S(460, 290)
    L, R, T, B = 70, 390, 50, 230
    s.line(L, T, R, T)
    s.line(R, T, R, B)
    s.line(R, B, L, B)
    s.line(L, B, L, T)
    s.circle(L, 140, 26, c=ENCRE, w=2, fill="#FFFFFF")
    s.text(L, 147, "G", 18, bold=True)
    s.text(L + 32, 146, "(E, r)", 13, anchor="start", bold=True)
    s.text(L + 6, 104, "P", 12, c=ROUGE, bold=True, anchor="start")
    s.text(L + 6, 186, "N", 12, c=BLEU, bold=True, anchor="start")
    s.circle(230, T, 24, c=ENCRE, w=2, fill="#FFFFFF")
    s.text(230, T + 7, "M", 18, bold=True)
    s.text(230, T + 44, "moteur (E′, r′)", 13, bold=True)
    s.rect(R - 13, 105, 26, 70, c=ENCRE, sw=2, fill="#FFFFFF")
    s.text(R + 22, 145, "R", 16, bold=True, anchor="start")
    s.arrow(250, B, 190, B, c=ORANGE, w=2.5, head=11)
    s.text(220, B + 22, "I", 16, c=ORANGE, bold=True, italic=True)
    s.arrow(L, 95, L, 70, c=ORANGE, w=2.5, head=10)
    s.text(230, 282, "Pouillet : I = (E − E′) / (r + r′ + R)", 14, bold=True)
    return s


@schema
def p1c_associations_condensateurs():
    s = S(480, 240)

    def cond(x, y, nom):
        s.line(x - 5, y - 18, x - 5, y + 18, w=3)
        s.line(x + 5, y - 18, x + 5, y + 18, w=3)
        s.text(x, y - 26, nom, 14, bold=True)

    y = 100
    s.line(20, y, 75, y)
    cond(80, y, "C1")
    s.line(85, y, 155, y)
    cond(160, y, "C2")
    s.line(165, y, 215, y)
    s.text(118, 180, "En série :", 14, bold=True)
    s.text(118, 202, "1/C = 1/C1 + 1/C2", 14, c=BLEU, bold=True)
    s.line(250, 200 - 40 - 60, 290, 100)
    s.line(290, 60, 290, 140)
    s.line(290, 60, 355, 60)
    s.line(365, 60, 420, 60)
    cond(360, 60, "C1")
    s.line(290, 140, 355, 140)
    s.line(365, 140, 420, 140)
    s.text(360, 172, "C2", 14, bold=True)
    s.line(355, 122, 355, 158, w=3)
    s.line(365, 122, 365, 158, w=3)
    s.line(420, 60, 420, 140)
    s.line(420, 100, 460, 100)
    s.text(365, 202, "En parallèle : C = C1 + C2", 14, c=BLEU, bold=True)
    s.line(240, 30, 240, 220, c=GRIS, w=1, dash="4,4")
    return s


def _p1c_aop(s, x, yh, yb, haut="−", bas="+"):
    """Triangle d'AOP : entrées en (x, yh) et (x, yb), sortie renvoyée."""
    xs, ym = x + 80, (yh + yb) / 2
    s.poly([(x, yh - 25), (x, yb + 25), (xs, ym)], c=ENCRE, w=2, fill="#FFFFFF")
    s.text(x + 12, yh + 6, haut, 17, bold=True, c=BLEU if haut == "−" else ROUGE)
    s.text(x + 12, yb + 6, bas, 17, bold=True, c=BLEU if bas == "−" else ROUGE)
    s.text(x + 42, ym + 5, "▷∞", 12, c=GRIS)
    return xs, ym


def _p1c_res_h(s, x1, x2, y, nom, dy=-14):
    s.rect(x1, y - 9, x2 - x1, 18, c=ENCRE, sw=2, fill="#FFFFFF")
    s.text((x1 + x2) / 2, y + dy if dy < 0 else y + dy + 4, nom, 14, bold=True)


def _p1c_masse(s, x, y):
    s.line(x - 14, y, x + 14, y, w=2.5)
    s.line(x - 9, y + 5, x + 9, y + 5, w=2)
    s.line(x - 4, y + 10, x + 4, y + 10, w=1.5)


@schema
def p1c_aop_inverseur():
    s = S(460, 280)
    G = 230
    xs, ym = _p1c_aop(s, 220, 115, 165)
    s.line(30, G, 420, G, c=GRIS, w=1.5)
    _p1c_masse(s, 230, G)
    s.line(40, 115, 80, 115)
    s.circle(40, 115, 4, fill="#FFFFFF")
    _p1c_res_h(s, 80, 140, 115, "R1")
    s.line(140, 115, 220, 115)
    s.circle(180, 115, 3.5, fill=ENCRE)
    s.text(176, 135, "N", 12, c=GRIS, anchor="end")
    s.line(180, 115, 180, 50)
    s.line(180, 50, 250, 50)
    _p1c_res_h(s, 250, 310, 50, "R2")
    s.line(310, 50, 360, 50)
    s.line(360, 50, 360, ym)
    s.line(xs, ym, 410, ym)
    s.circle(410, ym, 4, fill="#FFFFFF")
    s.circle(360, ym, 3.5, fill=ENCRE)
    s.line(220, 165, 195, 165)
    s.line(195, 165, 195, G)
    s.arrow(40, G - 4, 40, 124, c=ORANGE, w=2, head=9)
    s.text(48, 185, "ve", 15, c=ORANGE, bold=True, anchor="start")
    s.arrow(410, G - 4, 410, ym + 9, c=ORANGE, w=2, head=9)
    s.text(402, 195, "vs", 15, c=ORANGE, bold=True, anchor="end")
    s.text(230, 268, "vs = − (R2 / R1) × ve", 15, bold=True)
    return s


@schema
def p1c_aop_non_inverseur():
    s = S(460, 300)
    G = 250
    xs, ym = _p1c_aop(s, 220, 115, 165, haut="+", bas="−")
    s.line(30, G, 420, G, c=GRIS, w=1.5)
    _p1c_masse(s, 300, G)
    s.line(40, 115, 220, 115)
    s.circle(40, 115, 4, fill="#FFFFFF")
    s.line(220, 165, 170, 165)
    s.circle(195, 165, 3.5, fill=ENCRE)
    s.line(170, 165, 170, 180)
    s.rect(161, 180, 18, 50, c=ENCRE, sw=2, fill="#FFFFFF")
    s.text(155, 210, "R1", 14, bold=True, anchor="end")
    s.line(170, 230, 170, G)
    s.line(195, 165, 195, 210)
    s.line(195, 210, 250, 210)
    _p1c_res_h(s, 250, 310, 210, "R2")
    s.line(310, 210, 360, 210)
    s.line(360, 210, 360, ym)
    s.circle(360, ym, 3.5, fill=ENCRE)
    s.line(xs, ym, 410, ym)
    s.circle(410, ym, 4, fill="#FFFFFF")
    s.arrow(40, G - 4, 40, 124, c=ORANGE, w=2, head=9)
    s.text(48, 190, "ve", 15, c=ORANGE, bold=True, anchor="start")
    s.arrow(410, G - 4, 410, ym + 9, c=ORANGE, w=2, head=9)
    s.text(402, 195, "vs", 15, c=ORANGE, bold=True, anchor="end")
    s.text(230, 288, "vs = (1 + R2 / R1) × ve", 15, bold=True)
    return s


@schema
def p1c_aop_sommateur():
    s = S(460, 280)
    G = 230
    xs, ym = _p1c_aop(s, 230, 125, 175)
    s.line(30, G, 420, G, c=GRIS, w=1.5)
    _p1c_masse(s, 240, G)
    for y, r, v in ((95, "R1", "v1"), (155, "R2", "v2")):
        s.circle(40, y, 4, fill="#FFFFFF")
        s.text(32, y + 5, v, 15, c=ORANGE, bold=True, anchor="end")
        s.line(44, y, 80, y)
        _p1c_res_h(s, 80, 140, y, r)
        s.line(140, y, 180, y)
    s.line(180, 95, 180, 155)
    s.line(180, 125, 230, 125)
    s.circle(180, 125, 3.5, fill=ENCRE)
    s.line(180, 95, 180, 50)
    s.line(180, 50, 260, 50)
    _p1c_res_h(s, 260, 320, 50, "R")
    s.line(320, 50, 370, 50)
    s.line(370, 50, 370, ym)
    s.circle(370, ym, 3.5, fill=ENCRE)
    s.line(xs, ym, 410, ym)
    s.circle(410, ym, 4, fill="#FFFFFF")
    s.text(418, ym + 5, "vs", 15, c=ORANGE, bold=True, anchor="start")
    s.line(230, 175, 205, 175)
    s.line(205, 175, 205, G)
    s.text(230, 258, "vs = − R (v1 / R1 + v2 / R2)", 15, bold=True)
    s.text(230, 276, "tensions repérées par rapport à la masse", 12, c=GRIS)
    return s
