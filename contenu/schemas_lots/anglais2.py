@schema
def an2_frise_temps():
    s = S(500, 230)
    y = 120
    s.text(250, 26, "Les temps sur la ligne du temps", 14, c=ENCRE, bold=True)
    s.arrow(20, y, 485, y, w=3)
    s.text(90, y + 28, "PAST", 13, c=BRUN, bold=True)
    s.text(270, y + 28, "NOW", 13, c=ORANGE, bold=True)
    s.text(420, y + 28, "FUTURE", 13, c=VERT, bold=True)
    s.line(270, y - 10, 270, y + 10, c=ORANGE, w=3)
    # simple past : point dans le passé
    s.circle(80, y, 6, c=BRUN, w=2, fill=BRUN)
    s.text(70, y - 52, "Simple past", 12, c=BRUN, bold=True)
    s.text(70, y - 36, "I visited Man.", 11, c=ENCRE, italic=True)
    # present perfect : du passé jusqu'à maintenant
    s.arrow(150, y - 14, 266, y - 14, c=BLEU, w=2, head=8)
    s.text(215, y - 52, "Present perfect", 12, c=BLEU, bold=True)
    s.text(215, y - 36, "I have lived here since 2020.", 11, c=ENCRE, italic=True)
    # present continuous : maintenant
    s.text(270, y + 58, "Present continuous", 12, c=ORANGE, bold=True)
    s.text(270, y + 74, "I am studying now.", 11, c=ENCRE, italic=True)
    # futur
    s.circle(420, y, 6, c=VERT, w=2, fill=VERT)
    s.text(420, y - 52, "Future (will)", 12, c=VERT, bold=True)
    s.text(420, y - 36, "I will travel tomorrow.", 11, c=ENCRE, italic=True)
    # past continuous
    s.rect(30, y + 50, 110, 10, c=BRUN, sw=1, fill="none")
    s.text(85, y + 80, "Past continuous", 12, c=BRUN, bold=True)
    s.text(85, y + 96, "I was sleeping when…", 11, c=ENCRE, italic=True)
    return s
