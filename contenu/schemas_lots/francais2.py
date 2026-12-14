@schema
def fr2_jakobson():
    s = S(500, 330)
    def boite(x, y, w, h, titre, fonction, coul):
        s.rect(x, y, w, h, c=coul, sw=2, fill="none", r=8)
        s.text(x + w / 2, y + 22, titre, 14, c=ENCRE, bold=True)
        s.text(x + w / 2, y + 42, fonction, 13, c=coul, italic=True)
    boite(155, 12, 190, 52, "Référent (contexte)", "f. référentielle", BLEU)
    boite(10, 125, 140, 52, "Destinateur", "f. expressive", ORANGE)
    boite(180, 125, 140, 52, "Message", "f. poétique", VERT)
    boite(350, 125, 140, 52, "Destinataire", "f. conative", ROUGE)
    boite(180, 200, 140, 52, "Canal (contact)", "f. phatique", BRUN)
    boite(180, 268, 140, 52, "Code (langue)", "f. métalinguistique", GRIS)
    s.arrow(150, 151, 178, 151, c=ENCRE, w=2, head=8)
    s.arrow(320, 151, 348, 151, c=ENCRE, w=2, head=8)
    s.line(250, 64, 250, 125, c=GRIS, w=1.5, dash="4,4")
    s.line(250, 177, 250, 200, c=GRIS, w=1.5, dash="4,4")
    s.line(250, 252, 250, 268, c=GRIS, w=1.5, dash="4,4")
    s.text(80, 220, "Qui parle ?", 13, c=ORANGE)
    s.text(420, 220, "À qui ?", 13, c=ROUGE)
    return s


@schema
def fr2_plan_commentaire():
    s = S(500, 330)
    s.rect(20, 10, 460, 50, c=BLEU, sw=2, r=8)
    s.text(250, 31, "INTRODUCTION (un seul paragraphe)", 14, c=BLEU, bold=True)
    s.text(250, 50, "amorce · présentation du texte · idée générale · annonce du plan", 12, c=ENCRE)
    s.rect(20, 80, 220, 150, c=ORANGE, sw=2, r=8)
    s.text(130, 102, "1er centre d'intérêt", 14, c=ORANGE, bold=True)
    s.text(130, 128, "phrase introductive", 12, c=ENCRE)
    s.text(130, 150, "paragraphes : idée + indices", 12, c=ENCRE)
    s.text(130, 168, "textuels + effets de sens", 12, c=ENCRE)
    s.text(130, 192, "bilan partiel", 12, c=ENCRE)
    s.text(130, 214, "+ transition", 12, c=GRIS, italic=True)
    s.rect(260, 80, 220, 150, c=VERT, sw=2, r=8)
    s.text(370, 102, "2e centre d'intérêt", 14, c=VERT, bold=True)
    s.text(370, 128, "phrase introductive", 12, c=ENCRE)
    s.text(370, 150, "paragraphes : idée + indices", 12, c=ENCRE)
    s.text(370, 168, "textuels + effets de sens", 12, c=ENCRE)
    s.text(370, 192, "bilan partiel", 12, c=ENCRE)
    s.arrow(240, 214, 258, 214, c=GRIS, w=2, head=7)
    s.text(250, 252, "DÉVELOPPEMENT", 13, c=ENCRE, bold=True)
    s.rect(20, 268, 460, 50, c=ROUGE, sw=2, r=8)
    s.text(250, 289, "CONCLUSION", 14, c=ROUGE, bold=True)
    s.text(250, 308, "bilan des centres d'intérêt · ouverture", 12, c=ENCRE)
    return s


@schema
def fr2_paragraphe_argumentatif():
    s = S(460, 300)
    etapes = [
        ("1. Idée directrice (argument)", "énoncer clairement l'argument", ORANGE),
        ("2. Explication", "développer, justifier l'argument", BLEU),
        ("3. Illustration (exemple)", "fait précis, situation concrète", VERT),
        ("4. Conclusion partielle", "bilan ou transition vers l'argument suivant", ROUGE),
    ]
    y = 12
    for i, (t, d, c) in enumerate(etapes):
        s.rect(40, y, 380, 56, c=c, sw=2, r=8)
        s.text(230, y + 23, t, 14, c=c, bold=True)
        s.text(230, y + 43, d, 12, c=ENCRE)
        if i < 3:
            s.arrow(230, y + 56, 230, y + 72, c=GRIS, w=2, head=7)
        y += 72
    return s
