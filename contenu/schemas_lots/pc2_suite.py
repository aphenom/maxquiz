# Schémas complémentaires de Physique-Chimie de Seconde (préfixe pc2s_)

_PC2S_PH = ["#D7263D", "#E8442E", "#F0682A", "#F58E2A", "#F5B12E", "#F2D23A", "#C9D84A", "#7CC05A",
            "#3FA79A", "#3A8FC0", "#3B6FC0", "#4B55B4", "#5E44A8", "#6E3699", "#5A2A80"]


@schema
def pc2s_echelle_ph():
    s = S(480, 250)
    x0, y0, u, h = 22, 100, 29, 34
    for k in range(15):
        s.rect(x0 + k * u - u / 2 + 15, y0, u, h, c="#FFFFFF", sw=1, fill=_PC2S_PH[k])
        s.text(x0 + k * u + 15, y0 + 23, str(k), 13, c="#FFFFFF" if k not in (5, 6) else ENCRE, bold=True)
    xc = lambda p: x0 + 15 + p * u
    # zones
    s.text(xc(3), 40, "ACIDE", 15, c=ROUGE, bold=True)
    s.text(xc(7), 40, "NEUTRE", 15, c=VERT, bold=True)
    s.text(xc(11), 40, "BASIQUE", 15, c=BLEU, bold=True)
    s.arrow(xc(6), 62, xc(0), 62, c=ROUGE, w=2)
    s.text(xc(3), 82, "de plus en plus acide", 11, c=ROUGE, italic=True)
    s.arrow(xc(8), 62, xc(14), 62, c=BLEU, w=2)
    s.text(xc(11), 82, "de plus en plus basique", 11, c=BLEU, italic=True)
    s.line(xc(7), 48, xc(7), y0, c=VERT, w=1.5, dash="3,3")
    # exemples
    ex = [(2, "jus de citron", 160), (3, "vinaigre", 196), (7, "eau pure", 160),
          (10, "eau savonneuse", 196), (13, "soude", 160)]
    for p, t, yy in ex:
        s.line(xc(p), y0 + h, xc(p), yy - 14, c=GRIS, w=1.2)
        s.text(xc(p), yy, t, 12, c=ENCRE)
    s.text(240, 236, "Échelle de pH à 25 °C (0 à 14)", 13, c=ENCRE, bold=True)
    return s


@schema
def pc2s_indicateurs():
    s = S(480, 240)
    x0, u = 150, 22
    xc = lambda p: x0 + p * u
    rows = [
        ("Hélianthine", [(0, 3.1, "#D7263D", "rouge"), (3.1, 4.4, "#F58E2A", ""), (4.4, 14, "#F2D23A", "jaune")]),
        ("BBT", [(0, 6.0, "#F2D23A", "jaune"), (6.0, 7.6, "#4CAF50", ""), (7.6, 14, "#3A6FC0", "bleu")]),
        ("Phénolphtaléine", [(0, 8.2, "#FFFFFF", "incolore"), (8.2, 10, "#F4B6D2", ""), (10, 14, "#D6338A", "rose")]),
    ]
    for i, (nom, zones) in enumerate(rows):
        y = 30 + i * 52
        s.text(x0 - 10, y + 20, nom, 13, c=ENCRE, bold=True, anchor="end")
        for a, b, col, lab in zones:
            s.rect(xc(a), y, (b - a) * u, 28, c=ENCRE, sw=1, fill=col)
            if lab:
                s.text((xc(a) + xc(b)) / 2, y + 19, lab, 12,
                       c="#FFFFFF" if col in ("#D7263D", "#3A6FC0", "#D6338A") else ENCRE, bold=True)
    # axe
    ya = 192
    s.arrow(xc(0), ya, xc(14) + 12, ya, c=ENCRE, w=1.6, head=8)
    for p in range(0, 15, 2):
        s.line(xc(p), ya - 4, xc(p), ya + 4)
        s.text(xc(p), ya + 18, str(p), 11, c=BRUN)
    s.text(xc(14) + 6, ya - 8, "pH", 12, bold=True)
    s.text(240, 232, "Zones de virage (teintes intermédiaires) : 3,1-4,4 ; 6,0-7,6 ; 8,2-10", 11, c=BRUN)
    return s


