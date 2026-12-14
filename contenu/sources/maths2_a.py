NIVEAU, MATIERE = "2nde A", "Mathématiques"

CHAPITRES = [
dict(
nom="Calcul numérique",
fiche="""## Puissances
Pour a non nul et n entier naturel non nul : aⁿ = a × a × … × a (n facteurs), a⁰ = 1, a⁻ⁿ = 1/aⁿ.
• aᵐ × aⁿ = aᵐ⁺ⁿ ; aᵐ / aⁿ = aᵐ⁻ⁿ ; (aᵐ)ⁿ = aᵐˣⁿ ; (ab)ⁿ = aⁿbⁿ.
• Exemple : 2³ × 2⁴ = 2⁷ = 128 ; 10⁻² = 0,01.

## Quotients
• a/b + c/d = (ad + bc)/(bd) : on réduit d'abord au même dénominateur.
• (a/b) × (c/d) = (ac)/(bd) ; (a/b) ÷ (c/d) = (a/b) × (d/c).
• Exemple : 2/3 + 1/6 = 4/6 + 1/6 = 5/6.

## Racines carrées (a ≥ 0, b > 0)
• (√a)² = a ; √(a × b) = √a × √b ; √(a/b) = √a / √b.
• Simplifier : √50 = √(25 × 2) = 5√2.
• Supprimer le radical du dénominateur : 1/√2 = √2/(√2 × √2) = √2/2.
• Avec une somme, on multiplie par la « quantité conjuguée » : 1/(√3 − 1) = (√3 + 1)/((√3 − 1)(√3 + 1)) = (√3 + 1)/2.

## Proportionnalité et pourcentages
• t % d'une quantité Q : Q × t/100. 3/5 = 0,6 = 60 %.
• Augmenter de t % revient à multiplier par (1 + t/100) ; diminuer de t %, à multiplier par (1 − t/100).
• Deux évolutions successives : on multiplie les coefficients, on n'additionne pas les pourcentages.

## Exemple résolu
Un ordinateur coûte 400 000 F à Adjamé. Réduction de 5 %, puis de 10 %.
Coefficient global : 0,95 × 0,90 = 0,855. Prix final : 342 000 F.
La baisse totale est de 14,5 %, et non de 15 %.

## Arrondis
Arrondi d'ordre n (au 10⁻ⁿ près) : on garde n décimales et on regarde la suivante (≥ 5 : on augmente).
√2 ≈ 1,414 (ordre 3) ; π ≈ 3,14 (ordre 2).

## Pièges à éviter
• √(a + b) n'est pas égal à √a + √b : √(9 + 16) = 5, mais √9 + √16 = 7.
• Pour retrouver un prix avant réduction de 20 %, on divise par 0,8 : on n'ajoute pas 20 %.""",
questions=[
(1, "2³ × 2⁴ est égal à :", "2⁷", "2¹²", "4⁷", "4¹²",
 "Même base : on additionne les exposants, 3 + 4 = 7."),
(1, "10⁻² est égal à :", "0,01", "−100", "−20", "0,1",
 "10⁻² = 1/10² = 1/100 = 0,01."),
(1, "2/3 + 1/6 est égal à :", "5/6", "3/9", "3/6", "2/18",
 "2/3 = 4/6, donc 4/6 + 1/6 = 5/6."),
(2, "(3/4) ÷ (9/8) est égal à :", "2/3", "27/32", "3/2", "1/3",
 "Diviser, c'est multiplier par l'inverse : 3/4 × 8/9 = 24/36 = 2/3."),
(1, "√50 s'écrit sous forme simplifiée :", "5√2", "25√2", "2√5", "10√5",
 "√50 = √(25 × 2) = √25 × √2 = 5√2."),
(2, "L'écriture de 1/√2 sans radical au dénominateur est :", "√2/2", "√2", "1/2", "2√2",
 "On multiplie haut et bas par √2 : √2/(√2 × √2) = √2/2."),
(3, "L'écriture de 3/(2√3) sans radical au dénominateur est :", "√3/2", "3√3/2", "√3/6", "2√3/3",
 "3/(2√3) = 3√3/(2 × 3) = √3/2."),
(2, "Un pagne coûte 8 000 F. Son prix augmente de 15 %. Nouveau prix :", "9 200 F", "8 015 F", "9 500 F", "6 800 F",
 "8 000 × 1,15 = 9 200 F (augmentation de 1 200 F)."),
(3, "Une réduction de 5 % suivie d'une réduction de 10 % équivaut à une réduction de :", "14,5 %", "15 %", "14 %", "15,5 %",
 "0,95 × 0,90 = 0,855 : le prix est multiplié par 0,855, soit une baisse de 14,5 %."),
(2, "3/5 exprimé en pourcentage vaut :", "60 %", "35 %", "0,6 %", "53 %",
 "3/5 = 0,6 = 60/100 = 60 %."),
(2, "L'arrondi d'ordre 2 de 3,14159 est :", "3,14", "3,15", "3,1", "3,142",
 "On garde 2 décimales ; la 3e décimale est 1 (< 5), on ne change rien."),
(4, "Après une réduction de 20 %, un téléphone coûte 24 000 F. Son prix initial était :", "30 000 F", "28 800 F", "19 200 F", "26 000 F",
 "Prix initial × 0,8 = 24 000, donc prix initial = 24 000 ÷ 0,8 = 30 000 F."),
]),

dict(
nom="Calcul littéral",
fiche="""## Vocabulaire
• Développer : transformer un produit en somme. Factoriser : transformer une somme en produit.
• Réduire : regrouper les termes semblables. Ordonner : ranger selon les puissances décroissantes de x.

## Distributivité
• k(a + b) = ka + kb ; (a + b)(c + d) = ac + ad + bc + bd.
• Attention au signe moins devant une parenthèse : 3x − 2(x − 4) = 3x − 2x + 8 = x + 8.

## Produits remarquables (identités)
• (a + b)² = a² + 2ab + b²
• (a − b)² = a² − 2ab + b²
• (a − b)(a + b) = a² − b²
Exemples : (x + 5)² = x² + 10x + 25 ; (2x − 1)² = 4x² − 4x + 1 ; (x − 3)(x + 3) = x² − 9.

## Factoriser
• Par un facteur commun : 5x² + 10x = 5x(x + 2).
• Facteur commun entre parenthèses : (x + 1)(2x − 3) + (x + 1)(x + 4) = (x + 1)(3x + 1).
• Par une identité : x² − 16 = (x − 4)(x + 4) ; x² + 6x + 9 = (x + 3)².
• (2x + 1)² − 9 = (2x + 1 − 3)(2x + 1 + 3) = (2x − 2)(2x + 4).

## Valeur numérique
On remplace la lettre par le nombre, avec des parenthèses pour les négatifs.
Pour x = −1 : 2x² − 3x + 1 = 2 × (−1)² − 3 × (−1) + 1 = 2 + 3 + 1 = 6.

## Exemple résolu : la kermesse
Un terrain carré de côté x mètres. On retire à chaque coin un triangle rectangle isocèle
dont les côtés de l'angle droit mesurent 2 m. Il reste un octogone.
Aire d'un triangle : 2 × 2 ÷ 2 = 2 m². Aire de l'octogone : x² − 4 × 2 = x² − 8.
Pour x = 10 : 100 − 8 = 92 m².

## Pièges à éviter
• (a + b)² n'est pas égal à a² + b² : il manque le double produit 2ab.
• x² + 9 ne se factorise pas avec a² − b² : c'est une somme, pas une différence.""",
questions=[
(1, "(a + b)² est égal à :", "a² + 2ab + b²", "a² + b²", "a² + ab + b²", "2a + 2b",
 "Produit remarquable : ne pas oublier le double produit 2ab."),
(1, "Le développement de (x − 3)(x + 3) est :", "x² − 9", "x² + 9", "x² − 6x − 9", "x² − 3",
 "(a − b)(a + b) = a² − b² avec a = x et b = 3."),
(2, "Le développement de (x + 5)² est :", "x² + 10x + 25", "x² + 25", "x² + 5x + 25", "x² + 10x + 10",
 "(a + b)² = a² + 2ab + b² : x² + 2 × x × 5 + 25."),
(2, "Le développement de (2x − 1)² est :", "4x² − 4x + 1", "4x² + 1", "2x² − 4x + 1", "4x² − 2x + 1",
 "(2x)² − 2 × 2x × 1 + 1² = 4x² − 4x + 1."),
(2, "La factorisation de x² − 16 est :", "(x − 4)(x + 4)", "(x − 4)²", "(x − 8)(x + 8)", "(x + 4)²",
 "x² − 16 = x² − 4² = (x − 4)(x + 4)."),
(2, "La factorisation de 5x² + 10x est :", "5x(x + 2)", "5(x² + 10x)", "5x(x + 10)", "x(5x + 2)",
 "Le facteur commun est 5x : 5x × x + 5x × 2."),
(3, "La factorisation de x² + 6x + 9 est :", "(x + 3)²", "(x − 3)²", "(x + 3)(x − 3)", "(x + 6)²",
 "x² + 2 × x × 3 + 3² = (x + 3)²."),
(3, "La factorisation de (x + 1)(2x − 3) + (x + 1)(x + 4) est :", "(x + 1)(3x + 1)", "(x + 1)(x − 7)", "(x + 1)²(3x + 1)", "(x + 1)(3x + 7)",
 "Facteur commun (x + 1) ; il reste (2x − 3) + (x + 4) = 3x + 1."),
(2, "La valeur de 2x² − 3x + 1 pour x = −1 est :", "6", "0", "2", "−4",
 "2 × (−1)² − 3 × (−1) + 1 = 2 + 3 + 1 = 6."),
(3, "L'expression 3x − 2(x − 4) réduite est :", "x + 8", "x − 8", "x − 4", "5x − 8",
 "−2 × (−4) = +8 : 3x − 2x + 8 = x + 8."),
(4, "Un terrain carré de côté x m perd à chaque coin un triangle rectangle isocèle de côtés 2 m (angle droit). L'aire restante est :", "x² − 8", "x² − 16", "x² − 4", "(x − 4)²",
 "Chaque triangle a une aire de 2 × 2 ÷ 2 = 2 m² ; quatre triangles : 8 m²."),
(4, "La factorisation de (2x + 1)² − 9 est :", "(2x − 2)(2x + 4)", "(2x − 8)(2x + 10)", "(2x + 4)²", "(2x − 2)²",
 "a² − b² avec a = 2x + 1 et b = 3 : (2x + 1 − 3)(2x + 1 + 3)."),
]),

dict(
nom="Équations et inéquations dans ℝ",
fiche="""## Intervalles
• [a ; b] : a ≤ x ≤ b ; ]a ; b[ : a < x < b ; [a ; b[ : a ≤ x < b.
• [a ; +∞[ : x ≥ a ; ]−∞ ; b[ : x < b. Du côté de l'infini, le crochet est toujours ouvert.
• Intersection A ∩ B : nombres communs aux deux. Réunion A ∪ B : nombres de l'un OU de l'autre.
Exemple : [−1 ; 4] ∩ [2 ; 6] = [2 ; 4] et [−1 ; 4] ∪ [2 ; 6] = [−1 ; 6].
[[schema:m2a-intervalles|Représentation d'intervalles sur une droite graduée]]

## Équations
• ax + b = 0 (a ≠ 0) : x = −b/a. Exemple : 2x − 6 = 0 donne x = 3.
• Produit nul : (ax + b)(cx + d) = 0 si et seulement si ax + b = 0 ou cx + d = 0.
Exemple : (x − 2)(x + 5) = 0 : x = 2 ou x = −5.

## Signe de ax + b
ax + b s'annule en −b/a ; il a le signe de a à droite de −b/a, le signe contraire à gauche.
Exemple : −3x + 6 s'annule en 2 ; il est positif pour x < 2 et négatif pour x > 2.
Pour (ax + b)(cx + d), on fait un tableau de signes : une ligne par facteur, puis la règle des signes.

## Inéquations
• On peut ajouter ou retrancher un même nombre aux deux membres.
• Multiplier ou diviser par un nombre négatif CHANGE le sens de l'inégalité.
Exemple : −2x + 4 ≥ 0 ⇔ −2x ≥ −4 ⇔ x ≤ 2 : S = ]−∞ ; 2].
Exemple : (x − 1)(x + 3) < 0 : le produit est négatif entre les racines, S = ]−3 ; 1[.

## Exemple résolu : un problème
Awa a 2 500 F. Elle achète des cahiers à 300 F et veut garder au moins 400 F.
Avec n cahiers : 2 500 − 300n ≥ 400 ⇔ 300n ≤ 2 100 ⇔ n ≤ 7. Elle peut en acheter 7 au plus.

## Pièges à éviter
• Oublier de changer le sens de l'inégalité quand on divise par un négatif.
• Confondre ]a et [a : avec un crochet ouvert, la borne n'appartient pas à l'intervalle.
• Dans x² = 4x, ne pas diviser par x : on factorise x(x − 4) = 0 et on garde x = 0.""",
questions=[
(1, "La solution de 2x − 6 = 0 est :", "3", "−3", "6", "1/3",
 "2x = 6, donc x = 3."),
(1, "L'ensemble des réels x tels que −2 ≤ x < 3 s'écrit :", "[−2 ; 3[", "]−2 ; 3]", "[−2 ; 3]", "]−2 ; 3[",
 "−2 est compris (crochet fermé), 3 est exclu (crochet ouvert)."),
(1, "Le nombre 3 appartient-il à l'intervalle ]−2 ; 3[ ?", "Non, 3 est exclu (crochet ouvert)", "Oui, 3 est une borne", "Oui, car 3 > −2", "On ne peut pas savoir",
 "Le crochet est tourné vers l'extérieur en 3 : la borne n'est pas comprise."),
(2, "Les solutions de (x − 2)(x + 5) = 0 sont :", "2 et −5", "−2 et 5", "2 et 5", "seulement 2",
 "Produit nul : x − 2 = 0 ou x + 5 = 0."),
(2, "L'ensemble des solutions de 3x + 1 > 7 est :", "]2 ; +∞[", "[2 ; +∞[", "]−∞ ; 2[", "]6 ; +∞[",
 "3x > 6, donc x > 2 (inégalité stricte : 2 exclu)."),
(3, "L'ensemble des solutions de −2x + 4 ≥ 0 est :", "]−∞ ; 2]", "[2 ; +∞[", "]−∞ ; −2]", "]−∞ ; 2[",
 "−2x ≥ −4 ; on divise par −2 et on change le sens : x ≤ 2."),
(2, "Pour x > 2, l'expression −3x + 6 est :", "strictement négative", "strictement positive", "nulle", "positive puis négative",
 "−3x + 6 s'annule en 2 et a le signe de a = −3 à droite de 2."),
(2, "[−1 ; 4] ∩ [2 ; 6] est égal à :", "[2 ; 4]", "[−1 ; 6]", "[−1 ; 2]", "[4 ; 6]",
 "L'intersection contient les nombres communs aux deux intervalles."),
(2, "[−1 ; 4] ∪ [2 ; 6] est égal à :", "[−1 ; 6]", "[2 ; 4]", "[−1 ; 2]", "[−1 ; 4]",
 "La réunion contient les nombres de l'un ou de l'autre : de −1 à 6."),
(3, "L'ensemble des solutions de (x − 1)(x + 3) < 0 est :", "]−3 ; 1[", "]−∞ ; −3[ ∪ ]1 ; +∞[", "]−1 ; 3[", "[−3 ; 1]",
 "Racines −3 et 1 ; le tableau de signes montre que le produit est négatif entre les racines."),
(3, "Awa a 2 500 F, achète des cahiers à 300 F et veut garder au moins 400 F. Nombre maximal de cahiers :", "7", "8", "6", "9",
 "2 500 − 300n ≥ 400 donne n ≤ 7 ; avec 8 cahiers il ne resterait que 100 F."),
(4, "Les solutions de l'équation x² = 4x sont :", "0 et 4", "seulement 4", "−4 et 4", "0 et −4",
 "x² − 4x = 0, soit x(x − 4) = 0 : x = 0 ou x = 4."),
]),

dict(
nom="Systèmes d'équations linéaires",
fiche="""## Définition
Un système de deux équations linéaires à deux inconnues s'écrit :
{ ax + by = c ; a'x + b'y = c' }.
Une solution est un couple (x ; y) qui vérifie LES DEUX équations à la fois.

## Méthode par substitution
On exprime une inconnue en fonction de l'autre dans une équation, puis on remplace dans l'autre.
Exemple : { 2x + 3y = 12 ; x − y = 1 }. On tire x = y + 1.
2(y + 1) + 3y = 12 ⇔ 5y = 10 ⇔ y = 2, puis x = 3. Solution : (3 ; 2).

## Méthode par combinaison
On additionne (ou soustrait) les équations, éventuellement multipliées, pour éliminer une inconnue.
Exemple : { 3x + 2y = 7 ; 3x − 2y = 5 }. En additionnant : 6x = 12, x = 2 ; puis 2y = 1, y = 1/2.

## Méthode graphique
Chaque équation est une droite. La solution est le couple des coordonnées du point d'intersection.
[[schema:m2a-systeme-graphique|Les droites x + y = 5 et x − y = 1 se coupent en (3 ; 2)]]
• Droites sécantes : une seule solution.
• Droites parallèles distinctes : aucune solution.
• Droites confondues (ex. x + y = 5 et 2x + 2y = 10) : une infinité de solutions.

## Exemple résolu : les jus
Pour une fête, on achète 20 litres de jus : du bissap à 400 F le litre et du gnamankoudji à 500 F le litre.
On dépense 9 200 F. On note x et y les quantités.
{ x + y = 20 ; 400x + 500y = 9 200 }. Avec y = 20 − x : 400x + 10 000 − 500x = 9 200, donc x = 8.
On achète 8 L de bissap et 12 L de gnamankoudji.
Vérification : 8 × 400 + 12 × 500 = 3 200 + 6 000 = 9 200 F.

## Pièges à éviter
• Toujours vérifier la solution dans LES DEUX équations.
• Bien écrire le couple dans l'ordre (x ; y).""",
questions=[
(1, "Une solution d'un système de deux équations à deux inconnues est :", "un couple (x ; y) qui vérifie les deux équations", "un réel qui vérifie une équation", "un couple qui vérifie au moins une des équations", "la somme x + y",
 "Le couple doit satisfaire les deux équations en même temps."),
(1, "Le couple (2 ; 1) est solution du système :", "{ x + y = 3 ; x − y = 1 }", "{ x + y = 3 ; x − y = 3 }", "{ x + y = 2 ; x − y = 1 }", "{ 2x + y = 4 ; x − y = 1 }",
 "2 + 1 = 3 et 2 − 1 = 1 : les deux équations sont vérifiées."),
(2, "La solution du système { x + y = 10 ; x − y = 4 } est :", "(7 ; 3)", "(3 ; 7)", "(6 ; 4)", "(5 ; 5)",
 "En additionnant : 2x = 14, x = 7, puis y = 3."),
(2, "La solution du système { y = 2x ; x + y = 9 } est :", "(3 ; 6)", "(6 ; 3)", "(2 ; 7)", "(4,5 ; 4,5)",
 "On remplace y par 2x : 3x = 9, x = 3 et y = 6."),
(2, "Dans { 3x + 2y = 7 ; 3x − 2y = 5 }, en additionnant membre à membre on obtient :", "6x = 12", "4y = 2", "6x = 2", "0 = 12",
 "Les termes 2y et −2y s'éliminent : 6x = 7 + 5 = 12."),
(3, "La solution du système { 2x + 3y = 12 ; x − y = 1 } est :", "(3 ; 2)", "(2 ; 3)", "(6 ; 0)", "(4 ; 3)",
 "x = y + 1, puis 2(y + 1) + 3y = 12, donc y = 2 et x = 3."),
(2, "Sur le schéma, la solution du système { x + y = 5 ; x − y = 1 } est :", "(3 ; 2)", "(2 ; 3)", "(5 ; 1)", "(1 ; 5)",
 "C'est le point d'intersection des deux droites : 3 + 2 = 5 et 3 − 2 = 1.", "m2a-systeme-graphique"),
(3, "Si les deux droites d'un système sont parallèles et distinctes, le système a :", "aucune solution", "une seule solution", "deux solutions", "une infinité de solutions",
 "Les droites ne se coupent jamais : il n'y a pas de point commun."),
(3, "Le système { x + y = 5 ; 2x + 2y = 10 } a :", "une infinité de solutions", "aucune solution", "une seule solution, (5 ; 0)", "deux solutions",
 "La 2e équation est la 1re multipliée par 2 : les droites sont confondues."),
(3, "On achète 20 L de jus à 400 F et 500 F le litre pour 9 200 F. On a pris :", "8 L à 400 F et 12 L à 500 F", "12 L à 400 F et 8 L à 500 F", "10 L de chaque", "9 L à 400 F et 11 L à 500 F",
 "x + y = 20 et 400x + 500y = 9 200 donnent x = 8 et y = 12."),
(4, "À Bouaké, 2 kg de riz et 1 kg de sucre coûtent 1 700 F ; 1 kg de riz et 2 kg de sucre, 1 900 F. Le kg de riz coûte :", "500 F", "700 F", "600 F", "850 F",
 "En additionnant : 3r + 3s = 3 600, r + s = 1 200 ; avec 2r + s = 1 700 : r = 500 F (et s = 700 F)."),
(4, "Une classe de 45 élèves compte 9 filles de plus que de garçons. Nombre de filles :", "27", "18", "36", "22",
 "f + g = 45 et f − g = 9 : 2f = 54, f = 27 (et g = 18)."),
]),

dict(
nom="Généralités sur les fonctions",
fiche="""## Fonction numérique
Une fonction f définie sur un ensemble D associe à chaque réel x de D un unique réel noté f(x).
• f(x) est l'image de x ; x est un antécédent de f(x).
• L'ensemble de définition D est l'ensemble des x qui ont une image.
Exemple : f(x) = 1/(x − 2) n'est pas définie en 2 (division par 0) : D = ℝ \\ {2}.

## Calculer images et antécédents
f(x) = 2x + 3 : image de 4 : f(4) = 11. Antécédent de 7 : 2x + 3 = 7, donc x = 2.
Une image est unique ; un nombre peut avoir plusieurs antécédents, ou aucun.

## Sens de variation
• f est croissante sur I si, pour a < b dans I, f(a) ≤ f(b) : la courbe monte.
• f est décroissante sur I si, pour a < b dans I, f(a) ≥ f(b) : la courbe descend.
• On résume dans un tableau de variations (flèches montantes et descendantes).

## Maximum, minimum
M est le maximum de f sur I s'il existe a dans I avec f(a) = M et f(x) ≤ M pour tout x de I.
Le minimum se définit de même avec f(x) ≥ m. Maximum et minimum sont des extremums.

## Lecture graphique
[[schema:m2a-courbe-variations|Courbe d'une fonction f définie sur [−3 ; 4]]]
• Image de 0 : on lit l'ordonnée du point d'abscisse 0 : f(0) = 2.
• Antécédents de 1 : abscisses des points d'ordonnée 1 : −1 et 2.
• f est croissante sur [−3 ; 1], décroissante sur [1 ; 4].
• Maximum 3 atteint en 1 ; minimum −3 atteint en 4.
• f(x) ≥ 0 quand la courbe est au-dessus de l'axe des abscisses : S = [−2 ; 2,5].

## Exemple de la vie courante
Un arbre planté au Jardin botanique de Bingerville mesure 50 cm, puis 58, 65 et 71 cm les mois suivants.
La hauteur est une fonction du temps ; sur ces mois elle est croissante.

## Pièges à éviter
• Image : on lit sur l'axe vertical. Antécédent : on lit sur l'axe horizontal.
• Le maximum est une valeur de f(x), pas la valeur de x où il est atteint.""",
questions=[
(1, "Pour f(x) = 2x + 3, l'image de 4 est :", "11", "9", "24", "5",
 "f(4) = 2 × 4 + 3 = 11."),
(1, "L'ensemble de définition de f(x) = 1/(x − 2) est :", "ℝ privé de 2", "ℝ", "ℝ privé de −2", "]2 ; +∞[",
 "On ne peut pas diviser par 0 : x − 2 ≠ 0, donc x ≠ 2."),
(2, "Pour f(x) = 2x + 3, l'antécédent de 7 est :", "2", "17", "5", "−2",
 "2x + 3 = 7 donne 2x = 4, soit x = 2."),
(2, "Pour f(x) = 3 − x, la solution de f(x) = 5 est :", "−2", "2", "8", "−8",
 "3 − x = 5 donne x = −2."),
(2, "D'après la courbe, l'image de 0 par f est :", "2", "−2", "1", "3",
 "Le point de la courbe d'abscisse 0 a pour ordonnée 2.", "m2a-courbe-variations"),
(2, "D'après la courbe, les antécédents de 1 par f sont :", "−1 et 2", "seulement −1", "2 et 3", "0 et 1",
 "La droite horizontale y = 1 coupe la courbe aux points d'abscisses −1 et 2.", "m2a-courbe-variations"),
(3, "D'après la courbe, le maximum de f sur [−3 ; 4] est :", "3, atteint en x = 1", "1, atteint en x = 3", "4, atteint en x = −3", "3, atteint en x = 4",
 "Le point le plus haut de la courbe est (1 ; 3).", "m2a-courbe-variations"),
(3, "D'après la courbe, f est :", "croissante sur [−3 ; 1] puis décroissante sur [1 ; 4]", "décroissante sur [−3 ; 1] puis croissante sur [1 ; 4]", "croissante sur tout [−3 ; 4]", "décroissante sur tout [−3 ; 4]",
 "La courbe monte jusqu'au point (1 ; 3), puis descend.", "m2a-courbe-variations"),
(4, "D'après la courbe, l'ensemble des solutions de f(x) ≥ 0 est :", "[−2 ; 2,5]", "[−3 ; 1]", "[0 ; 3]", "[−2 ; 4]",
 "La courbe est sur ou au-dessus de l'axe des abscisses entre x = −2 et x = 2,5.", "m2a-courbe-variations"),
(2, "Dire que f est croissante sur I signifie que, pour a < b dans I :", "f(a) ≤ f(b)", "f(a) ≥ f(b)", "f(a) = f(b)", "f(a) > 0",
 "Quand x augmente, f(x) augmente (ou reste égal) : la courbe monte."),
(3, "f est décroissante sur [0 ; 5]. On peut affirmer que :", "f(1) ≥ f(4)", "f(1) ≤ f(4)", "f(4) > f(1)", "f(1) = 0",
 "1 < 4 et f décroissante : l'ordre est inversé, f(1) ≥ f(4)."),
(3, "Un arbre mesure 50 cm, puis 58, 65 et 71 cm les trois mois suivants. Sur cette période, sa hauteur :", "a toujours augmenté", "a toujours diminué", "est restée constante", "a augmenté puis diminué",
 "Chaque mois la hauteur est plus grande que le mois précédent : fonction croissante."),
]),

dict(
nom="Étude de fonctions élémentaires",
fiche="""## Fonctions linéaires et affines
• Linéaire : f(x) = ax. Sa courbe est une droite passant par l'origine (situation de proportionnalité).
• Affine : f(x) = ax + b. Sa courbe est une droite ; a est le coefficient directeur, b l'ordonnée à l'origine.
• a > 0 : f croissante sur ℝ ; a < 0 : f décroissante ; a = 0 : f constante.
• Calcul de a : a = (f(x₂) − f(x₁)) / (x₂ − x₁). Exemple : droite par (1 ; 2) et (3 ; 8) : a = 6/2 = 3.
• Pour tracer : deux points suffisent.

## Fonction affine par intervalles
Formule différente selon l'intervalle. Exemple : un livreur à moto facture 1 000 F jusqu'à 5 km,
puis 200 F par km au-delà : f(x) = 1 000 sur [0 ; 5] et f(x) = 1 000 + 200(x − 5) pour x > 5.
Pour 8 km : 1 000 + 200 × 3 = 1 600 F. La courbe est formée de segments.

## Fonction carré : x ↦ x²
• Définie sur ℝ ; x² ≥ 0 ; (−x)² = x².
• Décroissante sur ]−∞ ; 0], croissante sur [0 ; +∞[. Minimum 0 atteint en 0.
• Courbe : une parabole, symétrique par rapport à l'axe des ordonnées.
• x² = 4 a deux solutions : −2 et 2.

## Fonction inverse : x ↦ 1/x
• Définie sur ℝ* = ℝ privé de 0.
• Décroissante sur ]−∞ ; 0[ et décroissante sur ]0 ; +∞[.
• Courbe : une hyperbole en deux branches, symétrique par rapport à l'origine.
[[schema:m2a-carre-inverse|La parabole y = x² et l'hyperbole y = 1/x]]

## Utiliser le sens de variation
• Sur [0 ; +∞[, x² conserve l'ordre : 2 < 3 donne 4 < 9.
• Sur ]−∞ ; 0], x² inverse l'ordre : si −3 ≤ x ≤ −1, alors 1 ≤ x² ≤ 9.
• Sur ]0 ; +∞[, 1/x inverse l'ordre : 2 < 7 donne 1/2 > 1/7.
• Sur [−2 ; 3], x² a pour minimum 0 (en 0) et pour maximum 9 (en 3).

## Pièges à éviter
• Sur un intervalle qui contient 0, x² n'est ni croissante ni décroissante : on découpe en 0.
• 1/x n'est pas décroissante sur ℝ* d'un seul bloc : −1 < 1 et 1/(−1) = −1 < 1 = 1/1, l'ordre n'est pas inversé.""",
questions=[
(1, "La fonction f(x) = −2x + 5 est :", "décroissante sur ℝ", "croissante sur ℝ", "constante", "croissante puis décroissante",
 "Le coefficient a = −2 est négatif."),
(1, "La représentation graphique d'une fonction linéaire est :", "une droite passant par l'origine", "une parabole", "une hyperbole", "une droite qui ne passe jamais par l'origine",
 "f(x) = ax donne f(0) = 0 : la droite passe par O."),
(2, "La fonction affine f telle que f(0) = 1 et f(2) = 7 est :", "f(x) = 3x + 1", "f(x) = 3x + 7", "f(x) = 2x + 3", "f(x) = 4x + 1",
 "b = f(0) = 1 et a = (7 − 1)/(2 − 0) = 3."),
(2, "Le coefficient directeur de la droite passant par (1 ; 2) et (3 ; 8) est :", "3", "6", "1/3", "5",
 "a = (8 − 2)/(3 − 1) = 6/2 = 3."),
(2, "Sur l'intervalle [−3 ; 0], la fonction carré est :", "décroissante", "croissante", "constante", "négative",
 "x ↦ x² est décroissante sur ]−∞ ; 0]."),
(3, "Sur [−2 ; 3], le minimum de la fonction x ↦ x² est :", "0", "4", "−4", "9",
 "0 appartient à [−2 ; 3] et x² ≥ 0 = 0² : le minimum est 0, atteint en 0."),
(3, "Sur [−2 ; 3], le maximum de la fonction x ↦ x² est :", "9", "4", "6", "13",
 "Les candidats sont les bornes : (−2)² = 4 et 3² = 9 ; le maximum est 9."),
(2, "L'ensemble de définition de la fonction inverse x ↦ 1/x est :", "ℝ privé de 0", "ℝ", "[0 ; +∞[", "]0 ; +∞[",
 "On ne peut pas calculer 1/0 ; tous les autres réels ont une image, y compris les négatifs."),
(3, "La fonction inverse est décroissante sur ]0 ; +∞[ et 2 < 7. Donc :", "1/2 > 1/7", "1/2 < 1/7", "1/2 = 1/7", "on ne peut pas comparer 1/2 et 1/7",
 "Une fonction décroissante inverse l'ordre."),
(3, "Un livreur facture 1 000 F jusqu'à 5 km, puis 200 F par km au-delà de 5 km. Prix d'une course de 8 km :", "1 600 F", "2 600 F", "1 000 F", "1 800 F",
 "1 000 + 200 × (8 − 5) = 1 000 + 600 = 1 600 F."),
(4, "Les solutions de l'équation x² = 4 sont :", "−2 et 2", "seulement 2", "16", "−4 et 4",
 "La parabole coupe la droite y = 4 en deux points, d'abscisses −2 et 2."),
(4, "On sait que −3 ≤ x ≤ −1. On en déduit :", "1 ≤ x² ≤ 9", "−9 ≤ x² ≤ −1", "1 ≤ x² ≤ 3", "3 ≤ x² ≤ 9",
 "Sur ]−∞ ; 0], le carré inverse l'ordre : (−1)² = 1 et (−3)² = 9."),
]),

dict(
nom="Statistique",
fiche="""## Vocabulaire
• Population, individu, caractère (quantitatif discret ou continu), effectif nᵢ, effectif total N.
• Fréquence : fᵢ = nᵢ / N (souvent en %). 10 élèves sur 40 : 10/40 = 25 %.
• Série chronologique : valeurs relevées au cours du temps (pluie par mois, prix du cacao par année…).
On la représente par des points reliés, le temps en abscisse.

## Moyenne
x̄ = (n₁x₁ + n₂x₂ + … + nₚxₚ) / N.
Caractère continu (classes) : on remplace chaque classe par son centre. Centre de [30 ; 60[ : 45.
Exemple : notes 8, 10, 12, 14, 16 d'effectifs 3, 5, 7, 4, 1 (N = 20).
x̄ = (24 + 50 + 84 + 56 + 16)/20 = 230/20 = 11,5.

## Effectifs cumulés
• Croissants (ECC) : nombre d'individus dont la valeur est inférieure ou égale à xᵢ.
• Décroissants (ECD) : nombre d'individus dont la valeur est supérieure ou égale à xᵢ.
Exemple : ECD de 12 : 7 + 4 + 1 = 12 ; ECD de 14 : 4 + 1 = 5.
• Les fréquences cumulées se calculent de la même façon.

## Médiane
La médiane Me partage la série rangée en deux groupes de même effectif.
• N impair : valeur de rang (N + 1)/2. Série 3, 7, 9, 12, 20 : Me = 9.
• N pair : moyenne des valeurs de rangs N/2 et N/2 + 1. Série 4, 6, 10, 11 : Me = (6 + 10)/2 = 8.
• Graphiquement : abscisse du point du polygone des ECD d'ordonnée N/2.

## Exemple résolu : revenus dans un quartier de San-Pedro
Revenus mensuels de 100 ménages (milliers de F) : classes [0 ; 30[, [30 ; 60[, [60 ; 90[, [90 ; 120[, [120 ; 150[,
effectifs 10, 20, 30, 25, 15. ECD aux bornes inférieures : 100, 90, 70, 40, 15 (puis 0 en 150).
[[schema:m2a-ecd-revenus|Polygone des effectifs cumulés décroissants et médiane]]
• Médiane : 60 + 30 × (70 − 50)/(70 − 40) = 80, soit 80 000 F.
• Revenu d'au moins 90 000 F : 40 ménages ; moins de 90 000 F : 60 ménages, soit 60 %.
• Moyenne : (15×10 + 45×20 + 75×30 + 105×25 + 135×15)/100 = 79,5, soit 79 500 F.

## Pièges à éviter
• Toujours ranger les valeurs avant de chercher la médiane.
• Ne pas confondre médiane et moyenne : elles sont souvent différentes.""",
questions=[
(1, "Une série chronologique est une série :", "dont les valeurs sont relevées au cours du temps", "rangée par ordre croissant", "dont toutes les valeurs sont égales", "qui n'a pas de moyenne",
 "Exemple : le prix du kilo de cacao année après année."),
(2, "Notes 8, 10, 12, 14, 16 d'effectifs 3, 5, 7, 4, 1. La moyenne est :", "11,5", "12", "11", "12,5",
 "(24 + 50 + 84 + 56 + 16)/20 = 230/20 = 11,5."),
(2, "Notes 8, 10, 12, 14, 16 d'effectifs 3, 5, 7, 4, 1. La médiane est :", "12", "11,5", "10", "14",
 "N = 20 : les valeurs de rangs 10 et 11 valent toutes deux 12."),
(2, "Notes 8, 10, 12, 14, 16 d'effectifs 3, 5, 7, 4, 1. L'effectif cumulé décroissant de la note 14 est :", "5", "19", "4", "1",
 "Élèves ayant au moins 14 : 4 + 1 = 5."),
(1, "La médiane de la série 3, 7, 9, 12, 20 est :", "9", "10,2", "12", "7",
 "5 valeurs rangées : la 3e, 9, est au milieu."),
(2, "La médiane de la série 4, 6, 10, 11 est :", "8", "7,75", "10", "6",
 "N = 4 pair : (6 + 10)/2 = 8."),
(1, "Dans une classe de 40 élèves, 10 ont 15 ans. La fréquence des élèves de 15 ans est :", "25 %", "10 %", "40 %", "4 %",
 "10/40 = 0,25 = 25 %."),
(2, "Le centre de la classe [30 ; 60[ est :", "45", "30", "60", "90",
 "Centre = (30 + 60)/2 = 45."),
(3, "D'après le polygone, le nombre de ménages ayant un revenu d'au moins 90 000 F est :", "40", "70", "15", "60",
 "Le point d'abscisse 90 a pour ordonnée 40 (ECD).", "m2a-ecd-revenus"),
(3, "D'après le polygone, le revenu médian est :", "80 000 F", "75 000 F", "90 000 F", "60 000 F",
 "L'ordonnée N/2 = 50 correspond à l'abscisse 80 (milliers de F).", "m2a-ecd-revenus"),
(4, "D'après le polygone (100 ménages), le pourcentage de ménages sous le seuil de 90 000 F est :", "60 %", "40 %", "30 %", "70 %",
 "40 ménages ont au moins 90 000 F ; 100 − 40 = 60 ménages sont en dessous, soit 60 %.", "m2a-ecd-revenus"),
(4, "Classes [0 ; 30[, [30 ; 60[, [60 ; 90[, [90 ; 120[, [120 ; 150[ (milliers de F), effectifs 10, 20, 30, 25, 15. La moyenne est :", "79 500 F", "75 000 F", "80 000 F", "90 000 F",
 "Avec les centres : (150 + 900 + 2 250 + 2 625 + 2 025)/100 = 79,5 milliers de F."),
]),

dict(
nom="Dénombrement",
fiche="""## Ensembles finis
• Le cardinal d'un ensemble fini A, noté card(A), est son nombre d'éléments.
• A ∩ B (« A et B ») : éléments communs à A et à B.
• A ∪ B (« A ou B ») : éléments de A, de B, ou des deux.
• Complémentaire de A dans E : éléments de E qui ne sont pas dans A ; card = card(E) − card(A).
Exemple : A = {1 ; 2 ; 3 ; 4}, B = {3 ; 4 ; 5} : A ∩ B = {3 ; 4}, A ∪ B = {1 ; 2 ; 3 ; 4 ; 5}.

## Cardinal d'une réunion
card(A ∪ B) = card(A) + card(B) − card(A ∩ B).
On retire l'intersection, sinon ses éléments sont comptés deux fois.

## Traduire les mots
• « et » → ∩ ; « ou » → ∪ ; « ni… ni… » → hors de A ∪ B.
• « au moins un » : un ou plusieurs ; « au plus deux » : 0, 1 ou 2.

## Outils pour dénombrer
• Diagramme de Venn (patates).
• Tableau à double entrée : on lit les effectifs croisés (filles / garçons, internes / externes…).
• Arbre : à chaque étape une branche par choix ; le nombre de résultats est le produit des choix.
Exemple : 3 entrées et 4 plats donnent 3 × 4 = 12 menus.

## Exemple résolu
150 élèves parlent espagnol ou allemand : 95 parlent espagnol, 67 allemand.
card(Esp ∩ All) = 95 + 67 − 150 = 12 élèves parlent les deux langues.
Espagnol seulement : 95 − 12 = 83 ; allemand seulement : 67 − 12 = 55.
[[schema:m2a-venn-langues|Diagramme de Venn des langues parlées]]

## Exemple : « ni l'un ni l'autre »
Village de 200 planteurs : 120 cultivent le cacao, 90 l'hévéa, 30 aucun des deux.
Au moins une culture : 200 − 30 = 170. Les deux : 120 + 90 − 170 = 40.

## Pièges à éviter
• Additionner card(A) et card(B) sans retirer l'intersection.
• Confondre « au moins un » et « exactement un ».""",
questions=[
(1, "A = {1 ; 2 ; 3 ; 4} et B = {3 ; 4 ; 5}. A ∩ B est égal à :", "{3 ; 4}", "{1 ; 2 ; 3 ; 4 ; 5}", "{1 ; 2}", "{5}",
 "L'intersection contient les éléments communs."),
(1, "A = {1 ; 2 ; 3 ; 4} et B = {3 ; 4 ; 5}. A ∪ B est égal à :", "{1 ; 2 ; 3 ; 4 ; 5}", "{3 ; 4}", "{1 ; 2 ; 5}", "{1 ; 2 ; 3 ; 4}",
 "La réunion contient les éléments de A ou de B, chacun écrit une seule fois."),
(1, "Le symbole ∩ traduit le mot :", "et", "ou", "ni", "sans",
 "A ∩ B : les éléments qui sont dans A ET dans B."),
(2, "La formule du cardinal d'une réunion est card(A ∪ B) =", "card(A) + card(B) − card(A ∩ B)", "card(A) + card(B) + card(A ∩ B)", "card(A) × card(B)", "card(A) + card(B)",
 "On retire l'intersection, comptée deux fois dans card(A) + card(B)."),
(2, "150 élèves parlent espagnol ou allemand ; 95 parlent espagnol et 67 allemand. Nombre d'élèves parlant les deux :", "12", "28", "55", "162",
 "95 + 67 − 150 = 12."),
(2, "D'après le diagramme, le nombre d'élèves qui parlent seulement espagnol est :", "83", "95", "12", "55",
 "95 − 12 = 83 (on retire ceux qui parlent aussi allemand).", "m2a-venn-langues"),
(2, "Sur 40 élèves, 15 font du football. Le nombre d'élèves qui n'en font pas est :", "25", "15", "55", "40",
 "Complémentaire : 40 − 15 = 25."),
(2, "Un maquis de Yamoussoukro propose 3 entrées et 4 plats. Nombre de menus « entrée + plat » :", "12", "7", "6", "24",
 "Arbre : 3 branches, puis 4 branches pour chacune : 3 × 4 = 12."),
(3, "On lance une pièce de 100 F puis une pièce de 200 F (pile P ou face F). Nombre d'issues avec au moins un pile :", "3", "2", "1", "4",
 "Issues : PP, PF, FP, FF ; seule FF ne contient aucun pile."),
(3, "Avec les chiffres 1, 2 et 3, répétitions permises, combien de codes à 2 chiffres peut-on former ?", "9", "6", "3", "8",
 "3 choix pour le 1er chiffre, 3 pour le 2e : 3 × 3 = 9."),
(3, "Une classe compte 22 filles et 28 garçons ; 8 filles et 12 garçons sont internes. Nombre d'élèves qui sont des filles ou des internes :", "34", "42", "30", "20",
 "card(F ∪ I) = 22 + 20 − 8 = 34."),
(4, "200 planteurs : 120 cultivent le cacao, 90 l'hévéa et 30 aucun des deux. Nombre de planteurs cultivant les deux :", "40", "10", "70", "30",
 "Au moins une culture : 170. Les deux : 120 + 90 − 170 = 40."),
]),

dict(
nom="Révision de l'année",
fiche="""## Calcul numérique
• aᵐ × aⁿ = aᵐ⁺ⁿ ; a⁻ⁿ = 1/aⁿ ; √(ab) = √a × √b.
• Supprimer un radical au dénominateur : multiplier par √a ou par la quantité conjuguée.
• Évolutions successives : on multiplie les coefficients (1 + t/100) ou (1 − t/100).

## Calcul littéral
• (a + b)² = a² + 2ab + b² ; (a − b)² = a² − 2ab + b² ; (a − b)(a + b) = a² − b².
• Factoriser : facteur commun, puis identités remarquables.

## Équations, inéquations, systèmes
• ax + b = 0 : x = −b/a. Produit nul : un des facteurs est nul.
• Diviser une inégalité par un négatif change son sens. Solutions écrites en intervalles.
• Système : substitution, combinaison ou méthode graphique (point d'intersection).

## Fonctions
• Image : f(a) ; antécédent : solution de f(x) = b.
• Affine ax + b : croissante si a > 0, décroissante si a < 0.
• x² : décroissante sur ]−∞ ; 0], croissante sur [0 ; +∞[. 1/x : décroissante sur ]−∞ ; 0[ et sur ]0 ; +∞[.

## Statistique
• Moyenne : Σ nᵢxᵢ / N (centres des classes si caractère continu).
• Médiane : valeur du milieu de la série rangée ; graphiquement, abscisse du point d'ordonnée N/2 sur le polygone des ECD.
• ECD de xᵢ : nombre d'individus ayant une valeur supérieure ou égale à xᵢ.

## Dénombrement
• card(A ∪ B) = card(A) + card(B) − card(A ∩ B).
• Arbre : on multiplie le nombre de choix à chaque étape.

## Méthode pour réussir
• Relire la question, identifier le chapitre, écrire la formule, puis calculer.
• Vérifier le résultat : remplacer dans l'équation, contrôler l'ordre de grandeur.
• Pour un pourcentage, se demander si le résultat doit être plus grand ou plus petit que le départ.""",
questions=[
(1, "5² × 5⁻² est égal à :", "1", "0", "25", "625",
 "5² × 5⁻² = 5⁰ = 1."),
(1, "√16 + √9 est égal à :", "7", "5", "25", "12",
 "√16 = 4 et √9 = 3 : 4 + 3 = 7 (et non √25)."),
(2, "Deux augmentations successives de 10 % équivalent à une augmentation de :", "21 %", "20 %", "11 %", "1,21 %",
 "1,1 × 1,1 = 1,21, soit une hausse de 21 %."),
(2, "La factorisation de 9x² − 4 est :", "(3x − 2)(3x + 2)", "(3x − 2)²", "(9x − 4)(9x + 4)", "(3x − 4)(3x + 1)",
 "9x² − 4 = (3x)² − 2² = (3x − 2)(3x + 2)."),
(2, "La solution de 5x − 3 = 2x + 9 est :", "4", "2", "−4", "3",
 "3x = 12, donc x = 4."),
(3, "L'ensemble des solutions de −x + 2 < 0 est :", "]2 ; +∞[", "]−∞ ; 2[", "]−2 ; +∞[", "[2 ; +∞[",
 "−x < −2 ; on multiplie par −1 et on change le sens : x > 2."),
(3, "La solution du système { x + y = 7 ; 2x − y = 2 } est :", "(3 ; 4)", "(4 ; 3)", "(2 ; 5)", "(3 ; 2)",
 "En additionnant : 3x = 9, x = 3, puis y = 4."),
(2, "Pour f(x) = x², l'image de −3 est :", "9", "−9", "−6", "6",
 "(−3)² = (−3) × (−3) = 9."),
(3, "La fonction f(x) = 4 − 3x est :", "décroissante sur ℝ", "croissante sur ℝ", "constante", "croissante sur [0 ; +∞[",
 "f(x) = −3x + 4 : coefficient a = −3 négatif."),
(2, "La moyenne des notes 12, 15, 9 et 14 est :", "12,5", "12", "13", "13,5",
 "(12 + 15 + 9 + 14)/4 = 50/4 = 12,5."),
(3, "La médiane de la série 5, 8, 2, 9, 6, 11 est :", "7", "5,5", "6", "8",
 "Série rangée : 2, 5, 6, 8, 9, 11 ; médiane = (6 + 8)/2 = 7."),
(4, "Sur 60 élèves, 35 aiment les maths, 30 le français et 10 les deux. Nombre d'élèves qui n'aiment aucune des deux matières :", "5", "15", "0", "10",
 "Au moins une : 35 + 30 − 10 = 55 ; aucune : 60 − 55 = 5."),
(4, "L'écriture de 1/(√3 − 1) sans radical au dénominateur est :", "(√3 + 1)/2", "√3 + 1", "(√3 − 1)/2", "(√3 + 1)/4",
 "On multiplie par √3 + 1 : (√3 + 1)/((√3)² − 1²) = (√3 + 1)/2."),
]),
]
