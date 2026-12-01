NIVEAU, MATIERE = "6ème", "Mathématiques"

CHAPITRES = [
dict(
nom="Nombres entiers naturels",
fiche="""## L'ensemble ℕ
Les nombres entiers naturels sont 0 ; 1 ; 2 ; 3 ; … Leur ensemble se note ℕ.
• 15 ∈ ℕ se lit « 15 appartient à ℕ » ; 2,5 ∉ ℕ se lit « 2,5 n'appartient pas à ℕ ».
• Deux entiers consécutifs se suivent : 41 et 42.
• Nombre d'entiers consécutifs de m à n (m et n compris) : n − m + 1. De 12 à 20, il y a 20 − 12 + 1 = 9 entiers.

## Multiples et diviseurs
• Un multiple d'un entier est le produit de cet entier par un entier naturel : les multiples de 7 sont 0 ; 7 ; 14 ; 21 ; …
• 0 est multiple de tout entier.
• Un nombre pair est un multiple de 2 ; sinon il est impair.
• b est un diviseur de a si le reste de la division de a par b est 0. Comme 1 890 = 105 × 18, 18 et 105 sont des diviseurs de 1 890.
• Diviseurs de 12 en extension : {1 ; 2 ; 3 ; 4 ; 6 ; 12}.

## Critères de divisibilité
• Par 2 : le chiffre des unités est pair (0, 2, 4, 6 ou 8).
• Par 5 : le nombre se termine par 0 ou 5.
• Par 10, 100, 1 000 : il se termine par 0, 00, 000.
• Par 3 : la somme de ses chiffres est un multiple de 3.
• Par 9 : la somme de ses chiffres est un multiple de 9.

## Exemple
4 518 : 4 + 5 + 1 + 8 = 18. 18 est multiple de 3 et de 9, donc 4 518 est divisible par 3 et par 9 ; il se termine par 8, il est aussi divisible par 2.

## Piège à éviter
Un nombre divisible par 3 n'est pas toujours divisible par 9 : 12 (1 + 2 = 3) est divisible par 3 mais pas par 9.""",
questions=[
(1, "Quel nombre est un entier naturel ?", "25", "2,5", "−3", "1/2",
 "ℕ = {0 ; 1 ; 2 ; 3 ; …} : pas de virgule ni de signe moins."),
(1, "Quel nombre est un multiple de 7 ?", "28", "17", "27", "71",
 "28 = 7 × 4."),
(1, "Un nombre est divisible par 2 lorsque :", "son chiffre des unités est pair", "la somme de ses chiffres est paire", "il se termine par 5", "il a deux chiffres",
 "Chiffre des unités 0, 2, 4, 6 ou 8."),
(2, "Quel nombre est divisible par 3 ?", "4 518", "1 024", "2 501", "707",
 "4 + 5 + 1 + 8 = 18, multiple de 3."),
(2, "Quel nombre est divisible par 5 ?", "345", "534", "453", "354",
 "Il se termine par 0 ou 5."),
(2, "Les diviseurs de 12 sont :", "{1 ; 2 ; 3 ; 4 ; 6 ; 12}", "{2 ; 3 ; 4 ; 6}", "{1 ; 2 ; 4 ; 8 ; 12}", "{12 ; 24 ; 36}",
 "1 et 12 sont aussi des diviseurs ; 24 et 36 sont des multiples."),
(2, "0 est :", "un multiple de tout entier", "un diviseur de tout entier", "un nombre impair", "un nombre qui n'appartient pas à ℕ",
 "0 = n × 0 pour tout entier n."),
(3, "Combien y a-t-il d'entiers consécutifs de 12 à 20 (compris) ?", "9", "8", "10", "20",
 "20 − 12 + 1 = 9."),
(3, "Quel nombre est divisible par 3 mais pas par 9 ?", "12", "18", "27", "81",
 "1 + 2 = 3 : multiple de 3 mais pas de 9."),
(4, "Par quel chiffre remplacer ★ pour que 4★7 soit divisible par 9 ?", "7", "5", "9", "0",
 "4 + 7 + 7 = 18, multiple de 9."),
]),

dict(
nom="Droites et points",
fiche="""## Points et droites
• Un point se nomme par une lettre majuscule : A, B, M.
• Une droite est illimitée ; on la note (D) ou (AB) si elle passe par A et B.
• A ∈ (D) : A appartient à (D). B ∉ (D) : B n'appartient pas à (D).
• Des points alignés appartiennent à une même droite.

## Propriétés
• Par un point passent une infinité de droites.
• Par deux points distincts A et B passe une seule droite : (AB).
• Une demi-droite [MB) a une origine M et est illimitée du côté de B.

## Positions de deux droites
• Sécantes : elles ont un seul point commun.
• Perpendiculaires : sécantes en formant un angle droit ; on note (L) ⊥ (D).
• Parallèles : elles n'ont aucun point commun ou sont confondues ; on note (L) // (D).

[[schema:droites-perp-paral|Droites perpendiculaires et droites parallèles]]
## Propriétés à retenir
• Par un point, il passe une seule perpendiculaire à une droite donnée.
• Par un point extérieur à une droite, il passe une seule parallèle à cette droite.
• Si deux droites sont perpendiculaires à une même droite, elles sont parallèles entre elles.
• Si deux droites sont parallèles, toute droite perpendiculaire à l'une est perpendiculaire à l'autre.

## Outils
Équerre pour les perpendiculaires ; règle et équerre (en faisant glisser) pour les parallèles.""",
questions=[
(1, "Par deux points distincts A et B, il passe :", "une seule droite", "deux droites", "une infinité de droites", "aucune droite",
 "C'est la droite (AB)."),
(1, "Le symbole ⊥ signifie :", "perpendiculaire", "parallèle", "appartient", "confondue",
 "(L) ⊥ (D) : les droites forment un angle droit.", "droites-perp-paral"),
(1, "La notation A ∈ (D) se lit :", "A appartient à (D)", "A n'appartient pas à (D)", "A est parallèle à (D)", "A est l'origine de (D)",
 "∈ : appartient ; ∉ : n'appartient pas."),
(2, "Deux droites sécantes ont :", "un seul point commun", "aucun point commun", "deux points communs", "trois points communs",
 "Elles se coupent en un point."),
(2, "Des points alignés sont des points :", "qui appartiennent à une même droite", "qui sont tous à la même distance", "qui forment un triangle", "qui sont sur un cercle",
 "Définition des points alignés."),
(2, "La demi-droite [MB) a pour origine :", "M", "B", "le milieu de [MB]", "elle n'a pas d'origine",
 "Le crochet est du côté de l'origine."),
(2, "Pour tracer une perpendiculaire, on utilise :", "l'équerre", "le rapporteur seul", "le compas seul", "la règle seule",
 "L'équerre donne l'angle droit."),
(3, "(L) ⊥ (D) et (K) ⊥ (D). Alors :", "(L) // (K)", "(L) ⊥ (K)", "(L) et (K) sont sécantes", "on ne peut rien dire",
 "Deux droites perpendiculaires à une même droite sont parallèles."),
(3, "(L) // (K) et (D) ⊥ (L). Alors :", "(D) ⊥ (K)", "(D) // (K)", "(D) // (L)", "on ne peut rien dire",
 "Une perpendiculaire à l'une de deux parallèles est perpendiculaire à l'autre."),
(4, "Par un point A extérieur à une droite (D), combien de parallèles à (D) peut-on tracer ?", "une seule", "deux", "une infinité", "aucune",
 "Propriété : une seule parallèle passe par un point extérieur."),
]),

dict(
nom="Nombres décimaux relatifs",
fiche="""## Définitions
• Les entiers relatifs (ℤ) : …, −3, −2, −1, 0, +1, +2, … Exemples : +10 ; −4.
• Les décimaux relatifs (𝔻) : +2,5 ; −0,75 ; … On a ℕ ⊂ ℤ ⊂ 𝔻.
• 0 est à la fois positif et négatif.
• Sur une droite graduée, chaque point a une abscisse ; la distance à zéro est l'écart entre le nombre et 0 : la distance à zéro de −3,5 est 3,5.
• Deux nombres opposés ont la même distance à zéro et des signes contraires : 7 et −7. L'opposé de 0 est 0.

[[schema:droite-repere|Droite graduée : abscisses positives et négatives]]
## Comparer
• Un positif est plus grand qu'un négatif : +1 > −8.
• Entre deux positifs, le plus grand a la plus grande distance à zéro : +5 > +2.
• Entre deux négatifs, le plus grand a la plus petite distance à zéro : −2 > −5.

## Additionner
• Même signe : on additionne les distances à zéro et on garde le signe. (−3) + (−4) = −7.
• Signes contraires : on soustrait la plus petite distance à zéro de la plus grande et on prend le signe de celui qui a la plus grande. (+40) + (−6) = +34.
• La somme de deux opposés est nulle : (+9) + (−9) = 0.

## Exemple de la vie courante
Le matin il fait −2 °C sur un sommet, la température monte de 6 °C : (−2) + 6 = +4 °C.""",
questions=[
(1, "L'opposé de −7 est :", "7", "−7", "0", "1/7",
 "Même distance à zéro, signe contraire."),
(1, "La distance à zéro de −3,5 est :", "3,5", "−3,5", "0", "7",
 "On enlève le signe."),
(1, "Quel nombre est le plus grand ?", "+1", "−8", "−1", "0",
 "Un positif est plus grand qu'un négatif et que 0."),
(2, "Entre −2 et −5, le plus grand est :", "−2", "−5", "ils sont égaux", "on ne peut pas comparer",
 "Entre deux négatifs, le plus proche de zéro est le plus grand."),
(2, "(−3) + (−4) est égal à :", "−7", "7", "−1", "1",
 "Même signe : 3 + 4 = 7, on garde −."),
(2, "(+40) + (−6) est égal à :", "+34", "+46", "−34", "−46",
 "40 − 6 = 34, signe du plus grand en distance à zéro (+)."),
(2, "(+9) + (−9) est égal à :", "0", "18", "−18", "81",
 "Somme de deux opposés."),
(3, "(−12) + (+5) est égal à :", "−7", "+7", "−17", "+17",
 "12 − 5 = 7, signe de −12."),
(3, "Ranger dans l'ordre croissant : −1 ; 3 ; −4 ; 0", "−4 ; −1 ; 0 ; 3", "−1 ; −4 ; 0 ; 3", "0 ; −1 ; 3 ; −4", "3 ; 0 ; −1 ; −4",
 "Du plus petit au plus grand."),
(4, "Il fait −2 °C le matin ; la température monte de 6 °C. Elle devient :", "+4 °C", "−8 °C", "+8 °C", "−4 °C",
 "(−2) + (+6) = +4."),
]),

dict(
nom="Segments",
fiche="""## Définitions
• Le segment [AB] est la partie de la droite (AB) limitée par les points A et B, appelés ses extrémités.
• La droite (AB) est le support du segment [AB].
• La longueur du segment se note AB (sans crochets) : AB = 5 cm.
• Des segments de même longueur portent le même codage (mêmes petits traits).

## Milieu d'un segment
Le milieu I du segment [AB] est le point de [AB] tel que AI = IB. On a alors AI = IB = AB ÷ 2.

## Médiatrice
La médiatrice d'un segment est la droite qui passe par son milieu et qui est perpendiculaire à son support.
Construction au compas : avec un même écartement plus grand que la moitié de AB, on trace deux arcs centrés en A et en B ; ils se coupent en deux points et la droite qui les joint est la médiatrice.

## Exemple
AB = 7 cm. Le milieu I vérifie AI = IB = 3,5 cm.

## Pièges à éviter
• [AB] désigne le segment, AB sa longueur, (AB) la droite.
• Le milieu doit être SUR le segment : un point à égale distance de A et B n'est pas forcément le milieu.""",
questions=[
(1, "La notation [AB] désigne :", "le segment d'extrémités A et B", "la droite passant par A et B", "la longueur du segment", "la demi-droite d'origine A",
 "Crochets des deux côtés : segment."),
(1, "La notation AB (sans crochets ni parenthèses) désigne :", "la longueur du segment [AB]", "la droite (AB)", "la demi-droite [AB)", "le milieu de [AB]",
 "AB est un nombre : une longueur."),
(1, "Le support du segment [AB] est :", "la droite (AB)", "le point A", "le milieu de [AB]", "la médiatrice",
 "Définition du support."),
(2, "I est le milieu de [AB] et AB = 7 cm. Alors AI =", "3,5 cm", "7 cm", "14 cm", "3 cm",
 "AI = AB ÷ 2."),
(2, "Le milieu I de [AB] vérifie :", "I ∈ [AB] et AI = IB", "AI = AB", "I ∉ [AB]", "IA = 2 × IB",
 "Sur le segment et à égale distance des extrémités."),
(2, "La médiatrice d'un segment est perpendiculaire :", "à son support, en son milieu", "à son support, en une extrémité", "à son support, en un point quelconque", "à la droite qui passe par son milieu",
 "Définition de la médiatrice."),
(3, "I est le milieu de [AB] et AI = 4,2 cm. Alors AB =", "8,4 cm", "4,2 cm", "2,1 cm", "6,3 cm",
 "AB = 2 × AI."),
(3, "Pour construire la médiatrice de [AB] au compas, on trace :", "deux arcs de même rayon centrés en A et en B", "un cercle de centre A seulement", "un arc centré au milieu", "un seul arc centré en A",
 "Les deux points d'intersection des arcs définissent la médiatrice."),
(3, "Deux segments qui portent le même codage ont :", "la même longueur", "le même support", "le même milieu", "les mêmes extrémités",
 "Le codage indique des longueurs égales."),
(4, "A, I, B alignés dans cet ordre, AI = 3 cm et IB = 3 cm. Alors :", "I est le milieu de [AB] et AB = 6 cm", "I n'est pas le milieu", "AB = 3 cm", "AB = 9 cm",
 "I ∈ [AB] et AI = IB."),
]),

dict(
nom="Cercles et disques",
fiche="""## Définitions
• Le cercle C(O ; r) de centre O et de rayon r est l'ensemble des points situés à la distance r du point O.
• M ∈ C(O ; r) signifie OM = r.
• Le disque D(O ; r) est la surface délimitée par le cercle ; il contient le centre O.

[[schema:cercle-vocabulaire|Rayon, diamètre et corde d'un cercle]]
## Vocabulaire
• Rayon : segment qui joint le centre à un point du cercle (ou sa longueur r).
• Corde : segment qui joint deux points du cercle.
• Diamètre : corde qui passe par le centre ; sa longueur est d = 2 × r.

## Formules
• Périmètre du cercle : P = 2 × π × r = π × d.
• Aire du disque : A = π × r × r.
On prend souvent π ≈ 3,14.

## Exemple
r = 5 cm : P ≈ 2 × 3,14 × 5 = 31,4 cm et A ≈ 3,14 × 5 × 5 = 78,5 cm².

## Pièges à éviter
• Ne pas confondre rayon et diamètre : d = 2r.
• Le périmètre s'exprime en cm, l'aire en cm².""",
questions=[
(1, "Le diamètre d'un cercle de rayon 4 cm mesure :", "8 cm", "4 cm", "2 cm", "16 cm",
 "d = 2 × r.", "cercle-vocabulaire"),
(1, "Un segment qui joint deux points d'un cercle s'appelle :", "une corde", "un rayon", "un centre", "un disque",
 "Le diamètre est une corde particulière."),
(1, "M appartient au cercle C(O ; 3 cm) si :", "OM = 3 cm", "OM = 6 cm", "OM < 3 cm", "OM = 1,5 cm",
 "Tous les points du cercle sont à la distance r du centre."),
(2, "Le périmètre d'un cercle de rayon r est :", "2 × π × r", "π × r × r", "2 × r", "π × r",
 "P = 2πr = πd."),
(2, "Périmètre d'un cercle de rayon 5 cm (π ≈ 3,14) :", "31,4 cm", "15,7 cm", "78,5 cm", "10 cm",
 "2 × 3,14 × 5 = 31,4."),
(2, "Aire d'un disque de rayon 5 cm (π ≈ 3,14) :", "78,5 cm²", "31,4 cm²", "15,7 cm²", "25 cm²",
 "3,14 × 5 × 5 = 78,5."),
(3, "Un cercle a pour diamètre 10 cm. Son périmètre (π ≈ 3,14) est :", "31,4 cm", "62,8 cm", "314 cm", "15,7 cm",
 "P = π × d = 3,14 × 10."),
(3, "Aire d'un disque de rayon 2 cm (π ≈ 3,14) :", "12,56 cm²", "6,28 cm²", "12,56 cm", "4 cm²",
 "3,14 × 2 × 2 = 12,56 cm²."),
(3, "Un point N est tel que ON = 2 cm. Par rapport au cercle C(O ; 3 cm), N est :", "à l'intérieur du disque, pas sur le cercle", "sur le cercle", "à l'extérieur du disque", "le centre",
 "ON < r : N est dans le disque mais pas sur le cercle."),
(4, "Une piste circulaire a un rayon de 50 m. Un élève en fait 2 tours (π ≈ 3,14). Il parcourt :", "628 m", "314 m", "200 m", "7 850 m",
 "Un tour : 2 × 3,14 × 50 = 314 m ; deux tours : 628 m."),
]),

dict(
nom="Fractions",
fiche="""## Définitions
• Une fraction s'écrit a/b avec a entier naturel (numérateur) et b entier naturel non nul (dénominateur).
• Un entier n s'écrit n/1.
• Une fraction décimale a pour dénominateur 10, 100, 1 000… : 7/10 = 0,7.
• Sur une droite graduée, pour placer 3/4 : on partage l'unité en 4 parts égales et on en compte 3.

## Fractions égales et simplification
• On ne change pas une fraction en multipliant ou en divisant son numérateur et son dénominateur par un même nombre non nul : 2/3 = 4/6 = 10/15.
• Simplifier, c'est diviser par un diviseur commun : 18/24 = 3/4 (on divise par 6).

## Comparer
• Même dénominateur : la plus grande a le plus grand numérateur : 5/7 > 3/7.
• Même numérateur : la plus grande a le plus petit dénominateur : 3/4 > 3/7.
• Dénominateurs différents : on réduit au même dénominateur : 3/5 = 27/45 et 7/9 = 35/45, donc 3/5 < 7/9.
• Comparer à 1 : si numérateur < dénominateur, la fraction est inférieure à 1 ; s'ils sont égaux, elle vaut 1 ; sinon elle est supérieure à 1.

## Additionner
• Même dénominateur : on additionne les numérateurs : 2/9 + 5/9 = 7/9.
• Sinon on réduit d'abord au même dénominateur : 1/2 + 1/3 = 3/6 + 2/6 = 5/6.

## Piège à éviter
On n'additionne jamais les dénominateurs : 1/2 + 1/3 ≠ 2/5.""",
questions=[
(1, "Dans la fraction 3/8, le dénominateur est :", "8", "3", "11", "24",
 "Le dénominateur est sous le trait."),
(1, "7/10 s'écrit en nombre décimal :", "0,7", "7,10", "0,07", "70",
 "Sept dixièmes."),
(2, "Quelle fraction est égale à 2/3 ?", "10/15", "3/2", "2/6", "4/9",
 "On multiplie 2 et 3 par 5."),
(2, "18/24 simplifiée au maximum donne :", "3/4", "9/12", "6/8", "2/3",
 "On divise numérateur et dénominateur par 6."),
(2, "Quelle fraction est supérieure à 1 ?", "9/7", "7/9", "5/5", "1/3",
 "Numérateur plus grand que le dénominateur."),
(2, "2/9 + 5/9 est égal à :", "7/9", "7/18", "10/9", "3/9",
 "Même dénominateur : on additionne les numérateurs."),
(3, "Laquelle est la plus grande : 3/4 ou 3/7 ?", "3/4", "3/7", "elles sont égales", "on ne peut pas comparer",
 "Même numérateur : le plus petit dénominateur donne la plus grande fraction."),
(3, "1/2 + 1/3 est égal à :", "5/6", "2/5", "2/6", "1/6",
 "3/6 + 2/6 = 5/6."),
(3, "Comparer 3/5 et 7/9 :", "3/5 < 7/9", "3/5 > 7/9", "3/5 = 7/9", "on ne peut pas comparer",
 "27/45 < 35/45."),
(4, "Awa a mangé 1/4 d'un gâteau et Koffi 2/8. Ils ont mangé ensemble :", "la moitié du gâteau", "3/12 du gâteau", "3/8 du gâteau", "tout le gâteau",
 "2/8 = 1/4 ; 1/4 + 1/4 = 2/4 = 1/2."),
]),

dict(
nom="Angles",
fiche="""## Définition
Un angle est formé par deux demi-droites de même origine. Pour l'angle BAC (noté avec un chapeau sur A) : A est le sommet, [AB) et [AC) sont les côtés. La lettre du sommet est toujours au milieu.

## Mesurer avec le rapporteur
On place le centre du rapporteur sur le sommet, le 0 sur un côté, et on lit la graduation sur l'autre côté. L'unité est le degré (°).

## Types d'angles
• Nul : 0°.
• Aigu : entre 0° et 90°.
• Droit : 90°.
• Obtus : entre 90° et 180°.
• Plat : 180° (ses côtés forment une droite).

## Bissectrice
La bissectrice d'un angle est la droite qui passe par le sommet et partage l'angle en deux angles de même mesure. Pour un angle de 70°, chaque moitié mesure 35°.

[[schema:bissectrice|Bissectrice d'un angle]]
## Pièges à éviter
• Bien choisir la graduation qui part de 0 sur le rapporteur (intérieure ou extérieure).
• Un angle de 120° est obtus, pas aigu.""",
questions=[
(1, "Un angle droit mesure :", "90°", "180°", "45°", "360°",
 "Définition."),
(1, "Un angle plat mesure :", "180°", "90°", "0°", "360°",
 "Ses côtés forment une droite."),
(1, "Dans l'angle BAC, le sommet est :", "A", "B", "C", "le milieu de [BC]",
 "La lettre du sommet est au milieu."),
(2, "Un angle de 35° est :", "aigu", "obtus", "droit", "plat",
 "Entre 0° et 90°."),
(2, "Un angle de 120° est :", "obtus", "aigu", "droit", "plat",
 "Entre 90° et 180°."),
(2, "L'instrument pour mesurer un angle est :", "le rapporteur", "le compas", "l'équerre graduée", "la règle seule",
 "Le rapporteur est gradué en degrés."),
(3, "La bissectrice d'un angle de 70° le partage en deux angles de :", "35°", "70°", "140°", "20°",
 "70 ÷ 2 = 35.", "bissectrice"),
(3, "La bissectrice d'un angle :", "passe par son sommet", "est parallèle à un côté", "est perpendiculaire à un côté", "ne passe jamais par le sommet",
 "Elle part du sommet et coupe l'angle en deux."),
(3, "Pour mesurer un angle, on place le centre du rapporteur :", "sur le sommet", "sur un côté, loin du sommet", "au milieu de l'angle", "n'importe où",
 "Centre sur le sommet, 0 sur un côté."),
(4, "Un angle plat est partagé par une demi-droite en deux angles dont l'un mesure 65°. L'autre mesure :", "115°", "25°", "65°", "295°",
 "180 − 65 = 115."),
]),

dict(
nom="Triangles",
fiche="""## Vocabulaire
Un triangle ABC a trois sommets (A, B, C) et trois côtés ([AB], [BC], [AC]). Le côté opposé au sommet A est [BC].

## Construction
Connaissant les trois longueurs : on trace un côté, puis deux arcs de cercle au compas depuis ses extrémités ; leur point commun est le troisième sommet.

## Droites remarquables
• Hauteur : passe par un sommet et est perpendiculaire à la droite support du côté opposé.
• Médiane : passe par un sommet et par le milieu du côté opposé.
• Médiatrice d'un côté : perpendiculaire à ce côté en son milieu.

[[schema:triangle-hauteur|Hauteur d'un triangle]]
## Triangles particuliers
• Rectangle : deux côtés perpendiculaires ; le côté opposé à l'angle droit est l'hypoténuse.
• Isocèle : deux côtés de même longueur ; le troisième côté est la base.
• Équilatéral : trois côtés de même longueur (il est aussi isocèle).
• Rectangle isocèle : à la fois rectangle et isocèle.

## Formules
• Périmètre : P = a + b + c.
• Aire : A = (base × hauteur) ÷ 2.

## Exemple
Base 8 cm, hauteur 5 cm : A = 8 × 5 ÷ 2 = 20 cm².""",
questions=[
(1, "Un triangle qui a trois côtés de même longueur est :", "équilatéral", "rectangle", "isocèle seulement", "quelconque",
 "Définition du triangle équilatéral."),
(1, "Dans un triangle rectangle, le côté opposé à l'angle droit s'appelle :", "l'hypoténuse", "la base", "la hauteur", "la médiane",
 "Vocabulaire du triangle rectangle."),
(2, "Dans le triangle ABC, le côté opposé au sommet A est :", "[BC]", "[AB]", "[AC]", "(AB)",
 "Le côté qui ne contient pas A."),
(2, "La hauteur issue de A dans le triangle ABC est la droite qui :", "est perpendiculaire à (BC) et passe par A", "est parallèle à (BC)", "passe par le milieu de [BC] seulement", "est perpendiculaire à (AB)",
 "Définition de la hauteur.", "triangle-hauteur"),
(2, "La médiane issue de A passe par A et par :", "le milieu de [BC]", "le milieu de [AB]", "le point B", "le centre du cercle",
 "Définition de la médiane."),
(2, "Périmètre d'un triangle de côtés 4 cm, 5 cm et 6 cm :", "15 cm", "120 cm", "60 cm", "11 cm",
 "4 + 5 + 6 = 15."),
(3, "Aire d'un triangle de base 8 cm et de hauteur 5 cm :", "20 cm²", "40 cm²", "13 cm²", "26 cm²",
 "8 × 5 ÷ 2 = 20."),
(3, "Un triangle isocèle a deux côtés de 7 cm et une base de 4 cm. Son périmètre est :", "18 cm", "11 cm", "21 cm", "14 cm",
 "7 + 7 + 4 = 18."),
(3, "Un triangle équilatéral est toujours :", "isocèle", "rectangle", "rectangle isocèle", "quelconque",
 "Il a au moins deux côtés égaux."),
(4, "Un triangle rectangle a des côtés de l'angle droit de 6 cm et 4 cm. Son aire est :", "12 cm²", "24 cm²", "10 cm²", "20 cm²",
 "Un côté de l'angle droit sert de base, l'autre de hauteur : 6 × 4 ÷ 2."),
]),

dict(
nom="Proportionnalité",
fiche="""## Grandeurs proportionnelles
Deux grandeurs sont proportionnelles si l'on obtient les valeurs de l'une en multipliant celles de l'autre par un même nombre non nul : le coefficient de proportionnalité.
Exemple : le périmètre d'un carré = 4 × côté (coefficient 4).

## Tableau de proportionnalité
| Nombre de cahiers | 2 | 5 | 10 |
| Prix (F CFA) | 600 | 1 500 | 3 000 |
Coefficient : 600 ÷ 2 = 300. Chaque cahier coûte 300 F.

## Propriétés de linéarité
• On peut multiplier ou diviser une colonne par un même nombre.
• On peut additionner ou soustraire deux colonnes : 2 + 5 = 7 cahiers coûtent 600 + 1 500 = 2 100 F.

## Pourcentages
p % = p/100. Prendre p % d'un nombre, c'est le multiplier par p/100.
80 % de 1 465 = 1 465 × 80 ÷ 100 = 1 172.

## Échelle
Échelle = longueur sur le plan ÷ longueur réelle (dans la même unité).
5 cm sur la carte pour 20 km = 2 000 000 cm : échelle 5/2 000 000 = 1/400 000.

## Piège à éviter
Les deux longueurs doivent être dans la même unité avant de calculer une échelle.""",
questions=[
(1, "1 cahier coûte 300 F. 4 cahiers coûtent :", "1 200 F", "304 F", "900 F", "1 500 F",
 "4 × 300 = 1 200."),
(1, "50 % d'un nombre, c'est :", "sa moitié", "son double", "son quart", "le nombre lui-même",
 "50/100 = 1/2."),
(2, "2 cahiers coûtent 600 F et 5 cahiers 1 500 F. Le coefficient de proportionnalité est :", "300", "200", "3", "600",
 "600 ÷ 2 = 1 500 ÷ 5 = 300."),
(2, "10 % de 4 000 F est égal à :", "400 F", "40 F", "4 000 F", "100 F",
 "4 000 × 10 ÷ 100."),
(2, "Le périmètre d'un carré est proportionnel à son côté, avec le coefficient :", "4", "2", "1", "c'est l'aire qui est proportionnelle",
 "P = 4 × c."),
(3, "80 % de 1 465 est égal à :", "1 172", "1 385", "117,2", "293",
 "1 465 × 80 ÷ 100."),
(3, "Si 2 cahiers coûtent 600 F et 5 cahiers 1 500 F, alors 7 cahiers coûtent :", "2 100 F", "2 400 F", "1 800 F", "900 F",
 "On additionne les colonnes : 600 + 1 500."),
(3, "Lequel de ces tableaux est un tableau de proportionnalité ?", "1 → 3 ; 2 → 6 ; 5 → 15", "1 → 3 ; 2 → 5 ; 5 → 15", "1 → 2 ; 2 → 3 ; 5 → 6", "1 → 1 ; 2 → 4 ; 3 → 9",
 "On multiplie toujours par 3."),
(4, "Sur une carte, 5 cm représentent 20 km. L'échelle est :", "1/400 000", "1/4", "1/40 000", "1/4 000 000",
 "20 km = 2 000 000 cm ; 5/2 000 000 = 1/400 000."),
(4, "Une chemise à 8 000 F est soldée à −25 %. Son nouveau prix est :", "6 000 F", "2 000 F", "7 975 F", "10 000 F",
 "25 % de 8 000 = 2 000 ; 8 000 − 2 000."),
]),

dict(
nom="Figures symétriques par rapport à un point",
fiche="""## Définition
Le symétrique d'un point A par rapport à un point O est le point A' tel que O soit le milieu de [AA'].
Le symétrique de O est O lui-même.

## Construction
On trace la demi-droite [AO) et on place A' de l'autre côté de O tel que OA' = OA (au compas).

[[schema:symetrie-centrale|Triangle et son symétrique par rapport à O]]
## Propriétés : la symétrie centrale conserve
• l'alignement des points ;
• les longueurs : le symétrique d'un segment est un segment de même longueur ;
• les milieux ;
• les mesures d'angles ;
• le parallélisme et la perpendicularité ;
• les cercles : le symétrique d'un cercle est un cercle de même rayon.
Le symétrique d'une droite est une droite qui lui est parallèle.

## Centre de symétrie
Un point O est centre de symétrie d'une figure si la figure est son propre symétrique par rapport à O.
• Segment : son milieu.
• Cercle : son centre.
• Parallélogramme : le point de rencontre de ses diagonales.""",
questions=[
(1, "A' est le symétrique de A par rapport à O. Alors O est :", "le milieu de [AA']", "sur la médiatrice de [AA'] seulement", "le symétrique de A'", "à l'extérieur de [AA']",
 "Définition de la symétrie centrale.", "symetrie-centrale"),
(1, "Le symétrique du point O par rapport à O est :", "O lui-même", "un point à 2 cm de O", "n'existe pas", "un point quelconque du plan",
 "Le centre est son propre symétrique."),
(2, "Le symétrique d'un segment de 5 cm par rapport à un point est un segment de :", "5 cm", "10 cm", "2,5 cm", "longueur variable",
 "La symétrie centrale conserve les longueurs."),
(2, "Le symétrique d'une droite par rapport à un point est :", "une droite parallèle", "une droite perpendiculaire", "un cercle", "un segment",
 "Propriété de la symétrie centrale."),
(2, "Le centre de symétrie d'un segment est :", "son milieu", "une de ses extrémités", "un point de sa médiatrice quelconque", "il n'en a pas",
 "Le segment est son propre symétrique par rapport à son milieu."),
(2, "Le symétrique d'un cercle de rayon 3 cm est :", "un cercle de rayon 3 cm", "un cercle de rayon 6 cm", "un disque de rayon 1,5 cm", "une droite",
 "Les cercles sont conservés avec leur rayon."),
(3, "Le symétrique d'un angle de 40° par rapport à un point mesure :", "40°", "140°", "80°", "320°",
 "Les angles sont conservés."),
(3, "OA = 4 cm. A' est le symétrique de A par rapport à O. Alors AA' =", "8 cm", "4 cm", "2 cm", "16 cm",
 "OA' = OA = 4, donc AA' = 8."),
(3, "Le centre de symétrie d'un parallélogramme est :", "le point de rencontre de ses diagonales", "un de ses sommets", "le milieu d'un côté", "il n'en a pas",
 "Les diagonales se coupent en leur milieu."),
(4, "Trois points A, B, C alignés ont pour symétriques A', B', C'. Ces trois points sont :", "alignés", "jamais alignés", "les sommets d'un triangle", "confondus",
 "La symétrie centrale conserve l'alignement."),
]),

dict(
nom="Parallélogramme",
fiche="""## Quadrilatère
Un quadrilatère est une figure à quatre côtés. Vocabulaire : sommets, côtés consécutifs (qui se suivent), côtés opposés, diagonales (segments qui joignent deux sommets opposés).

## Définition
Un parallélogramme est un quadrilatère dont les côtés opposés ont des supports parallèles.

[[schema:parallelogramme|Parallélogramme et ses diagonales]]
## Propriétés
• Si un quadrilatère est un parallélogramme, ses côtés opposés ont la même longueur.
• Réciproquement, un quadrilatère (non croisé) dont les côtés opposés ont deux à deux la même longueur est un parallélogramme.
• Si un quadrilatère est un parallélogramme, ses diagonales se coupent en leur milieu.
• Réciproquement, un quadrilatère dont les diagonales se coupent en leur milieu est un parallélogramme.
• Le point de rencontre des diagonales est son centre de symétrie.

## Formules
• Périmètre : P = (a + b) × 2.
• Aire : A = b × h, où h est la hauteur relative au côté de longueur b.

## Exemples
Côtés 5 cm et 3 cm : P = (5 + 3) × 2 = 16 cm. Côté 7 cm et hauteur 3 cm : A = 7 × 3 = 21 cm².""",
questions=[
(1, "Un quadrilatère a :", "4 côtés", "3 côtés", "5 côtés", "6 côtés",
 "Quadri = quatre."),
(1, "Dans un parallélogramme, les côtés opposés sont :", "parallèles", "perpendiculaires", "sécants", "de longueurs toujours différentes",
 "Définition du parallélogramme.", "parallelogramme"),
(2, "Les diagonales d'un parallélogramme :", "se coupent en leur milieu", "sont toujours perpendiculaires", "sont toujours égales", "ne se coupent pas",
 "Propriété des diagonales."),
(2, "ABCD est un parallélogramme avec AB = 6 cm. Alors CD =", "6 cm", "3 cm", "12 cm", "on ne peut pas savoir",
 "Les côtés opposés ont la même longueur."),
(2, "Périmètre d'un parallélogramme de côtés 5 cm et 3 cm :", "16 cm", "15 cm", "8 cm", "30 cm",
 "(5 + 3) × 2."),
(2, "Aire d'un parallélogramme de côté 7 cm et de hauteur relative 3 cm :", "21 cm²", "10,5 cm²", "20 cm²", "42 cm²",
 "A = b × h."),
(3, "Un quadrilatère dont les diagonales se coupent en leur milieu est forcément :", "un parallélogramme", "un rectangle", "un carré", "un quadrilatère sans côtés parallèles",
 "Réciproque de la propriété des diagonales."),
(3, "Le centre de symétrie d'un parallélogramme ABCD est :", "le point de rencontre des diagonales", "le sommet A", "le milieu de [AB]", "il n'en a pas",
 "Les diagonales se coupent en leur milieu."),
(3, "Une diagonale d'un quadrilatère joint :", "deux sommets opposés", "deux sommets consécutifs", "un sommet et le milieu d'un côté", "deux milieux",
 "Définition."),
(4, "Un parallélogramme a une aire de 36 cm² et un côté de 9 cm. La hauteur relative à ce côté est :", "4 cm", "27 cm", "45 cm", "324 cm",
 "h = A ÷ b = 36 ÷ 9."),
]),

dict(
nom="Statistiques",
fiche="""## Vocabulaire
• On étudie un caractère (note, âge, couleur…) sur une population.
• L'effectif d'une valeur est le nombre de fois où elle apparaît.
• L'effectif total est la somme de tous les effectifs.

## Fréquence
• Fréquence = effectif de la valeur ÷ effectif total.
• Fréquence en % = (effectif ÷ effectif total) × 100.
• La somme de toutes les fréquences vaut 1 (soit 100 %).
• Effectifs et fréquences sont proportionnels.

## Exemple
Notes d'une classe de 50 élèves (tableau ci-dessous) : la note 14 apparaît 10 fois.
Fréquence : 10/50 = 1/5 = 0,2, soit 20 %.

## Tableau des effectifs
| Note | 8 | 10 | 12 | 14 |
| Effectif | 5 | 15 | 20 | 10 |
Effectif total : 5 + 15 + 20 + 10 = 50.

## Représentations
Diagramme en bâtons (hauteur = effectif) ou diagramme circulaire (angle proportionnel à l'effectif : 360° pour l'effectif total).""",
questions=[
(1, "L'effectif d'une valeur est :", "le nombre de fois où elle apparaît", "la plus grande valeur", "la moyenne", "le pourcentage",
 "Définition de l'effectif."),
(1, "L'effectif total est :", "la somme des effectifs", "le plus grand effectif", "le nombre de valeurs différentes", "la fréquence",
 "On additionne tous les effectifs."),
(2, "Effectifs : 5 ; 15 ; 20 ; 10. L'effectif total est :", "50", "20", "4", "45",
 "5 + 15 + 20 + 10."),
(2, "La fréquence d'une valeur est égale à :", "effectif ÷ effectif total", "effectif total ÷ effectif", "effectif × effectif total", "effectif + effectif total",
 "Définition."),
(2, "La somme de toutes les fréquences d'une série vaut :", "1", "0", "la plus grande fréquence", "l'effectif total",
 "Ou 100 % en pourcentage."),
(3, "Sur 50 élèves, 10 ont eu 12. La fréquence de la note 12 en % est :", "20 %", "10 %", "12 %", "50 %",
 "10 ÷ 50 × 100 = 20."),
(3, "Sur 40 élèves, 10 viennent à pied. La fréquence est :", "1/4", "1/10", "4", "10/4",
 "10/40 = 1/4."),
(3, "Dans un diagramme en bâtons, la hauteur de chaque bâton représente :", "l'effectif", "la valeur", "l'effectif total", "la moyenne",
 "Plus l'effectif est grand, plus le bâton est haut."),
(4, "Dans un diagramme circulaire, une valeur de fréquence 25 % correspond à un angle de :", "90°", "25°", "45°", "180°",
 "25 % de 360° = 90°.", "diagramme-circulaire"),
(4, "Sur 25 élèves, la fréquence des filles est 60 %. Le nombre de filles est :", "15", "10", "60", "6",
 "25 × 60 ÷ 100 = 15."),
]),

dict(
nom="Pavés droits et cylindres droits",
fiche="""## Pavé droit
Un pavé droit (parallélépipède rectangle) a 6 faces rectangulaires, 8 sommets et 12 arêtes.
Le cube est un pavé droit dont toutes les arêtes ont la même longueur ; ses 6 faces sont des carrés.

[[schema:perspective-cube|Cube en perspective cavalière]]
## Formules du pavé droit (longueur a, largeur b, hauteur c)
• Aire latérale : AL = 2ac + 2bc.
• Aire totale : AT = 2ab + 2ac + 2bc.
• Volume : V = a × b × c.
Pour un cube d'arête a : AL = 4 × a × a, AT = 6 × a × a, V = a × a × a.

## Cylindre droit
Deux bases qui sont des disques parallèles et superposables, une surface latérale, une hauteur h.
• Aire d'une base : π × r × r.
• Aire latérale : 2 × π × r × h.
• Aire totale : 2 × aire de base + aire latérale.
• Volume : π × r × r × h.

[[schema:prisme-cylindre|Prisme droit et cylindre droit]]
## Patron
Un patron est une figure plane qui, pliée, forme le solide. Le patron d'un cylindre : deux disques et un rectangle de longueur 2πr.

## Exemples
Pavé 7 cm × 4 cm × 3,5 cm : V = 7 × 4 × 3,5 = 98 cm³.
Cube d'arête 2,5 cm : V = 2,5 × 2,5 × 2,5 = 15,625 cm³.""",
questions=[
(1, "Un pavé droit a combien de faces ?", "6", "4", "8", "12",
 "6 faces rectangulaires."),
(1, "Un cube a combien d'arêtes ?", "12", "6", "8", "4",
 "Comme tout pavé droit.", "perspective-cube"),
(1, "Les bases d'un cylindre droit sont :", "des disques", "des rectangles", "des triangles", "des carrés",
 "Deux disques parallèles et superposables."),
(2, "Volume d'un pavé droit de 5 cm × 4 cm × 2 cm :", "40 cm³", "11 cm³", "40 cm²", "76 cm³",
 "5 × 4 × 2."),
(2, "Volume d'un cube d'arête 3 cm :", "27 cm³", "9 cm³", "18 cm³", "54 cm³",
 "3 × 3 × 3."),
(2, "Aire totale d'un cube d'arête 2 cm :", "24 cm²", "8 cm²", "16 cm²", "12 cm²",
 "6 × 2 × 2 = 24."),
(3, "Volume d'un pavé de 7 cm × 4 cm × 3,5 cm :", "98 cm³", "14,5 cm³", "133 cm³", "105 cm³",
 "7 × 4 × 3,5 = 98."),
(3, "Le volume d'un cylindre de rayon r et de hauteur h est :", "π × r × r × h", "2 × π × r × h", "π × r × h", "2 × π × r",
 "Aire de base × hauteur.", "prisme-cylindre"),
(3, "Dans le patron d'un cylindre, la surface latérale est :", "un rectangle", "un disque", "un triangle", "un carré obligatoirement",
 "Déroulée, elle forme un rectangle de longueur 2πr."),
(4, "Une citerne cylindrique a un rayon de 1 m et une hauteur de 2 m (π ≈ 3,14). Son volume est :", "6,28 m³", "12,56 m³", "3,14 m³", "4 m³",
 "3,14 × 1 × 1 × 2 = 6,28."),
]),

dict(
nom="Révision de l'année",
fiche="""## Nombres
• Critères de divisibilité : 2 (chiffre pair), 5 (0 ou 5), 3 et 9 (somme des chiffres).
• Relatifs : entre deux négatifs, le plus grand est le plus proche de zéro ; (−3) + (−4) = −7 ; (+40) + (−6) = +34.
• Fractions : 2/3 = 4/6 ; on additionne les numérateurs quand les dénominateurs sont égaux.

## Géométrie
• Droites : deux perpendiculaires à une même droite sont parallèles.
• Milieu : AI = IB ; médiatrice : perpendiculaire au segment en son milieu.
• Cercle : d = 2r ; P = 2πr ; aire du disque π × r × r.
• Angles : aigu < 90° < obtus < 180° ; bissectrice = moitié de l'angle.
• Triangle : aire = base × hauteur ÷ 2.
• Parallélogramme : diagonales qui se coupent en leur milieu ; aire = b × h.
• Symétrie centrale : O milieu de [AA'] ; conserve longueurs et angles.

## Proportionnalité et statistiques
• p % de x = x × p ÷ 100 ; échelle = plan ÷ réel (même unité).
• Fréquence = effectif ÷ effectif total.

## Solides
Pavé : V = a × b × c ; cube : V = a × a × a ; cylindre : V = π × r × r × h.""",
questions=[
(1, "Quel nombre est divisible par 9 ?", "117", "116", "119", "121",
 "1 + 1 + 7 = 9."),
(1, "Le diamètre d'un cercle de rayon 6 cm mesure :", "12 cm", "3 cm", "6 cm", "36 cm",
 "d = 2r."),
(2, "(−8) + (+3) est égal à :", "−5", "+5", "−11", "+11",
 "8 − 3 = 5, signe de −8."),
(2, "3/7 + 2/7 est égal à :", "5/7", "5/14", "6/7", "1/7",
 "Même dénominateur."),
(2, "Un angle de 95° est :", "obtus", "aigu", "droit", "plat",
 "Entre 90° et 180°."),
(2, "Aire d'un triangle de base 10 cm et de hauteur 4 cm :", "20 cm²", "40 cm²", "14 cm²", "28 cm²",
 "10 × 4 ÷ 2."),
(3, "20 % de 2 500 F :", "500 F", "250 F", "50 F", "2 000 F",
 "2 500 × 20 ÷ 100."),
(3, "Volume d'un cube d'arête 4 cm :", "64 cm³", "16 cm³", "12 cm³", "96 cm³",
 "4 × 4 × 4."),
(3, "Sur 30 élèves, 6 portent des lunettes. La fréquence en % est :", "20 %", "6 %", "30 %", "5 %",
 "6 ÷ 30 × 100 = 20."),
(3, "Les diagonales d'un quadrilatère se coupent en leur milieu. C'est forcément :", "un parallélogramme", "un rectangle", "un carré", "un quadrilatère sans côtés parallèles",
 "Propriété caractéristique."),
(4, "OA = 2,5 cm et A' est le symétrique de A par rapport à O. AA' mesure :", "5 cm", "2,5 cm", "1,25 cm", "7,5 cm",
 "AA' = 2 × OA."),
(4, "Sur une carte à l'échelle 1/100 000, 3 cm représentent :", "3 km", "300 m", "30 km", "300 km",
 "3 × 100 000 = 300 000 cm = 3 km."),
]),
]
