NIVEAU, MATIERE = "2nde C", "Mathématiques"

CHAPITRES = [
dict(
nom="Vecteurs et points du plan",
fiche="""## Vecteurs : rappels
• Un vecteur AB⃗ est défini par une direction, un sens et une longueur (sa norme ‖AB⃗‖ = AB).
• Pour tout point O et tout vecteur u⃗, il existe un unique point M tel que OM⃗ = u⃗.
• Relation de Chasles : AB⃗ + BC⃗ = AC⃗. Vecteur nul : AA⃗ = 0⃗.
• Un vecteur unitaire est un vecteur de norme 1.

## Colinéarité
• u⃗ et v⃗ sont colinéaires s'il existe un réel λ tel que v⃗ = λu⃗ (ou si u⃗ = 0⃗).
• (AB) // (CD) ⇔ AB⃗ et CD⃗ colinéaires. A, B, C alignés ⇔ AB⃗ et AC⃗ colinéaires.
• Deux vecteurs non colinéaires forment une base du plan.

## Coordonnées (repère orthonormé)
• A(xA ; yA), B(xB ; yB) : AB⃗(xB − xA ; yB − yA) ; milieu I((xA + xB)/2 ; (yA + yB)/2).
• u⃗(x ; y) : ‖u⃗‖ = √(x² + y²).
• u⃗(x ; y) et v⃗(x′ ; y′) colinéaires ⇔ xy′ − x′y = 0.

## Centre de gravité
[[schema:m2c-centre-gravite|Les trois médianes se coupent en G]]
• G est le point tel que GA⃗ + GB⃗ + GC⃗ = 0⃗.
• Si I est le milieu de [BC], alors AG⃗ = (2/3) AI⃗.
• Coordonnées : G((xA + xB + xC)/3 ; (yA + yB + yC)/3).

## Exemple résolu
A(1 ; 1), B(3 ; 5), C(4 ; 7). AB⃗(2 ; 4) et AC⃗(3 ; 6).
2 × 6 − 3 × 4 = 0 : les vecteurs sont colinéaires, donc A, B et C sont alignés.

## Pièges à éviter
• AB⃗ − AC⃗ n'est pas BC⃗ : AB⃗ − AC⃗ = AB⃗ + CA⃗ = CB⃗.
• ABCD est un parallélogramme quand AB⃗ = DC⃗ (et non AB⃗ = CD⃗).""",
questions=[
(1, "AB⃗ + BC⃗ est égal à :", "AC⃗", "CA⃗", "BA⃗", "2 AC⃗",
 "C'est la relation de Chasles : AB⃗ + BC⃗ = AC⃗."),
(1, "Dans un repère orthonormé, la norme du vecteur u⃗(3 ; 4) vaut :", "5", "7", "25", "√7",
 "‖u⃗‖ = √(3² + 4²) = √25 = 5."),
(2, "Les vecteurs u⃗(2 ; −6) et v⃗(−1 ; 3) sont :", "colinéaires, car u⃗ = −2v⃗", "orthogonaux",
 "ni colinéaires ni orthogonaux", "égaux",
 "(−2) × (−1 ; 3) = (2 ; −6) = u⃗. Ils ne sont pas orthogonaux : 2 × (−1) + (−6) × 3 = −20 ≠ 0 (critère vu au chapitre « Produit scalaire »)."),
(2, "u⃗(x ; y) et v⃗(x′ ; y′) sont colinéaires si et seulement si :", "xy′ − x′y = 0", "xx′ + yy′ = 0",
 "xy′ + x′y = 0", "x + y = x′ + y′",
 "Condition de colinéarité : le « déterminant » xy′ − x′y est nul. xx′ + yy′ = 0 traduit l'orthogonalité."),
(2, "Avec A(1 ; 2) et B(4 ; 6), les coordonnées de AB⃗ sont :", "(3 ; 4)", "(5 ; 8)", "(−3 ; −4)", "(3 ; 8)",
 "AB⃗(xB − xA ; yB − yA) = (4 − 1 ; 6 − 2) = (3 ; 4)."),
(2, "Le milieu de [AB] avec A(1 ; 2) et B(5 ; −4) est :", "(3 ; −1)", "(2 ; −3)", "(6 ; −2)", "(4 ; −6)",
 "((1 + 5)/2 ; (2 − 4)/2) = (3 ; −1)."),
(3, "G est le centre de gravité du triangle ABC et I le milieu de [BC]. Alors :", "AG⃗ = (2/3) AI⃗",
 "AG⃗ = (1/3) AI⃗", "AG⃗ = (1/2) AI⃗", "GI⃗ = (2/3) AI⃗",
 "G est situé aux deux tiers de la médiane en partant du sommet : AG⃗ = (2/3) AI⃗ et GI⃗ = (1/3) AI⃗.",
 "m2c-centre-gravite"),
(3, "Les points A(1 ; 1), B(3 ; 5) et C(4 ; 7) sont :", "alignés, car AB⃗ et AC⃗ sont colinéaires",
 "non alignés, car AB⃗ ≠ AC⃗", "les sommets d'un triangle rectangle en A", "les sommets d'un triangle isocèle",
 "AB⃗(2 ; 4), AC⃗(3 ; 6) : 2 × 6 − 3 × 4 = 0, donc les vecteurs sont colinéaires et les points alignés."),
(2, "Un vecteur unitaire colinéaire à u⃗(3 ; 4) est :", "(3/5 ; 4/5)", "(3 ; 4)", "(1/3 ; 1/4)", "(4/5 ; 3/5)",
 "On divise u⃗ par sa norme 5 : (3/5 ; 4/5), de norme √(9/25 + 16/25) = 1."),
(3, "Le centre de gravité du triangle A(0 ; 0), B(6 ; 0), C(0 ; 3) est :", "(2 ; 1)", "(3 ; 1,5)", "(6 ; 3)",
 "(2 ; 1,5)", "G((0 + 6 + 0)/3 ; (0 + 0 + 3)/3) = (2 ; 1)."),
(4, "Pour quelle valeur de k les vecteurs u⃗(1 ; 2) et v⃗(2 ; k) ne forment-ils PAS une base ?", "k = 4",
 "k = 1", "k = −4", "k = 2",
 "Ils ne forment pas une base s'ils sont colinéaires : 1 × k − 2 × 2 = 0, soit k = 4."),
(4, "A(1 ; 0), B(4 ; 1), C(5 ; 4). Le point D tel que ABCD soit un parallélogramme est :", "D(2 ; 3)",
 "D(8 ; 5)", "D(0 ; −3)", "D(2 ; 5)",
 "ABCD parallélogramme ⇔ AB⃗ = DC⃗. AB⃗(3 ; 1), donc D = C − (3 ; 1) = (2 ; 3)."),
]),
dict(
nom="Ensemble des nombres réels",
fiche="""## Les ensembles de nombres
• ℕ ⊂ ℤ ⊂ 𝔻 ⊂ ℚ ⊂ ℝ. ℚ : quotients p/q d'entiers (q ≠ 0). 𝔻 : décimaux.
• Les réels non rationnels sont les irrationnels (ℝ ∖ ℚ) : √2, √3, π…
• 1/3 est rationnel mais pas décimal (1/3 = 0,333…).

## √2 est irrationnel (raisonnement par l'absurde)
• Supposons √2 = p/q, fraction irréductible. Alors p² = 2q², donc p² est pair, donc p est pair.
• p = 2k donne 4k² = 2q², soit q² = 2k² : q est pair aussi.
• p et q pairs contredit « irréductible » : √2 n'est donc pas rationnel.

## Majorant, minorant
• M est un majorant de A si x ≤ M pour tout x de A ; m est un minorant si m ≤ x pour tout x de A.
• Un plus grand élément (maximum) est un majorant qui appartient à A.
• Exemple : A = [−1 ; 3[ a pour minimum −1, et n'a pas de maximum (3 n'appartient pas à A).

## Valeur absolue et distance
• |x| = x si x ≥ 0 ; |x| = −x si x ≤ 0. |x − a| est la distance entre x et a.
• |x − a| = r (r > 0) ⇔ x = a − r ou x = a + r.
• |x − a| ≤ r ⇔ a − r ≤ x ≤ a + r ⇔ x ∈ [a − r ; a + r].
• |x − a| > r ⇔ x < a − r ou x > a + r.
[[schema:m2c-valeur-absolue|Intervalle de centre 4 et de rayon 3]]

## Exemple résolu
[−3 ; 7] : centre a = (−3 + 7)/2 = 2 ; rayon r = (7 − (−3))/2 = 5.
Donc x ∈ [−3 ; 7] ⇔ |x − 2| ≤ 5.

## Pièges à éviter
• |−x| n'est pas toujours égal à x : |−x| = |x|.
• |2 − √5| = √5 − 2, car √5 > 2.""",
questions=[
(1, "Lequel de ces nombres est irrationnel ?", "√2", "1/3", "0,75", "√9",
 "√9 = 3, 0,75 = 3/4 et 1/3 sont rationnels ; √2 ne peut pas s'écrire p/q."),
(1, "|−7| est égal à :", "7", "−7", "1/7", "−1/7",
 "La valeur absolue d'un nombre négatif est son opposé : |−7| = 7."),
(2, "|x − 4| ≤ 3 équivaut à :", "x ∈ [1 ; 7]", "x ∈ [−1 ; 7]", "x ∈ ]1 ; 7[", "x ∈ [4 ; 7]",
 "La distance de x à 4 est au plus 3 : 4 − 3 ≤ x ≤ 4 + 3.", "m2c-valeur-absolue"),
(2, "Les solutions de |x + 2| = 5 sont :", "−7 et 3", "3 seulement", "7 et −3", "3 et 7",
 "x + 2 = 5 donne x = 3 ; x + 2 = −5 donne x = −7."),
(2, "Sur une droite graduée, la distance entre les points d'abscisses −3 et 5 est :", "8", "2", "−8", "15",
 "|5 − (−3)| = |8| = 8."),
(2, "Pour A = [−1 ; 3[, on peut affirmer que :", "−1 est le plus petit élément de A et A n'a pas de plus grand élément",
 "3 est le plus grand élément de A", "A n'a pas de plus petit élément", "−1 n'est pas un minorant de A",
 "−1 appartient à A et minore A. 3 majore A mais n'appartient pas à A : pas de maximum."),
(2, "Le nombre 1/3 appartient à :", "ℚ, mais pas à 𝔻", "𝔻", "ℤ", "ℝ ∖ ℚ",
 "1/3 est un quotient d'entiers mais son écriture décimale 0,333… est illimitée."),
(3, "Dans la preuve que √2 est irrationnel, on suppose √2 = p/q irréductible. La contradiction vient de ce que :",
 "p et q seraient tous deux pairs", "p² serait impair", "q serait nul", "√2 serait négatif",
 "p² = 2q² rend p pair, puis q pair : la fraction ne serait pas irréductible."),
(3, "|x − 1| > 2 équivaut à :", "x ∈ ]−∞ ; −1[ ∪ ]3 ; +∞[", "x ∈ ]−1 ; 3[", "x ∈ ]−∞ ; −3[ ∪ ]1 ; +∞[",
 "x ∈ [−1 ; 3]", "La distance de x à 1 dépasse 2 : x < 1 − 2 ou x > 1 + 2."),
(2, "|2 − √5| est égal à :", "√5 − 2", "2 − √5", "2 + √5", "−2 − √5",
 "√5 ≈ 2,24 > 2, donc 2 − √5 < 0 et sa valeur absolue est son opposé √5 − 2."),
(4, "L'intervalle [−3 ; 7] s'écrit |x − a| ≤ r avec :", "a = 2 et r = 5", "a = 5 et r = 2", "a = −3 et r = 7",
 "a = 2 et r = 10", "Centre (−3 + 7)/2 = 2, rayon (7 + 3)/2 = 5."),
(3, "Pour A = {x ∈ ℝ / x² < 4}, lequel de ces nombres est un majorant de A ?", "2", "1", "0", "−2",
 "A = ]−2 ; 2[. Tout nombre ≥ 2 majore A ; 1 ne majore pas A car 1,5 ∈ A."),
]),
dict(
nom="Symétries et translations",
fiche="""## Translation
• La translation de vecteur u⃗ transforme M en M′ tel que MM′⃗ = u⃗.
• En coordonnées : u⃗(a ; b), M(x ; y) → M′(x + a ; y + b).
• Si M → M′ et N → N′, alors M′N′⃗ = MN⃗.

## Symétrie centrale
• La symétrie de centre A transforme M en M′ tel que A soit le milieu de [MM′] : AM′⃗ = −AM⃗.
• En coordonnées, centre Ω(a ; b) : M′(2a − x ; 2b − y). Seul point invariant : le centre.

## Symétrie orthogonale (axiale)
• La symétrie d'axe (D) transforme M en M′ tel que (D) soit la médiatrice de [MM′].
• Les points invariants sont les points de (D).
• Axe des abscisses : (x ; y) → (x ; −y). Droite y = x : (x ; y) → (y ; x).

## Propriétés communes
• Ces transformations conservent les distances, les angles géométriques, l'alignement, les milieux,
le parallélisme et l'orthogonalité.
• L'image d'une droite est une droite (parallèle à la première pour une translation ou une symétrie centrale).
• L'image d'un cercle de centre O et de rayon r est le cercle de centre O′ (image de O) et de même rayon r.

## Images de vecteurs
• Translation : si M → M′ et N → N′, alors M′N′⃗ = MN⃗.
• Symétrie centrale : si M → M′ et N → N′, alors M′N′⃗ = −MN⃗.

## Exemple résolu
Image de M(4 ; −1) par la symétrie de centre Ω(1 ; 2) :
M′(2 × 1 − 4 ; 2 × 2 − (−1)) = (−2 ; 5). Vérification : le milieu de [MM′] est (1 ; 2).

## Pièges à éviter
• Pour une symétrie centrale, on ne « recopie » pas le vecteur : on prend son opposé.
• Une symétrie centrale conserve les longueurs mais change le sens des vecteurs : M′N′⃗ = −MN⃗.""",
questions=[
(1, "Par la translation de vecteur u⃗, M a pour image M′ si et seulement si :", "MM′⃗ = u⃗", "M′M⃗ = u⃗",
 "MM′⃗ = 2u⃗", "OM′⃗ = u⃗ pour un point O fixé", "C'est la définition : on « pousse » M du vecteur u⃗."),
(1, "M′ est l'image de M par la symétrie de centre A si :", "A est le milieu de [MM′]", "M est le milieu de [AM′]",
 "AM = 2AM′", "(AM) ⊥ (AM′)", "Définition de la symétrie centrale de centre A."),
(1, "M′ est l'image de M (M hors de (D)) par la symétrie orthogonale d'axe (D) si :", "(D) est la médiatrice de [MM′]",
 "(D) est parallèle à (MM′)", "M′ est sur (D)", "(D) passe par M et M′",
 "L'axe est la médiatrice du segment qui joint un point à son image."),
(2, "L'image de M(1 ; 4) par la translation de vecteur u⃗(2 ; −3) est :", "(3 ; 1)", "(−1 ; 7)", "(2 ; −12)", "(3 ; 7)",
 "On ajoute les coordonnées : (1 + 2 ; 4 − 3) = (3 ; 1)."),
(2, "L'image de M(4 ; −1) par la symétrie de centre Ω(1 ; 2) est :", "(−2 ; 5)", "(2,5 ; 0,5)", "(7 ; −4)", "(−4 ; 1)",
 "M′(2 × 1 − 4 ; 2 × 2 + 1) = (−2 ; 5). (2,5 ; 0,5) est le milieu de [ΩM], pas l'image."),
(2, "L'image de M(3 ; −5) par la symétrie d'axe l'axe des abscisses est :", "(3 ; 5)", "(−3 ; −5)", "(−3 ; 5)", "(5 ; 3)",
 "L'abscisse est conservée et l'ordonnée change de signe."),
(2, "L'image d'une droite (D) par une symétrie centrale est :", "une droite parallèle à (D)", "une droite perpendiculaire à (D)",
 "toujours la droite (D) elle-même", "une demi-droite",
 "Une symétrie centrale transforme une droite en une droite parallèle (confondue si elle passe par le centre)."),
(3, "Par la symétrie de centre A, M a pour image M′ et N a pour image N′. Alors :",
 "M′N′⃗ = −MN⃗", "M′N′⃗ = MN⃗", "M′N′⃗ = 2MN⃗", "M′N′ = 2MN",
 "AM′⃗ = −AM⃗ et AN′⃗ = −AN⃗, donc M′N′⃗ = AN′⃗ − AM′⃗ = −(AN⃗ − AM⃗) = −MN⃗."),
(3, "Par la translation de vecteur u⃗, M a pour image M′ et N a pour image N′. Alors :",
 "M′N′⃗ = MN⃗", "M′N′⃗ = −MN⃗", "M′N′⃗ = 2MN⃗", "MN′⃗ = u⃗",
 "Chasles : M′N′⃗ = M′M⃗ + MN⃗ + NN′⃗ = −u⃗ + MN⃗ + u⃗ = MN⃗."),
(2, "Les points invariants d'une symétrie orthogonale d'axe (D) sont :", "les points de (D)", "aucun point",
 "un seul point de (D)", "tous les points du plan", "Un point de l'axe est sa propre image ; aucun autre point ne l'est."),
(3, "Une translation de vecteur non nul transforme le cercle de centre O et de rayon 3 en :",
 "le cercle de rayon 3 dont le centre est l'image de O", "le cercle de centre O et de rayon 3", "un cercle de rayon 6",
 "un cercle de centre O et de rayon 6", "Une translation conserve les distances mais déplace le centre."),
(4, "L'image de M(2 ; 5) par la symétrie d'axe la droite d'équation y = x est :", "(5 ; 2)", "(−2 ; 5)", "(2 ; −5)", "(−5 ; −2)",
 "La symétrie d'axe y = x échange abscisse et ordonnée."),
]),
dict(
nom="Généralités sur les fonctions",
fiche="""## Définitions
• Une fonction f de ℝ dans ℝ associe à chaque réel x de son ensemble de définition Df une seule image f(x).
• Si f(x) = y, x est un antécédent de y. Un réel peut avoir 0, 1 ou plusieurs antécédents.
• Image directe de A : f(A) = {f(x) / x ∈ A}. Image réciproque de B : ensemble des x tels que f(x) ∈ B.

## Ensemble de définition
• Un quotient exige un dénominateur non nul : 1/(x − 2) est définie sur ℝ ∖ {2}.
• Une racine carrée exige un radicande positif : √(x + 5) est définie sur [−5 ; +∞[.

## Sens de variation
• f est croissante sur I si, pour a < b dans I, f(a) ≤ f(b) ; décroissante si f(a) ≥ f(b).
• f est constante sur I si f(a) = f(b) pour tous a, b de I.
• M est le maximum de f sur I si f(x) ≤ M pour tout x de I et si M est atteint.

## Parité
• f est paire si Df est symétrique par rapport à 0 et f(−x) = f(x) : courbe symétrique par rapport à (Oy).
• f est impaire si Df est symétrique par rapport à 0 et f(−x) = −f(x) : courbe symétrique par rapport à l'origine O.

## Égalité de deux fonctions
• f et g sont égales sur E si elles sont définies sur E et f(x) = g(x) pour tout x de E.
• (x² − 1)/(x − 1) et x + 1 sont égales sur ℝ ∖ {1}, mais pas sur ℝ : la première n'est pas définie en 1.

## Exemple résolu
f(x) = 3 − (x − 1)². Comme (x − 1)² ≥ 0, f(x) ≤ 3 pour tout x, et f(1) = 3.
Donc f admet sur ℝ un maximum égal à 3, atteint en x = 1.

## Pièges à éviter
• « Antécédent » et « image » ne s'échangent pas : on calcule l'image, on résout pour l'antécédent.
• √(4 − 2x) est définie quand 4 − 2x ≥ 0, c'est-à-dire x ≤ 2 (le sens change en divisant par −2).""",
questions=[
(1, "Pour f(x) = x² − 3, l'image de −2 est :", "1", "−7", "7", "−1",
 "f(−2) = (−2)² − 3 = 4 − 3 = 1."),
(2, "L'ensemble de définition de g(x) = √(x + 5) est :", "[−5 ; +∞[", "]−5 ; +∞[", "[5 ; +∞[", "ℝ",
 "Il faut x + 5 ≥ 0, soit x ≥ −5 (−5 compris, car √0 = 0)."),
(2, "L'ensemble de définition de h(x) = 1/(x − 2) est :", "ℝ ∖ {2}", "ℝ ∖ {−2}", "]2 ; +∞[", "ℝ",
 "Le dénominateur s'annule pour x = 2, seule valeur interdite."),
(2, "Par f(x) = x², les antécédents de 4 sont :", "−2 et 2", "16", "2 seulement", "aucun",
 "x² = 4 ⇔ x = 2 ou x = −2."),
(2, "f est croissante sur un intervalle I signifie : pour tous a et b de I,", "si a < b alors f(a) ≤ f(b)",
 "si a < b alors f(a) > f(b)", "f(a) = f(b)", "f(a) ≥ 0",
 "Une fonction croissante conserve l'ordre."),
(2, "Par f(x) = x², l'image réciproque de l'intervalle [0 ; 4] est :", "[−2 ; 2]", "[0 ; 16]", "[0 ; 2]", "[−4 ; 4]",
 "On cherche les x tels que 0 ≤ x² ≤ 4, soit −2 ≤ x ≤ 2."),
(2, "f(x) = (x² − 1)/(x − 1) et g(x) = x + 1. Alors :", "f et g sont égales sur ℝ ∖ {1} mais pas sur ℝ",
 "f et g sont égales sur ℝ", "f et g ne sont égales en aucun point", "f et g ont le même ensemble de définition",
 "f n'est pas définie en 1 ; pour x ≠ 1, (x² − 1)/(x − 1) = x + 1."),
(3, "Sur ℝ, la fonction f(x) = 3 − (x − 1)² admet :", "un maximum égal à 3, atteint en x = 1", "un minimum égal à 3",
 "un maximum égal à 1, atteint en x = 3", "ni maximum ni minimum",
 "(x − 1)² ≥ 0 donc f(x) ≤ 3, avec égalité pour x = 1."),
(3, "L'ensemble de définition de f(x) = √(4 − 2x) est :", "]−∞ ; 2]", "[2 ; +∞[", "]−∞ ; 2[", "]−∞ ; −2]",
 "4 − 2x ≥ 0 ⇔ −2x ≥ −4 ⇔ x ≤ 2 (on divise par −2 : le sens change)."),
(1, "Par une fonction f, un réel x de l'ensemble de définition a :", "une seule image", "au plus deux images",
 "exactement deux images", "aucune image", "Par définition, une fonction associe à chaque x une unique image."),
(3, "L'ensemble de définition de f(x) = 1/(x² − 9) est :", "ℝ ∖ {−3 ; 3}", "ℝ ∖ {3}", "ℝ ∖ {9}", "]−3 ; 3[",
 "x² − 9 = 0 ⇔ x = 3 ou x = −3 : deux valeurs interdites."),
(4, "La fonction f(x) = x³ − x, définie sur ℝ, est :", "impaire", "paire", "ni paire ni impaire", "constante",
 "f(−x) = −x³ + x = −(x³ − x) = −f(x) : f est impaire."),
]),
dict(
nom="Droites et plans de l'espace",
fiche="""## Règles de base (axiomes)
• Par deux points distincts passe une seule droite.
• Par trois points non alignés passe un seul plan. Un plan est aussi défini par deux droites sécantes,
ou par deux droites strictement parallèles, ou par une droite et un point hors de cette droite.
• Si deux points d'une droite sont dans un plan, toute la droite est dans ce plan.

## Positions relatives
• Deux droites : coplanaires (sécantes ou parallèles) ou non coplanaires (ni parallèles ni sécantes).
• Une droite et un plan : droite incluse, sécante (un seul point commun) ou strictement parallèle.
• Deux plans : confondus, strictement parallèles, ou sécants suivant une droite.

## Parallélisme
• Une droite est parallèle à un plan si elle est parallèle à une droite de ce plan.
• Deux plans sont parallèles si l'un contient deux droites sécantes parallèles à l'autre.
• Si deux plans sont parallèles, tout plan qui coupe l'un coupe l'autre, et les droites d'intersection sont parallèles.
• Théorème du toit : si (d) ⊂ P et (d′) ⊂ Q sont parallèles et si P et Q se coupent suivant (Δ), alors (Δ) // (d).

## Le cube, figure de référence
[[schema:m2c-cube|Cube ABCDEFGH : les arêtes cachées sont en pointillés]]
• Les faces opposées sont dans des plans parallèles : (ABC) // (EFG).
• (EG) // (AC) car ACGE est un rectangle ; donc (EG) est parallèle au plan (ABC).
• (AE) et (BC) sont non coplanaires.

## Exemple résolu
Intersection des plans (ABF) et (BCG) du cube : B et F appartiennent aux deux plans.
Les plans sont distincts et sécants, donc leur intersection est la droite (BF).

## Pièges à éviter
• Dans l'espace, deux droites qui ne se coupent pas ne sont pas forcément parallèles.
• Sur un dessin en perspective, deux droites qui semblent se croiser ne se coupent pas forcément.""",
questions=[
(1, "Combien de plans passent par trois points non alignés ?", "un seul", "aucun", "deux", "une infinité",
 "Trois points non alignés définissent un unique plan."),
(1, "Deux droites de l'espace non coplanaires sont :", "ni parallèles ni sécantes", "forcément parallèles",
 "forcément sécantes", "confondues", "Deux droites parallèles ou sécantes sont toujours coplanaires."),
(2, "Dans le cube ABCDEFGH, les droites (EG) et (AC) sont :", "parallèles", "sécantes", "non coplanaires", "confondues",
 "ACGE est un rectangle : ses côtés opposés (EG) et (AC) sont parallèles.", "m2c-cube"),
(2, "Dans le cube ABCDEFGH, les droites (AE) et (BC) sont :", "non coplanaires", "sécantes en B", "parallèles",
 "sécantes en A", "(AE) est verticale et passe par A ; (BC) est dans le plan du bas sans passer par A : elles ne se rencontrent pas et ne sont pas parallèles.",
 "m2c-cube"),
(2, "Dans le cube ABCDEFGH, la droite (EG) et le plan (ABC) :", "sont parallèles", "se coupent en un seul point",
 "(EG) est incluse dans (ABC)", "sont perpendiculaires",
 "(EG) est parallèle à (AC), droite du plan (ABC) : elle est donc parallèle à ce plan.", "m2c-cube"),
(2, "Dans le cube ABCDEFGH, les plans (ABC) et (EFG) sont :", "strictement parallèles", "sécants suivant (AE)",
 "confondus", "sécants suivant (AB)", "Ce sont les plans de deux faces opposées du cube."),
(3, "Une droite (d) est parallèle à une droite (d′) contenue dans un plan P. Alors :", "(d) est parallèle au plan P",
 "(d) coupe P en un point", "(d) est perpendiculaire à P", "(d) et (d′) sont non coplanaires",
 "C'est le critère de parallélisme d'une droite et d'un plan."),
(3, "Deux plans strictement parallèles sont coupés par un troisième plan. Les deux droites d'intersection sont :",
 "parallèles", "sécantes", "non coplanaires", "perpendiculaires",
 "Elles sont dans le même plan sécant et n'ont aucun point commun : elles sont parallèles."),
(3, "Dans le cube ABCDEFGH, l'intersection des plans (ABF) et (BCG) est :", "la droite (BF)", "la droite (AB)",
 "la droite (BC)", "le point B seul", "B et F sont communs aux deux faces, et deux plans sécants se coupent suivant une droite."),
(4, "(d) ⊂ P et (d′) ⊂ Q sont parallèles, et les plans P et Q se coupent suivant (Δ). Alors :", "(Δ) est parallèle à (d)",
 "(Δ) est perpendiculaire à (d)", "(Δ) coupe (d) en un point", "P et Q sont parallèles",
 "C'est le théorème du toit."),
(2, "Deux plans distincts et non parallèles ont pour intersection :", "une droite", "un point", "aucun point", "deux droites",
 "Deux plans sécants se coupent toujours suivant une droite."),
(4, "Dans le cube ABCDEFGH, les diagonales (AG) et (EC) sont :", "sécantes au centre du cube", "parallèles",
 "non coplanaires", "confondues",
 "Elles sont les diagonales du rectangle ACGE : elles se coupent en leur milieu, le centre du cube."),
]),
dict(
nom="Polynômes et fractions rationnelles",
fiche="""## Polynômes
• P(x) = aₙxⁿ + … + a₁x + a₀ avec aₙ ≠ 0 : P est de degré n. d°(P × Q) = d°P + d°Q.
• α est un zéro (une racine) de P si P(α) = 0. Alors P(x) = (x − α)Q(x), avec d°Q = d°P − 1.
• Deux polynômes sont égaux si leurs coefficients de même degré sont égaux.

## Identités remarquables
• (a + b)² = a² + 2ab + b² ; (a − b)² = a² − 2ab + b² ; a² − b² = (a − b)(a + b).
• a³ − b³ = (a − b)(a² + ab + b²) ; a³ + b³ = (a + b)(a² − ab + b²).

## Trinôme du second degré ax² + bx + c (a ≠ 0)
• Forme canonique : ax² + bx + c = a(x + b/(2a))² + c − b²/(4a). Exemple : 2x² + x + 3 = 2(x + 1/4)² + 23/8.
• Signe : si la forme canonique permet de factoriser, le trinôme a le signe de a à l'extérieur des racines
et le signe contraire entre les racines ; sinon (a(x + …)² + nombre de même signe que a), il garde le signe de a.
• Exemple : x² − 6x + 5 = (x − 3)² − 4 = (x − 1)(x − 5), négatif sur ]1 ; 5[.

## Factoriser par x − α
• Méthode 1 : division euclidienne de P(x) par x − α.
• Méthode 2 : coefficients indéterminés. Exemple : P(x) = 2x³ + x² − 5x + 2, P(1) = 0.
On pose P(x) = (x − 1)(ax² + bx + c) : a = 2, c = −2, et b − a = 1 donne b = 3.
P(x) = (x − 1)(2x² + 3x − 2).

## Fractions rationnelles
• F(x) = P(x)/Q(x) est définie pour Q(x) ≠ 0.
• On simplifie après avoir factorisé, en gardant les valeurs interdites :
(x² − 1)/(x² + x) = (x − 1)(x + 1)/(x(x + 1)) = (x − 1)/x, pour x ≠ 0 et x ≠ −1.

## Pièges à éviter
• (a − b)³ n'est pas a³ − b³.
• Après simplification, on garde les valeurs interdites de la fraction de départ.""",
questions=[
(1, "Le degré de P(x) = 3x⁴ − x + 2 est :", "4", "3", "2", "5",
 "Le plus grand exposant de x (avec un coefficient non nul) est 4."),
(1, "Le produit d'un polynôme de degré 2 par un polynôme de degré 3 est de degré :", "5", "6", "3", "1",
 "d°(PQ) = d°P + d°Q = 2 + 3 = 5."),
(2, "P(x) = x³ − 2x² − x + 2 vérifie P(1) = 0. On peut donc écrire :", "P(x) = (x − 1)Q(x) avec Q de degré 2",
 "P(x) = (x − 1) + Q(x)", "P(x) = (x − 1)Q(x) avec Q de degré 3", "P(x) = x × Q(x)",
 "Si 1 est zéro de P, P est factorisable par x − 1, et le quotient a un degré de moins."),
(2, "Une factorisation de x³ − 2x² − x + 2 est :", "(x − 1)(x + 1)(x − 2)", "(x − 1)²(x + 2)", "(x + 1)(x − 1)(x + 2)",
 "(x − 1)(x − 2)(x − 3)", "(x − 1)(x + 1) = x² − 1, puis (x² − 1)(x − 2) = x³ − 2x² − x + 2."),
(2, "a³ − b³ est égal à :", "(a − b)(a² + ab + b²)", "(a − b)³", "(a − b)(a² − ab + b²)", "(a + b)(a² − ab + b²)",
 "Identité remarquable du troisième degré ; (a + b)(a² − ab + b²) donne a³ + b³."),
(2, "La forme canonique de x² − 6x + 5 est :", "(x − 3)² − 4", "(x − 3)² + 5", "(x + 3)² − 4", "(x − 6)² − 31",
 "(x − 3)² = x² − 6x + 9, donc x² − 6x + 5 = (x − 3)² − 9 + 5 = (x − 3)² − 4."),
(3, "x² − 6x + 5 est strictement négatif pour x dans :", "]1 ; 5[", "]−∞ ; 1[ ∪ ]5 ; +∞[", "]−5 ; −1[", "[1 ; 5]",
 "x² − 6x + 5 = (x − 1)(x − 5) : signe de a = 1 > 0 à l'extérieur des racines, négatif entre elles (bornes exclues)."),
(2, "La fraction F(x) = (x + 1)/(x² − 4) est définie sur :", "ℝ ∖ {−2 ; 2}", "ℝ ∖ {−1}", "ℝ ∖ {4}", "ℝ ∖ {2}",
 "x² − 4 = 0 ⇔ x = 2 ou x = −2."),
(3, "(x² − 1)/(x² + x) se simplifie en :", "(x − 1)/x, pour x ≠ 0 et x ≠ −1", "(x + 1)/x, pour x ≠ 0",
 "x − 1 pour tout réel x", "−1/x pour x ≠ 0",
 "(x − 1)(x + 1)/(x(x + 1)) = (x − 1)/x, en gardant les valeurs interdites 0 et −1."),
(3, "Le quotient de la division de x³ − 1 par x − 1 est :", "x² + x + 1", "x² − x + 1", "x² + 1", "x² − 1",
 "x³ − 1 = (x − 1)(x² + x + 1) : c'est a³ − b³ avec a = x et b = 1."),
(4, "P(x) = 2x³ + x² − 5x + 2 = (x − 1)Q(x). Alors Q(x) est égal à :", "2x² + 3x − 2", "2x² − 3x − 2", "2x² + 3x + 2",
 "2x² + x − 2", "Avec Q = ax² + bx + c : a = 2, −c = 2 donc c = −2, et b − a = 1 donc b = 3."),
(4, "Le trinôme 2x² + x + 3 :", "est strictement positif pour tout réel x", "s'annule pour deux valeurs de x",
 "change de signe en x = 0", "est négatif pour x < 0",
 "Forme canonique : 2x² + x + 3 = 2(x + 1/4)² + 23/8. Comme 2(x + 1/4)² ≥ 0, le trinôme est toujours ≥ 23/8 > 0."),
]),
dict(
nom="Angles inscrits",
fiche="""## Angle inscrit, angle au centre
• Un angle inscrit dans un cercle a son sommet sur le cercle ; ses côtés coupent le cercle.
• L'angle au centre a pour sommet le centre O du cercle.
• Un angle inscrit mesure la moitié de l'angle au centre qui intercepte le même arc.
[[schema:m2c-angle-inscrit|L'angle inscrit en M vaut la moitié de l'angle au centre en O]]

## Conséquences
• Deux angles inscrits qui interceptent le même arc ont la même mesure.
• S'ils interceptent deux arcs complémentaires (de part et d'autre de la corde), ils sont supplémentaires.
• Dans un quadrilatère inscrit dans un cercle, les angles opposés sont supplémentaires.
• Un angle inscrit qui intercepte un demi-cercle est droit.
• Angle entre la tangente en A et la corde [AB] : il vaut la moitié de l'angle au centre AOB.

## Arc capable
• L'ensemble des points M tels que l'angle AMB = θ (0 < θ < 180°) est la réunion de deux arcs
de cercle d'extrémités A et B, symétriques par rapport à (AB), A et B exclus.
• Pour θ = 90°, c'est le cercle de diamètre [AB] privé de A et B.

## Radian
• 180° = π rad. Degrés → radians : multiplier par π/180. 60° = π/3 ; 135° = 3π/4.

## Relations dans un triangle (côtés a, b, c opposés à A, B, C)
• Aire : S = ½ bc sin A.
• Loi des sinus : a/sin A = b/sin B = c/sin C = 2R (R : rayon du cercle circonscrit).

## Exemple résolu
a = 6 et A = 30° : 2R = 6/sin 30° = 6/0,5 = 12, donc R = 6.

## Pièges à éviter
• Ne pas confondre 2R et R dans la loi des sinus.
• L'angle au centre est le double de l'angle inscrit, et non l'inverse.""",
questions=[
(1, "Un angle au centre mesure 80°. L'angle inscrit qui intercepte le même arc mesure :", "40°", "80°", "160°", "100°",
 "L'angle inscrit vaut la moitié de l'angle au centre."),
(1, "Deux angles inscrits qui interceptent le même arc sont :", "égaux", "supplémentaires", "complémentaires",
 "toujours droits", "Ils valent tous deux la moitié du même angle au centre."),
(2, "Sur la figure, l'angle au centre AOB mesure 110°. L'angle inscrit AMB mesure :", "55°", "110°", "220°", "70°",
 "AMB = ½ × AOB = 55°.", "m2c-angle-inscrit"),
(2, "Un angle inscrit qui intercepte un demi-cercle mesure :", "90°", "180°", "45°", "60°",
 "L'angle au centre correspondant est plat (180°), donc l'angle inscrit vaut 90°."),
(2, "60° exprimé en radians vaut :", "π/3", "π/6", "2π/3", "3π",
 "60 × π/180 = π/3."),
(2, "3π/4 radians exprimé en degrés vaut :", "135°", "45°", "270°", "120°",
 "3π/4 × 180/π = 3 × 45 = 135°."),
(3, "ABCD est un quadrilatère inscrit dans un cercle, avec Â = 70°. Alors Ĉ mesure :", "110°", "70°", "140°", "35°",
 "Les angles opposés d'un quadrilatère inscrit sont supplémentaires : 180° − 70° = 110°."),
(3, "Dans le triangle ABC, AC = 6, AB = 5 et Â = 30°. Son aire vaut :", "7,5", "15", "30", "7,5√3",
 "S = ½ × 6 × 5 × sin 30° = ½ × 30 × ½ = 7,5."),
(3, "Dans un triangle, a = 6 et Â = 30°. Le rayon du cercle circonscrit vaut :", "6", "3", "12", "6√3",
 "a/sin A = 2R : 6/0,5 = 12 = 2R, donc R = 6."),
(3, "La tangente en A au cercle de centre O et la corde [AB] forment un angle aigu ; l'angle au centre AOB vaut 100°. Cet angle aigu mesure :",
 "50°", "100°", "80°", "200°", "L'angle tangente-corde vaut la moitié de l'angle au centre qui intercepte le même arc."),
(4, "L'ensemble des points M du plan tels que l'angle AMB = 90° est :", "le cercle de diamètre [AB] privé de A et B",
 "la médiatrice de [AB]", "le cercle de centre A passant par B", "un seul arc de cercle d'extrémités A et B",
 "Arc capable de 90° : les deux arcs symétriques forment le cercle de diamètre [AB]."),
(4, "Dans un triangle, a = 4, Â = 30° et B̂ = 45°. Le côté b vaut :", "4√2", "2√2", "4√3", "8",
 "b = a × sin B / sin A = 4 × (√2/2)/(1/2) = 4√2."),
]),
dict(
nom="Angles orientés et trigonométrie",
fiche="""## Angles orientés
• Un couple de vecteurs non nuls (u⃗, v⃗) a une infinité de mesures, égales à 2kπ près.
• La mesure principale est l'unique mesure dans ]−π ; π].
• Exemple : 17π/4 = π/4 + 4π, donc la mesure principale est π/4.
• Relation de Chasles : (u⃗, v⃗) + (v⃗, w⃗) = (u⃗, w⃗) (à 2π près). (v⃗, u⃗) = −(u⃗, v⃗).

## Cercle trigonométrique
• Cercle de centre O, de rayon 1, orienté dans le sens direct (inverse des aiguilles d'une montre).
• Le point M associé au réel α a pour coordonnées (cos α ; sin α).
[[schema:m2c-cercle-trigo|Point associé à 2π/3 sur le cercle trigonométrique]]

## Formules
• cos²α + sin²α = 1 ; −1 ≤ cos α ≤ 1 ; −1 ≤ sin α ≤ 1.
• tan α = sin α / cos α (cos α ≠ 0) ; 1 + tan²α = 1/cos²α.
• cos(−α) = cos α ; sin(−α) = −sin α.
• cos(π − α) = −cos α ; sin(π − α) = sin α.

## Valeurs remarquables
• cos 0 = 1, sin 0 = 0 ; cos π/6 = √3/2, sin π/6 = 1/2 ; cos π/4 = sin π/4 = √2/2.
• cos π/3 = 1/2, sin π/3 = √3/2 ; cos π/2 = 0, sin π/2 = 1.

## Exemple résolu
sin x = 3/5 avec x ∈ [0 ; π/2]. cos²x = 1 − 9/25 = 16/25. Comme cos x ≥ 0 sur cet intervalle, cos x = 4/5.
Alors tan x = (3/5)/(4/5) = 3/4.

## Pièges à éviter
• Une mesure principale est dans ]−π ; π] : 4π/3 ne convient pas (on écrit −2π/3).
• Le signe de cos x se choisit grâce à l'intervalle où se trouve x.""",
questions=[
(1, "Pour tout réel α, cos²α + sin²α est égal à :", "1", "0", "2", "tan²α",
 "M(cos α ; sin α) est sur le cercle de rayon 1."),
(1, "La mesure principale de 7π/3 est :", "π/3", "7π/3", "−π/3", "2π/3",
 "7π/3 − 2π = π/3, qui est dans ]−π ; π]."),
(2, "La mesure principale de 17π/4 est :", "π/4", "−π/4", "3π/4", "π/2",
 "17π/4 − 4π = 17π/4 − 16π/4 = π/4."),
(2, "La mesure principale de −5π/3 est :", "π/3", "−π/3", "2π/3", "5π/3",
 "−5π/3 + 2π = π/3."),
(2, "D'après la figure, cos(2π/3) est égal à :", "−1/2", "1/2", "√3/2", "−√3/2",
 "L'abscisse du point M associé à 2π/3 est −1/2 ; son ordonnée √3/2 est le sinus.", "m2c-cercle-trigo"),
(2, "Pour tout réel α, sin(−α) est égal à :", "−sin α", "sin α", "cos α", "−cos α",
 "Les points associés à α et −α sont symétriques par rapport à l'axe des abscisses : l'ordonnée change de signe."),
(2, "cos(π/6) est égal à :", "√3/2", "1/2", "√2/2", "√3",
 "Valeur remarquable : cos π/6 = √3/2 et sin π/6 = 1/2."),
(3, "sin x = 3/5 et x ∈ [0 ; π/2]. Alors cos x est égal à :", "4/5", "−4/5", "2/5", "16/25",
 "cos²x = 1 − 9/25 = 16/25, et cos x ≥ 0 sur [0 ; π/2], donc cos x = 4/5."),
(3, "sin x = 3/5 et cos x = 4/5. Alors tan x est égal à :", "3/4", "4/3", "12/25", "7/5",
 "tan x = sin x / cos x = (3/5)/(4/5) = 3/4."),
(3, "tan x = 2 (avec cos x ≠ 0). Alors cos²x est égal à :", "1/5", "1/4", "5", "1/3",
 "1 + tan²x = 1/cos²x : 1 + 4 = 5, donc cos²x = 1/5."),
(3, "Pour tout réel x, cos(π − x) est égal à :", "−cos x", "cos x", "sin x", "−sin x",
 "Les points associés à x et π − x sont symétriques par rapport à l'axe des ordonnées."),
(4, "(u⃗, v⃗) = π/3 et (v⃗, w⃗) = π/2. Une mesure de (u⃗, w⃗) est :", "5π/6", "π/6", "−π/6", "5π/3",
 "Chasles : (u⃗, w⃗) = (u⃗, v⃗) + (v⃗, w⃗) = π/3 + π/2 = 5π/6."),
]),
dict(
nom="Statistiques",
fiche="""## Vocabulaire
• Population : ensemble étudié ; individu : chaque élément ; caractère : ce que l'on étudie.
• Un caractère quantitatif peut être discret (valeurs isolées) ou continu (regroupé en classes [a ; b[).
• Centre d'une classe [a ; b[ : (a + b)/2. Fréquence = effectif / effectif total N.

## Effectifs cumulés
• Effectif cumulé croissant (ECC) d'une valeur : nombre d'individus dont la valeur est inférieure ou égale
(pour des classes : inférieure à la borne supérieure).
• Effectif cumulé décroissant (ECD) : nombre d'individus de valeur supérieure ou égale.
• On représente une série continue par un histogramme et par les polygones des effectifs cumulés.

## Paramètres de position
• Mode : valeur (ou classe) de plus grand effectif.
• Moyenne : x̄ = (n₁x₁ + n₂x₂ + … + nₚxₚ)/N (avec les centres des classes pour une série continue).
• Médiane Me : valeur qui partage la série ordonnée en deux groupes de même effectif.

## Exemple résolu (temps de trajet, en min, de 40 élèves d'Abobo)
Classes [0 ; 10[ : 12 ; [10 ; 20[ : 18 ; [20 ; 30[ : 10. ECC : 12 ; 30 ; 40.
[[schema:m2c-ecc-mediane|Lecture graphique de la médiane]]
• N/2 = 20 est atteint dans [10 ; 20[. Interpolation : Me = 10 + 10 × (20 − 12)/(30 − 12) ≈ 14,4 min.
• Moyenne : (12 × 5 + 18 × 15 + 10 × 25)/40 = 580/40 = 14,5 min.

## Paramètres de dispersion
• Écart moyen : moyenne des |xᵢ − x̄|.
• Variance : V = (1/N) Σ nᵢ(xᵢ − x̄)².
• Écart type : σ = √V. Plus σ est grand, plus les valeurs sont dispersées autour de la moyenne.

## Pièges à éviter
• Pour la médiane, on range d'abord les valeurs dans l'ordre croissant.
• La moyenne des écarts (xᵢ − x̄) est toujours nulle : c'est pourquoi on utilise |xᵢ − x̄| ou (xᵢ − x̄)².""",
questions=[
(1, "Le mode de la série 8 ; 10 ; 10 ; 12 ; 14 ; 10 ; 8 est :", "10", "8", "14", "12",
 "10 apparaît trois fois : c'est la valeur la plus fréquente."),
(1, "Dans une enquête sur la taille des élèves d'une classe, le caractère étudié est :", "la taille", "les élèves",
 "la classe", "le nombre d'élèves", "La population est l'ensemble des élèves ; le caractère est la taille."),
(2, "Notes 6 ; 9 ; 12 ; 13 d'effectifs respectifs 2 ; 3 ; 4 ; 1. La moyenne vaut :", "10", "10,5", "9,5", "11",
 "(2 × 6 + 3 × 9 + 4 × 12 + 1 × 13)/10 = (12 + 27 + 48 + 13)/10 = 100/10 = 10."),
(2, "La médiane de la série 3 ; 7 ; 8 ; 12 ; 15 ; 20 est :", "10", "8", "12", "10,8",
 "Six valeurs rangées : la médiane est la moyenne des 3e et 4e, (8 + 12)/2 = 10."),
(2, "Dans une classe de 40 élèves, 12 viennent à pied. La fréquence correspondante est :", "30 %", "12 %", "40 %", "28 %",
 "12/40 = 0,3 = 30 %."),
(2, "D'après le polygone, combien d'élèves ont un temps de trajet inférieur à 20 min ?", "30", "18", "12", "20",
 "L'effectif cumulé croissant au point d'abscisse 20 vaut 30.", "m2c-ecc-mediane"),
(3, "D'après le polygone, la médiane obtenue par interpolation linéaire vaut environ :", "14,4 min", "15 min",
 "20 min", "12 min", "Me = 10 + 10 × (20 − 12)/(30 − 12) = 10 + 80/18 ≈ 14,4.", "m2c-ecc-mediane"),
(3, "Classes [0 ; 10[, [10 ; 20[, [20 ; 30[ d'effectifs 12, 18 et 10. La moyenne vaut :", "14,5", "15", "13,3", "14,4",
 "On utilise les centres 5, 15, 25 : (60 + 270 + 250)/40 = 580/40 = 14,5."),
(3, "La variance de la série 2 ; 4 ; 6 ; 8 est :", "5", "20", "√5", "25",
 "x̄ = 5. V = ((−3)² + (−1)² + 1² + 3²)/4 = 20/4 = 5."),
(2, "Une série a pour variance 16. Son écart type vaut :", "4", "16", "8", "256",
 "σ = √V = √16 = 4."),
(4, "L'écart type de la série 5 ; 5 ; 11 ; 11 est :", "3", "9", "6", "√3",
 "x̄ = 8 ; les écarts sont −3, −3, 3, 3. V = (9 + 9 + 9 + 9)/4 = 9, donc σ = √9 = 3."),
(2, "L'écart moyen d'une série de moyenne x̄ est la moyenne des nombres :", "|xᵢ − x̄|", "xᵢ − x̄", "(xᵢ − x̄)²", "xᵢ²",
 "On prend les écarts en valeur absolue ; la moyenne des carrés des écarts est la variance."),
]),
dict(
nom="Produit scalaire",
fiche="""## Définitions
• u⃗ · v⃗ = ‖u⃗‖ × ‖v⃗‖ × cos(u⃗, v⃗) (et 0 si l'un des vecteurs est nul).
• Projection : si H est le projeté orthogonal de C sur (AB), AB⃗ · AC⃗ = AB⃗ · AH⃗.
Ce produit vaut AB × AH si AB⃗ et AH⃗ sont de même sens, −AB × AH sinon.
[[schema:m2c-projection|Produit scalaire et projection orthogonale]]
• Forme analytique (base orthonormée) : u⃗(x ; y), v⃗(x′ ; y′) : u⃗ · v⃗ = xx′ + yy′.

## Propriétés
• u⃗ ⊥ v⃗ ⇔ u⃗ · v⃗ = 0. u⃗² = u⃗ · u⃗ = ‖u⃗‖².
• (u⃗ + v⃗)² = u⃗² + 2u⃗ · v⃗ + v⃗² ; (u⃗ − v⃗)² = u⃗² − 2u⃗ · v⃗ + v⃗² ; (u⃗ + v⃗)·(u⃗ − v⃗) = u⃗² − v⃗².

## Relations métriques dans un triangle
• Al-Kashi : a² = b² + c² − 2bc cos A (généralise Pythagore).
• Théorème de la médiane (I milieu de [BC]) : AB² + AC² = 2AI² + BC²/2.

## Cercle
• Cercle de centre Ω(a ; b) et de rayon r : (x − a)² + (y − b)² = r²,
soit x² + y² − 2ax − 2by + c = 0 avec c = a² + b² − r².
• M est sur le cercle de diamètre [AB] ⇔ MA⃗ · MB⃗ = 0.

## Exemple résolu
x² + y² − 4x + 6y − 12 = 0 ⇔ (x − 2)² − 4 + (y + 3)² − 9 − 12 = 0 ⇔ (x − 2)² + (y + 3)² = 25.
C'est le cercle de centre (2 ; −3) et de rayon 5.

## Pièges à éviter
• Le produit scalaire est un nombre, pas un vecteur.
• Si l'angle est obtus, le produit scalaire est négatif.""",
questions=[
(1, "‖u⃗‖ = 2, ‖v⃗‖ = 3 et (u⃗, v⃗) = π/3. Alors u⃗ · v⃗ vaut :", "3", "6", "3√3", "1,5",
 "u⃗ · v⃗ = 2 × 3 × cos(π/3) = 6 × ½ = 3."),
(1, "Deux vecteurs non nuls u⃗ et v⃗ sont orthogonaux si et seulement si :", "u⃗ · v⃗ = 0", "u⃗ · v⃗ = 1",
 "‖u⃗‖ = ‖v⃗‖", "u⃗ = −v⃗", "C'est la caractérisation de l'orthogonalité par le produit scalaire."),
(2, "u⃗(2 ; −1) et v⃗(3 ; 4) dans une base orthonormée. u⃗ · v⃗ vaut :", "2", "10", "−2", "(6 ; −4)",
 "xx′ + yy′ = 2 × 3 + (−1) × 4 = 6 − 4 = 2."),
(2, "u⃗(2 ; k) et v⃗(3 ; −6) sont orthogonaux pour :", "k = 1", "k = −1", "k = 4", "k = −4",
 "2 × 3 + k × (−6) = 0 ⇔ 6 − 6k = 0 ⇔ k = 1."),
(2, "Sur la figure, AB = 6 et AH = 2 (H projeté orthogonal de C sur (AB)). AB⃗ · AC⃗ vaut :", "12", "8", "3", "36",
 "AB⃗ · AC⃗ = AB⃗ · AH⃗ = 6 × 2 = 12 (même sens).", "m2c-projection"),
(2, "‖u⃗‖ = 3, ‖v⃗‖ = 4 et u⃗ · v⃗ = 2. Alors ‖u⃗ + v⃗‖² vaut :", "29", "25", "49", "27",
 "‖u⃗ + v⃗‖² = 9 + 2 × 2 + 16 = 29."),
(3, "Dans le triangle ABC, AC = 5, AB = 8 et Â = 60°. BC vaut :", "7", "√89", "√129", "49",
 "Al-Kashi : BC² = 25 + 64 − 2 × 5 × 8 × ½ = 89 − 40 = 49, donc BC = 7."),
(3, "Triangle ABC avec AB = 6, AC = 8, BC = 10 et I milieu de [BC]. AI vaut :", "5", "7", "25", "√50",
 "AB² + AC² = 2AI² + BC²/2 : 100 = 2AI² + 50, donc AI² = 25 et AI = 5."),
(3, "Le cercle d'équation x² + y² − 4x + 6y − 12 = 0 a pour centre et rayon :", "(2 ; −3) et 5", "(−2 ; 3) et 5",
 "(2 ; −3) et 25", "(4 ; −6) et 12",
 "(x − 2)² + (y + 3)² = 4 + 9 + 12 = 25 : centre (2 ; −3), rayon √25 = 5."),
(3, "M appartient au cercle de diamètre [AB] si et seulement si :", "MA⃗ · MB⃗ = 0", "MA = MB",
 "MA⃗ + MB⃗ = 0⃗", "MA⃗ · MB⃗ = AB²", "L'angle AMB est droit (ou M = A, ou M = B) : le produit scalaire est nul."),
(4, "AB = 4, AC = 5 et l'angle BAC mesure 120°. AB⃗ · AC⃗ vaut :", "−10", "10", "−10√3", "20",
 "4 × 5 × cos 120° = 20 × (−½) = −10 : l'angle est obtus, le produit est négatif."),
(4, "Dans une base orthonormée, l'angle géométrique entre u⃗(1 ; 1) et v⃗(1 ; 0) mesure :", "π/4", "π/2", "π/3", "π/6",
 "cos θ = (u⃗ · v⃗)/(‖u⃗‖ ‖v⃗‖) = 1/(√2 × 1) = √2/2, donc θ = π/4."),
]),
dict(
nom="Équations et inéquations dans ℝ",
fiche="""## Équations équivalentes
• Deux équations sont équivalentes si elles ont le même ensemble de solutions.
• On obtient une équation équivalente en ajoutant un même nombre aux deux membres,
ou en les multipliant par un même nombre non nul.
• x² = 9 et x = 3 ne sont pas équivalentes : −3 est solution de la première seulement.

## Équations polynomiales
• On ramène à P(x) = 0, puis on factorise. Un produit est nul si l'un de ses facteurs est nul.
• Exemple : x² = 5x ⇔ x(x − 5) = 0 ⇔ x = 0 ou x = 5. (On ne divise pas par x !)

## Équations et inéquations rationnelles
• On fixe d'abord les valeurs interdites (dénominateur nul).
• A(x)/B(x) = 0 ⇔ A(x) = 0 et B(x) ≠ 0.
• Pour A(x)/B(x) ≥ 0, on fait un tableau de signes ; les valeurs interdites sont toujours exclues.
• Exemple : (x − 1)/(x + 2) ≥ 0 ⇔ x ∈ ]−∞ ; −2[ ∪ [1 ; +∞[.

## Valeurs absolues
• |A| = |B| ⇔ A = B ou A = −B. |A| = k (k ≥ 0) ⇔ A = k ou A = −k.
• |f(x)| = g(x) exige g(x) ≥ 0 ; on vérifie cette condition pour chaque solution trouvée.
• Pour |A| ≤ |B|, on peut comparer les carrés : A² ≤ B².
• Sinon on enlève les valeurs absolues dans un tableau, intervalle par intervalle.

## Exemple résolu
|x − 3| = x − 5. Condition : x ≥ 5. x − 3 = x − 5 est impossible ; x − 3 = −(x − 5) donne x = 4.
Mais 4 < 5 : aucune solution, S = ∅.

## Pièges à éviter
• Quand on multiplie ou divise une inéquation par un nombre négatif, on change le sens.
• Une valeur interdite n'est jamais solution, même si elle annule le numérateur.""",
questions=[
(1, "La solution de 3x − 5 = 7 est :", "4", "2/3", "−4", "12",
 "3x = 12, donc x = 4."),
(2, "Les solutions de (2x − 1)(x + 3) = 0 sont :", "1/2 et −3", "−1/2 et 3", "1 et −3", "2 et −3",
 "Produit nul : 2x − 1 = 0 donne x = 1/2 ; x + 3 = 0 donne x = −3."),
(2, "L'ensemble des solutions de x² = 5x est :", "{0 ; 5}", "{5}", "{0}", "{−5 ; 5}",
 "x² − 5x = x(x − 5) = 0. Diviser par x ferait perdre la solution 0."),
(2, "L'ensemble des solutions de (x + 1)/(x − 2) = 0 est :", "{−1}", "{−1 ; 2}", "{2}", "∅",
 "Le numérateur s'annule en −1 ; 2 est une valeur interdite."),
(2, "L'ensemble des solutions de −2x + 6 > 0 est :", "]−∞ ; 3[", "]3 ; +∞[", "]−∞ ; −3[", "]−3 ; +∞[",
 "−2x > −6 ⇔ x < 3 (division par −2 : le sens change)."),
(3, "L'ensemble des solutions de |2x − 1| = 5 est :", "{−2 ; 3}", "{3}", "{−3 ; 2}", "{2 ; 3}",
 "2x − 1 = 5 donne x = 3 ; 2x − 1 = −5 donne x = −2."),
(3, "L'ensemble des solutions de |x − 3| = x − 5 est :", "∅", "{4}", "{5}", "{4 ; 5}",
 "Il faut x − 5 ≥ 0. Le seul candidat, x = 4, ne vérifie pas x ≥ 5."),
(3, "L'ensemble des solutions de (x − 1)/(x + 2) ≥ 0 est :", "]−∞ ; −2[ ∪ [1 ; +∞[", "]−∞ ; −2] ∪ [1 ; +∞[",
 "]−2 ; 1]", "[1 ; +∞[", "Tableau de signes : le quotient est positif hors de ]−2 ; 1[, et −2 est interdit."),
(3, "L'ensemble des solutions de x² − 4 < 0 est :", "]−2 ; 2[", "]−∞ ; 2[", "]−∞ ; −2[ ∪ ]2 ; +∞[", "[−2 ; 2]",
 "(x − 2)(x + 2) < 0 entre les racines, bornes exclues."),
(2, "Les équations x² = 9 et x = 3 sont :", "non équivalentes, car −3 est solution de la première seulement",
 "équivalentes", "non équivalentes, car 3 n'est pas solution de la première", "équivalentes pour x négatif",
 "x² = 9 a pour solutions −3 et 3 ; x = 3 n'en a qu'une."),
(4, "L'ensemble des solutions de |x − 1| ≤ |x + 3| est :", "[−1 ; +∞[", "]−∞ ; −1]", "[1 ; +∞[", "ℝ",
 "On compare les carrés : x² − 2x + 1 ≤ x² + 6x + 9 ⇔ −8 ≤ 8x ⇔ x ≥ −1."),
(4, "L'ensemble des solutions de (x² − 1)/(x − 1) = 0 est :", "{−1}", "{−1 ; 1}", "{1}", "∅",
 "x² − 1 = 0 donne ±1, mais 1 est une valeur interdite."),
]),
dict(
nom="Homothéties",
fiche="""## Définition
• O est un point et k un réel non nul. L'homothétie h de centre O et de rapport k transforme M en M′ tel que
OM′⃗ = k OM⃗.
• Le centre O est invariant ; si k ≠ 1, c'est le seul point invariant.
• k = 1 : identité. k = −1 : symétrie centrale de centre O.
[[schema:m2c-homothetie|Agrandissement de centre O (k > 1)]]

## Propriété fondamentale
• Si h(M) = M′ et h(N) = N′, alors M′N′⃗ = k MN⃗.
• Les longueurs sont multipliées par |k|, les aires par k².
• Réciproquement, si A ≠ B et A′B′⃗ = k AB⃗ (k ≠ 0 et k ≠ 1), il existe une homothétie de rapport k qui envoie A sur A′ et B sur B′.

## Ce qu'une homothétie conserve
• L'alignement, les milieux, le parallélisme, l'orthogonalité, les angles (géométriques et orientés).
• L'image d'une droite est une droite parallèle.
• L'image d'un cercle de centre I et de rayon r est le cercle de centre h(I) et de rayon |k|r.
• Elle ne conserve pas les longueurs (sauf si k = 1 ou k = −1).

## En coordonnées
• Centre Ω, rapport k : ΩM′⃗ = k ΩM⃗. Avec Ω(1 ; 1), k = 3, M(2 ; 0) : ΩM⃗(1 ; −1), ΩM′⃗(3 ; −3), M′(4 ; −2).

## Exemple résolu (trouver le centre)
h de rapport 2 envoie A(1 ; 0) sur A′(3 ; 2). ΩA′⃗ = 2ΩA⃗ ⇔ A′ − Ω = 2(A − Ω) ⇔ Ω = 2A − A′ = (−1 ; −2).

## Pièges à éviter
• Si k < 0, M et M′ sont de part et d'autre de O : le sens des vecteurs est inversé.
• On multiplie les longueurs par |k| (et non par k) et les aires par k².""",
questions=[
(1, "L'homothétie de centre O et de rapport k transforme M en M′ tel que :", "OM′⃗ = k OM⃗", "OM⃗ = k OM′⃗",
 "MM′⃗ = k OM⃗", "OM′ = OM + k", "C'est la définition de l'homothétie h(O ; k)."),
(1, "L'homothétie de centre O et de rapport −1 est :", "la symétrie centrale de centre O", "l'identité",
 "une translation", "une symétrie orthogonale", "OM′⃗ = −OM⃗ : O est le milieu de [MM′]."),
(2, "Une homothétie de rapport −3 transforme un segment de longueur 2 cm en un segment de longueur :", "6 cm", "−6 cm",
 "2/3 cm", "18 cm", "Les longueurs sont multipliées par |−3| = 3."),
(2, "Une homothétie de rapport 3 transforme une figure d'aire 5 cm² en une figure d'aire :", "45 cm²", "15 cm²", "8 cm²", "25 cm²",
 "Les aires sont multipliées par k² = 9 : 5 × 9 = 45 cm²."),
(2, "L'image d'un cercle de rayon 4 par une homothétie de rapport −1/2 est un cercle de rayon :", "2", "−2", "8", "4",
 "Le rayon est multiplié par |−1/2| = 1/2."),
(2, "L'image de M(2 ; 0) par l'homothétie de centre Ω(1 ; 1) et de rapport 3 est :", "(4 ; −2)", "(6 ; 0)", "(3 ; −3)", "(5 ; −1)",
 "ΩM⃗(1 ; −1), donc ΩM′⃗(3 ; −3) et M′ = (1 + 3 ; 1 − 3) = (4 ; −2)."),
(2, "L'image d'une droite par une homothétie est :", "une droite parallèle", "une droite perpendiculaire",
 "un cercle", "toujours la même droite", "Une homothétie conserve le parallélisme : l'image est parallèle (ou confondue)."),
(3, "h est une homothétie de rapport k, avec h(M) = M′ et h(N) = N′. Alors :", "M′N′⃗ = k MN⃗", "M′N′⃗ = MN⃗",
 "M′N′⃗ = |k| MN⃗", "M′N′⃗ = (1/k) MN⃗", "C'est la propriété fondamentale des homothéties.", "m2c-homothetie"),
(3, "Une homothétie envoie A sur A′ et B sur B′ avec A′B′⃗ = −2 AB⃗. Son rapport est :", "−2", "2", "−1/2", "4",
 "Par la propriété fondamentale, A′B′⃗ = k AB⃗, donc k = −2."),
(3, "Une homothétie de rapport k ≠ 1 a pour points invariants :", "son centre seulement", "aucun point",
 "tous les points d'une droite", "tous les points du plan", "OM′⃗ = k OM⃗ = OM⃗ impose (k − 1)OM⃗ = 0⃗, donc M = O."),
(4, "Une homothétie de rapport 2 envoie A(1 ; 0) sur A′(3 ; 2). Son centre est :", "(−1 ; −2)", "(2 ; 1)", "(5 ; 4)", "(1 ; 2)",
 "ΩA′⃗ = 2ΩA⃗ donne Ω = 2A − A′ = (2 − 3 ; 0 − 2) = (−1 ; −2)."),
(4, "Une homothétie de rapport −2 conserve :", "les angles géométriques et le parallélisme", "les longueurs",
 "les aires", "le sens des vecteurs", "Les longueurs sont doublées, les aires quadruplées et, comme k < 0, les vecteurs changent de sens."),
]),
dict(
nom="Étude de fonctions élémentaires",
fiche="""## Fonctions affines par intervalles
• Une fonction affine par intervalles s'écrit ax + b sur chaque intervalle d'une subdivision.
• Fonction valeur absolue : |x| = −x sur ]−∞ ; 0] et x sur [0 ; +∞[.
• Exemple : |−2x + 4| = −2x + 4 pour x ≤ 2, et 2x − 4 pour x ≥ 2.
• Une fonction en escalier est constante sur chaque intervalle.

## Partie entière
• E(x) est l'unique entier n tel que n ≤ x < n + 1. E(2,7) = 2 ; E(−2,3) = −3 ; E(5) = 5.
• E est constante sur chaque intervalle [n ; n + 1[ : sa courbe est un escalier.
[[schema:m2c-partie-entiere|Courbe de la fonction partie entière]]

## Fonctions de référence
[[schema:m2c-fonctions-ref|Courbes de x², 1/x et √x]]
• x ↦ x² : définie sur ℝ, paire, décroissante sur ]−∞ ; 0], croissante sur [0 ; +∞[. Courbe : parabole.
• x ↦ 1/x : définie sur ℝ*, impaire, décroissante sur ]−∞ ; 0[ et sur ]0 ; +∞[. Courbe : hyperbole.
• x ↦ √x : définie et croissante sur [0 ; +∞[.
• x ↦ x³ : définie, impaire et croissante sur ℝ.

## Fonctions x ↦ ax² et x ↦ a/x (a ≠ 0)
• ax² : si a > 0, mêmes variations que x² ; si a < 0, croissante sur ]−∞ ; 0] puis décroissante.
• a/x : si a > 0, décroissante sur chaque intervalle de ℝ* ; si a < 0, croissante sur chacun.

## Exemple résolu
Si 2 < x < 5 : la fonction carré est croissante sur [0 ; +∞[, donc 4 < x² < 25 ;
la fonction inverse est décroissante sur ]0 ; +∞[, donc 1/5 < 1/x < 1/2.

## Pièges à éviter
• 1/x n'est pas décroissante sur ℝ* tout entier : −1 < 1 mais 1/(−1) < 1/1.
• E(−2,3) n'est pas −2 : la partie entière est le plus grand entier inférieur ou égal.""",
questions=[
(1, "E(2,7) est égal à :", "2", "3", "0,7", "2,7",
 "2 ≤ 2,7 < 3, donc E(2,7) = 2."),
(2, "E(−2,3) est égal à :", "−3", "−2", "2", "−2,3",
 "−3 ≤ −2,3 < −2 : la partie entière est −3."),
(2, "D'après la courbe, E(x) = 1 lorsque x appartient à :", "[1 ; 2[", "]1 ; 2]", "[0 ; 1[", "[1 ; 2]",
 "1 ≤ x < 2 : point plein en 1, point vide en 2.", "m2c-partie-entiere"),
(2, "Pour x ≥ 2, |−2x + 4| est égal à :", "2x − 4", "−2x + 4", "2x + 4", "−2x − 4",
 "Pour x ≥ 2, −2x + 4 ≤ 0 : on prend l'opposé, 2x − 4."),
(1, "La fonction carré x ↦ x² est :", "décroissante sur ]−∞ ; 0] et croissante sur [0 ; +∞[", "croissante sur ℝ",
 "décroissante sur ℝ", "croissante sur ]−∞ ; 0] et décroissante sur [0 ; +∞[",
 "Sa courbe est une parabole de sommet O tournée vers le haut."),
(2, "La fonction inverse x ↦ 1/x est :", "décroissante sur ]−∞ ; 0[ et sur ]0 ; +∞[", "décroissante sur ℝ*",
 "croissante sur ]0 ; +∞[", "croissante sur ]−∞ ; 0[",
 "Elle décroît sur chacun des deux intervalles, mais pas sur leur réunion : f(−1) = −1 < f(1) = 1."),
(2, "L'ensemble de définition de x ↦ √x est :", "[0 ; +∞[", "]0 ; +∞[", "ℝ", "]−∞ ; 0]",
 "√x existe pour x ≥ 0, et √0 = 0."),
(2, "La fonction f(x) = −2x² est :", "croissante sur ]−∞ ; 0] et décroissante sur [0 ; +∞[",
 "décroissante sur ]−∞ ; 0] et croissante sur [0 ; +∞[", "croissante sur ℝ", "décroissante sur ℝ",
 "a = −2 < 0 : la parabole est tournée vers le bas, avec un maximum en 0."),
(3, "La fonction g(x) = −2/x est :", "croissante sur ]−∞ ; 0[ et sur ]0 ; +∞[", "décroissante sur ]−∞ ; 0[ et sur ]0 ; +∞[",
 "croissante sur ℝ", "définie en 0", "a = −2 < 0 : g croît sur chacun des intervalles de ℝ*."),
(3, "Sachant que 2 < x < 5, on peut affirmer que :", "4 < x² < 25", "1/2 < 1/x < 1/5", "x² < 4", "√x < √2",
 "Le carré est croissant sur [0 ; +∞[ ; pour 1/x, l'ordre s'inverse : 1/5 < 1/x < 1/2."),
(3, "Les courbes de y = x² et y = √x se coupent aux points d'abscisses :", "0 et 1", "1 seulement", "0 seulement", "−1 et 1",
 "x² = √x pour x = 0 et x = 1 (√x n'est pas défini pour x < 0).", "m2c-fonctions-ref"),
(4, "Pour x ∈ [−1 ; 1], f(x) = |x − 1| + |x + 1| est égal à :", "2", "2x", "−2x", "0",
 "Sur [−1 ; 1] : |x − 1| = 1 − x et |x + 1| = x + 1, donc f(x) = 2."),
]),
dict(
nom="Rotations",
fiche="""## Définition
• O est un point et α un réel. La rotation r de centre O et d'angle α transforme :
O en O ; tout point M ≠ O en M′ tel que OM′ = OM et (OM⃗, OM′⃗) = α.
[[schema:m2c-rotation|Rotation de centre O et d'angle θ]]
• Si α ≠ 0 (à 2π près), le seul point invariant est le centre O.
• α = 0 : identité. α = π : symétrie centrale de centre O.

## Propriété fondamentale
• Si r(A) = A′ et r(B) = B′, alors A′B′ = AB et (AB⃗, A′B′⃗) = α.

## Images de figures
• Une droite a pour image une droite ; un segment, un segment de même longueur ;
un cercle de centre I et de rayon R, le cercle de centre r(I) et de même rayon R.
• Une rotation conserve les distances, les milieux, l'alignement, le parallélisme,
l'orthogonalité, les angles orientés et les aires.
• Une rotation d'angle π/2 transforme une droite en une droite perpendiculaire.

## Situations classiques
• OAB triangle équilatéral direct : la rotation de centre O et d'angle π/3 envoie A sur B.
• ABCD carré direct de centre O : la rotation de centre O et d'angle π/2 envoie A sur B, B sur C…
• ABC isocèle rectangle en A direct : la rotation de centre A et d'angle π/2 envoie B sur C.

## Exemple résolu
OAB et OBC équilatéraux directs. La rotation r de centre O et d'angle π/3 envoie A sur B et B sur C.
Donc r transforme le segment [AB] en [BC] et AB = BC.

## Pièges à éviter
• Le sens compte : π/3 (sens direct) et −π/3 (sens des aiguilles d'une montre) donnent des images différentes.
• OM′ = OM ne suffit pas : il faut aussi l'angle (OM⃗, OM′⃗).""",
questions=[
(1, "La rotation de centre O et d'angle α transforme M (M ≠ O) en M′ tel que :", "OM′ = OM et (OM⃗, OM′⃗) = α",
 "OM′ = OM seulement", "(OM⃗, OM′⃗) = α seulement", "OM′⃗ = α OM⃗",
 "Il faut les deux conditions : même distance au centre et angle orienté α.", "m2c-rotation"),
(1, "La rotation de centre O et d'angle π est :", "la symétrie centrale de centre O", "l'identité",
 "une translation", "une symétrie orthogonale", "M′ est à la même distance de O, dans la direction opposée."),
(1, "Une rotation d'angle nul est :", "l'identité", "une symétrie centrale", "une homothétie de rapport −1",
 "une translation de vecteur non nul", "Chaque point est sa propre image."),
(2, "Une rotation transforme un cercle de rayon 3 en :", "un cercle de rayon 3", "un cercle de rayon 6",
 "une droite", "un cercle de rayon 3π", "Une rotation conserve les distances, donc les rayons."),
(2, "Une rotation d'angle α ≠ 0 (à 2π près) a pour points invariants :", "son centre seulement", "aucun point",
 "tous les points d'un cercle", "tous les points du plan", "Tout point M ≠ O « tourne » autour de O."),
(2, "Dans un repère orthonormé direct d'origine O, l'image de A(2 ; 0) par la rotation de centre O et d'angle π/2 est :",
 "(0 ; 2)", "(0 ; −2)", "(−2 ; 0)", "(2 ; 2)",
 "Un quart de tour dans le sens direct envoie l'axe des abscisses sur l'axe des ordonnées positif."),
(2, "r est une rotation d'angle α, avec r(A) = A′ et r(B) = B′. Alors :", "A′B′ = AB et (AB⃗, A′B′⃗) = α",
 "A′B′ = α × AB", "A′B′⃗ = AB⃗", "(AB) et (A′B′) sont toujours parallèles",
 "C'est la propriété fondamentale des rotations."),
(3, "OAB est un triangle équilatéral direct. La rotation de centre O qui transforme A en B a pour angle :", "π/3", "−π/3",
 "2π/3", "π/6", "OA = OB et (OA⃗, OB⃗) = π/3 dans un triangle équilatéral direct."),
(3, "ABCD est un carré direct de centre O. L'image de A par la rotation de centre O et d'angle π/2 est :", "B", "D", "C", "A",
 "OA = OB et (OA⃗, OB⃗) = π/2 : les diagonales d'un carré sont perpendiculaires et de même longueur."),
(3, "Une rotation d'angle π/2 transforme une droite (d) en une droite :", "perpendiculaire à (d)", "parallèle à (d)",
 "confondue avec (d)", "qui fait un angle de π/4 avec (d)", "L'angle entre (d) et son image est égal à l'angle de la rotation."),
(4, "OAB et OBC sont des triangles équilatéraux directs. La rotation de centre O et d'angle π/3 transforme [AB] en :",
 "[BC]", "[OC]", "[AC]", "[OB]", "Elle envoie A sur B et B sur C, donc [AB] sur [BC]."),
(4, "ABC est isocèle rectangle en A, avec (AB⃗, AC⃗) = π/2. L'image de B par la rotation de centre A et d'angle π/2 est :",
 "C", "le symétrique de C par rapport à A", "B", "le milieu de [BC]",
 "AC = AB et (AB⃗, AC⃗) = π/2 : C est l'image de B."),
]),
dict(
nom="Inéquations dans ℝ × ℝ",
fiche="""## Équation linéaire à deux inconnues
• ax + by = c avec (a ; b) ≠ (0 ; 0). Le couple (x₀ ; y₀) est solution si ax₀ + by₀ = c.
• L'ensemble des solutions est une droite du plan muni d'un repère.

## Théorème fondamental
• La droite (D) : ax + by + c = 0 partage le plan en deux demi-plans ouverts :
l'un où ax + by + c > 0, l'autre où ax + by + c < 0.
• Inégalité stricte (< ou >) : la frontière est exclue (on la trace en pointillés).
• Inégalité large (≤ ou ≥) : la frontière est incluse (trait plein).

## Méthode graphique
• 1) Tracer la droite frontière (deux points suffisent).
• 2) Tester un point qui n'est pas sur la droite (souvent O).
• 3) Si le test est vrai, garder le demi-plan qui contient ce point ; sinon, l'autre.
[[schema:m2c-demi-plan|Solutions de 3x + 2y < 6 : le demi-plan contenant O]]

## Systèmes d'inéquations
• On représente chaque inéquation ; les solutions sont la partie commune aux demi-plans.
• Exemple : x + 2y < 4 et 3x − 2y ≥ 2. Le point (2 ; 0) convient : 2 < 4 et 6 ≥ 2.

## Exemple résolu (kermesse)
Budget 6 000 F, masse maximale 3 kg. Un paquet de cahiers : 1 000 F et 1 kg ; un lot de crayons : 500 F et 250 g.
Avec x paquets et y lots : 1 000x + 500y ≤ 6 000, soit 2x + y ≤ 12 ; x + 0,25y ≤ 3, soit 4x + y ≤ 12 ;
x ≥ 0 et y ≥ 0. Le couple (2 ; 4) convient : 2 × 2 + 4 = 8 ≤ 12 et 4 × 2 + 4 = 12 ≤ 12.

## Pièges à éviter
• Ne pas tester un point situé sur la frontière : le test ne dit rien.
• Bien distinguer frontière incluse (≤, ≥) et exclue (<, >).""",
questions=[
(1, "Lequel de ces couples est solution de 2x + 3y = 8 ?", "(1 ; 2)", "(2 ; 1)", "(3 ; 1)", "(0 ; 3)",
 "2 × 1 + 3 × 2 = 8. Les autres donnent 7, 9 et 9."),
(2, "D'après la figure, lequel de ces points vérifie 3x + 2y < 6 ?", "(1 ; 1)", "(2 ; 1)", "(0 ; 3)", "(3 ; 0)",
 "3 + 2 = 5 < 6. (0 ; 3) donne 6, sur la frontière exclue ; les autres donnent 8 et 9.", "m2c-demi-plan"),
(2, "Pour choisir le bon demi-plan, on :", "teste les coordonnées d'un point qui n'est pas sur la frontière",
 "teste un point de la frontière", "prend toujours le demi-plan du dessus", "prend toujours le demi-plan contenant O",
 "Le point test indique de quel côté de la droite l'inégalité est vraie."),
(2, "La droite d'équation x + 2y = 4 coupe les axes aux points :", "(4 ; 0) et (0 ; 2)", "(2 ; 0) et (0 ; 4)",
 "(4 ; 0) et (0 ; 4)", "(1 ; 0) et (0 ; 2)", "y = 0 donne x = 4 ; x = 0 donne y = 2."),
(2, "Pour résoudre 2x − y > 3, on teste O(0 ; 0) : on obtient 0 > 3, ce qui est faux. Les solutions forment :",
 "le demi-plan ouvert qui ne contient pas O", "le demi-plan qui contient O", "la droite 2x − y = 3", "le plan entier",
 "Le test est faux en O : on garde l'autre demi-plan, frontière exclue."),
(3, "Lequel de ces points est solution du système x + 2y < 4 et 3x − 2y ≥ 2 ?", "(2 ; 0)", "(0 ; 0)", "(1 ; 2)", "(4 ; 1)",
 "(2 ; 0) : 2 < 4 et 6 ≥ 2. (0 ; 0) échoue à la 2e ; (1 ; 2) et (4 ; 1) échouent à la 1re."),
(3, "Pour représenter les solutions de x − y ≥ 1, la droite x − y = 1 est tracée :", "en trait plein, car elle fait partie des solutions",
 "en pointillés, car elle est exclue", "en pointillés, car l'inégalité est large", "elle n'est pas tracée",
 "Inégalité large (≥) : les points de la frontière sont solutions."),
(3, "Kermesse : x paquets de cahiers à 1 000 F et y lots de crayons à 500 F, budget 6 000 F. La contrainte de budget s'écrit :",
 "2x + y ≤ 12", "x + 2y ≤ 12", "2x + y ≥ 12", "x + y ≤ 6 000",
 "1 000x + 500y ≤ 6 000 ; en divisant par 500 : 2x + y ≤ 12."),
(3, "Kermesse : un paquet de cahiers pèse 1 kg, un lot de crayons 250 g, masse maximale 3 kg. La contrainte de masse s'écrit :",
 "4x + y ≤ 12", "x + 4y ≤ 12", "x + y ≤ 3", "4x + y ≥ 12",
 "x + 0,25y ≤ 3 ; en multipliant par 4 : 4x + y ≤ 12."),
(4, "Avec 2x + y ≤ 12 et 4x + y ≤ 12 (x ≥ 0, y ≥ 0), quel achat est possible ?", "2 paquets et 4 lots", "3 paquets et 2 lots",
 "1 paquet et 10 lots", "0 paquet et 13 lots",
 "(2 ; 4) : 8 ≤ 12 et 12 ≤ 12. (3 ; 2) et (1 ; 10) dépassent la masse ; (0 ; 13) dépasse le budget."),
(4, "Lequel de ces points est solution du système 3x − 5y ≥ 1 et −2x + y < 2 ?", "(2 ; 1)", "(0 ; 0)", "(1 ; 1)", "(−3 ; −3)",
 "(2 ; 1) : 6 − 5 = 1 ≥ 1 et −4 + 1 = −3 < 2. (−3 ; −3) donne 6 − 3 = 3, qui n'est pas < 2."),
(2, "L'ensemble des points M(x ; y) tels que x ≥ 0 est :", "le demi-plan fermé à droite de l'axe des ordonnées",
 "le demi-plan au-dessus de l'axe des abscisses", "l'axe des ordonnées seulement", "le quart de plan x ≥ 0 et y ≥ 0",
 "La frontière est la droite x = 0 (axe des ordonnées), incluse ; y est quelconque."),
]),
dict(
nom="Révision de l'année",
fiche="""## Calcul vectoriel et géométrie plane
• Chasles : AB⃗ + BC⃗ = AC⃗. Colinéarité : xy′ − x′y = 0. Norme : √(x² + y²).
• Centre de gravité : GA⃗ + GB⃗ + GC⃗ = 0⃗, G((xA + xB + xC)/3 ; (yA + yB + yC)/3).
• Produit scalaire : u⃗ · v⃗ = xx′ + yy′ = ‖u⃗‖‖v⃗‖cos(u⃗, v⃗) ; u⃗ ⊥ v⃗ ⇔ u⃗ · v⃗ = 0.
• Al-Kashi : a² = b² + c² − 2bc cos A. Médiane : AB² + AC² = 2AI² + BC²/2.
• Angle inscrit = ½ angle au centre. Loi des sinus : a/sin A = 2R. Aire : ½ bc sin A.

## Transformations
• Translation : MM′⃗ = u⃗. Symétrie centrale : centre milieu de [MM′]. Symétrie axiale : axe médiatrice.
• Homothétie : OM′⃗ = k OM⃗ ; longueurs × |k|, aires × k².
• Rotation : OM′ = OM et (OM⃗, OM′⃗) = α ; elle conserve longueurs et aires.

## Trigonométrie
• Mesure principale dans ]−π ; π]. cos²x + sin²x = 1. 180° = π rad.

## Nombres, équations, inéquations
• |x − a| ≤ r ⇔ x ∈ [a − r ; a + r].
• Produit nul, tableau de signes, valeurs interdites, valeurs absolues.
• Trinôme : forme canonique, signe de a hors des racines. Factorisation par x − α si P(α) = 0.
• Inéquations à deux inconnues : droite frontière, point test, demi-plan.

## Fonctions
• Ensemble de définition, variations, parité. Fonctions de référence : x², 1/x, √x, x³, E(x).

## Espace
• Positions relatives de droites et de plans ; parallélisme ; théorème du toit.

## Statistiques
• Mode, moyenne, médiane (interpolation), variance V, écart type σ = √V.

## Méthode de révision
• Refaire un exercice type par chapitre, sans regarder la correction, puis vérifier chaque calcul.
• Faire une figure à main levée avant tout exercice de géométrie.""",
questions=[
(1, "La norme du vecteur u⃗(6 ; 8) dans une base orthonormée est :", "10", "14", "100", "√14",
 "√(36 + 64) = √100 = 10."),
(2, "|x + 1| ≤ 2 équivaut à :", "x ∈ [−3 ; 1]", "x ∈ [−1 ; 3]", "x ∈ [−2 ; 2]", "x ∈ ]−3 ; 1[",
 "|x − (−1)| ≤ 2 : intervalle de centre −1 et de rayon 2."),
(2, "La mesure principale de 11π/6 est :", "−π/6", "π/6", "11π/6", "5π/6",
 "11π/6 − 2π = −π/6, qui appartient à ]−π ; π]."),
(2, "Les vecteurs u⃗(1 ; 3) et v⃗(3 ; −1) sont :", "orthogonaux", "colinéaires", "de normes différentes", "égaux",
 "1 × 3 + 3 × (−1) = 0. Ils ont d'ailleurs la même norme √10."),
(2, "La forme canonique de x² + 4x + 1 est :", "(x + 2)² − 3", "(x + 2)² + 1", "(x − 2)² − 3", "(x + 4)² − 15",
 "(x + 2)² = x² + 4x + 4, donc x² + 4x + 1 = (x + 2)² − 3."),
(3, "Dans le triangle ABC, AC = 3, AB = 5 et Â = 120°. BC vaut :", "7", "√19", "8", "49",
 "BC² = 9 + 25 − 2 × 3 × 5 × cos 120° = 34 + 15 = 49, donc BC = 7."),
(2, "Une homothétie de rapport −2 multiplie les aires par :", "4", "−2", "2", "−4",
 "Les aires sont multipliées par k² = (−2)² = 4."),
(2, "E(−0,5) est égal à :", "−1", "0", "−0,5", "1",
 "−1 ≤ −0,5 < 0 : la partie entière est −1."),
(3, "La variance de la série 4 ; 6 ; 8 ; 10 ; 12 est :", "8", "40", "√8", "2",
 "x̄ = 8. V = (16 + 4 + 0 + 4 + 16)/5 = 40/5 = 8."),
(3, "Un angle au centre mesure 150°. Un angle inscrit qui intercepte le même arc mesure :", "75°", "150°", "300°", "30°",
 "L'angle inscrit vaut la moitié de l'angle au centre : 150 / 2 = 75°."),
(3, "L'ensemble des solutions de (2x + 3)/(x − 1) ≤ 0 est :", "[−3/2 ; 1[", "[−3/2 ; 1]", "]−∞ ; −3/2] ∪ ]1 ; +∞[",
 "]−3/2 ; 1[", "Le quotient est négatif entre −3/2 (compris, numérateur nul) et 1 (exclu, valeur interdite)."),
(4, "Le centre de gravité du triangle A(1 ; 2), B(3 ; −1), C(5 ; 5) est :", "(3 ; 2)", "(9 ; 6)", "(3 ; 3)", "(4,5 ; 3)",
 "G((1 + 3 + 5)/3 ; (2 − 1 + 5)/3) = (9/3 ; 6/3) = (3 ; 2)."),
]),
]