@schema
def pc2s_montage_dosage():
    s = S(440, 340)
    # potence
    s.rect(40, 300, 140, 10, c=BRUN, sw=0, fill=BRUN)
    s.line(60, 300, 60, 20, c=BRUN, w=5)
    s.line(60, 60, 112, 60, c=BRUN, w=4)
    # burette
    bx = 120
    s.rect(bx - 9, 22, 18, 170, sw=2, fill="#FFFFFF")
    s.rect(bx - 7, 52, 14, 138, c="none", sw=0, fill="#CFE3F5")
    for k in range(9):
        y = 40 + k * 18
        s.line(bx - 9, y, bx - 1, y, w=1)
    s.line(bx, 192, bx, 205, w=3)
    s.rect(bx - 12, 197, 24, 7, sw=1.5, fill=GRIS)
    s.line(bx, 205, bx, 222, w=2)
    s.dot(bx, 230, "", c=BLEU, size=1)
    # agitateur magnétique (boîtier)
    s.rect(70, 274, 100, 26, sw=2, fill="#E8E2D8", r=3)
    s.circle(155, 287, 4, c=ENCRE, w=1.5, fill="#FFFFFF")
    # bécher posé sur l'agitateur
    s.path("M90,214 L90,268 Q90,274 96,274 L144,274 Q150,274 150,268 L150,214", w=2.2, fill="#FFFFFF")
    s.rect(92, 236, 56, 36, c="none", sw=0, fill="#F2D23A")
    s.rect(110, 264, 20, 5, c=ENCRE, sw=0, fill=ENCRE, r=2)
    # étiquettes
    def lab(x1, y1, x2, t1, t2=""):
        s.line(x1, y1, x2 - 6, y1, c=GRIS, w=1.2)
        s.text(x2, y1 + 4, t1, 13, c=ENCRE, bold=True, anchor="start")
        if t2:
            s.text(x2, y1 + 21, t2, 11, c=BRUN, anchor="start")
    lab(bx + 10, 80, 200, "burette graduée", "solution titrante : soude (Cb)")
    lab(bx + 12, 200, 200, "robinet")
    lab(150, 228, 200, "bécher", "acide (Ca, Va) + BBT")
    lab(131, 266, 200, "barreau aimanté")
    lab(170, 292, 200, "agitateur magnétique")
    return s


@schema
def pc2s_cadran():
    s = S(420, 260)
    cx, cy, R = 210, 205, 150
    s.rect(30, 20, 360, 225, sw=2, fill="#FFFFFF", r=12)
    a1, a2 = 150, 30
    pts = [(cx + R * math.cos(math.radians(a)), cy - R * math.sin(math.radians(a))) for a in range(a1, a2 - 1, -2)]
    s.poly(pts, c=ENCRE, w=2, closed=False)
    for k in range(0, 101, 5):
        a = math.radians(a1 - (a1 - a2) * k / 100)
        l = 14 if k % 10 == 0 else 7
        x1, y1 = cx + R * math.cos(a), cy - R * math.sin(a)
        x2, y2 = cx + (R - l) * math.cos(a), cy - (R - l) * math.sin(a)
        s.line(x1, y1, x2, y2, w=1.5 if k % 10 == 0 else 1)
        if k % 20 == 0:
            xt, yt = cx + (R + 16) * math.cos(a), cy - (R + 16) * math.sin(a)
            s.text(xt, yt + 4, str(k), 12, c=BRUN)
    n = 40
    a = math.radians(a1 - (a1 - a2) * n / 100)
    s.line(cx, cy, cx + (R - 6) * math.cos(a), cy - (R - 6) * math.sin(a), c=ROUGE, w=3)
    s.circle(cx, cy, 7, c=ENCRE, fill=ENCRE)
    s.text(345, 196, "A", 22, c=BLEU, bold=True)
    s.text(cx, 234, "calibre : 300 mA ; échelle de 100 divisions", 12, c=ENCRE, bold=True)
    return s


