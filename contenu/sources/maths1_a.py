NIVEAU, MATIERE = "1ère A", "Mathématiques"

CHAPITRES = [
dict(
nom="Équations et inéquations du second degré",
fiche="""## Trinôme du second degré
Un trinôme est une expression P(x) = ax² + bx + c avec a ≠ 0.
Son discriminant est Δ = b² − 4ac.

## Résoudre ax² + bx + c = 0
• Si Δ > 0 : deux solutions x₁ = (−b − √Δ)/(2a) et x₂ = (−b + √Δ)/(2a).
• Si Δ = 0 : une solution double x₀ = −b/(2a).
• Si Δ < 0 : aucune solution dans ℝ.

## Factoriser
• Δ > 0 : ax² + bx + c = a(x − x₁)(x − x₂).
• Δ = 0 : ax² + bx + c = a(x − x₀)².
• Δ < 0 : pas de factorisation en produit de facteurs du premier degré.

## Équations bicarrées ax⁴ + bx² + c = 0
On pose X = x² (X ≥ 0) et on résout aX² + bX + c = 0. Puis on revient à x :
x² = X a deux solutions √X et −√X si X > 0, la seule solution 0 si X = 0, aucune si X < 0.
Exemple : x⁴ − 5x² + 4 = 0 → X² − 5X + 4 = 0 → X = 1 ou X = 4 → S = {−2 ; −1 ; 1 ; 2}.

## Signe du trinôme
• Δ > 0 : P(x) a le signe de a à l'extérieur des racines, le signe contraire entre les racines.
• Δ ≤ 0 : P(x) a le signe de a pour tout x (il s'annule en x₀ si Δ = 0).
[[schema:m1a-signe-trinome|x² − 2x − 3 est positif hors de [−1 ; 3], négatif entre −1 et 3]]

## Méthode pour une inéquation
1. Tout ramener dans un membre : P(x) < 0, P(x) ≥ 0…
2. Calculer Δ et les racines. 3. Dresser le signe. 4. Lire l'ensemble des solutions.
Pour un quotient (ax + b)/(cx + d), on étudie le signe de chaque facteur dans un tableau de signes ;
la valeur qui annule le dénominateur est une valeur interdite (toujours exclue, crochet ouvert).

## Exemple résolu
x² − 5x + 6 = 0 : Δ = 25 − 24 = 1 ; x₁ = (5 − 1)/2 = 2 et x₂ = (5 + 1)/2 = 3. S = {2 ; 3}.
x² − 5x + 6 = (x − 2)(x − 3). Comme a = 1 > 0, x² − 5x + 6 < 0 pour x ∈ ]2 ; 3[.

## Pièges à éviter
• Dans Δ = b² − 4ac, attention aux signes : pour 2x² + 3x − 5, Δ = 9 − 4 × 2 × (−5) = 49.
• Ne pas oublier le coefficient a dans la factorisation : 2x² − 3x + 1 = 2(x − 1)(x − 1/2).
• Si a < 0, le trinôme est positif ENTRE les racines.""",
questions=[
(1, "Le discriminant du trinôme 2x² + 3x − 5 est :", "49", "−31", "31", "19",
 "Δ = b² − 4ac = 3² − 4 × 2 × (−5) = 9 + 40 = 49."),
(1, "Si Δ < 0, l'équation ax² + bx + c = 0 :", "n'a aucune solution dans ℝ", "a deux solutions opposées", "a une solution double", "a deux solutions distinctes",
 "Un discriminant strictement négatif signifie qu'il n'y a pas de solution réelle."),
(2, "L'ensemble des solutions de x² − 5x + 6 = 0 est :", "{2 ; 3}", "{−2 ; −3}", "{1 ; 6}", "{−1 ; 6}",
 "Δ = 25 − 24 = 1, donc x = (5 − 1)/2 = 2 ou x = (5 + 1)/2 = 3."),
(2, "L'ensemble des solutions de x² − 6x + 9 = 0 est :", "{3}", "{−3}", "{−3 ; 3}", "∅",
 "Δ = 36 − 36 = 0 : solution double x₀ = 6/2 = 3. En effet x² − 6x + 9 = (x − 3)²."),
(2, "La forme factorisée de x² − x − 6 est :", "(x − 3)(x + 2)", "(x + 3)(x − 2)", "(x − 3)(x − 2)", "(x − 6)(x + 1)",
 "Δ = 1 + 24 = 25 ; racines (1 − 5)/2 = −2 et (1 + 5)/2 = 3, d'où (x − 3)(x + 2)."),
(3, "L'ensemble des solutions de 2x² − 3x + 1 = 0 est :", "{1/2 ; 1}", "{−1 ; −1/2}", "{1 ; 2}", "{−1/2 ; 1}",
 "Δ = 9 − 8 = 1 ; x = (3 − 1)/4 = 1/2 ou x = (3 + 1)/4 = 1."),
(2, "L'ensemble des solutions de x² − 5x + 6 < 0 est :", "]2 ; 3[", "]−∞ ; 2[ ∪ ]3 ; +∞[", "[2 ; 3]", "]−3 ; −2[",
 "Racines 2 et 3, a = 1 > 0 : le trinôme est négatif entre les racines, bornes exclues (inégalité stricte)."),
(3, "L'ensemble des solutions de x² + x + 1 > 0 est :", "ℝ", "∅", "]−1 ; 0[", "]0 ; +∞[",
 "Δ = 1 − 4 = −3 < 0 : le trinôme a toujours le signe de a = 1, donc il est toujours positif."),
(3, "L'ensemble des solutions de −x² + 4x − 3 ≥ 0 est :", "[1 ; 3]", "]1 ; 3[", "]−∞ ; 1] ∪ [3 ; +∞[", "[−3 ; −1]",
 "Δ = 16 − 12 = 4, racines 1 et 3. Comme a = −1 < 0, le trinôme est positif entre les racines, bornes comprises."),
(3, "L'ensemble des solutions de (x − 2)/(x + 1) ≥ 0 est :", "]−∞ ; −1[ ∪ [2 ; +∞[", "]−∞ ; −1] ∪ [2 ; +∞[", "]−1 ; 2]", "[−1 ; 2]",
 "Le quotient est positif quand les deux facteurs ont le même signe ; −1 est une valeur interdite (crochet ouvert), 2 est inclus."),
(4, "Un terrain rectangulaire à Bouaké a une aire de 60 m² ; sa longueur dépasse sa largeur de 7 m. Sa largeur est :", "5 m", "12 m", "7 m", "6 m",
 "x(x + 7) = 60 donne x² + 7x − 60 = 0 ; Δ = 49 + 240 = 289 = 17² ; x = (−7 + 17)/2 = 5 (l'autre racine, −12, est négative)."),
(4, "L'équation x² + bx + c = 0 a pour solutions 2 et 5. Alors :", "b = −7 et c = 10", "b = 7 et c = 10", "b = −7 et c = −10", "b = 10 et c = −7",
 "x² + bx + c = (x − 2)(x − 5) = x² − 7x + 10, donc b = −7 et c = 10."),
(3, "L'ensemble des solutions de l'équation bicarrée x⁴ − 13x² + 36 = 0 est :", "{−3 ; −2 ; 2 ; 3}", "{4 ; 9}", "{2 ; 3}", "{−9 ; −4 ; 4 ; 9}",
 "X = x² : X² − 13X + 36 = 0, Δ = 169 − 144 = 25, X = 4 ou X = 9 ; x² = 4 ou x² = 9 donne x = ±2 ou x = ±3."),
(4, "L'ensemble des solutions de x⁴ + x² − 6 = 0 est :", "{−√2 ; √2}", "{−√2 ; √2 ; −√3 ; √3}", "{−3 ; 2}", "∅",
 "X = x² : X² + X − 6 = 0 donne X = 2 ou X = −3. x² = −3 est impossible ; x² = 2 donne x = √2 ou x = −√2."),
]),
dict(
nom="Dénombrement : listes, arrangements et combinaisons",
fiche="""## Cardinal et complémentaire
• Le cardinal d'un ensemble fini E, noté card(E), est son nombre d'éléments.
• Si A ⊂ E, le complémentaire Ā contient les éléments de E qui ne sont pas dans A : card(Ā) = card(E) − card(A).
• Produit cartésien : card(A × B) = card(A) × card(B).

## p-listes (ordre compte, répétitions permises)
Le nombre de p-listes d'un ensemble à n éléments est nᵖ.
Modèle : tirages SUCCESSIFS AVEC REMISE de p boules parmi n.

## Arrangements (ordre compte, pas de répétition)
Pour p ≤ n : Aₙᵖ = n × (n − 1) × … × (n − p + 1) = n!/(n − p)!  (p facteurs).
Modèle : tirages SUCCESSIFS SANS REMISE.
• Factorielle : n! = n × (n − 1) × … × 2 × 1, et 0! = 1.
• Permutation : un arrangement des n éléments ; il y en a n!.

## Combinaisons (ordre ne compte pas)
Cₙᵖ = n!/(p!(n − p)!) = Aₙᵖ/p!
Modèle : tirages SIMULTANÉS de p boules parmi n.
• Cₙ⁰ = Cₙⁿ = 1 ; Cₙ¹ = n ; Cₙᵖ = Cₙⁿ⁻ᵖ.

## Méthode : choisir le bon outil
• L'ordre compte-t-il ? Non → combinaisons.
• Oui : répétitions possibles → p-listes ; sinon → arrangements.
• « Au moins un » : on compte souvent le complémentaire (aucun) puis on soustrait.

## Exemple résolu
Une urne contient 5 boules rouges et 3 vertes. On tire 2 boules.
• Simultanément : C₈² = 28 tirages ; bicolores : 5 × 3 = 15.
• Successivement sans remise : A₈² = 8 × 7 = 56. Avec remise : 8² = 64.

## Pièges à éviter
• A₅³ = 5 × 4 × 3 = 60 et non 5³ = 125.
• Élire un président et un trésorier (rôles distincts) : l'ordre compte, ce sont des arrangements.""",
questions=[
(1, "5! est égal à :", "120", "25", "15", "60",
 "5! = 5 × 4 × 3 × 2 × 1 = 120."),
(1, "Pour tirer simultanément p boules d'une urne, on dénombre à l'aide :", "des combinaisons", "des p-listes", "des arrangements", "des permutations",
 "Un tirage simultané ne tient pas compte de l'ordre : ce sont des combinaisons."),
(2, "A₅³ est égal à :", "60", "10", "125", "15",
 "A₅³ = 5 × 4 × 3 = 60 (trois facteurs décroissants à partir de 5)."),
(2, "C₆² est égal à :", "15", "30", "12", "36",
 "C₆² = (6 × 5)/(2 × 1) = 15."),
(2, "C₂₀¹⁸ est égal à :", "190", "380", "20", "18",
 "C₂₀¹⁸ = C₂₀² = (20 × 19)/2 = 190."),
(2, "Combien de codes de 4 chiffres (de 0 à 9, répétitions permises) peut-on former ?", "10 000", "5 040", "210", "40",
 "Ce sont des 4-listes de 10 chiffres : 10⁴ = 10 000."),
(2, "De combien de façons peut-on ranger 4 livres différents sur une étagère ?", "24", "16", "4", "256",
 "Ce sont les permutations de 4 éléments : 4! = 24."),
(3, "Une coopérative de 10 membres élit un président, un secrétaire et un trésorier (cumul interdit). Nombre de bureaux possibles :", "720", "120", "1 000", "30",
 "Les rôles sont distincts : l'ordre compte, sans répétition. A₁₀³ = 10 × 9 × 8 = 720."),
(3, "On choisit 3 délégués (sans rôle particulier) parmi 10 élèves. Nombre de choix possibles :", "120", "720", "1 000", "30",
 "L'ordre ne compte pas : C₁₀³ = (10 × 9 × 8)/(3 × 2 × 1) = 120."),
(3, "Une urne contient 5 boules rouges et 3 vertes. On tire simultanément 2 boules. Nombre de tirages de 2 boules de même couleur :", "13", "15", "28", "16",
 "Deux rouges : C₅² = 10 ; deux vertes : C₃² = 3 ; total 10 + 3 = 13."),
(4, "On tire successivement et sans remise 3 boules d'une urne de 8 boules. Nombre de tirages possibles :", "336", "512", "56", "24",
 "Successif sans remise : arrangements, A₈³ = 8 × 7 × 6 = 336."),
(4, "Une urne contient 4 boules blanches et 6 noires. On tire simultanément 3 boules. Nombre de tirages contenant au moins une blanche :", "100", "20", "144", "60",
 "Total C₁₀³ = 120 ; tirages sans blanche C₆³ = 20 ; au moins une blanche : 120 − 20 = 100."),
]),
dict(
nom="Parité et symétries d'une courbe",
fiche="""## Ensemble de définition symétrique
Dire que Df est symétrique par rapport à 0 signifie : pour tout x de Df, −x est aussi dans Df.
Exemples : ℝ, [−3 ; 3], ℝ \\ {0} le sont ; [−2 ; 3] et [0 ; +∞[ ne le sont pas.

## Fonction paire
f est paire si Df est symétrique par rapport à 0 et si, pour tout x de Df, f(−x) = f(x).
Sa courbe est symétrique par rapport à l'axe des ordonnées.
Exemples : x ↦ x², x ↦ x⁴ − 3x², x ↦ |x|.

## Fonction impaire
f est impaire si Df est symétrique par rapport à 0 et si, pour tout x de Df, f(−x) = −f(x).
Sa courbe est symétrique par rapport à l'origine O du repère.
Exemples : x ↦ x³, x ↦ 1/x, x ↦ x³ + 2x.
[[schema:m1a-paire-impaire|Courbe 1 : fonction paire (axe des ordonnées) ; courbe 2 : fonction impaire (centre O)]]

## Axe de symétrie
La droite d'équation x = a est axe de symétrie de la courbe de f si, pour tout x de Df,
(2a − x) est dans Df et f(2a − x) = f(x).

## Centre de symétrie
Le point Ω(a ; b) est centre de symétrie de la courbe de f si, pour tout x de Df,
(2a − x) est dans Df et f(2a − x) + f(x) = 2b.

## Méthode
1. Vérifier que l'ensemble de définition est symétrique. 2. Calculer f(−x) (ou f(2a − x)).
3. Comparer avec f(x) ou −f(x) (ou avec 2b − f(x)).
Pour prouver qu'une fonction n'est ni paire ni impaire, un seul contre-exemple suffit.

## Exemples résolus
• f(x) = x² − 4x + 1 : f(4 − x) = 16 − 8x + x² − 16 + 4x + 1 = x² − 4x + 1 = f(x), donc la droite x = 2 est axe de symétrie.
• g(x) = x³ − 3x², Dg = ℝ : g(2 − x) = (2 − x)³ − 3(2 − x)² = −x³ + 3x² − 4,
  g(2 − x) + g(x) = −4 = 2 × (−2) : Ω(1 ; −2) est centre de symétrie.

## Pièges à éviter
• x² sur [−2 ; 3] n'est pas paire : l'ensemble de définition n'est pas symétrique.
• Une fonction peut n'être ni paire ni impaire (ex. x² + x : f(1) = 2, f(−1) = 0).""",
questions=[
(1, "Dire que f est paire signifie que, pour tout x de Df (symétrique par rapport à 0) :", "f(−x) = f(x)", "f(−x) = −f(x)", "f(x) = 0", "f(−x) = 1/f(x)",
 "Définition d'une fonction paire : f(−x) = f(x)."),
(1, "La courbe d'une fonction impaire est symétrique par rapport :", "à l'origine O du repère", "à l'axe des ordonnées", "à l'axe des abscisses", "à la droite d'équation y = x",
 "f(−x) = −f(x) : le point (−x ; −f(x)) est le symétrique de (x ; f(x)) par rapport à O."),
(2, "La fonction f définie sur ℝ par f(x) = x⁴ − 3x² est :", "paire", "impaire", "ni paire ni impaire", "à la fois paire et impaire",
 "f(−x) = (−x)⁴ − 3(−x)² = x⁴ − 3x² = f(x)."),
(2, "La fonction f définie sur ℝ par f(x) = x³ + 2x est :", "impaire", "paire", "ni paire ni impaire", "constante",
 "f(−x) = −x³ − 2x = −(x³ + 2x) = −f(x)."),
(2, "La fonction f définie sur ℝ par f(x) = x² + x est :", "ni paire ni impaire", "paire", "impaire", "à la fois paire et impaire",
 "f(1) = 2 et f(−1) = 0 : on n'a ni f(−1) = f(1), ni f(−1) = −f(1)."),
(3, "La fonction f définie sur [−2 ; 3] par f(x) = x² est :", "ni paire ni impaire", "paire", "impaire", "paire car (−x)² = x²",
 "[−2 ; 3] n'est pas symétrique par rapport à 0 (3 est dans Df mais pas −3) : f ne peut pas être paire."),
(2, "f est une fonction impaire et f(2) = 5. Alors f(−2) est égal à :", "−5", "5", "1/5", "−1/5",
 "f(−2) = −f(2) = −5."),
(1, "Sur le schéma, la courbe 1 représente une fonction :", "paire", "impaire", "ni paire ni impaire", "dont la courbe est symétrique par rapport à O",
 "La courbe 1 est symétrique par rapport à l'axe des ordonnées : la fonction est paire.", "m1a-paire-impaire"),
(3, "La courbe de f(x) = x² − 4x + 1 admet pour axe de symétrie la droite d'équation :", "x = 2", "x = −2", "x = 4", "x = 1",
 "f(4 − x) = x² − 4x + 1 = f(x), donc la droite x = 2 (2a = 4) est axe de symétrie."),
(3, "Pour montrer que la droite x = a est axe de symétrie de la courbe de f, on vérifie que, pour tout x de Df :", "2a − x ∈ Df et f(2a − x) = f(x)", "f(2a − x) = −f(x)", "f(a − x) = f(x)", "f(x + a) = f(x) + a",
 "Le symétrique de x par rapport à a est 2a − x ; les deux points doivent avoir la même ordonnée."),
(4, "La courbe de f(x) = x³ − 3x² (définie sur ℝ) admet pour centre de symétrie le point :", "Ω(1 ; −2)", "Ω(−2 ; 1)", "Ω(1 ; 2)", "Ω(0 ; 0)",
 "f(2 − x) = (2 − x)³ − 3(2 − x)² = −x³ + 3x² − 4, donc f(2 − x) + f(x) = −4 = 2 × (−2) : Ω(1 ; −2) est centre de symétrie."),
(4, "Une fonction définie sur ℝ est à la fois paire et impaire. Alors :", "c'est la fonction nulle", "c'est la fonction x ↦ x", "c'est une fonction constante non nulle", "une telle fonction n'existe pas",
 "f(−x) = f(x) et f(−x) = −f(x) donnent f(x) = −f(x), donc f(x) = 0 pour tout x."),
]),
dict(
nom="Dérivation et étude de fonctions",
fiche="""## Nombre dérivé
Le nombre dérivé de f en a, noté f′(a), est le coefficient directeur de la tangente à la courbe de f au point A(a ; f(a)).
Intuitivement, c'est la valeur dont se rapproche le taux d'accroissement (f(a + h) − f(a))/h quand h devient très petit.

## Tangente
Équation de la tangente à la courbe de f au point d'abscisse a : y = f′(a)(x − a) + f(a).
[[schema:m1a-tangente|Tangente (T) en A(1 ; 2) à la courbe de f(x) = x² + 1 : coefficient directeur 2]]

## Dérivées usuelles
• k (constante) → 0 ; x → 1 ; ax + b → a.
• x² → 2x ; x³ → 3x² ; xⁿ → n xⁿ⁻¹.
• 1/x → −1/x² et a/x → −a/x² (x ≠ 0).

## Opérations (u et v dérivables, k réel)
• (u + v)′ = u′ + v′ ; (k u)′ = k u′ ; (uv)′ = u′v + uv′ ; (u/v)′ = (u′v − uv′)/v² (v ≠ 0).
• (u v)′ = u′v + u v′.

## Sens de variation et extremums
• Si f′ > 0 sur un intervalle I (f′ pouvant s'annuler en des points isolés), f est strictement croissante sur I.
• Si f′ < 0 sur I, f est strictement décroissante sur I ; si f′ = 0 sur I, f est constante.
• Si f′ s'annule en x₀ en changeant de signe, f admet un extremum relatif en x₀ :
  maximum si f′ passe de + à −, minimum si f′ passe de − à +.

## Méthode d'étude d'une fonction
1. Ensemble de définition. 2. Calcul de f′(x). 3. Signe de f′(x).
4. Tableau de variation avec les extremums. 5. Tracé (tangentes horizontales aux extremums).

## Exemple résolu : bénéfice maximal
Une coopérative d'Abengourou vend x tonnes de produit ; son bénéfice est B(x) = −2x² + 80x − 600 (milliers de F).
B′(x) = −4x + 80 ; B′(x) = 0 pour x = 20 ; B′ > 0 avant 20 et B′ < 0 après.
Maximum : B(20) = −800 + 1 600 − 600 = 200, soit 200 000 F pour 20 tonnes.

## Pièges à éviter
• La dérivée d'une constante est 0 : (3x² − 4x + 1)′ = 6x − 4.
• (u v)′ n'est pas u′ × v′.
• f′ > 0 signifie que f est croissante, pas que f est positive.""",
questions=[
(1, "La dérivée de f(x) = x³ est :", "f′(x) = 3x²", "f′(x) = x²", "f′(x) = 3x", "f′(x) = 3x³",
 "(xⁿ)′ = n xⁿ⁻¹ : (x³)′ = 3x²."),
(1, "La dérivée de f(x) = 5x − 7 est :", "f′(x) = 5", "f′(x) = 5x", "f′(x) = −7", "f′(x) = −2",
 "(ax + b)′ = a ; ici a = 5."),
(2, "La dérivée de f(x) = 3x² − 4x + 1 est :", "f′(x) = 6x − 4", "f′(x) = 6x − 3", "f′(x) = 3x − 4", "f′(x) = 6x² − 4",
 "(3x²)′ = 6x, (−4x)′ = −4 et la constante 1 a pour dérivée 0."),
(2, "Pour f(x) = x², le nombre dérivé f′(3) vaut :", "6", "9", "3", "2",
 "f′(x) = 2x, donc f′(3) = 6."),
(2, "La dérivée de f(x) = 1/x sur ]0 ; +∞[ est :", "f′(x) = −1/x²", "f′(x) = 1/x²", "f′(x) = −1/x", "f′(x) = x",
 "Dérivée usuelle : (1/x)′ = −1/x²."),
(2, "La dérivée de f(x) = (2x − 1)(x + 3) est :", "f′(x) = 4x + 5", "f′(x) = 2", "f′(x) = 4x − 5", "f′(x) = 2x + 5",
 "(uv)′ = u′v + uv′ = 2(x + 3) + (2x − 1) × 1 = 4x + 5 (ou développer : 2x² + 5x − 3)."),
(3, "L'équation de la tangente à la courbe de f(x) = x² au point d'abscisse 1 est :", "y = 2x − 1", "y = 2x + 1", "y = x + 1", "y = 2x",
 "f(1) = 1, f′(1) = 2 : y = 2(x − 1) + 1 = 2x − 1."),
(2, "Sur le schéma, la tangente (T) en A(1 ; 2) passe par B(3 ; 6). Le nombre dérivé f′(1) vaut :", "2", "4", "1/2", "6",
 "f′(1) est le coefficient directeur de (T) : (6 − 2)/(3 − 1) = 4/2 = 2.", "m1a-tangente"),
(2, "Si f′(x) > 0 pour tout x d'un intervalle I, alors :", "f est strictement croissante sur I", "f est strictement décroissante sur I", "f est constante sur I", "f est positive sur I",
 "Le signe de la dérivée donne le sens de variation, pas le signe de f."),
(3, "La fonction f(x) = x² − 6x + 5 est décroissante sur :", "]−∞ ; 3]", "[3 ; +∞[", "]−∞ ; 5]", "[1 ; 5]",
 "f′(x) = 2x − 6 ≤ 0 pour x ≤ 3."),
(3, "La dérivée de f(x) = x + 4/x sur ]0 ; +∞[ est :", "f′(x) = 1 − 4/x²", "f′(x) = 1 + 4/x²", "f′(x) = 1 − 4/x", "f′(x) = −4/x²",
 "(x)′ = 1 et (a/x)′ = −a/x² avec a = 4 : f′(x) = 1 − 4/x²."),
(3, "Pour f(x) = x³ − 3x, on peut affirmer :", "f admet un maximum relatif égal à 2 en x = −1", "f admet un maximum relatif égal à 2 en x = 1", "f admet un minimum relatif égal à 2 en x = −1", "f admet un maximum relatif égal à −2 en x = 1",
 "f′(x) = 3x² − 3 s'annule en −1 et 1 ; f′ passe de + à − en −1 : maximum f(−1) = −1 + 3 = 2."),
(4, "Une coopérative d'Abengourou a un bénéfice B(x) = −2x² + 80x − 600 (en milliers de F) pour x tonnes vendues. Le bénéfice maximal est :", "200 000 F", "20 000 F", "600 000 F", "1 000 000 F",
 "B′(x) = −4x + 80 = 0 pour x = 20 ; B(20) = −800 + 1 600 − 600 = 200 milliers de F."),
]),
dict(
nom="Suites numériques",
fiche="""## Généralités
Une suite (uₙ) associe à chaque entier naturel n (à partir d'un rang n₀) un réel uₙ, le terme d'indice n.
• Définition explicite : uₙ = f(n), par exemple uₙ = 3n + 2.
• Définition par récurrence : on donne u₀ et une relation uₙ₊₁ = … en fonction de uₙ.
• Sens de variation : si uₙ₊₁ − uₙ ≥ 0 pour tout n, (uₙ) est croissante ; si uₙ₊₁ − uₙ ≤ 0, elle est décroissante.

## Suite arithmétique de raison r
• uₙ₊₁ = uₙ + r : on ajoute toujours le même nombre r.
• Terme général : uₙ = u₀ + n r, et plus généralement uₙ = uₚ + (n − p) r.
• r > 0 : croissante ; r < 0 : décroissante ; r = 0 : constante.
• Somme de termes consécutifs : S = (nombre de termes) × (premier terme + dernier terme)/2.
• Cas particulier : 1 + 2 + … + n = n(n + 1)/2.

## Suite géométrique de raison q
• vₙ₊₁ = q × vₙ : on multiplie toujours par le même nombre q.
• Terme général : vₙ = v₀ × qⁿ, et plus généralement vₙ = vₚ × qⁿ⁻ᵖ.
• Si v₀ > 0 : q > 1 croissante ; 0 < q < 1 décroissante ; q = 1 constante ; q < 0 : signes alternés.
• Somme de termes consécutifs (q ≠ 1) : S = premier terme × (1 − q^(nombre de termes))/(1 − q).

## Méthode : reconnaître une suite
• uₙ₊₁ − uₙ constant → arithmétique (la raison est cette différence).
• vₙ₊₁/vₙ constant (termes non nuls) → géométrique (la raison est ce quotient).
• Une hausse de t % chaque période donne une suite géométrique de raison 1 + t/100 ;
  un versement fixe ajouté chaque période donne une suite arithmétique.

## Exemples résolus
• Épargne : Koffi a 100 000 F et ajoute 5 000 F chaque mois. uₙ = 100 000 + 5 000n ; après 12 mois, u₁₂ = 160 000 F.
• Population : une ville de 200 000 habitants augmente de 3 % par an. vₙ = 200 000 × 1,03ⁿ ;
  dans 2 ans : v₂ = 200 000 × 1,0609 = 212 180 habitants.

## Pièges à éviter
• De u₀ à uₙ, il y a n + 1 termes (et non n).
• Dans une suite géométrique, qⁿ n'est pas n × q : 3⁴ = 81, pas 12.
• Deux hausses de 3 % ne font pas 6 % : 1,03² = 1,0609, soit 6,09 %.""",
questions=[
(1, "La suite définie par uₙ = 3n + 2 a pour terme u₄ :", "14", "11", "12", "20",
 "u₄ = 3 × 4 + 2 = 12 + 2 = 14."),
(1, "Une suite arithmétique de premier terme u₀ = 5 et de raison r = 3 a pour terme général :", "uₙ = 5 + 3n", "uₙ = 3 + 5n", "uₙ = 5 × 3ⁿ", "uₙ = 5 + 3ⁿ",
 "Pour une suite arithmétique, uₙ = u₀ + n r = 5 + 3n."),
(2, "(vₙ) est géométrique de premier terme v₀ = 2 et de raison q = 3. v₄ vaut :", "162", "24", "1 296", "54",
 "v₄ = v₀ × q⁴ = 2 × 81 = 162."),
(2, "(uₙ) est arithmétique avec u₃ = 10 et u₇ = 22. Sa raison est :", "3", "12", "4", "2",
 "u₇ = u₃ + 4r, donc 4r = 22 − 10 = 12 et r = 3."),
(2, "La suite définie par uₙ = 7 − 2n est :", "décroissante", "croissante", "constante", "ni croissante ni décroissante",
 "uₙ₊₁ − uₙ = −2 < 0 : suite arithmétique de raison −2, donc décroissante."),
(2, "Les termes 3, 6, 12, 24 sont les premiers termes d'une suite :", "géométrique de raison 2", "arithmétique de raison 3", "géométrique de raison 3", "arithmétique de raison 2",
 "Chaque terme est le double du précédent : 6/3 = 12/6 = 24/12 = 2."),
(2, "La suite définie par vₙ = 5 × 0,8ⁿ est :", "décroissante", "croissante", "constante", "à termes de signes alternés",
 "Suite géométrique de premier terme 5 > 0 et de raison 0,8 comprise entre 0 et 1 : elle est décroissante."),
(3, "La somme 1 + 2 + 3 + … + 100 est égale à :", "5 050", "10 100", "5 000", "100",
 "1 + 2 + … + n = n(n + 1)/2 = 100 × 101/2 = 5 050."),
(3, "(uₙ) est arithmétique avec u₀ = 4 et r = 3. La somme u₀ + u₁ + … + u₉ vaut :", "175", "157,5", "350", "155",
 "u₉ = 4 + 9 × 3 = 31 ; il y a 10 termes : S = 10 × (4 + 31)/2 = 175."),
(3, "La somme 1 + 2 + 4 + 8 + … + 2⁹ est égale à :", "1 023", "1 024", "512", "2 046",
 "Suite géométrique de raison 2, 10 termes : S = 1 × (1 − 2¹⁰)/(1 − 2) = 2¹⁰ − 1 = 1 023."),
(3, "Une commune de 50 000 habitants voit sa population augmenter de 2 % par an. Sa population dans 2 ans sera :", "52 020", "52 000", "51 000", "54 000",
 "Suite géométrique de raison 1,02 : 50 000 × 1,02² = 50 000 × 1,0404 = 52 020."),
(4, "Aya épargne 2 000 F la 1re semaine, puis chaque semaine 500 F de plus que la précédente. Total épargné en 10 semaines :", "42 500 F", "65 000 F", "45 000 F", "6 500 F",
 "Suite arithmétique : u₁ = 2 000, u₁₀ = 2 000 + 9 × 500 = 6 500 ; S = 10 × (2 000 + 6 500)/2 = 42 500 F."),
(4, "Un capital de 100 000 F est placé à intérêts composés de 10 % par an. Au bout de 3 ans, il vaut :", "133 100 F", "130 000 F", "133 000 F", "300 000 F",
 "Chaque année le capital est multiplié par 1,1 : 100 000 × 1,1³ = 100 000 × 1,331 = 133 100 F."),
]),
dict(
nom="Statistique : paramètres de position et de dispersion",
fiche="""## Séries regroupées en classes
• Classe [a ; b[ : amplitude b − a ; centre c = (a + b)/2.
• Densité d'une classe = effectif ÷ amplitude.
• Histogramme : rectangles accolés ; avec des amplitudes inégales, la hauteur est proportionnelle à la densité.
• Classe modale : classe de plus grande densité (de plus grand effectif si les amplitudes sont égales).

## Paramètres de position
• Moyenne : x̄ = (n₁c₁ + n₂c₂ + … + nₚcₚ)/N, où cᵢ sont les centres et N l'effectif total.
• Médiane Me : valeur qui partage l'effectif en deux moitiés. Dans la classe [a ; b[ qui contient N/2 :
  Me = a + (N/2 − ECC(a)) × (b − a)/n, où ECC(a) est l'effectif cumulé avant a et n l'effectif de la classe.
• Quartiles : Q₁ (rang N/4) et Q₃ (rang 3N/4) se calculent de la même façon.
• On peut aussi lire Me, Q₁ et Q₃ sur la courbe des effectifs cumulés.

## Paramètres de dispersion
• Variance : V = (n₁c₁² + … + nₚcₚ²)/N − x̄².
• Écart type : σ = √V.
• Écart moyen : e = (n₁|c₁ − x̄| + … + nₚ|cₚ − x̄|)/N.
• Écart interquartile : Q₃ − Q₁.
Plus ces paramètres sont petits, plus la série est homogène (regroupée autour de sa moyenne ou de sa médiane).

## Exemple résolu
Durée du trajet (min) de 20 élèves de Yopougon : [0 ; 10[ : 4 ; [10 ; 20[ : 8 ; [20 ; 30[ : 6 ; [30 ; 40[ : 2.
[[schema:m1a-histogramme|Histogramme de la durée du trajet de 20 élèves]]
• Centres 5, 15, 25, 35. x̄ = (20 + 120 + 150 + 70)/20 = 360/20 = 18 min.
• Effectifs cumulés : 4 ; 12 ; 18 ; 20. N/2 = 10 tombe dans [10 ; 20[ : Me = 10 + (10 − 4) × 10/8 = 17,5 min.
• Q₁ (rang 5) : 10 + (5 − 4) × 10/8 = 11,25 ; Q₃ (rang 15) : 20 + (15 − 12) × 10/6 = 25. Écart interquartile 13,75.
• V = (4 × 25 + 8 × 225 + 6 × 625 + 2 × 1 225)/20 − 18² = 405 − 324 = 81 ; σ = 9 min.

## Pièges à éviter
• Dans la formule de la variance, on soustrait x̄² APRÈS avoir divisé par N.
• Avec des amplitudes inégales, la classe modale n'est pas forcément celle du plus grand effectif.
• L'écart type s'exprime dans la même unité que les valeurs ; la variance non.""",
questions=[
(1, "L'amplitude de la classe [20 ; 35[ est :", "15", "27,5", "55", "35",
 "Amplitude = borne supérieure − borne inférieure = 35 − 20 = 15."),
(1, "La variance d'une série vaut 81. Son écart type est :", "9", "40,5", "6 561", "81",
 "σ = √V = √81 = 9."),
(2, "Dans un histogramme à classes d'amplitudes inégales, la hauteur de chaque rectangle est proportionnelle :", "à la densité de la classe (effectif ÷ amplitude)", "à l'effectif de la classe", "au centre de la classe", "à l'amplitude de la classe",
 "C'est l'aire des rectangles qui doit être proportionnelle à l'effectif : la hauteur correspond donc à la densité."),
(2, "Une classe [10 ; 30[ a un effectif de 50. Sa densité est :", "2,5", "50", "20", "1 000",
 "Densité = effectif ÷ amplitude = 50 ÷ 20 = 2,5."),
(1, "D'après l'histogramme (classes de même amplitude), la classe modale est :", "[10 ; 20[", "[0 ; 10[", "[20 ; 30[", "[30 ; 40[",
 "Avec des amplitudes égales, la classe modale est celle du plus haut rectangle (effectif 8).", "m1a-histogramme"),
(3, "Classes [0 ; 10[, [10 ; 30[, [30 ; 40[ d'effectifs 12, 20 et 9. La classe modale est :", "[0 ; 10[", "[10 ; 30[", "[30 ; 40[", "il n'y en a pas",
 "Densités : 12/10 = 1,2 ; 20/20 = 1 ; 9/10 = 0,9. La plus grande densité est celle de [0 ; 10[."),
(2, "Série : classes [0 ; 10[, [10 ; 20[, [20 ; 30[, [30 ; 40[ d'effectifs 4, 8, 6, 2. La moyenne est :", "18", "20", "17,5", "19",
 "Centres 5, 15, 25, 35 : (4 × 5 + 8 × 15 + 6 × 25 + 2 × 35)/20 = 360/20 = 18."),
(3, "Série : classes [0 ; 10[, [10 ; 20[, [20 ; 30[, [30 ; 40[ d'effectifs 4, 8, 6, 2. La médiane est :", "17,5", "18", "15", "20",
 "N/2 = 10 ; effectifs cumulés 4 ; 12. Me = 10 + (10 − 4) × 10/8 = 17,5."),
(3, "Série : classes [0 ; 10[, [10 ; 20[, [20 ; 30[, [30 ; 40[ d'effectifs 4, 8, 6, 2. Le premier quartile Q₁ est :", "11,25", "10", "12,5", "5",
 "N/4 = 5 se trouve dans [10 ; 20[ : Q₁ = 10 + (5 − 4) × 10/8 = 11,25."),
(4, "Série : classes [0 ; 10[, [10 ; 20[, [20 ; 30[, [30 ; 40[ d'effectifs 4, 8, 6, 2 (moyenne 18). La variance est :", "81", "9", "405", "324",
 "Σnᵢcᵢ²/N = 8 100/20 = 405, puis V = 405 − 18² = 405 − 324 = 81."),
(2, "Une série a pour quartiles Q₁ = 11,25 et Q₃ = 25. Son écart interquartile est :", "13,75", "36,25", "18,125", "11,25",
 "Écart interquartile = Q₃ − Q₁ = 25 − 11,25 = 13,75."),
(2, "Deux groupes d'élèves ont la même moyenne en maths ; le groupe A a un écart type plus petit que le groupe B. On peut dire que :", "les notes de A sont plus regroupées autour de la moyenne", "les notes de A sont plus dispersées", "le groupe A a moins d'élèves", "le groupe A a de meilleures notes",
 "Un écart type plus petit traduit une série plus homogène, moins dispersée."),
]),
dict(
nom="Systèmes d'équations et d'inéquations linéaires dans ℝ × ℝ",
fiche="""## Système de deux équations à deux inconnues
Système { ax + by = c ; a′x + b′y = c′ } : une solution est un couple (x ; y) qui vérifie les deux équations.
• Substitution : on exprime une inconnue dans une équation, puis on la remplace dans l'autre.
• Combinaison : on multiplie les équations par des nombres choisis pour éliminer une inconnue en les additionnant.
• Interprétation graphique : chaque équation est une droite. Droites sécantes → un seul couple solution (le point
  d'intersection) ; droites strictement parallèles → aucune solution ; droites confondues → une infinité de solutions.
Exemple : 2x + y = 7 et x − y = 2. En additionnant : 3x = 9, donc x = 3, puis y = 7 − 6 = 1. S = {(3 ; 1)}.

## Inéquation du premier degré à deux inconnues
C'est une inéquation du type ax + by + c ≤ 0 (ou <, ≥, >), avec a et b non tous deux nuls.
Une solution est un couple (x ; y), représenté par un point du plan.

## Résolution graphique
1. Tracer la droite (D) d'équation ax + by + c = 0 : elle partage le plan en deux demi-plans.
2. Choisir un point test hors de (D) (souvent O(0 ; 0)) et remplacer ses coordonnées dans l'inéquation.
3. Si l'inégalité est vraie, le demi-plan contenant ce point est solution ; sinon, c'est l'autre.
• Inégalité large (≤, ≥) : la droite fait partie des solutions (trait plein).
• Inégalité stricte (<, >) : la droite est exclue (trait en pointillés).
• On hachure en général la partie rejetée ; la partie restante est l'ensemble des solutions.

## Système d'inéquations
L'ensemble des solutions d'un système est l'intersection des demi-plans solutions de chaque inéquation.
Les sommets de la zone se trouvent en résolvant le système formé par deux équations de droites.
[[schema:m1a-systeme-zone|Système x ≥ 0, y ≥ 0, x + 2y ≤ 8, 3x + y ≤ 9 : zone solution en vert]]

## Mise en équation d'un problème
• Choisir les inconnues (x et y, souvent des quantités positives : x ≥ 0, y ≥ 0).
• Traduire chaque contrainte (budget, temps, stock) par une inéquation.
• Résoudre graphiquement ; si les quantités sont entières, ne garder que les points à coordonnées entières.
• Pour optimiser un bénéfice, on compare sa valeur aux sommets (ou aux points entiers proches).

## Exemple résolu
Un artisan de Korhogo fabrique x tabourets et y chaises par jour.
Sculpture : x + 2y ≤ 8 ; finition : 3x + y ≤ 9 ; x ≥ 0, y ≥ 0.
Sommets : O(0 ; 0), (3 ; 0), (2 ; 3) (car x + 2y = 8 et 3x + y = 9 donnent x = 2, y = 3), (0 ; 4).
Bénéfice 2 000x + 1 000y F : 6 000 F en (3 ; 0), 7 000 F en (2 ; 3), 4 000 F en (0 ; 4).
Le bénéfice maximal est 7 000 F avec 2 tabourets et 3 chaises.

## Pièges à éviter
• Un point situé sur une droite frontière stricte n'est pas solution.
• Le point test ne doit pas être sur la droite (si (D) passe par O, choisir par exemple (1 ; 0)).""",
questions=[
(1, "Lequel de ces couples est solution de 2x + y < 5 ?", "(1 ; 2)", "(2 ; 1)", "(3 ; 0)", "(0 ; 5)",
 "2 × 1 + 2 = 4 < 5. Pour (2 ; 1) on obtient 5, qui n'est pas strictement inférieur à 5."),
(2, "La solution du système 3x + 2y = 12 et x − y = −1 est :", "(2 ; 3)", "(3 ; 2)", "(4 ; 0)", "(−2 ; 3)",
 "Substitution : x = y − 1, donc 3(y − 1) + 2y = 12, 5y = 15, y = 3 et x = 2. Vérification : 6 + 6 = 12 et 2 − 3 = −1."),
(3, "Au marché de Treichville, 2 kg de riz et 1 L d'huile coûtent 2 200 F ; 1 kg de riz et 2 L d'huile coûtent 2 900 F. Le litre d'huile coûte :", "1 200 F", "500 F", "1 100 F", "900 F",
 "2r + h = 2 200 et r + 2h = 2 900. De la 1re : h = 2 200 − 2r ; alors r + 4 400 − 4r = 2 900, r = 500 F et h = 1 200 F."),
(1, "La droite frontière de l'inéquation x + 2y − 4 ≥ 0 a pour équation :", "x + 2y − 4 = 0", "x + 2y = 0", "y = 2x − 4", "x + 2y + 4 = 0",
 "On remplace le symbole d'inégalité par « = »."),
(2, "Pour l'inéquation 3x − y > 2, la droite d'équation 3x − y = 2 :", "est exclue des solutions (tracée en pointillés)", "fait partie des solutions", "est l'ensemble de toutes les solutions", "est parallèle à l'axe des ordonnées",
 "L'inégalité est stricte : les points de la droite donnent 3x − y = 2, qui n'est pas > 2."),
(2, "Le point O(0 ; 0) appartient-il au demi-plan solution de x + y − 3 ≤ 0 ?", "Oui, car 0 + 0 − 3 = −3 ≤ 0", "Non, car −3 est négatif", "Non, car O est sur la droite", "On ne peut pas savoir sans tracer la droite",
 "On remplace : −3 ≤ 0 est vrai, donc le demi-plan contenant O est solution."),
(2, "Le point A(2 ; −1) vérifie-t-il x − 2y ≥ 5 ?", "Non, car x − 2y = 4", "Oui, car x − 2y = 4", "Oui, car x − 2y = 0", "Non, car x − 2y = 0",
 "2 − 2 × (−1) = 2 + 2 = 4, et 4 ≥ 5 est faux."),
(2, "L'ensemble des solutions de y ≥ 2 est :", "le demi-plan au-dessus de la droite y = 2, droite comprise", "le demi-plan au-dessous de la droite y = 2", "le demi-plan à droite de la droite x = 2", "la droite d'équation y = 2 seulement",
 "Les points d'ordonnée supérieure ou égale à 2 sont sur ou au-dessus de la droite horizontale y = 2."),
(2, "Awa dispose de 10 000 F pour acheter x cahiers à 500 F et y stylos à 250 F. La contrainte de budget s'écrit :", "500x + 250y ≤ 10 000", "500x + 250y ≥ 10 000", "x + y ≤ 10 000", "250x + 500y ≤ 10 000",
 "Dépense = 500x + 250y, qui ne doit pas dépasser 10 000 F."),
(3, "D'après le schéma, lequel de ces points est solution du système ?", "(1 ; 2)", "(3 ; 2)", "(0 ; 5)", "(4 ; 0)",
 "(1 ; 2) : 1 + 4 = 5 ≤ 8 et 3 + 2 = 5 ≤ 9. (3 ; 2) donne 3x + y = 11 > 9.", "m1a-systeme-zone"),
(3, "La zone solution de x ≥ 0, y ≥ 0, x + 2y ≤ 8, 3x + y ≤ 9 a pour sommets O(0 ; 0), (3 ; 0), (2 ; 3) et :", "(0 ; 4)", "(0 ; 8)", "(0 ; 9)", "(8 ; 0)",
 "Sur l'axe des ordonnées (x = 0), la contrainte x + 2y ≤ 8 donne y ≤ 4 et 3x + y ≤ 9 donne y ≤ 9 : le sommet est (0 ; 4)."),
(3, "Combien de couples d'entiers (x ; y) vérifient x ≥ 0, y ≥ 0 et x + y ≤ 2 ?", "6", "3", "4", "9",
 "(0 ; 0), (1 ; 0), (2 ; 0), (0 ; 1), (1 ; 1), (0 ; 2) : 6 couples."),
(3, "Le système x + y ≤ 1 et x + y ≥ 3 :", "n'a aucune solution", "a pour solutions les points de la droite x + y = 2", "a une infinité de solutions entre les deux droites", "a pour unique solution (1 ; 2)",
 "Une même quantité x + y ne peut pas être à la fois ≤ 1 et ≥ 3 : les deux demi-plans ne se rencontrent pas."),
(4, "Un artisan fabrique x tabourets et y chaises (entiers) avec x ≥ 0, y ≥ 0, x + 2y ≤ 8 et 3x + y ≤ 9. Bénéfice : 2 000x + 1 000y F. Le bénéfice maximal est :", "7 000 F", "6 000 F", "9 000 F", "8 000 F",
 "Aux sommets : (3 ; 0) → 6 000 F, (2 ; 3) → 7 000 F, (0 ; 4) → 4 000 F. Aucun point entier de la zone ne fait mieux que 7 000 F."),
]),
dict(
nom="Révision de l'année",
fiche="""## Second degré
• Δ = b² − 4ac. Δ > 0 : x = (−b ± √Δ)/(2a) ; Δ = 0 : x₀ = −b/(2a) ; Δ < 0 : pas de solution.
• Factorisation : a(x − x₁)(x − x₂). Signe : signe de a à l'extérieur des racines.
• Quotient : tableau de signes, valeur interdite exclue.

## Dénombrement
• Successifs avec remise : nᵖ. Successifs sans remise : Aₙᵖ = n!/(n − p)!.
• Simultanés : Cₙᵖ = n!/(p!(n − p)!). Permutations : n!.
• « Au moins un » : total − « aucun ».

## Parité et symétries
• Paire : f(−x) = f(x), symétrie par rapport à l'axe des ordonnées.
• Impaire : f(−x) = −f(x), symétrie par rapport à O.
• Axe x = a : f(2a − x) = f(x). Centre Ω(a ; b) : f(2a − x) + f(x) = 2b.
• Toujours vérifier d'abord que Df est symétrique.

## Dérivation
• (xⁿ)′ = n xⁿ⁻¹ ; (1/x)′ = −1/x² ; (uv)′ = u′v + uv′ ; (u/v)′ = (u′v − uv′)/v².
• Tangente : y = f′(a)(x − a) + f(a).
• f′ > 0 : f croissante ; f′ < 0 : f décroissante ; f′ s'annule en changeant de signe : extremum.

## Suites numériques
• Arithmétique : uₙ = u₀ + n r ; géométrique : vₙ = v₀ × qⁿ ; somme arithmétique = nombre de termes × (premier + dernier)/2.

## Statistique
• Centre (a + b)/2, densité = effectif ÷ amplitude.
• Moyenne x̄ = Σnᵢcᵢ/N ; médiane par interpolation dans la classe contenant N/2.
• V = Σnᵢcᵢ²/N − x̄² ; σ = √V ; écart interquartile Q₃ − Q₁.

## Systèmes d'équations et d'inéquations
• Système d'équations : substitution ou combinaison ; deux droites sécantes → un seul couple solution.
• Tracer chaque droite frontière, tester un point, garder le bon demi-plan.
• Stricte : droite exclue. Solution du système : intersection des demi-plans.
• Problèmes : contraintes x ≥ 0, y ≥ 0, comparer l'objectif aux sommets.

## Méthode pour l'examen
Lire l'énoncé deux fois, identifier le chapitre, écrire la formule avant de calculer,
puis vérifier le résultat (une longueur positive, un nombre de tirages entier…).""",
questions=[
(1, "Le discriminant de x² + 2x + 1 est :", "0", "8", "4", "−4",
 "Δ = 2² − 4 × 1 × 1 = 4 − 4 = 0 : x² + 2x + 1 = (x + 1)²."),
(2, "L'ensemble des solutions de x² + 2x − 3 = 0 est :", "{−3 ; 1}", "{3 ; −1}", "{−1 ; −3}", "{1 ; 3}",
 "Δ = 4 + 12 = 16 ; x = (−2 − 4)/2 = −3 ou x = (−2 + 4)/2 = 1."),
(3, "L'ensemble des solutions de x² − 4x ≤ 0 est :", "[0 ; 4]", "]0 ; 4[", "]−∞ ; 0] ∪ [4 ; +∞[", "[−4 ; 0]",
 "x² − 4x = x(x − 4), racines 0 et 4 ; a = 1 > 0, donc négatif entre les racines, bornes comprises."),
(2, "C₇³ est égal à :", "35", "210", "21", "343",
 "C₇³ = (7 × 6 × 5)/(3 × 2 × 1) = 210/6 = 35."),
(2, "Six athlètes disputent une course à Yamoussoukro. Nombre de podiums possibles (or, argent, bronze) :", "120", "20", "216", "18",
 "L'ordre compte et un athlète ne peut occuper qu'une place : A₆³ = 6 × 5 × 4 = 120."),
(2, "La fonction f définie sur ℝ par f(x) = 2x³ − x est :", "impaire", "paire", "ni paire ni impaire", "constante",
 "f(−x) = −2x³ + x = −(2x³ − x) = −f(x)."),
(1, "La dérivée de f(x) = x⁴ est :", "f′(x) = 4x³", "f′(x) = x³", "f′(x) = 4x⁴", "f′(x) = 4x",
 "(xⁿ)′ = n xⁿ⁻¹ avec n = 4."),
(3, "L'équation de la tangente à la courbe de f(x) = x³ au point d'abscisse 1 est :", "y = 3x − 2", "y = 3x + 1", "y = 3x − 1", "y = x",
 "f(1) = 1 et f′(1) = 3 × 1² = 3 : y = 3(x − 1) + 1 = 3x − 2."),
(3, "La fonction f(x) = −x² + 6x admet un maximum égal à :", "9", "3", "6", "18",
 "f′(x) = −2x + 6 s'annule en x = 3 et passe de + à − ; f(3) = −9 + 18 = 9."),
(2, "Classes [0 ; 4[ et [4 ; 8[ d'effectifs 3 et 1. La moyenne de la série est :", "3", "4", "2", "6",
 "Centres 2 et 6 : (3 × 2 + 1 × 6)/4 = 12/4 = 3."),
(3, "Les valeurs 2, 4 et 6 (chacune d'effectif 1) ont pour variance :", "8/3", "8", "4", "√8",
 "x̄ = 4 ; V = (4 + 16 + 36)/3 − 16 = 56/3 − 48/3 = 8/3."),
(2, "Lequel de ces couples est solution du système x ≥ 1, y ≥ 1, x + y ≤ 3 ?", "(1 ; 2)", "(2 ; 2)", "(0 ; 1)", "(3 ; 0)",
 "(1 ; 2) : 1 ≥ 1, 2 ≥ 1 et 1 + 2 = 3 ≤ 3. (2 ; 2) donne 4 > 3 ; (0 ; 1) et (3 ; 0) ne vérifient pas x ≥ 1 ou y ≥ 1."),
(2, "(uₙ) est une suite arithmétique avec u₀ = 7 et r = −2. u₅ vaut :", "−3", "17", "−10", "−224",
 "u₅ = u₀ + 5r = 7 − 10 = −3."),
(2, "La solution du système x + 2y = 7 et 2x − y = 4 est :", "(3 ; 2)", "(2 ; 3)", "(1 ; 3)", "(5 ; 1)",
 "x = 7 − 2y, donc 2(7 − 2y) − y = 4, 14 − 5y = 4, y = 2 et x = 3. Vérification : 3 + 4 = 7 et 6 − 2 = 4."),
]),
]