@schema
def pc2s_circuit_tensions():
    s = S(420, 270)
    L, R, T, B = 60, 360, 70, 200
    s.line(L, T, R, T)
    s.line(R, T, R, B)
    s.line(L, B, R, B)
    s.line(L, T, L, B)
    s.rect(L - 18, 125, 36, 20, c="#FFFFFF", sw=0, fill="#FFFFFF")
    _pile(s, L, 135, vertical=True)
    s.text(L + 34, 164, "G", 14, bold=True)
    for x, n in ((160, "L1"), (260, "L2")):
        s.rect(x - 16, T - 16, 32, 32, c="#FFFFFF", sw=0, fill="#FFFFFF")
        _lampe(s, x, T)
        s.text(x, T + 34, n, 13, bold=True)
    s.arrow(184, T - 26, 136, T - 26, c=VERT, w=2)
    s.text(160, T - 34, "U1 = 2,5 V", 13, c=VERT, bold=True)
    s.arrow(284, T - 26, 236, T - 26, c=ORANGE, w=2)
    s.text(260, T - 34, "U2 = ?", 13, c=ORANGE, bold=True)
    s.arrow(L - 30, B - 10, L - 30, T + 10, c=BLEU, w=2)
    s.text(L - 34, B + 26, "UPN = 6 V", 13, c=BLEU, bold=True, anchor="start")
    s.text(210, 250, "Deux lampes en série alimentées par un générateur", 12, c=BRUN)
    return s


@schema
def pc2s_diode():
    s = S(400, 270)
    ox, oy = 200, 215
    s.arrow(40, oy, 370, oy, w=1.6, head=8)
    s.arrow(ox, 245, ox, 25, w=1.6, head=8)
    s.text(370, oy + 20, "U (V)", 12, bold=True, anchor="end")
    s.text(ox + 8, 32, "I (mA)", 12, bold=True, anchor="start")
    ux = 120  # px par volt
    pts = [(40, oy), (ox, oy)]
    for k in range(0, 41):
        u = 0.6 + k * 0.006
        i = (u - 0.6) ** 1.2 * 900
        if i > 175:
            break
        pts.append((ox + u * ux, oy - i))
    s.poly([(ox, oy), (ox + 0.6 * ux, oy)] + pts[2:], c=ORANGE, w=3, closed=False)
    s.line(40, oy, ox, oy, c=ORANGE, w=3)
    s.line(ox + 0.6 * ux, oy - 4, ox + 0.6 * ux, oy + 4, w=2)
    s.text(ox + 0.6 * ux, oy + 20, "0,6", 12, c=BLEU, bold=True)
    s.text(ox + 0.6 * ux + 40, 120, "sens", 12, c=VERT, bold=True, anchor="start")
    s.text(ox + 0.6 * ux + 40, 136, "passant", 12, c=VERT, bold=True, anchor="start")
    s.text(110, oy - 12, "diode bloquée : I = 0", 12, c=ROUGE, bold=True)
    s.text(200, 262, "Caractéristique d'une diode (tension de seuil ≈ 0,6 V)", 12, c=ENCRE, bold=True)
    return s


def _pc2s_npn(s, cx, cy, r=30):
    """Symbole du transistor NPN centré en (cx, cy) ; renvoie les points B, C, E."""
    s.circle(cx, cy, r, w=2, fill="#FFFFFF")
    s.line(cx - 10, cy - 18, cx - 10, cy + 18, w=4)
    s.line(cx - 10, cy - 8, cx + 12, cy - 26, w=2)
    s.arrow(cx - 10, cy + 8, cx + 12, cy + 26, w=2, head=8)
    s.line(cx + 12, cy - 26, cx + 12, cy - r - 10, w=2)
    s.line(cx + 12, cy + 26, cx + 12, cy + r + 10, w=2)
    s.line(cx - r - 10, cy, cx - 10, cy, w=2)
    return (cx - r - 10, cy), (cx + 12, cy - r - 10), (cx + 12, cy + r + 10)


@schema
def pc2s_transistor_npn():
    s = S(420, 280)
    B, C, E = _pc2s_npn(s, 210, 140, r=34)
    s.line(C[0], C[1], C[0], 40, w=2)
    s.line(E[0], E[1], E[0], 240, w=2)
    s.line(B[0], B[1], 100, B[1], w=2)
    s.text(C[0] - 14, 52, "C", 16, bold=True)
    s.text(C[0] - 14, 236, "E", 16, bold=True)
    s.text(110, B[1] - 12, "B", 16, bold=True)
    s.arrow(C[0] + 22, 44, C[0] + 22, 84, c=ORANGE, w=2.5)
    s.text(C[0] + 32, 70, "IC", 15, c=ORANGE, bold=True, anchor="start")
    s.arrow(130, B[1] + 16, 165, B[1] + 16, c=BLEU, w=2.5)
    s.text(140, B[1] + 38, "IB", 15, c=BLEU, bold=True)
    s.arrow(C[0] + 22, 196, C[0] + 22, 236, c=VERT, w=2.5)
    s.text(C[0] + 32, 222, "IE", 15, c=VERT, bold=True, anchor="start")
    s.text(330, 120, "IE = IB + IC", 14, c=VERT, bold=True)
    s.text(330, 146, "IC = β × IB", 14, c=ORANGE, bold=True)
    s.text(210, 270, "Transistor NPN : base B, collecteur C, émetteur E", 12, c=ENCRE, bold=True)
    return s


@schema
def pc2s_transistor_interrupteur():
    s = S(440, 300)
    T, Bt = 40, 250
    s.line(60, T, 302, T, w=2)
    s.line(60, Bt, 302, Bt, w=2)
    s.line(60, T, 60, Bt, w=2)
    s.rect(42, 135, 36, 20, c="#FFFFFF", sw=0, fill="#FFFFFF")
    _pile(s, 60, 145, vertical=True)
    s.text(30, 150, "6 V", 13, bold=True, anchor="end")
    # branche collecteur : résistor + DEL
    B, C, E = _pc2s_npn(s, 290, 175, r=28)
    s.line(C[0], C[1], C[0], T, w=2)
    s.line(E[0], E[1], E[0], Bt, w=2)
    s.rect(C[0] - 8, 58, 16, 34, sw=2, fill="#FFFFFF")
    s.text(C[0] + 14, 80, "RC", 12, bold=True, anchor="start")
    s.poly([(C[0] - 10, 104), (C[0] + 10, 104), (C[0], 120)], w=2, fill="#FFFFFF")
    s.line(C[0] - 10, 120, C[0] + 10, 120, w=2)
    s.arrow(C[0] + 14, 108, C[0] + 28, 98, c=ORANGE, w=1.5, head=6)
    s.arrow(C[0] + 14, 118, C[0] + 28, 108, c=ORANGE, w=1.5, head=6)
    s.text(C[0] + 32, 122, "DEL", 12, c=ORANGE, bold=True, anchor="start")
    # branche base : interrupteur K + RB
    s.line(150, T, 150, 100, w=2)
    s.line(150, 100, 140, 130, w=2)
    s.line(150, 134, 150, B[1], w=2)
    s.dot(150, 100, "", size=1)
    s.dot(150, 134, "", size=1)
    s.text(132, 122, "K", 13, bold=True, anchor="end")
    s.line(150, B[1], B[0], B[1], w=2)
    s.rect(180, B[1] - 8, 36, 16, sw=2, fill="#FFFFFF")
    s.text(198, B[1] - 14, "RB", 12, bold=True)
    s.text(220, 285, "Interrupteur K dans le circuit de base (commande de IB)", 12, c=ENCRE, bold=True)
    return s
