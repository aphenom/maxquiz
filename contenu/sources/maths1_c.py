NIVEAU, MATIERE = "1ère C", "Mathématiques"

CHAPITRES = [
dict(
nom="Fonctions et applications",
fiche="""## Restriction, prolongement, composée
• Si f est définie sur D et I ⊂ D, la restriction de f à I est la fonction qui coïncide avec f sur I seulement.
• Si g est définie sur un ensemble plus grand que D et coïncide avec f sur D, g est un prolongement de f.
• La composée de f suivie de g est g∘f : x ↦ g(f(x)), définie quand x ∈ Df et f(x) ∈ Dg.
• En général g∘f ≠ f∘g.

## Injection, surjection, bijection (f : E → F)
• f est injective si deux éléments distincts de E ont des images distinctes : f(a) = f(b) ⇒ a = b.
• f est surjective si tout élément de F a au moins un antécédent dans E.
• f est bijective si elle est injective et surjective : tout élément de F a exactement un antécédent.
• Une fonction continue et strictement monotone sur un intervalle I réalise une bijection de I sur f(I).

## Bijection réciproque
• Si f : E → F est bijective, f⁻¹ : F → E associe à y l'unique x tel que f(x) = y.
• f⁻¹∘f = identité de E et f∘f⁻¹ = identité de F.
• Dans un repère orthonormé, Cf et Cf⁻¹ sont symétriques par rapport à la droite y = x.
[[schema:m1c-reciproque|x ↦ x² sur [0 ; +∞[ et sa réciproque x ↦ √x]]

## Fonctions associées (à partir de Cf)
• x ↦ f(x) + b : translation de vecteur b j⃗ ; x ↦ f(x + a) : translation de vecteur −a i⃗.
• x ↦ −f(x) : symétrie par rapport à (Ox) ; x ↦ f(−x) : symétrie par rapport à (Oy).
• x ↦ |f(x)| : on garde les parties de Cf au-dessus de (Ox) et on remplace celles en dessous par leurs symétriques par rapport à (Ox).
• Comparaison : f ≤ g sur I signifie f(x) ≤ g(x) pour tout x de I (Cf sous Cg).

## Parité, périodicité, éléments de symétrie
• f paire : f(−x) = f(x) (Cf symétrique par rapport à (Oy)) ; f impaire : f(−x) = −f(x) (symétrie de centre O).
• f périodique de période T : f(x + T) = f(x) pour tout x de Df.
• La droite x = a est axe de symétrie de Cf si, pour tout h tel que a ± h ∈ Df : f(a − h) = f(a + h).
• Ω(a ; b) est centre de symétrie de Cf si f(a − h) + f(a + h) = 2b.

## Exemple résolu
f(x) = 3x − 6 de ℝ dans ℝ. y = 3x − 6 ⇔ x = (y + 6)/3 : chaque y a un unique antécédent.
f est bijective et f⁻¹(x) = (x + 6)/3.

## Pièges à éviter
• x ↦ f(x + 3) se déduit de Cf par une translation vers la GAUCHE (vecteur −3 i⃗).
• Une même formule peut être bijective ou non selon les ensembles de départ et d'arrivée.""",
questions=[
(1, "Avec f(x) = 2x + 1 et g(x) = x², l'expression de (g∘f)(x) est :", "(2x + 1)²", "2x² + 1", "x² + 2x + 1",
 "(2x)² + 1", "(g∘f)(x) = g(f(x)) = (2x + 1)². L'expression 2x² + 1 correspond à f∘g."),
(2, "Une application f de E dans F est injective lorsque :", "deux éléments distincts de E ont des images distinctes",
 "tout élément de F a au moins un antécédent", "tout élément de E a une image dans F",
 "l'ensemble F est inclus dans l'ensemble E",
 "Injective : f(a) = f(b) ⇒ a = b. « Au moins un antécédent pour tout élément de F » définit la surjectivité."),
(2, "L'application f : ℝ → ℝ, x ↦ x² est :", "ni injective ni surjective", "injective mais pas surjective",
 "surjective mais pas injective", "bijective",
 "f(−1) = f(1) : pas injective. −1 n'a aucun antécédent (un carré est positif) : pas surjective."),
(2, "L'application f : [0 ; +∞[ → [0 ; +∞[, x ↦ x² est :", "bijective, de réciproque x ↦ √x",
 "bijective, de réciproque x ↦ 1/x²", "injective mais pas surjective", "surjective mais pas injective",
 "Sur [0 ; +∞[, tout y ≥ 0 a un unique antécédent positif √y : f est bijective et f⁻¹(x) = √x."),
(3, "f : ℝ → ℝ, f(x) = 3x − 6 est bijective. Sa bijection réciproque est :", "f⁻¹(x) = (x + 6)/3",
 "f⁻¹(x) = 3x + 6", "f⁻¹(x) = x/3 − 6", "f⁻¹(x) = 1/(3x − 6)",
 "y = 3x − 6 ⇔ x = (y + 6)/3. Attention : 1/f(x) n'est pas f⁻¹(x)."),
(2, "Dans un repère orthonormé, les courbes de f et de sa bijection réciproque f⁻¹ sont symétriques par rapport :",
 "à la droite d'équation y = x", "à l'axe des abscisses", "à l'origine du repère", "à la droite d'équation y = −x",
 "Si M(a ; b) est sur Cf, alors M′(b ; a) est sur Cf⁻¹ : M et M′ sont symétriques par rapport à y = x.",
 "m1c-reciproque"),
(2, "La courbe de x ↦ f(x + 3) se déduit de Cf par la translation de vecteur :", "−3 i⃗", "3 i⃗", "3 j⃗", "−3 j⃗",
 "Le point (x ; f(x + 3)) est le point (x + 3 ; f(x + 3)) de Cf décalé de 3 vers la gauche."),
(3, "On obtient la courbe de x ↦ |f(x)| à partir de Cf :",
 "en gardant les parties au-dessus de (Ox) et en remplaçant celles en dessous par leurs symétriques par rapport à (Ox)",
 "en gardant les parties au-dessus de (Ox) et en remplaçant celles en dessous par leurs symétriques par rapport à (Oy)",
 "en prenant la symétrique de toute la courbe Cf par rapport à (Ox)",
 "en gardant la partie à droite de (Oy) et en la complétant par sa symétrique par rapport à (Oy)",
 "|f(x)| = f(x) si f(x) ≥ 0 et −f(x) si f(x) < 0. La dernière construction donne la courbe de x ↦ f(|x|)."),
(3, "Pour montrer que la droite d'équation x = a est axe de symétrie de Cf, on vérifie que (a ± h dans Df) :",
 "f(a − h) = f(a + h)", "f(a − h) + f(a + h) = 2a", "f(−h) = f(h)", "f(a + h) = −f(a − h)",
 "Les points d'abscisses a − h et a + h ont la même ordonnée. La condition f(a − h) + f(a + h) = 2b concerne un centre Ω(a ; b)."),
(4, "f(x) = (2x + 1)/(x − 1) = 2 + 3/(x − 1). Le centre de symétrie de Cf est :", "Ω(1 ; 2)", "Ω(2 ; 1)",
 "Ω(−1 ; 2)", "Ω(1 ; −2)",
 "f(1 − h) + f(1 + h) = 2 − 3/h + 2 + 3/h = 4 = 2 × 2 : Ω(1 ; 2), point d'intersection des asymptotes."),
(2, "La fonction f(x) = x³ − x définie sur ℝ est :", "impaire", "paire", "ni paire ni impaire", "à la fois paire et impaire",
 "f(−x) = −x³ + x = −(x³ − x) = −f(x) : f est impaire, Cf est symétrique par rapport à O."),
(3, "f est définie sur ℝ par f(x) = x², g est définie sur [0 ; +∞[ par g(x) = x². Alors :",
 "g est la restriction de f à [0 ; +∞[", "f est la restriction de g à ℝ", "g est un prolongement de f",
 "f et g sont la même fonction",
 "g a la même formule que f mais sur un ensemble plus petit : c'est une restriction. f est un prolongement de g."),
]),
dict(
nom="Équations, inéquations et systèmes linéaires",
fiche="""## Trinôme du second degré ax² + bx + c (a ≠ 0)
• Discriminant : Δ = b² − 4ac.
• Δ > 0 : deux racines x₁ = (−b − √Δ)/(2a) et x₂ = (−b + √Δ)/(2a) ; ax² + bx + c = a(x − x₁)(x − x₂).
• Δ = 0 : une racine double x₀ = −b/(2a) ; ax² + bx + c = a(x − x₀)².
• Δ < 0 : aucune racine réelle ; pas de factorisation dans ℝ.
• Somme et produit des racines : S = x₁ + x₂ = −b/a et P = x₁x₂ = c/a.
• Deux nombres de somme S et de produit P sont les solutions de X² − SX + P = 0.

## Signe du trinôme
• Il est du signe de a sauf entre les racines (quand elles existent).
• Δ < 0 : signe de a pour tout réel x. Δ = 0 : signe de a, nul en x₀.
[[schema:m1a-signe-trinome|Signe d'un trinôme selon Δ et a]]

## Équations bicarrées ax⁴ + bx² + c = 0
• On pose X = x² (X ≥ 0), on résout aX² + bX + c = 0, puis on garde les solutions X ≥ 0 et x = ±√X.

## Équations et inéquations irrationnelles
• √A = B ⇔ B ≥ 0 et A = B².
• √A < B ⇔ A ≥ 0, B > 0 et A < B².
• √A > B ⇔ (B < 0 et A ≥ 0) ou (B ≥ 0 et A > B²).
• Toujours vérifier les conditions : élever au carré peut ajouter de fausses solutions.

## Systèmes linéaires 3 × 3 (pivot de Gauss)
• On garde une équation « pivot » et on élimine une inconnue dans les deux autres par combinaisons.
• On obtient un système triangulaire que l'on résout en remontant.

## Exemple résolu
√(x + 5) = x − 1. Condition x ≥ 1 ; x + 5 = x² − 2x + 1 ⇔ x² − 3x − 4 = 0 ⇔ x = −1 ou x = 4.
−1 ne vérifie pas x ≥ 1 : S = {4}.

## Pièges à éviter
• Ne pas oublier les conditions d'existence (A ≥ 0 sous la racine).
• Dans une bicarrée, une valeur X < 0 ne donne aucune solution x.""",
questions=[
(1, "Le discriminant du trinôme 2x² − 3x + 1 est :", "1", "17", "−1", "5",
 "Δ = b² − 4ac = (−3)² − 4 × 2 × 1 = 9 − 8 = 1."),
(2, "Les solutions de l'équation x² − 5x + 6 = 0 sont :", "2 et 3", "−2 et −3", "1 et 6", "−1 et 6",
 "Δ = 25 − 24 = 1 ; x = (5 ± 1)/2, soit 2 et 3. Vérification : somme 5, produit 6."),
(2, "L'équation 3x² + 5x − 7 = 0 a deux racines. Leur somme vaut :", "−5/3", "5/3", "−7/3", "7/3",
 "S = −b/a = −5/3 (Δ = 25 + 84 > 0). −7/3 est le produit c/a."),
(3, "Deux nombres ont pour somme 10 et pour produit 21. Ce sont :", "3 et 7", "4 et 6", "1 et 21", "−3 et −7",
 "Ils sont solutions de X² − 10X + 21 = 0 : Δ = 100 − 84 = 16, X = (10 ± 4)/2, soit 7 et 3."),
(2, "L'ensemble des solutions de −x² + 4x − 3 > 0 est :", "]1 ; 3[", "]−∞ ; 1[ ∪ ]3 ; +∞[", "[1 ; 3]", "]−3 ; −1[",
 "Racines 1 et 3, a = −1 < 0 : le trinôme est positif entre les racines, strictement entre 1 et 3."),
(3, "Les solutions réelles de x⁴ − 5x² + 4 = 0 sont :", "−2, −1, 1 et 2", "1 et 4", "−4, −1, 1 et 4", "1 et 2",
 "X = x² : X² − 5X + 4 = 0 donne X = 1 ou X = 4, d'où x = ±1 ou x = ±2."),
(3, "Les solutions réelles de x⁴ + 3x² − 4 = 0 sont :", "−1 et 1", "−2, −1, 1 et 2", "1 et −4", "il n'y en a aucune",
 "X = x² : X² + 3X − 4 = 0 donne X = 1 ou X = −4. X = −4 est impossible (x² ≥ 0) ; X = 1 donne x = ±1."),
(3, "L'ensemble des solutions de √(x + 5) = x − 1 est :", "{4}", "{−1 ; 4}", "{−1}", "l'ensemble vide",
 "Condition x ≥ 1, puis x + 5 = (x − 1)² ⇔ x² − 3x − 4 = 0 ⇔ x = −1 ou 4. Seul 4 vérifie x ≥ 1."),
(4, "L'ensemble des solutions de l'inéquation √(x + 2) < x est :", "]2 ; +∞[", "]−1 ; 2[", "[−2 ; −1[ ∪ ]2 ; +∞[",
 "]0 ; 2[",
 "Il faut x + 2 ≥ 0, x > 0 et x + 2 < x², soit x² − x − 2 > 0 ⇔ x < −1 ou x > 2. Avec x > 0 : x > 2."),
(3, "La solution du système x + y + z = 6 ; x − y + z = 2 ; x + y − z = 0 est (x ; y ; z) =", "(1 ; 2 ; 3)",
 "(2 ; 1 ; 3)", "(3 ; 2 ; 1)", "(1 ; 3 ; 2)",
 "(1) − (2) : 2y = 4, y = 2. (1) − (3) : 2z = 6, z = 3. Puis x = 6 − 2 − 3 = 1."),
(2, "Si Δ < 0, le trinôme ax² + bx + c (a ≠ 0) :", "garde le signe de a pour tout réel x",
 "change de signe entre ses deux racines", "est positif pour tout réel x", "s'annule une seule fois",
 "Sans racine réelle, le trinôme ne s'annule pas et garde le signe de a : il est négatif partout si a < 0."),
(4, "Pour quelles valeurs de m l'équation x² + mx + 4 = 0 admet-elle une racine double ?", "m = −4 ou m = 4",
 "m = 4 seulement", "m = 16", "m = −2 ou m = 2",
 "Racine double ⇔ Δ = m² − 16 = 0 ⇔ m = 4 ou m = −4."),
]),
dict(
nom="Limites et continuité",
fiche="""## Limites de référence
• En +∞ : x, x², x³, √x tendent vers +∞ ; 1/x, 1/x², 1/√x tendent vers 0.
• En 0 : 1/x tend vers +∞ si x → 0⁺ et vers −∞ si x → 0⁻ ; 1/x² tend vers +∞.

## Opérations et formes indéterminées
• On combine les limites (somme, produit, quotient) comme on s'y attend avec les nombres.
• Formes indéterminées : « +∞ − ∞ », « 0 × ∞ », « ∞/∞ », « 0/0 ». Il faut alors transformer l'écriture
  (factoriser, simplifier, multiplier par l'expression conjuguée…).
• En ±∞, un polynôme a la même limite que son terme de plus haut degré ;
  une fonction rationnelle a la même limite que le quotient de ses termes de plus haut degré.

## Comparaison et encadrement
• Si f(x) ≥ g(x) et lim g = +∞, alors lim f = +∞ (et de même vers −∞).
• Théorème des gendarmes : si g(x) ≤ f(x) ≤ h(x) et lim g = lim h = L, alors lim f = L.

## Asymptotes
• lim f(x) = ±∞ quand x → a : la droite x = a est asymptote verticale.
• lim f(x) = b quand x → ±∞ : la droite y = b est asymptote horizontale.
• lim [f(x) − (ax + b)] = 0 quand x → ±∞ : la droite y = ax + b est asymptote oblique.
[[schema:m1c-asymptotes|Asymptotes x = 1 et y = 2 de y = (2x + 1)/(x − 1)]]

## Continuité
• f est continue en a si lim f(x) = f(a) quand x → a ; continue sur I si elle l'est en tout point de I.
• Polynômes, fonctions rationnelles, √, sin et cos sont continues sur chaque intervalle de leur ensemble de définition.
• Si f n'est pas définie en a mais lim f(x) = L (finie) quand x → a, on prolonge f par continuité en posant f(a) = L.

## Exemple résolu
lim (x² − 4)/(x − 2) quand x → 2 : forme « 0/0 ». Pour x ≠ 2, (x² − 4)/(x − 2) = x + 2, qui tend vers 4.

## Pièges à éviter
• « ∞ − ∞ » n'est pas égal à 0 : c'est une forme indéterminée.
• lim sin x / x vaut 1 en 0 mais 0 en +∞.""",
questions=[
(1, "La limite de 1/x quand x tend vers +∞ est :", "0", "+∞", "1", "elle n'existe pas",
 "Plus x est grand, plus 1/x est proche de 0."),
(2, "La limite de −3x³ + x² + 1 quand x tend vers +∞ est :", "−∞", "+∞", "−3", "1",
 "Un polynôme a la limite de son terme de plus haut degré : −3x³ tend vers −∞."),
(2, "La limite de (2x² + 1)/(x² − 3) quand x tend vers +∞ est :", "2", "+∞", "0", "−1/3",
 "Quotient des termes de plus haut degré : 2x²/x² = 2."),
(2, "La limite de (x + 1)/(x² + 1) quand x tend vers +∞ est :", "0", "1", "+∞", "1/2",
 "Quotient des termes de plus haut degré : x/x² = 1/x, qui tend vers 0."),
(3, "La limite de 1/(x − 1) quand x tend vers 1 avec x > 1 est :", "+∞", "−∞", "0", "1",
 "x − 1 tend vers 0 en restant positif : son inverse tend vers +∞."),
(3, "La fonction f(x) = (2x + 1)/(x − 1) admet pour asymptotes :", "x = 1 (verticale) et y = 2 (horizontale)",
 "x = 2 (verticale) et y = 1 (horizontale)", "x = −1 (verticale) et y = 2 (horizontale)",
 "x = 1 (verticale) et y = −1 (horizontale)",
 "Le dénominateur s'annule en 1 (limite infinie) ; en ±∞, f(x) tend vers 2x/x = 2.", "m1c-asymptotes"),
(3, "Laquelle de ces écritures est une forme indéterminée ?", "(+∞) − (+∞)", "(+∞) + (+∞)", "(+∞) × (−2)",
 "5/(+∞)",
 "+∞ − ∞ peut donner n'importe quel résultat. Les autres valent +∞, −∞ et 0."),
(3, "La limite de (x² − 4)/(x − 2) quand x tend vers 2 est :", "4", "0", "2", "+∞",
 "Pour x ≠ 2, (x² − 4)/(x − 2) = (x − 2)(x + 2)/(x − 2) = x + 2, qui tend vers 4."),
(4, "La limite de (sin x)/x quand x tend vers +∞ est :", "0", "1", "elle n'existe pas", "+∞",
 "Pour x > 0 : −1/x ≤ (sin x)/x ≤ 1/x ; les deux bornes tendent vers 0 (gendarmes). La limite 1 concerne x → 0."),
(3, "f(x) = (x² − 1)/(x − 1) est définie sur ℝ \\ {1}. On la prolonge par continuité en 1 en posant f(1) =", "2",
 "0", "1", "f n'est pas prolongeable par continuité en 1",
 "Pour x ≠ 1, f(x) = x + 1, qui tend vers 2 quand x tend vers 1 : on pose f(1) = 2."),
(2, "Une fonction f définie en a est continue en a lorsque :", "la limite de f(x) quand x tend vers a est f(a)",
 "f(a) = 0", "la limite de f(x) quand x tend vers a est 0", "f est croissante au voisinage de a",
 "C'est la définition : lim f(x) = f(a) quand x → a."),
(4, "f(x) = (x² + x + 1)/x. En +∞, la courbe de f admet l'asymptote oblique :", "y = x + 1", "y = x", "y = 1",
 "y = x − 1",
 "f(x) = x + 1 + 1/x et 1/x tend vers 0 : f(x) − (x + 1) tend vers 0."),
]),
dict(
nom="Dérivation",
fiche="""## Nombre dérivé et tangente
• f est dérivable en a si le taux d'accroissement (f(a + h) − f(a))/h a une limite finie quand h → 0.
  Cette limite est le nombre dérivé f′(a).
• f′(a) est le coefficient directeur de la tangente à Cf au point A(a ; f(a)).
• Équation de la tangente : y = f′(a)(x − a) + f(a).
• Si le taux d'accroissement tend vers ±∞, f n'est pas dérivable en a et Cf a une (demi-)tangente verticale.
• Une fonction dérivable en a est continue en a (la réciproque est fausse : √x en 0, |x| en 0).
[[schema:m1c-tangente|Tangente en A(1 ; 1) à la parabole y = x²]]

## Dérivées usuelles
• (k)′ = 0 ; (x)′ = 1 ; (xⁿ)′ = nxⁿ⁻¹ ; (1/x)′ = −1/x² ; (√x)′ = 1/(2√x) sur ]0 ; +∞[.
• (sin x)′ = cos x ; (cos x)′ = −sin x ; (tan x)′ = 1 + tan² x = 1/cos² x.

## Opérations
• (u + v)′ = u′ + v′ ; (ku)′ = ku′ ; (uv)′ = u′v + uv′.
• (1/v)′ = −v′/v² ; (u/v)′ = (u′v − uv′)/v².
• (uⁿ)′ = n u′ uⁿ⁻¹ ; si f(x) = u(ax + b), alors f′(x) = a u′(ax + b).

## Sens de variation et extremums
• f′ > 0 sur I (ou f′ ≥ 0 ne s'annulant qu'en des points isolés) : f strictement croissante sur I.
• f′ < 0 sur I : f strictement décroissante ; f′ = 0 sur I : f constante.
• Si f′ s'annule en x₀ en changeant de signe, f admet un extremum relatif en x₀.

## Exemple résolu
f(x) = x³ − 3x : f′(x) = 3x² − 3 = 3(x − 1)(x + 1).
f′ < 0 sur ]−1 ; 1[ : f décroît sur [−1 ; 1] et croît sur ]−∞ ; −1] et [1 ; +∞[.
Maximum relatif f(−1) = 2, minimum relatif f(1) = −2.

## Pièges à éviter
• (uv)′ ≠ u′v′ et (u/v)′ ≠ u′/v′.
• Ne pas oublier le facteur a dans la dérivée de u(ax + b) : (sin 3x)′ = 3 cos 3x.""",
questions=[
(1, "La dérivée de f(x) = x³ est :", "f′(x) = 3x²", "f′(x) = x²", "f′(x) = 3x³", "f′(x) = 3x",
 "(xⁿ)′ = nxⁿ⁻¹ avec n = 3."),
(2, "Sur ]0 ; +∞[, la dérivée de f(x) = √x est :", "1/(2√x)", "1/√x", "2√x", "√x/2",
 "Formule de référence : (√x)′ = 1/(2√x)."),
(2, "La dérivée de f(x) = (2x + 1)(x − 3) est :", "4x − 5", "2", "4x + 5", "2x − 5",
 "(uv)′ = u′v + uv′ = 2(x − 3) + (2x + 1) × 1 = 4x − 5."),
(3, "La dérivée de f(x) = (x + 1)/(x − 2) sur ℝ \\ {2} est :", "−3/(x − 2)²", "3/(x − 2)²", "1",
 "−1/(x − 2)²",
 "(u′v − uv′)/v² = [1 × (x − 2) − (x + 1) × 1]/(x − 2)² = −3/(x − 2)²."),
(2, "L'équation de la tangente à la courbe de f(x) = x² au point d'abscisse 1 est :", "y = 2x − 1", "y = 2x + 1",
 "y = x", "y = 2x",
 "f(1) = 1 et f′(1) = 2 : y = 2(x − 1) + 1 = 2x − 1.", "m1c-tangente"),
(3, "La dérivée de f(x) = sin(3x) est :", "3 cos(3x)", "cos(3x)", "−3 cos(3x)", "3 sin(3x)",
 "f(x) = u(3x) avec u = sin : f′(x) = 3 u′(3x) = 3 cos(3x)."),
(2, "Si f′(x) > 0 pour tout x d'un intervalle I, alors :", "f est strictement croissante sur I",
 "f est positive sur I", "f est strictement décroissante sur I", "f est constante sur I",
 "Le signe de f′ donne le sens de variation de f, pas le signe de f."),
(3, "Le nombre dérivé de f en a est, s'il existe et est fini :", "la limite de (f(a + h) − f(a))/h quand h tend vers 0",
 "la limite de f(a + h) − f(a) quand h tend vers 0", "la valeur de (f(a + h) − f(a))/h pour h = 1",
 "la limite de f(a + h)/h quand h tend vers 0",
 "C'est la limite du taux d'accroissement. La limite de f(a + h) − f(a) vaut 0 dès que f est continue en a."),
(3, "f(x) = x³ − 3x. Sur quel intervalle f est-elle décroissante ?", "[−1 ; 1]", "]−∞ ; −1]", "[1 ; +∞[", "[0 ; 3]",
 "f′(x) = 3(x − 1)(x + 1) est négative entre −1 et 1."),
(4, "En quel point la courbe de f(x) = x² − 6x + 1 admet-elle une tangente horizontale ?", "(3 ; −8)", "(−3 ; 28)",
 "(3 ; 1)", "(6 ; 1)",
 "Tangente horizontale ⇔ f′(x) = 2x − 6 = 0 ⇔ x = 3 ; f(3) = 9 − 18 + 1 = −8."),
(3, "La fonction racine carrée, en 0 :",
 "n'est pas dérivable et sa courbe admet une demi-tangente verticale en O", "est dérivable avec f′(0) = 0",
 "est dérivable avec f′(0) = 1/2", "n'est pas continue",
 "Le taux √h/h = 1/√h tend vers +∞ quand h → 0⁺ : pas dérivable, demi-tangente verticale. Elle est pourtant continue en 0."),
(3, "La dérivée de f(x) = (2x − 1)⁴ est :", "8(2x − 1)³", "4(2x − 1)³", "8(2x − 1)⁴", "2(2x − 1)³",
 "(uⁿ)′ = n u′ uⁿ⁻¹ = 4 × 2 × (2x − 1)³ = 8(2x − 1)³."),
]),
dict(
nom="Étude de fonctions",
fiche="""## Plan d'étude d'une fonction
1. Ensemble de définition Df.
2. Parité, périodicité, éléments de symétrie : ils permettent de réduire l'intervalle d'étude.
3. Limites aux bornes de Df et asymptotes éventuelles.
4. Dérivée, signe de f′, tableau de variations, extremums.
5. Points particuliers : intersections avec les axes, tangentes utiles.
6. Tracé de la courbe (asymptotes d'abord, puis points et tangentes).

## Asymptote oblique et position relative
• y = ax + b est asymptote oblique en ±∞ si lim [f(x) − (ax + b)] = 0.
• Méthode : écrire f(x) = ax + b + g(x) avec lim g(x) = 0 (division euclidienne pour une fonction rationnelle).
• Position de Cf par rapport à la droite (D) : signe de f(x) − (ax + b).
  Positif : Cf au-dessus de (D) ; négatif : Cf en dessous.
• De même, la position de Cf et Cg s'obtient par le signe de f(x) − g(x).
[[schema:m1c-oblique|f(x) = x + 1/x : asymptotes y = x et x = 0]]

## Réduction de l'intervalle d'étude
• f paire ou impaire : on étudie sur Df ∩ [0 ; +∞[ puis on complète par symétrie.
• f périodique de période T : on étudie sur un intervalle de longueur T.
• Centre ou axe de symétrie : on étudie d'un seul côté.

## Fonctions trigonométriques
• sin : impaire, 2π-périodique ; cos : paire, 2π-périodique ; tan : impaire, π-périodique.
• x ↦ cos(ax) et x ↦ sin(ax) (a > 0) sont périodiques de période 2π/a.
• Pour cos, paire et 2π-périodique, l'étude sur [0 ; π] suffit.

## Exemple résolu
f(x) = x + 1/x sur ℝ*. f est impaire. f′(x) = 1 − 1/x² = (x² − 1)/x².
Sur ]0 ; +∞[ : f décroît sur ]0 ; 1], croît sur [1 ; +∞[ ; minimum f(1) = 2.
f(x) − x = 1/x > 0 pour x > 0 : Cf est au-dessus de l'asymptote y = x.

## Pièges à éviter
• Intersection avec (Ox) : résoudre f(x) = 0 ; avec (Oy) : calculer f(0).
• f′(x₀) = 0 sans changement de signe ne donne pas d'extremum (x³ en 0).""",
questions=[
(1, "Quelle est la première étape de l'étude d'une fonction ?", "déterminer son ensemble de définition",
 "tracer sa courbe", "calculer sa dérivée", "dresser son tableau de variations",
 "Tout le reste (limites, dérivée, variations) dépend de l'ensemble de définition."),
(2, "La droite d'équation y = ax + b est asymptote oblique à Cf en +∞ lorsque, quand x tend vers +∞ :",
 "f(x) − (ax + b) tend vers 0", "f(x) tend vers a", "f(x) − ax tend vers 0", "f(x)/x tend vers 0",
 "C'est la définition : l'écart vertical entre la courbe et la droite tend vers 0."),
(3, "f(x) = x + 1/x. Sur ]0 ; +∞[, la courbe Cf est, par rapport à son asymptote y = x :", "au-dessus",
 "en dessous", "au-dessus puis en dessous, en la coupant en x = 1", "confondue avec elle",
 "f(x) − x = 1/x > 0 pour x > 0 : Cf est au-dessus de la droite.", "m1c-oblique"),
(3, "Sur ]0 ; +∞[, la fonction f(x) = x + 1/x admet pour minimum :", "2, atteint en x = 1", "0, atteint en x = 0",
 "1, atteint en x = 1", "−2, atteint en x = −1",
 "f′(x) = (x² − 1)/x² : négative sur ]0 ; 1[, positive ensuite. Minimum f(1) = 1 + 1 = 2."),
(2, "La fonction f(x) = x + 1/x est impaire. Sa courbe est donc symétrique par rapport :", "à l'origine O",
 "à l'axe des ordonnées", "à la droite y = x", "à l'axe des abscisses",
 "f(−x) = −f(x) : Cf est symétrique par rapport au point O."),
(2, "La fonction cosinus est :", "paire et 2π-périodique", "impaire et 2π-périodique", "paire et π-périodique",
 "impaire et π-périodique",
 "cos(−x) = cos x et cos(x + 2π) = cos x."),
(3, "La fonction tangente est périodique de période :", "π", "2π", "π/2", "elle n'est pas périodique",
 "tan(x + π) = sin(x + π)/cos(x + π) = (−sin x)/(−cos x) = tan x."),
(3, "Si f′ s'annule en x₀ en passant du signe + au signe −, alors :", "f admet un maximum relatif en x₀",
 "f admet un minimum relatif en x₀", "f n'est pas définie en x₀", "f(x₀) = 0",
 "f croît puis décroît : f(x₀) est un maximum relatif. Rien n'indique que f(x₀) soit nul."),
(2, "Pour trouver les points d'intersection de Cf avec l'axe des abscisses, on :", "résout l'équation f(x) = 0",
 "résout l'équation f′(x) = 0", "calcule f(0)", "résout l'équation f(x) = x",
 "Un point de (Ox) a une ordonnée nulle. Calculer f(0) donne l'intersection avec (Oy)."),
(3, "f(x) = x² et g(x) = x. Sur ]0 ; 1[, la courbe Cf est :", "en dessous de Cg", "au-dessus de Cg",
 "confondue avec Cg", "coupée par Cg en x = 1/2",
 "f(x) − g(x) = x(x − 1) < 0 pour 0 < x < 1."),
(4, "f(x) = (x² + 2x + 2)/(x + 1) = x + 1 + 1/(x + 1). Le centre de symétrie de Cf est :", "Ω(−1 ; 0)",
 "Ω(1 ; 0)", "Ω(−1 ; 1)", "Ω(0 ; 1)",
 "Asymptotes x = −1 et y = x + 1, qui se coupent en (−1 ; 0). Vérification : f(−1 − h) + f(−1 + h) = 0 = 2 × 0."),
(4, "f est paire et périodique de période 2π. On peut réduire son étude à l'intervalle :", "[0 ; π]", "[0 ; π/2]",
 "[0 ; π/4]", "[π/2 ; π]",
 "La période réduit l'étude à [−π ; π], la parité à [0 ; π]. Les autres intervalles sont trop petits."),
]),
dict(
nom="Dénombrement",
fiche="""## Ensembles finis
• Card(A) est le nombre d'éléments de A.
• Card(A ∪ B) = Card(A) + Card(B) − Card(A ∩ B) ; si A et B sont disjoints, Card(A ∪ B) = Card(A) + Card(B).
• Card(A × B) = Card(A) × Card(B) (principe multiplicatif, arbre de choix).
• Complémentaire dans E : Card(Ā) = Card(E) − Card(A).

## p-listes (ordre compté, répétition permise)
• Nombre de p-listes d'un ensemble à n éléments : nᵖ.
• Exemple : codes de 4 chiffres : 10⁴ = 10 000 ; tirages successifs AVEC remise.

## Arrangements et permutations (ordre compté, sans répétition)
• Aₙᵖ = n × (n − 1) × … × (n − p + 1) = n!/(n − p)! (p ≤ n).
• Permutations de n éléments : n! = n × (n − 1) × … × 2 × 1, avec 0! = 1.
• Exemple : tirages successifs SANS remise, élection d'un bureau (président, secrétaire…).
• Anagrammes d'un mot ayant une lettre répétée k fois : on divise n! par k!.

## Combinaisons (ordre non compté, sans répétition)
• Cₙᵖ = n!/(p!(n − p)!) = Aₙᵖ/p! : nombre de parties à p éléments d'un ensemble à n éléments.
• Exemple : tirages SIMULTANÉS, choix d'un comité, mains de cartes.
• Propriétés : Cₙ⁰ = Cₙⁿ = 1 ; Cₙᵖ = Cₙⁿ⁻ᵖ ; Cₙᵖ = Cₙ₋₁ᵖ⁻¹ + Cₙ₋₁ᵖ (triangle de Pascal).
[[schema:m1c-pascal|Triangle de Pascal : chaque nombre est la somme des deux au-dessus]]
• Binôme de Newton : (a + b)ⁿ = Σ Cₙᵖ aⁿ⁻ᵖ bᵖ (p de 0 à n).

## Bien choisir l'outil
• L'ordre compte ? Répétition possible ? → p-liste (oui, oui), arrangement (oui, non), combinaison (non, non).

## Exemple résolu
Urne : 5 boules rouges et 4 vertes. On tire simultanément 3 boules.
Nombre total de tirages : C₉³ = 84. Exactement 2 rouges : C₅² × C₄¹ = 10 × 4 = 40.

## Pièges à éviter
• Bureau de 3 personnes aux rôles différents : A₁₀³ = 720 ; simple comité de 3 : C₁₀³ = 120.
• « Au moins un » : penser au complémentaire.""",
questions=[
(1, "La valeur de 5! est :", "120", "25", "60", "15", "5! = 5 × 4 × 3 × 2 × 1 = 120."),
(2, "Combien de codes de 4 chiffres (de 0 à 9, répétitions permises) peut-on former ?", "10 000", "5 040", "210",
 "40", "Chaque position a 10 choix : 10⁴ = 10 000 (4-listes). 5 040 compterait les codes sans répétition."),
(2, "La valeur de A₅² est :", "20", "10", "25", "60", "A₅² = 5 × 4 = 20. C₅² = 10 ne tient pas compte de l'ordre."),
(2, "La valeur de C₆² est :", "15", "30", "12", "36", "C₆² = (6 × 5)/(2 × 1) = 15."),
(3, "Dans une classe de 10 élèves, de combien de façons peut-on élire un président, un secrétaire et un trésorier (3 personnes distinctes) ?",
 "720", "120", "1 000", "30",
 "Les rôles sont différents (ordre compté) et sans répétition : A₁₀³ = 10 × 9 × 8 = 720."),
(3, "De combien de façons peut-on choisir un comité de 3 élèves parmi 10 ?", "120", "720", "1 000", "30",
 "Pas d'ordre, pas de répétition : C₁₀³ = 720/3! = 120."),
(3, "Combien d'anagrammes (avec ou sans sens) peut-on former avec les lettres du mot ABIDJAN ?", "2 520", "5 040",
 "720", "49",
 "7 lettres dont A deux fois : 7!/2! = 5 040/2 = 2 520."),
(2, "Dans une classe, 25 élèves aiment le football, 18 le basket et 7 aiment les deux. Combien aiment au moins l'un des deux sports ?",
 "36", "43", "50", "18",
 "Card(A ∪ B) = 25 + 18 − 7 = 36 : on retire ceux comptés deux fois."),
(2, "D'après la règle du triangle de Pascal, la ligne n = 6 est :", "1 6 15 20 15 6 1", "1 6 12 18 12 6 1",
 "1 5 10 10 5 1", "1 6 15 15 6 1",
 "On additionne les voisins de la ligne 5 (1 5 10 10 5 1) : 1, 1+5, 5+10, 10+10, 10+5, 5+1, 1.", "m1c-pascal"),
(3, "Une urne contient 5 boules rouges et 4 vertes. On tire simultanément 3 boules. Nombre de tirages contenant exactement 2 rouges :",
 "40", "84", "80", "14",
 "On choisit 2 rouges parmi 5 et 1 verte parmi 4 : C₅² × C₄¹ = 10 × 4 = 40. 84 est le nombre total de tirages."),
(4, "Même urne (5 rouges, 4 vertes). On tire successivement et sans remise 2 boules. Nombre de tirages donnant 2 boules de même couleur :",
 "32", "16", "72", "41",
 "Ordre compté : 2 rouges : 5 × 4 = 20 ; 2 vertes : 4 × 3 = 12 ; total 32."),
(3, "La valeur de C₂₀¹⁸ est :", "190", "380", "20", "36",
 "C₂₀¹⁸ = C₂₀² = (20 × 19)/2 = 190."),
]),
dict(
nom="Suites numériques",
fiche="""## Généralités
• Une suite (uₙ) associe à tout entier naturel n (éventuellement à partir d'un rang n₀) un réel uₙ.
• Définition explicite : uₙ = f(n). Définition par récurrence : u₀ donné et uₙ₊₁ = f(uₙ).
• (uₙ) est croissante si uₙ₊₁ − uₙ ≥ 0 pour tout n ; décroissante si uₙ₊₁ − uₙ ≤ 0.
  Pour une suite à termes strictement positifs, on peut comparer uₙ₊₁/uₙ à 1.

## Suites arithmétiques
• uₙ₊₁ = uₙ + r (r : raison) ; uₙ = u₀ + nr = uₚ + (n − p)r.
• Somme de termes consécutifs : (nombre de termes) × (premier + dernier)/2.
• Exemple : 1 + 2 + … + n = n(n + 1)/2.

## Suites géométriques
• uₙ₊₁ = q uₙ (q : raison) ; uₙ = u₀ qⁿ = uₚ qⁿ⁻ᵖ.
• Somme (q ≠ 1) : premier terme × (1 − q^N)/(1 − q), où N est le nombre de termes.
• Exemple : 1 + q + q² + … + qⁿ = (1 − qⁿ⁺¹)/(1 − q).
• Intérêts composés au taux t : le capital est multiplié par (1 + t) chaque année.

## Représentation graphique et suite auxiliaire
• Pour uₙ₊₁ = f(uₙ), on trace Cf et la droite y = x, puis on construit les termes « en escalier ».
[[schema:m1c-escalier|uₙ₊₁ = 0,5 uₙ + 2 avec u₀ = 0 : les termes se rapprochent de 4]]
• Pour uₙ₊₁ = a uₙ + b (a ≠ 1), on pose vₙ = uₙ − ℓ où ℓ = aℓ + b : (vₙ) est géométrique de raison a.

## Exemple résolu
u₀ = 0 et uₙ₊₁ = 0,5 uₙ + 2. ℓ = 0,5ℓ + 2 donne ℓ = 4. vₙ = uₙ − 4 : vₙ₊₁ = 0,5 uₙ − 2 = 0,5 vₙ.
v₀ = −4, donc vₙ = −4 × 0,5ⁿ et uₙ = 4 − 4 × 0,5ⁿ.

## Pièges à éviter
• De u₀ à uₙ il y a n + 1 termes.
• Somme télescopique : 1/(k(k + 1)) = 1/k − 1/(k + 1), presque tout se simplifie.""",
questions=[
(1, "La suite (uₙ) est définie par uₙ = 2n + 3. Le terme u₅ vaut :", "13", "10", "5", "16",
 "u₅ = 2 × 5 + 3 = 13."),
(2, "(uₙ) est arithmétique de premier terme u₀ = 3 et de raison 4. Alors u₁₀ vaut :", "43", "40", "47",
 "3 × 4¹⁰", "uₙ = u₀ + nr = 3 + 10 × 4 = 43."),
(2, "La suite définie par u₀ = 7 et uₙ₊₁ = uₙ − 5 est :", "arithmétique de raison −5", "géométrique de raison −5",
 "arithmétique de raison 5", "ni arithmétique ni géométrique",
 "On passe d'un terme au suivant en ajoutant −5."),
(3, "La somme 1 + 2 + 3 + … + 100 vaut :", "5 050", "10 000", "5 000", "10 100",
 "100 termes : 100 × (1 + 100)/2 = 5 050."),
(3, "La somme 1 + 2 + 4 + … + 2⁹ vaut :", "1 023", "1 024", "512", "2 047",
 "10 termes d'une suite géométrique de raison 2 : (1 − 2¹⁰)/(1 − 2) = 1 024 − 1 = 1 023."),
(3, "(uₙ) est arithmétique avec u₃ = 11 et u₇ = 23. Sa raison est :", "3", "12", "4", "2",
 "u₇ = u₃ + 4r, donc 4r = 12 et r = 3."),
(3, "La suite définie par uₙ = 3 − 2/(n + 1) est :", "strictement croissante", "strictement décroissante",
 "constante", "ni croissante ni décroissante",
 "uₙ₊₁ − uₙ = 2/(n + 1) − 2/(n + 2) = 2/((n + 1)(n + 2)) > 0."),
(3, "Un commerçant d'Abidjan place 100 000 F CFA à 5 % par an à intérêts composés. Au bout de 3 ans, il dispose de :",
 "115 762,5 F CFA", "115 000 F CFA", "105 000 F CFA", "157 625 F CFA",
 "Le capital est multiplié par 1,05 chaque année : 100 000 × 1,05³ = 115 762,5 F CFA. 115 000 correspondrait à des intérêts simples."),
(4, "u₀ = 0 et uₙ₊₁ = 0,5 uₙ + 2. La suite vₙ = uₙ − 4 est :", "géométrique de raison 0,5",
 "arithmétique de raison 2", "géométrique de raison 2", "arithmétique de raison −4",
 "vₙ₊₁ = 0,5 uₙ + 2 − 4 = 0,5(uₙ − 4) = 0,5 vₙ.", "m1c-escalier"),
(4, "Avec u₀ = 0 et uₙ₊₁ = 0,5 uₙ + 2, l'expression de uₙ en fonction de n est :", "uₙ = 4 − 4 × 0,5ⁿ",
 "uₙ = 4 × 0,5ⁿ", "uₙ = 4 + 4 × 0,5ⁿ", "uₙ = 2n",
 "vₙ = uₙ − 4 est géométrique de raison 0,5 et v₀ = −4 : vₙ = −4 × 0,5ⁿ, d'où uₙ = 4 − 4 × 0,5ⁿ (u₀ = 0 ✓, u₁ = 2 ✓)."),
(2, "D'après la construction en escalier ci-contre, les termes uₙ semblent :", "croître en se rapprochant de 4",
 "dépasser 4 puis s'en éloigner", "décroître vers 0", "être tous égaux à 2",
 "u₀ = 0, u₁ = 2, u₂ = 3, u₃ = 3,5… : les termes augmentent et s'approchent de l'abscisse 4 du point d'intersection.",
 "m1c-escalier"),
(4, "La somme 1/(1 × 2) + 1/(2 × 3) + … + 1/(9 × 10) vaut :", "9/10", "1", "1/10", "10/9",
 "1/(k(k + 1)) = 1/k − 1/(k + 1) : la somme se télescope en 1 − 1/10 = 9/10."),
]),
dict(
nom="Statistiques",
fiche="""## Séries à une variable
• Effectif nᵢ, effectif total N, fréquence fᵢ = nᵢ/N ; effectifs cumulés croissants (ECC) et décroissants (ECD).
• Données regroupées en classes : chaque classe est représentée par son centre.
• Histogramme : les AIRES des rectangles sont proportionnelles aux effectifs (indispensable si les amplitudes diffèrent).
• Polygones des effectifs cumulés : ils servent à lire ou calculer la médiane.

## Caractéristiques de position
• Mode (ou classe modale) : valeur (ou classe) de plus grand effectif.
• Moyenne : x̄ = (1/N) Σ nᵢxᵢ.
• Médiane M : valeur qui partage l'effectif en deux moitiés ; pour des classes, abscisse du point d'ECC N/2,
  calculée par interpolation linéaire.

## Caractéristiques de dispersion
• Variance : V(x) = (1/N) Σ nᵢxᵢ² − x̄² (« moyenne des carrés moins carré de la moyenne »).
• Écart-type : σ = √V(x).

## Séries à deux variables
• Nuage de points Mᵢ(xᵢ ; yᵢ) ; point moyen G(x̄ ; ȳ).
• Covariance : Cov(x, y) = (1/N) Σ xᵢyᵢ − x̄ȳ.
• Droite de régression de y en x : y = ax + b avec a = Cov(x, y)/V(x) et b = ȳ − a x̄ ; elle passe par G.
• Coefficient de corrélation : r = Cov(x, y)/(σₓ σᵧ), compris entre −1 et 1.
  |r| proche de 1 (en pratique |r| > 0,8) : forte corrélation linéaire ; signe de r = sens de la liaison.
[[schema:m1c-nuage|Nuage de points, point moyen G et droite de régression]]

## Exemple résolu
Notes 8, 10, 12, 14 avec effectifs 2, 3, 3, 2 (N = 10).
x̄ = (16 + 30 + 36 + 28)/10 = 11. Moyenne des carrés : (128 + 300 + 432 + 392)/10 = 125,2.
V = 125,2 − 121 = 4,2 et σ = √4,2 ≈ 2,05.

## Pièges à éviter
• Ne pas oublier de soustraire x̄² dans la variance.
• La droite de régression sert à faire des prévisions seulement si la corrélation est forte.""",
questions=[
(1, "La classe modale d'une série regroupée en classes est la classe :", "de plus grand effectif",
 "de plus grande amplitude", "qui contient la médiane", "située au milieu du tableau",
 "Le mode correspond à l'effectif le plus élevé."),
(2, "Notes 8, 10, 12, 14 avec les effectifs 2, 3, 3, 2. La moyenne est :", "11", "10", "12", "11,5",
 "x̄ = (2 × 8 + 3 × 10 + 3 × 12 + 2 × 14)/10 = 110/10 = 11."),
(3, "Même série (notes 8, 10, 12, 14 ; effectifs 2, 3, 3, 2 ; moyenne 11). La variance est :", "4,2", "2,05",
 "125,2", "1,2",
 "Moyenne des carrés : 1 252/10 = 125,2 ; V = 125,2 − 11² = 4,2. 2,05 est l'écart-type."),
(2, "Pour calculer la moyenne d'une série regroupée en classes, on remplace chaque classe par :", "son centre",
 "sa borne inférieure", "son effectif", "son amplitude",
 "Le centre de [a ; b[ est (a + b)/2."),
(3, "Classes [0 ; 10[, [10 ; 20[, [20 ; 30[ d'effectifs 10, 20, 10. Par interpolation linéaire, la médiane vaut :",
 "15", "20", "10", "12,5",
 "N/2 = 20. ECC : 10 en x = 10 et 30 en x = 20. M = 10 + (20 − 10)/(30 − 10) × 10 = 15."),
(2, "Dans un histogramme dont les classes n'ont pas toutes la même amplitude :",
 "les aires des rectangles sont proportionnelles aux effectifs",
 "les hauteurs sont égales aux effectifs, quelles que soient les amplitudes",
 "les largeurs des rectangles sont proportionnelles aux effectifs",
 "tous les rectangles ont la même aire",
 "C'est l'aire qui représente l'effectif ; la hauteur vaut effectif/amplitude (à un facteur près)."),
(2, "Série double : x : 1, 2, 3, 4 et y : 2, 4, 5, 9. Le point moyen est :", "G(2,5 ; 5)", "G(5 ; 2,5)", "G(2 ; 5)",
 "G(10 ; 20)",
 "x̄ = 10/4 = 2,5 et ȳ = 20/4 = 5."),
(3, "La covariance d'une série double (xᵢ ; yᵢ) d'effectif N est :", "(1/N) Σ xᵢyᵢ − x̄ȳ", "(1/N) Σ xᵢyᵢ",
 "(1/N) Σ xᵢ² − x̄²", "x̄ȳ − (1/N) Σ xᵢyᵢ",
 "Cov(x, y) = moyenne des produits moins produit des moyennes. (1/N) Σ xᵢ² − x̄² est la variance de x."),
(3, "On donne Cov(x, y) = 6, V(x) = 4, x̄ = 2 et ȳ = 10. La droite de régression de y en x a pour équation :",
 "y = 1,5x + 7", "y = 0,67x + 8,67", "y = 1,5x + 10", "y = 6x − 2",
 "a = Cov/V(x) = 6/4 = 1,5 ; b = ȳ − a x̄ = 10 − 3 = 7."),
(2, "La droite de régression de y en x passe toujours par :", "le point moyen G(x̄ ; ȳ)", "l'origine du repère",
 "le premier point du nuage", "le point du nuage d'ordonnée maximale",
 "b = ȳ − a x̄ signifie que ȳ = a x̄ + b : G est sur la droite.", "m1c-nuage"),
(3, "Un coefficient de corrélation linéaire r = −0,95 indique :", "une forte corrélation linéaire négative",
 "une absence de corrélation", "une corrélation faible", "une erreur de calcul, car r est toujours positif",
 "|r| = 0,95 est proche de 1 : forte corrélation ; r < 0 : y diminue quand x augmente."),
(4, "Les ventes y (en millions de F CFA) d'une entreprise de Bouaké sont ajustées par y = 1,5x + 7, où x est le rang de l'année. La prévision pour x = 6 est :",
 "16 millions", "13 millions", "9 millions", "21 millions",
 "y = 1,5 × 6 + 7 = 9 + 7 = 16."),
]),
dict(
nom="Barycentre",
fiche="""## Barycentre de deux points
• (A, a) est un point pondéré. Si a + b ≠ 0, il existe un unique point G tel que a GA⃗ + b GB⃗ = 0⃗ :
  c'est le barycentre de (A, a) et (B, b), noté G = bar{(A, a), (B, b)}.
• Position : AG⃗ = (b/(a + b)) AB⃗. G est sur la droite (AB).
• Si a et b ont le même signe, G ∈ [AB] ; s'ils sont de signes contraires, G est hors du segment.
• Isobarycentre (a = b) : milieu de [AB].
[[schema:m1c-barycentre|G = bar{(A, 1), (B, 3)} : AG⃗ = (3/4) AB⃗]]

## Barycentre de trois points (a + b + c ≠ 0)
• G est l'unique point tel que a GA⃗ + b GB⃗ + c GC⃗ = 0⃗.
• Isobarycentre de A, B, C : centre de gravité du triangle.

## Propriétés
• Homogénéité : on peut multiplier tous les coefficients par un même réel non nul.
• Réduction : pour tout point M, a MA⃗ + b MB⃗ + c MC⃗ = (a + b + c) MG⃗.
• Associativité : si H = bar{(A, a), (B, b)} avec a + b ≠ 0, alors G = bar{(H, a + b), (C, c)}.
• Coordonnées : xG = (a xA + b xB + c xC)/(a + b + c), de même pour yG.

## Lignes de niveau (lieux de points)
• ‖a MA⃗ + b MB⃗‖ = k (a + b ≠ 0) ⇔ |a + b| MG = k : cercle de centre G (ou {G}, ou ∅).
• ‖a MA⃗ + b MB⃗‖ = ‖c MA⃗ + d MB⃗‖ : se ramène à MG₁ = MG₂ (médiatrice de [G₁G₂]) si les sommes des coefficients sont égales.
• a MA² + b MB² = k (a + b ≠ 0) : cercle de centre G, réduit à {G} ou vide.

## Exemple résolu
A(1 ; 2), B(4 ; −1), G = bar{(A, 2), (B, 1)}.
xG = (2 × 1 + 4)/3 = 2 ; yG = (2 × 2 − 1)/3 = 1. G(2 ; 1).

## Pièges à éviter
• AG⃗ = (b/(a + b)) AB⃗ : c'est le coefficient de B qui figure au numérateur.
• Pas de barycentre si la somme des coefficients est nulle.""",
questions=[
(1, "Le barycentre de (A, 1) et (B, 1) est :", "le milieu de [AB]", "le point A", "le point B",
 "le symétrique de A par rapport à B",
 "Coefficients égaux : isobarycentre, c'est-à-dire le milieu."),
(2, "G = bar{(A, 1), (B, 3)}. Alors :", "AG⃗ = (3/4) AB⃗", "AG⃗ = (1/4) AB⃗", "AG⃗ = (1/3) AB⃗", "AG⃗ = 3 AB⃗",
 "AG⃗ = (b/(a + b)) AB⃗ = (3/4) AB⃗ : G est plus près de B, qui a le plus grand poids.", "m1c-barycentre"),
(2, "Le barycentre de (A, a) et (B, b) existe si et seulement si :", "a + b ≠ 0", "a ≠ b", "a et b sont positifs",
 "a × b ≠ 0",
 "Il faut a + b ≠ 0 ; les coefficients peuvent être négatifs ou égaux."),
(3, "Si 2 GA⃗ − GB⃗ = 0⃗, alors :", "AG⃗ = −AB⃗", "AG⃗ = AB⃗", "AG⃗ = (1/3) AB⃗", "G est le milieu de [AB]",
 "G = bar{(A, 2), (B, −1)} : AG⃗ = (−1/(2 − 1)) AB⃗ = −AB⃗ (G est le symétrique de B par rapport à A)."),
(2, "Le barycentre de (A, 2) et (B, 6) est aussi le barycentre de :", "(A, 1) et (B, 3)", "(A, 3) et (B, 1)",
 "(A, 2) et (B, 3)", "(A, 4) et (B, 8)",
 "Homogénéité : on divise les deux coefficients par 2."),
(3, "A(1 ; 2), B(4 ; −1) et G = bar{(A, 2), (B, 1)}. Les coordonnées de G sont :", "(2 ; 1)", "(3 ; 0)",
 "(2,5 ; 0,5)", "(6 ; 3)",
 "xG = (2 × 1 + 1 × 4)/3 = 2 ; yG = (2 × 2 + 1 × (−1))/3 = 1. (3 ; 0) correspondrait aux poids 1 et 2."),
(3, "G = bar{(A, 1), (B, 2)}. Pour tout point M, MA⃗ + 2 MB⃗ est égal à :", "3 MG⃗", "MG⃗", "2 MG⃗", "0⃗",
 "Réduction : a MA⃗ + b MB⃗ = (a + b) MG⃗."),
(3, "I est le milieu de [AB] et G = bar{(A, 1), (B, 1), (C, 2)}. Alors G est :", "le milieu de [IC]",
 "le centre de gravité du triangle ABC", "le point I", "le point C",
 "Associativité : bar{(A, 1), (B, 1)} = I, affecté du poids 2, donc G = bar{(I, 2), (C, 2)} = milieu de [IC]."),
(4, "A et B sont distincts. L'ensemble des points M tels que ‖MA⃗ + MB⃗‖ = AB est :", "le cercle de diamètre [AB]",
 "la médiatrice de [AB]", "le segment [AB]", "le cercle de centre A et de rayon AB",
 "MA⃗ + MB⃗ = 2 MI⃗ (I milieu de [AB]), donc 2 MI = AB ⇔ MI = AB/2 : cercle de centre I de rayon AB/2."),
(4, "A et B sont distincts. L'ensemble des points M tels que ‖2 MA⃗ + MB⃗‖ = ‖MA⃗ + 2 MB⃗‖ est :",
 "la médiatrice de [AB]", "le cercle de diamètre [AB]", "la droite (AB)", "le seul point I, milieu de [AB]",
 "Avec G₁ = bar{(A, 2), (B, 1)} et G₂ = bar{(A, 1), (B, 2)} : 3 MG₁ = 3 MG₂. G₁ et G₂ sont symétriques par rapport à I sur (AB) : la médiatrice de [G₁G₂] est celle de [AB]."),
(3, "Si a et b sont strictement positifs, G = bar{(A, a), (B, b)} appartient :", "au segment [AB]",
 "à la droite (AB) privée du segment [AB]", "à la médiatrice de [AB]", "au cercle de diamètre [AB]",
 "AG⃗ = (b/(a + b)) AB⃗ avec 0 < b/(a + b) < 1."),
(2, "L'isobarycentre des sommets d'un triangle ABC est :", "le centre de gravité du triangle",
 "le centre du cercle circonscrit", "l'orthocentre", "le centre du cercle inscrit",
 "GA⃗ + GB⃗ + GC⃗ = 0⃗ caractérise le centre de gravité (intersection des médianes)."),
]),
dict(
nom="Angles orientés et trigonométrie",
fiche="""## Angles orientés
• Un angle orienté de vecteurs non nuls (u⃗ , v⃗) a une infinité de mesures θ + 2kπ (k ∈ ℤ).
• La mesure principale est celle qui appartient à ]−π ; π].
• (v⃗ , u⃗) = −(u⃗ , v⃗) ; relation de Chasles : (u⃗ , v⃗) + (v⃗ , w⃗) = (u⃗ , w⃗) (à 2π près).
• (−u⃗ , v⃗) = (u⃗ , v⃗) + π.
• A, B, C sont alignés ⇔ (AB⃗ , AC⃗) = kπ. M (≠ A, B) est sur le cercle de diamètre [AB] ⇔ (MA⃗ , MB⃗) = π/2 + kπ.
[[schema:m1c-angle-oriente|Angle orienté de u⃗ vers v⃗, sens direct]]

## Cercle trigonométrique, angles associés
• cos x et sin x sont les coordonnées du point M du cercle trigonométrique associé à x ; tan x = sin x / cos x.
• cos² x + sin² x = 1. Valeurs : cos(π/6) = √3/2, cos(π/4) = √2/2, cos(π/3) = 1/2 ; sin(π/6) = 1/2, sin(π/4) = √2/2, sin(π/3) = √3/2.
• cos(−x) = cos x ; sin(−x) = −sin x ; cos(π − x) = −cos x ; sin(π − x) = sin x.
• cos(π + x) = −cos x ; sin(π + x) = −sin x ; cos(π/2 − x) = sin x ; sin(π/2 − x) = cos x.
[[schema:m1c-angles-associes|Points associés à x, π − x, −x et π + x]]

## Formules d'addition et de duplication
• cos(a − b) = cos a cos b + sin a sin b ; cos(a + b) = cos a cos b − sin a sin b.
• sin(a + b) = sin a cos b + cos a sin b ; sin(a − b) = sin a cos b − cos a sin b.
• sin 2a = 2 sin a cos a ; cos 2a = cos² a − sin² a = 2cos² a − 1 = 1 − 2sin² a.
• Linéarisation : cos² a = (1 + cos 2a)/2 ; sin² a = (1 − cos 2a)/2.
• a cos x + b sin x = r cos(x − α), avec r = √(a² + b²), cos α = a/r et sin α = b/r.

## Équations trigonométriques
• cos x = cos a ⇔ x = a + 2kπ ou x = −a + 2kπ.
• sin x = sin a ⇔ x = a + 2kπ ou x = π − a + 2kπ.
• tan x = tan a ⇔ x = a + kπ.
• Inéquations : on lit les solutions sur le cercle trigonométrique sur une période.

## Exemple résolu
cos(π/12) = cos(π/3 − π/4) = (1/2)(√2/2) + (√3/2)(√2/2) = (√2 + √6)/4.

## Pièges à éviter
• cos(a + b) ≠ cos a + cos b.
• Ne pas oublier la seconde famille de solutions (−a ou π − a).""",
questions=[
(1, "La mesure principale de l'angle orienté de mesure 7π/3 est :", "π/3", "7π/3", "−π/3", "2π/3",
 "7π/3 = π/3 + 2π, et π/3 ∈ ]−π ; π]."),
(2, "La mesure principale de l'angle orienté de mesure −5π/4 est :", "3π/4", "5π/4", "−π/4", "−3π/4",
 "−5π/4 < −π ; on ajoute 2π : −5π/4 + 2π = 3π/4."),
(2, "Si (u⃗ , v⃗) = π/3, alors une mesure de (v⃗ , u⃗) est :", "−π/3", "π/3", "2π/3", "π/6",
 "Changer l'ordre des vecteurs change le signe de la mesure.", "m1c-angle-oriente"),
(2, "Si (u⃗ , v⃗) = π/3 et (v⃗ , w⃗) = π/4, alors une mesure de (u⃗ , w⃗) est :", "7π/12", "π/12", "π/7",
 "π²/12", "Chasles : (u⃗ , w⃗) = π/3 + π/4 = 4π/12 + 3π/12 = 7π/12."),
(2, "Pour tout réel x, cos(π − x) est égal à :", "−cos x", "cos x", "sin x", "−sin x",
 "Les points associés à x et π − x sont symétriques par rapport à l'axe des ordonnées : abscisses opposées.",
 "m1c-angles-associes"),
(3, "La valeur exacte de cos(π/12) est :", "(√6 + √2)/4", "(√6 − √2)/4", "√3/2 − √2/2", "1/2",
 "cos(π/3 − π/4) = cos(π/3)cos(π/4) + sin(π/3)sin(π/4) = √2/4 + √6/4. (√6 − √2)/4 est sin(π/12)."),
(2, "On sait que cos a = 3/5 et sin a = 4/5. Alors sin 2a vaut :", "24/25", "−7/25", "12/25", "8/5",
 "sin 2a = 2 sin a cos a = 2 × 4/5 × 3/5 = 24/25. −7/25 est cos 2a."),
(3, "Dans ℝ, les solutions de cos x = 1/2 sont :", "x = π/3 + 2kπ ou x = −π/3 + 2kπ (k ∈ ℤ)",
 "x = π/3 + kπ (k ∈ ℤ)", "x = π/6 + 2kπ ou x = 5π/6 + 2kπ (k ∈ ℤ)", "x = π/3 + 2kπ ou x = 2π/3 + 2kπ (k ∈ ℤ)",
 "cos x = cos(π/3) ⇔ x = ±π/3 + 2kπ. π/6 et 5π/6 sont les solutions de sin x = 1/2."),
(3, "Dans ]−π ; π], les solutions de sin x = √2/2 sont :", "π/4 et 3π/4", "π/4 et −π/4", "π/4 seulement",
 "−3π/4 et 3π/4",
 "sin x = sin(π/4) ⇔ x = π/4 + 2kπ ou x = π − π/4 + 2kπ = 3π/4 + 2kπ."),
(4, "Pour tout réel x, cos x + √3 sin x est égal à :", "2 cos(x − π/3)", "2 cos(x − π/6)", "4 cos(x − π/3)",
 "2 cos(x + π/3)",
 "r = √(1 + 3) = 2 ; cos α = 1/2 et sin α = √3/2 donnent α = π/3."),
(3, "Trois points distincts A, B, C sont alignés si et seulement si une mesure de (AB⃗ , AC⃗) est :", "kπ (k ∈ ℤ)",
 "π/2 + kπ (k ∈ ℤ)", "π/4 + kπ (k ∈ ℤ)", "π/3 + 2kπ (k ∈ ℤ)",
 "AB⃗ et AC⃗ sont colinéaires (même sens : 0, sens contraires : π)."),
(3, "Un point M distinct de A et B est sur le cercle de diamètre [AB] si et seulement si :",
 "(MA⃗ , MB⃗) = π/2 + kπ (k ∈ ℤ)", "(MA⃗ , MB⃗) = kπ (k ∈ ℤ)", "(MA⃗ , MB⃗) = π/4 + kπ (k ∈ ℤ)",
 "(MA⃗ , MB⃗) = 2kπ (k ∈ ℤ)",
 "Le triangle AMB est rectangle en M : les vecteurs MA⃗ et MB⃗ sont orthogonaux.", "m1c-cercle-diametre"),
]),
dict(
nom="Transformations du plan",
fiche="""## Translations
• La translation de vecteur u⃗ associe à M le point M′ tel que MM′⃗ = u⃗.
• Caractérisation : t(M) = M′ et t(N) = N′ ⇒ M′N′⃗ = MN⃗.
• Composée : t(u⃗) ∘ t(v⃗) = t(u⃗ + v⃗).

## Symétries axiales et leurs composées
• s(D₂) ∘ s(D₁) avec (D₁) // (D₂) : translation de vecteur 2 HK⃗ (H ∈ (D₁), K ∈ (D₂), (HK) ⊥ (D₁)).
• (D₁) et (D₂) sécantes en O avec (D₁, D₂) = θ : rotation de centre O et d'angle 2θ.
• (D₁) ⊥ (D₂) en O : symétrie centrale de centre O.
[[schema:m1c-compo-symetries|Deux symétries d'axes sécants donnent une rotation]]

## Rotations
• r(O, θ) : OM′ = OM et (OM⃗ , OM′⃗) = θ (M ≠ O). Elle conserve distances, angles orientés, alignement.
• Caractérisation : r(M) = M′, r(N) = N′ ⇒ M′N′ = MN et (MN⃗ , M′N′⃗) = θ.
• Même centre : r(O, θ′) ∘ r(O, θ) = r(O, θ + θ′) ; c'est l'identité si θ + θ′ = 2kπ,
  la symétrie centrale de centre O si θ + θ′ = π + 2kπ.
• Centres distincts : translation si θ + θ′ = 2kπ, sinon rotation d'angle θ + θ′.

## Homothéties
• h(O, k), k ≠ 0 : OM′⃗ = k OM⃗. Elle multiplie les distances par |k|, les aires par k² ;
  elle transforme une droite en une droite parallèle et conserve les angles.
• Même centre : h(O, k′) ∘ h(O, k) = h(O, kk′) ; identité si kk′ = 1, symétrie centrale si kk′ = −1.
• Centres distincts : translation si kk′ = 1 ; sinon homothétie de rapport kk′ dont le centre est sur (OO′).

## Exemple résolu
r(O, π/3) ∘ r(O, π/6) = r(O, π/2) : rotation de centre O et d'angle droit.
h(O, 2) ∘ h(O, −3) = h(O, −6).

## Pièges à éviter
• L'angle de la composée de deux symétries axiales est le DOUBLE de l'angle des axes.
• Une rotation d'angle π est une symétrie centrale.""",
questions=[
(1, "La translation de vecteur u⃗ transforme M en M′ lorsque :", "MM′⃗ = u⃗", "M′M⃗ = u⃗", "OM′⃗ = u⃗",
 "MM′ = ‖u⃗‖ seulement",
 "Par définition, MM′⃗ = u⃗. Une simple égalité de longueurs ne suffit pas."),
(2, "La composée t(u⃗) ∘ t(v⃗) de deux translations est :", "la translation de vecteur u⃗ + v⃗",
 "la translation de vecteur u⃗ − v⃗", "une rotation", "une homothétie de rapport 2",
 "On enchaîne les deux déplacements : les vecteurs s'ajoutent."),
(2, "La composée de deux symétries axiales d'axes parallèles (distincts) est :", "une translation",
 "une rotation", "une symétrie centrale", "une homothétie de rapport 2",
 "s(D₂) ∘ s(D₁) = t(2 HK⃗), où HK⃗ est perpendiculaire aux axes et va de (D₁) à (D₂)."),
(3, "(D₁) et (D₂) se coupent en O et une mesure de l'angle (D₁, D₂) est θ. Alors s(D₂) ∘ s(D₁) est :",
 "la rotation de centre O et d'angle 2θ", "la rotation de centre O et d'angle θ",
 "la rotation de centre O et d'angle −2θ", "une translation",
 "L'angle de la rotation est le double de l'angle des axes, orienté de (D₁) vers (D₂).", "m1c-compo-symetries"),
(3, "La composée r(O, π/3) ∘ r(O, π/6) est :", "la rotation de centre O et d'angle π/2",
 "la rotation de centre O et d'angle π/18", "la symétrie centrale de centre O",
 "la rotation de centre O et d'angle π/6",
 "Même centre : les angles s'ajoutent, π/3 + π/6 = π/2."),
(3, "La composée r(O, π/2) ∘ r(O, π/2) est :", "la symétrie centrale de centre O", "l'identité",
 "une translation", "la rotation de centre O et d'angle π/4",
 "π/2 + π/2 = π : une rotation d'angle π est la symétrie de centre O."),
(3, "La composée h(O, 2) ∘ h(O, −3) est :", "l'homothétie de centre O et de rapport −6",
 "l'homothétie de centre O et de rapport −1", "l'homothétie de centre O et de rapport 6", "une translation",
 "Même centre : les rapports se multiplient, 2 × (−3) = −6."),
(3, "La composée h(O, 2) ∘ h(O, 1/2) est :", "l'identité", "la symétrie centrale de centre O",
 "l'homothétie de centre O et de rapport 5/2", "une translation de vecteur non nul",
 "2 × 1/2 = 1 : h(O, 1) est l'identité."),
(3, "A et B sont distincts. La composée r(B, 3π/2) ∘ r(A, π/2) est :", "une translation",
 "une rotation d'angle π/2", "une symétrie centrale", "une homothétie de rapport −1",
 "Centres distincts et π/2 + 3π/2 = 2π : la composée est une translation."),
(4, "A et B sont distincts. La composée h(B, 3) ∘ h(A, 2) est :",
 "une homothétie de rapport 6 dont le centre est sur la droite (AB)", "une homothétie de rapport 5",
 "une translation", "une homothétie de rapport 6 de centre le milieu de [AB]",
 "2 × 3 = 6 ≠ 1 : homothétie de rapport 6, de centre aligné avec A et B (ici le point C tel que AC⃗ = (2/5) AB⃗, pas le milieu)."),
(2, "L'image d'une droite (D) par une homothétie est :", "une droite parallèle à (D)",
 "une droite perpendiculaire à (D)", "un cercle", "toujours la droite (D) elle-même",
 "Une homothétie conserve la direction des droites (la droite est invariante seulement si elle passe par le centre)."),
(2, "Une rotation conserve :", "les distances et les angles orientés", "les distances mais pas les angles",
 "les aires mais pas les distances", "seulement les points de son centre",
 "Une rotation est une isométrie qui conserve aussi les angles orientés ; elle tourne les directions de son angle."),
]),
dict(
nom="Orthogonalité dans l'espace",
fiche="""## Droites orthogonales
• Deux droites de l'espace sont orthogonales si leurs parallèles menées par un même point sont perpendiculaires.
• Deux droites orthogonales ne sont pas forcément sécantes (elles peuvent être non coplanaires).
• Si deux droites sont parallèles, toute droite orthogonale à l'une est orthogonale à l'autre.

## Droite orthogonale à un plan
• Une droite (D) est orthogonale à un plan (P) si elle est orthogonale à deux droites sécantes de (P).
• Elle est alors orthogonale à TOUTES les droites de (P).
• Par un point, il passe une unique droite orthogonale à un plan donné et un unique plan orthogonal à une droite donnée.
• Deux droites orthogonales à un même plan sont parallèles ; deux plans orthogonaux à une même droite sont parallèles.
• Si (D) // (Δ) et (Δ) ⊥ (P), alors (D) ⊥ (P).

## Plans perpendiculaires
• (P) ⊥ (Q) si l'un des plans contient une droite orthogonale à l'autre. Deux plans perpendiculaires sont sécants.

## Projection orthogonale sur un plan
• Le projeté de M sur (P) est le point d'intersection de (P) avec la droite passant par M et orthogonale à (P).
• Le projeté du milieu d'un segment est le milieu du segment projeté.

## Méthode : montrer que deux droites sont orthogonales
• On montre que l'une est orthogonale à un plan contenant l'autre.

## Exemple résolu : le cube ABCDEFGH
[[schema:m1c-cube-ortho|Cube ABCDEFGH : (BD) est orthogonale au plan (ACG)]]
• (BD) ⊥ (AC) (diagonales du carré ABCD) et (BD) ⊥ (AE) (car (AE) ⊥ (ABC)).
• (AC) et (AE) sont sécantes dans le plan (ACG), donc (BD) ⊥ (ACG) et (BD) ⊥ (AG).

## Autres figures classiques
• Tétraèdre régulier : deux arêtes opposées sont orthogonales.
• Pyramide régulière : la hauteur est orthogonale à la base.

## Pièges à éviter
• Dans l'espace, deux droites orthogonales à une même troisième ne sont pas forcément parallèles.
• Une droite orthogonale à UNE seule droite d'un plan n'est pas orthogonale au plan.""",
questions=[
(1, "Une droite est orthogonale à un plan lorsqu'elle est orthogonale à :", "deux droites sécantes de ce plan",
 "une droite de ce plan", "deux droites parallèles de ce plan", "un vecteur quelconque de ce plan",
 "Il faut deux droites sécantes du plan ; deux droites parallèles ne suffisent pas."),
(2, "Si une droite (D) est orthogonale à un plan (P), alors (D) est orthogonale :", "à toutes les droites de (P)",
 "à une seule droite de (P)", "à aucune droite de (P)", "seulement aux droites de (P) passant par son pied",
 "C'est la propriété fondamentale de l'orthogonalité droite-plan."),
(2, "Deux droites orthogonales à un même plan sont :", "parallèles", "orthogonales entre elles", "sécantes",
 "non coplanaires", "Elles ont la même direction, celle orthogonale au plan."),
(2, "Deux plans orthogonaux à une même droite sont :", "parallèles", "perpendiculaires", "sécants",
 "forcément confondus", "Ils ont la même direction ; ils peuvent être distincts."),
(3, "Dans le cube ABCDEFGH (ABCD et EFGH faces opposées, arêtes [AE], [BF], [CG], [DH]), la droite (AE) est orthogonale à :",
 "(BD)", "(AG)", "(EC)", "(BH)",
 "(AE) est orthogonale au plan (ABC), donc à la droite (BD) de ce plan. Les trois autres sont des diagonales du cube."),
(3, "Dans le cube ABCDEFGH, pourquoi la droite (BD) est-elle orthogonale à (AG) ?",
 "car (BD) est orthogonale aux droites sécantes (AC) et (AE) du plan (ACG), qui contient (AG)",
 "car (BD) et (AG) sont coplanaires et perpendiculaires", "car (BD) est parallèle à (AE)",
 "car (AG) est contenue dans le plan (ABC)",
 "(BD) ⊥ (AC) (carré) et (BD) ⊥ (AE) : (BD) ⊥ plan (ACG), donc (BD) ⊥ (AG). (BD) et (AG) ne sont pas coplanaires.",
 "m1c-cube-ortho"),
(2, "Deux plans (P) et (Q) sont perpendiculaires lorsque :", "l'un contient une droite orthogonale à l'autre",
 "ils n'ont aucun point commun", "ils contiennent deux droites parallèles", "ils passent par un même point",
 "C'est la définition des plans perpendiculaires."),
(3, "Dans le cube ABCDEFGH, les plans (ABF) et (ABC) sont :", "perpendiculaires", "parallèles", "confondus",
 "sécants selon la droite (AC)",
 "(BF) ⊥ (ABC) et (BF) est dans (ABF) : les plans sont perpendiculaires, sécants selon (AB)."),
(3, "Le projeté orthogonal, sur un plan, du milieu I d'un segment [AB] est :",
 "le milieu du segment formé par les projetés de A et de B", "toujours le point I lui-même",
 "le projeté du point A", "le point d'intersection de la droite (AB) avec le plan",
 "La projection orthogonale conserve les milieux."),
(3, "Dans un tétraèdre régulier ABCD, les droites (AB) et (CD) sont :", "orthogonales", "parallèles", "sécantes",
 "coplanaires",
 "Avec I milieu de [CD] : (CD) ⊥ (AI) et (CD) ⊥ (BI) (médianes de triangles équilatéraux), donc (CD) ⊥ (ABI) et (CD) ⊥ (AB)."),
(4, "Une droite (D) est parallèle à une droite (Δ) orthogonale au plan (P). Alors :", "(D) est orthogonale à (P)",
 "(D) est contenue dans (P)", "(D) est parallèle à (P)", "(D) n'a aucun point commun avec (P)",
 "Une parallèle à une droite orthogonale à un plan est orthogonale à ce plan (elle le coupe en un point)."),
(4, "Dans l'espace, deux droites orthogonales à une même troisième droite sont :",
 "ni forcément parallèles, ni forcément sécantes", "toujours parallèles", "toujours orthogonales entre elles",
 "toujours sécantes",
 "Dans le cube, (AB) et (AD) sont orthogonales à (AE) et sécantes ; (AB) et (EH) le sont aussi, mais non coplanaires."),
]),
dict(
nom="Géométrie analytique du plan",
fiche="""## Cadre
Le plan est muni d'un repère orthonormé (O, i⃗, j⃗). Pour u⃗(x ; y) et v⃗(x′ ; y′) : u⃗ · v⃗ = xx′ + yy′.

## Vecteur directeur, vecteur normal
• La droite (D) : ax + by + c = 0 (a et b non tous deux nuls) a pour vecteur directeur u⃗(−b ; a)
  et pour vecteur normal n⃗(a ; b).
• Un vecteur normal à (D) est un vecteur non nul orthogonal à un vecteur directeur de (D).
• Droite passant par A(x₀ ; y₀) de vecteur normal n⃗(a ; b) : a(x − x₀) + b(y − y₀) = 0.

## Parallélisme et orthogonalité
• (D) : ax + by + c = 0 et (D′) : a′x + b′y + c′ = 0.
• (D) // (D′) ⇔ vecteurs normaux colinéaires ⇔ ab′ − a′b = 0.
• (D) ⊥ (D′) ⇔ vecteurs normaux orthogonaux ⇔ aa′ + bb′ = 0.

## Distance d'un point à une droite
• d(M, D) = |ax₀ + by₀ + c| / √(a² + b²) pour M(x₀ ; y₀) ; c'est la distance MH, où H est le projeté orthogonal de M.
[[schema:m1c-distance-droite|Distance du point M à la droite (D)]]

## Droites remarquables du triangle
• Médiatrice de [AB] : passe par le milieu I de [AB], de vecteur normal AB⃗.
• Hauteur issue de A dans ABC : passe par A, de vecteur normal BC⃗.
• Le centre du cercle circonscrit est l'intersection de deux médiatrices.

## Cercle
• Cercle de centre Ω(a ; b) et de rayon r : (x − a)² + (y − b)² = r².
• Une équation x² + y² − 2ax − 2by + c = 0 se met sous cette forme en complétant les carrés.
• Position d'une droite et d'un cercle : on compare d(Ω, D) au rayon r (d > r : aucun point commun ;
  d = r : tangente ; d < r : deux points communs).

## Exemple résolu
Médiatrice de [AB] avec A(1 ; 1) et B(3 ; 5) : I(2 ; 3), AB⃗(2 ; 4).
2(x − 2) + 4(y − 3) = 0 ⇔ x + 2y − 8 = 0.

## Pièges à éviter
• Dans ax + by + c = 0, (a ; b) est NORMAL et (−b ; a) est DIRECTEUR.
• Ne pas oublier la valeur absolue dans la formule de distance.""",
questions=[
(1, "Un vecteur normal à la droite d'équation 2x − 3y + 5 = 0 est :", "n⃗(2 ; −3)", "n⃗(3 ; 2)", "n⃗(2 ; 3)",
 "n⃗(−3 ; 5)",
 "Pour ax + by + c = 0, n⃗(a ; b) est normal. (3 ; 2) est un vecteur directeur."),
(2, "La droite passant par A(1 ; 2) et de vecteur normal n⃗(3 ; −1) a pour équation :", "3x − y − 1 = 0",
 "3x − y + 1 = 0", "x + 3y − 7 = 0", "3x − y − 5 = 0",
 "3(x − 1) − (y − 2) = 0 ⇔ 3x − y − 1 = 0. x + 3y − 7 = 0 passe par A mais a pour normal (1 ; 3)."),
(2, "Les droites 2x + y − 1 = 0 et x − 2y + 3 = 0 sont :", "perpendiculaires", "parallèles", "confondues",
 "sécantes mais non perpendiculaires",
 "Vecteurs normaux (2 ; 1) et (1 ; −2) : 2 × 1 + 1 × (−2) = 0."),
(3, "La distance de l'origine O à la droite 3x + 4y − 10 = 0 est :", "2", "10", "10/7", "4",
 "d = |3 × 0 + 4 × 0 − 10| / √(9 + 16) = 10/5 = 2.", "m1c-distance-droite"),
(3, "La distance du point M(1 ; 2) à la droite x − y + 3 = 0 est :", "√2", "2", "√2/2", "3√2",
 "d = |1 − 2 + 3| / √(1 + 1) = 2/√2 = √2."),
(3, "A(1 ; 1) et B(3 ; 5). La médiatrice de [AB] a pour équation :", "x + 2y − 8 = 0", "2x − y − 1 = 0",
 "x + 2y − 3 = 0", "x + 2y − 5 = 0",
 "Elle passe par I(2 ; 3), de vecteur normal AB⃗(2 ; 4) : 2(x − 2) + 4(y − 3) = 0 ⇔ x + 2y − 8 = 0. 2x − y − 1 = 0 est la droite (AB)."),
(2, "Les droites ax + by + c = 0 et a′x + b′y + c′ = 0 sont parallèles si et seulement si :", "ab′ − a′b = 0",
 "aa′ + bb′ = 0", "c = c′", "a = a′ et b = b′ seulement",
 "Vecteurs normaux colinéaires. aa′ + bb′ = 0 traduit la perpendicularité."),
(3, "La droite passant par A(2 ; −1) et parallèle à 3x + y − 4 = 0 a pour équation :", "3x + y − 5 = 0",
 "x − 3y − 5 = 0", "3x + y − 4 = 0", "3x + y + 5 = 0",
 "Elle est de la forme 3x + y + c = 0 avec 6 − 1 + c = 0, soit c = −5. x − 3y − 5 = 0 passe par A mais est perpendiculaire."),
(3, "Le cercle d'équation x² + y² − 4x + 6y − 3 = 0 a pour :", "centre (2 ; −3) et rayon 4",
 "centre (−2 ; 3) et rayon 4", "centre (2 ; −3) et rayon 3", "centre (2 ; −3) et rayon 16",
 "(x − 2)² − 4 + (y + 3)² − 9 − 3 = 0 ⇔ (x − 2)² + (y + 3)² = 16 = 4²."),
(4, "A(0 ; 0), B(4 ; 0) et C(1 ; 3). La hauteur issue de A du triangle ABC a pour équation :", "x − y = 0",
 "x + y = 0", "x − y − 4 = 0", "3x − y = 0",
 "Elle passe par A, de vecteur normal BC⃗(−3 ; 3) : −3x + 3y = 0 ⇔ x − y = 0. 3x − y = 0 est la droite (AC)."),
(2, "Un vecteur directeur de la droite 2x − 3y + 5 = 0 est :", "u⃗(3 ; 2)", "u⃗(2 ; −3)", "u⃗(3 ; −2)",
 "u⃗(2 ; 3)",
 "Pour ax + by + c = 0, u⃗(−b ; a) = (3 ; 2) est directeur ; (2 ; −3) est normal."),
(4, "Le cercle de centre O et de rayon 2 et la droite x + y − 4 = 0 :", "n'ont aucun point commun",
 "sont tangents", "se coupent en deux points", "se coupent au centre O",
 "d(O, D) = |−4|/√2 = 2√2 ≈ 2,83 > 2 : la droite est extérieure au cercle."),
]),
dict(
nom="Vecteurs de l'espace",
fiche="""## Vecteurs de l'espace
• Les notions du plan (égalité, somme, relation de Chasles, produit par un réel) s'étendent à l'espace.
• u⃗ et v⃗ sont colinéaires s'il existe un réel k tel que v⃗ = k u⃗ (ou u⃗ = 0⃗).
• A, B, C sont alignés ⇔ AB⃗ et AC⃗ colinéaires.

## Vecteurs coplanaires
• Si u⃗ et v⃗ ne sont pas colinéaires : u⃗, v⃗, w⃗ sont coplanaires ⇔ il existe deux réels α et β tels que
  w⃗ = αu⃗ + βv⃗.
• A, B, C, D sont coplanaires ⇔ AB⃗, AC⃗, AD⃗ sont coplanaires.

## Bases et repères
• Une base de l'espace est un triplet (i⃗, j⃗, k⃗) de vecteurs non coplanaires.
• Elle est orthonormée si les trois vecteurs sont unitaires et deux à deux orthogonaux.
• Repère (O, i⃗, j⃗, k⃗) : M(x ; y ; z) ⇔ OM⃗ = x i⃗ + y j⃗ + z k⃗.
[[schema:m1c-repere-espace|Le point M(2 ; 3 ; 2) dans le repère (O, i⃗, j⃗, k⃗)]]

## Coordonnées
• AB⃗(xB − xA ; yB − yA ; zB − zA) ; milieu de [AB] : ((xA + xB)/2 ; (yA + yB)/2 ; (zA + zB)/2).
• Les coordonnées de u⃗ + v⃗ et de k u⃗ se calculent composante par composante.

## Produit scalaire (base orthonormée)
• u⃗(x ; y ; z) · v⃗(x′ ; y′ ; z′) = xx′ + yy′ + zz′.
• ‖u⃗‖ = √(x² + y² + z²) ; AB = √((xB − xA)² + (yB − yA)² + (zB − zA)²).
• u⃗ ⊥ v⃗ ⇔ xx′ + yy′ + zz′ = 0.

## Exemple résolu
u⃗(1 ; 0 ; 1), v⃗(0 ; 1 ; 1), w⃗(1 ; 1 ; 2) : w⃗ = u⃗ + v⃗, donc les trois vecteurs sont coplanaires.
u⃗ · v⃗ = 0 + 0 + 1 = 1 ≠ 0 : u⃗ et v⃗ ne sont pas orthogonaux.

## Dans un cube ABCDEFGH
• AB⃗ + AD⃗ + AE⃗ = AG⃗ (règle du parallélépipède).

## Pièges à éviter
• Trois vecteurs deux à deux non colinéaires peuvent être coplanaires.
• La formule xx′ + yy′ + zz′ n'est valable que dans une base orthonormée.""",
questions=[
(1, "Une base de l'espace est formée de trois vecteurs :", "non coplanaires", "coplanaires",
 "deux à deux colinéaires", "de même norme",
 "Trois vecteurs non coplanaires permettent d'écrire tout vecteur de l'espace de façon unique."),
(2, "Les vecteurs u⃗(1 ; 2 ; −1) et v⃗(2 ; 4 ; −2) sont :", "colinéaires", "orthogonaux", "de même norme",
 "ni colinéaires ni orthogonaux",
 "v⃗ = 2u⃗. Ils ne sont pas orthogonaux : 2 + 8 + 2 = 12 ≠ 0."),
(2, "Dans une base orthonormée, u⃗(1 ; 2 ; 3) · v⃗(2 ; −1 ; 1) vaut :", "3", "0", "6", "(2 ; −2 ; 3)",
 "1 × 2 + 2 × (−1) + 3 × 1 = 2 − 2 + 3 = 3. Le produit scalaire est un nombre, pas un vecteur."),
(2, "Dans une base orthonormée, la norme de u⃗(2 ; −1 ; 2) est :", "3", "√5", "9", "5",
 "‖u⃗‖ = √(4 + 1 + 4) = √9 = 3."),
(3, "Pour quelle valeur de m les vecteurs u⃗(1 ; 2 ; m) et v⃗(4 ; 1 ; −2) sont-ils orthogonaux ?", "m = 3",
 "m = −3", "m = 2", "m = 6",
 "u⃗ · v⃗ = 4 + 2 − 2m = 0 ⇔ m = 3."),
(3, "Dans un repère orthonormé, la distance entre A(1 ; 2 ; 3) et B(3 ; 0 ; 4) est :", "3", "9", "√5", "5",
 "AB = √(2² + (−2)² + 1²) = √9 = 3."),
(3, "Si w⃗ = 2u⃗ − 3v⃗, alors les vecteurs u⃗, v⃗ et w⃗ sont :", "coplanaires", "non coplanaires",
 "deux à deux orthogonaux", "tous nuls",
 "w⃗ est combinaison linéaire de u⃗ et v⃗ : les trois vecteurs sont coplanaires."),
(2, "OM⃗ = 2 i⃗ + 3 j⃗ + 2 k⃗. Les coordonnées de M sont :", "(2 ; 3 ; 2)", "(3 ; 2 ; 2)", "(2 ; 2 ; 3)",
 "(2 ; 3 ; 0)",
 "Les coordonnées sont les coefficients de i⃗, j⃗, k⃗ dans cet ordre. (2 ; 3 ; 0) est le projeté de M sur le plan (O, i⃗, j⃗).",
 "m1c-repere-espace"),
(3, "Le milieu de [AB] avec A(1 ; −2 ; 3) et B(3 ; 4 ; −1) est :", "(2 ; 1 ; 1)", "(1 ; 3 ; −2)", "(4 ; 2 ; 2)",
 "(2 ; 3 ; 2)",
 "((1 + 3)/2 ; (−2 + 4)/2 ; (3 − 1)/2) = (2 ; 1 ; 1). (1 ; 3 ; −2) correspond à AB⃗/2."),
(3, "Dans le cube ABCDEFGH (ABCD et EFGH faces opposées, arêtes [AE], [BF], [CG], [DH]), AB⃗ + AD⃗ + AE⃗ est égal à :",
 "AG⃗", "AC⃗", "AH⃗", "AF⃗",
 "AB⃗ + AD⃗ = AC⃗ (carré ABCD) et AC⃗ + AE⃗ = AC⃗ + CG⃗ = AG⃗."),
(4, "Les vecteurs u⃗(1 ; 0 ; 1), v⃗(0 ; 1 ; 1) et w⃗(1 ; 1 ; 2) :", "sont coplanaires, car w⃗ = u⃗ + v⃗",
 "forment une base de l'espace", "sont deux à deux orthogonaux", "sont deux à deux colinéaires",
 "(1 ; 0 ; 1) + (0 ; 1 ; 1) = (1 ; 1 ; 2). Ils ne sont pas orthogonaux : u⃗ · v⃗ = 1."),
(4, "Les points A(1 ; 1 ; 1), B(2 ; 3 ; 0) et C(4 ; 7 ; −2) sont :", "alignés, car AC⃗ = 3 AB⃗",
 "non alignés", "alignés, car AC⃗ = 2 AB⃗", "les sommets d'un triangle rectangle",
 "AB⃗(1 ; 2 ; −1) et AC⃗(3 ; 6 ; −3) = 3 AB⃗ : vecteurs colinéaires."),
]),
dict(
nom="Géométrie analytique de l'espace",
fiche="""## Cadre
L'espace est muni d'un repère orthonormé (O, i⃗, j⃗, k⃗).

## Équation cartésienne d'un plan
• Le plan passant par A et de vecteur normal n⃗(a ; b ; c) est l'ensemble des points M tels que AM⃗ · n⃗ = 0.
• Il a une équation de la forme ax + by + cz + d = 0 ; réciproquement, une telle équation
  ((a ; b ; c) ≠ (0 ; 0 ; 0)) définit un plan de vecteur normal n⃗(a ; b ; c).
• Plan par A(x₀ ; y₀ ; z₀) de normal n⃗(a ; b ; c) : a(x − x₀) + b(y − y₀) + c(z − z₀) = 0.

## Distance d'un point à un plan
• d(A, P) = |ax₀ + by₀ + cz₀ + d| / √(a² + b² + c²) pour A(x₀ ; y₀ ; z₀).

## Représentation paramétrique d'une droite
• Droite passant par A(x₀ ; y₀ ; z₀) de vecteur directeur u⃗(α ; β ; γ) :
  x = x₀ + αt ; y = y₀ + βt ; z = z₀ + γt (t ∈ ℝ).

## Positions relatives
• Deux plans : normaux colinéaires ⇒ parallèles (strictement ou confondus) ; sinon sécants selon une droite.
  Normaux orthogonaux ⇒ plans perpendiculaires.
• Droite (vecteur u⃗) et plan (normal n⃗) : u⃗ · n⃗ = 0 ⇒ droite parallèle au plan ou incluse
  (on teste un point) ; sinon la droite coupe le plan en un point. u⃗ colinéaire à n⃗ ⇒ droite orthogonale au plan.
• Deux droites : vecteurs directeurs colinéaires ⇒ parallèles ou confondues ; sinon sécantes ou non coplanaires.

## Intersection droite-plan
• On remplace x, y, z de la représentation paramétrique dans l'équation du plan, on trouve t, puis le point.

## Exemple résolu
Droite x = t, y = 1 + t, z = 2t et plan x + y + z = 9.
t + 1 + t + 2t = 9 ⇔ t = 2 : point d'intersection (2 ; 3 ; 4).

## Pièges à éviter
• Dans l'espace, une seule équation ax + by + cz + d = 0 décrit un PLAN, pas une droite.
• Vérifier qu'un point vérifie bien l'équation pour distinguer « parallèles » et « confondus ».""",
questions=[
(1, "Un vecteur normal au plan 2x − y + 3z − 5 = 0 est :", "n⃗(2 ; −1 ; 3)", "n⃗(2 ; −1 ; −5)", "n⃗(−1 ; 3 ; −5)",
 "n⃗(1 ; 2 ; 3)", "Pour ax + by + cz + d = 0, n⃗(a ; b ; c) est normal."),
(2, "Le plan passant par A(1 ; 0 ; 2) et de vecteur normal n⃗(1 ; 2 ; −1) a pour équation :",
 "x + 2y − z + 1 = 0", "x + 2y − z − 1 = 0", "x + 2y − z = 0", "2x + y − z = 0",
 "(x − 1) + 2y − (z − 2) = 0 ⇔ x + 2y − z + 1 = 0. Vérification avec A : 1 + 0 − 2 + 1 = 0."),
(2, "Lequel de ces points appartient au plan d'équation x + y + z = 6 ?", "(1 ; 2 ; 3)", "(1 ; 1 ; 1)",
 "(2 ; 2 ; 3)", "(6 ; 6 ; 6)", "1 + 2 + 3 = 6. Les autres donnent 3, 7 et 18."),
(3, "La distance du point A(1 ; 2 ; 3) au plan 2x − y + 2z + 3 = 0 est :", "3", "9", "1", "√3",
 "d = |2 − 2 + 6 + 3| / √(4 + 1 + 4) = 9/3 = 3."),
(2, "Une représentation paramétrique de la droite passant par A(1 ; −1 ; 2) et de vecteur directeur u⃗(2 ; 0 ; 1) est :",
 "x = 1 + 2t ; y = −1 ; z = 2 + t", "x = 2 + t ; y = −t ; z = 1 + 2t", "x = 1 + 2t ; y = −1 + t ; z = 2 + t",
 "x = 2t ; y = 0 ; z = t",
 "x = x₀ + αt, y = y₀ + βt, z = z₀ + γt avec (α ; β ; γ) = (2 ; 0 ; 1)."),
(3, "Les plans x + 2y − z + 1 = 0 et −2x − 4y + 2z + 5 = 0 sont :", "strictement parallèles", "confondus",
 "sécants", "perpendiculaires",
 "Normaux (1 ; 2 ; −1) et (−2 ; −4 ; 2) = −2 × (1 ; 2 ; −1) : parallèles. En multipliant la 1re par −2 on obtient −2 et non 5 : plans distincts."),
(3, "La droite passant par A(1 ; 0 ; 0) de vecteur directeur u⃗(1 ; 1 ; 1) et le plan x − 2y + z = 0 :",
 "sont strictement parallèles", "sont tels que la droite est incluse dans le plan",
 "sont orthogonaux", "se coupent en un seul point",
 "u⃗ · n⃗ = 1 − 2 + 1 = 0 : droite parallèle au plan ou incluse. A n'est pas dans le plan (1 − 0 + 0 = 1 ≠ 0) : strictement parallèles."),
(3, "Le point d'intersection de la droite x = t, y = 1 + t, z = 2t et du plan x + y + z = 9 est :", "(2 ; 3 ; 4)",
 "(1 ; 2 ; 2)", "(3 ; 4 ; 6)", "(9 ; 0 ; 0)",
 "t + (1 + t) + 2t = 9 ⇔ 4t = 8 ⇔ t = 2, d'où (2 ; 3 ; 4)."),
(3, "Une droite orthogonale au plan 3x − y + 2z − 4 = 0 a pour vecteur directeur :", "(3 ; −1 ; 2)", "(1 ; 3 ; 0)",
 "(3 ; −1 ; −4)", "(−1 ; 2 ; −4)",
 "Une droite orthogonale au plan est dirigée par son vecteur normal. (1 ; 3 ; 0) vérifie 3 − 3 + 0 = 0 : il est parallèle au plan."),
(4, "Les plans x + y + z = 0 et x − 2y + z + 3 = 0 sont :", "perpendiculaires", "parallèles", "confondus",
 "sécants mais non perpendiculaires",
 "Normaux (1 ; 1 ; 1) et (1 ; −2 ; 1) : produit scalaire 1 − 2 + 1 = 0."),
(3, "Deux droites de vecteurs directeurs u⃗(1 ; 2 ; −1) et v⃗(−2 ; −4 ; 2) sont :", "parallèles ou confondues",
 "sécantes en un seul point", "orthogonales", "non coplanaires",
 "v⃗ = −2u⃗ : vecteurs directeurs colinéaires."),
(4, "Une équation du plan passant par A(1 ; 0 ; 0), B(0 ; 2 ; 0) et C(0 ; 0 ; 3) est :", "6x + 3y + 2z − 6 = 0",
 "x + 2y + 3z − 1 = 0", "6x + 3y + 2z = 0", "3x + 2y + z − 3 = 0",
 "On vérifie les trois points : 6 − 6 = 0 ; 6 − 6 = 0 ; 6 − 6 = 0. Les autres équations ne passent pas par B (ou par A)."),
]),
dict(
nom="Révision de l'année",
fiche="""## Analyse
• Fonctions : composée g∘f, bijection et réciproque (courbes symétriques par rapport à y = x),
  fonctions associées, parité, axe x = a [f(a − h) = f(a + h)] et centre Ω(a ; b) [f(a − h) + f(a + h) = 2b].
• Trinôme : Δ = b² − 4ac, S = −b/a, P = c/a, signe de a hors des racines ; bicarrées (X = x²) ; √A = B ⇔ B ≥ 0 et A = B².
• Limites : terme de plus haut degré en ±∞ ; formes indéterminées ; asymptotes verticale, horizontale, oblique.
• Dérivées : (uv)′ = u′v + uv′ ; (u/v)′ = (u′v − uv′)/v² ; tangente y = f′(a)(x − a) + f(a).
• Étude de fonction : Df, symétries, limites, dérivée, variations, asymptotes, tracé.

## Dénombrement et suites
• p-listes nᵖ ; arrangements Aₙᵖ = n!/(n − p)! ; combinaisons Cₙᵖ = n!/(p!(n − p)!).
• Arithmétique : uₙ = u₀ + nr ; somme = nombre de termes × (premier + dernier)/2.
• Géométrique : uₙ = u₀qⁿ ; somme de N termes (q ≠ 1) = premier × (1 − q^N)/(1 − q).

## Statistiques
• Médiane : valeur centrale de la série rangée ; x̄ = (1/N) Σ nᵢxᵢ ; V = (1/N) Σ nᵢxᵢ² − x̄² ; σ = √V.
• Régression de y en x : a = Cov(x, y)/V(x), b = ȳ − a x̄ ; la droite passe par G(x̄ ; ȳ).

## Géométrie plane
• Barycentre : a GA⃗ + b GB⃗ = 0⃗ ⇔ AG⃗ = (b/(a + b)) AB⃗ ; a MA⃗ + b MB⃗ = (a + b) MG⃗.
• Trigonométrie : formules d'addition, sin 2a = 2 sin a cos a, cos 2a = 2cos² a − 1 ;
  cos x = cos a ⇔ x = ±a + 2kπ ; sin x = sin a ⇔ x = a + 2kπ ou π − a + 2kπ.
• Transformations : rotations de même centre (angles qui s'ajoutent), homothéties de même centre (rapports qui se multiplient),
  deux symétries axiales → translation ou rotation d'angle double.
• Droite ax + by + c = 0 : normal (a ; b) ; d(M, D) = |ax₀ + by₀ + c| / √(a² + b²).

## Géométrie dans l'espace
• Droite ⊥ plan ⇔ orthogonale à deux droites sécantes du plan.
• u⃗ · v⃗ = xx′ + yy′ + zz′ ; ‖u⃗‖ = √(x² + y² + z²).
• Plan ax + by + cz + d = 0 de normal (a ; b ; c) ; d(A, P) = |ax₀ + by₀ + cz₀ + d| / √(a² + b² + c²).
• Droite : x = x₀ + αt, y = y₀ + βt, z = z₀ + γt.

## Conseils pour l'examen
• Vérifier les conditions d'existence (dénominateur, racine carrée).
• Contrôler un résultat par un cas particulier (n = 0, x = 0, un point connu).""",
questions=[
(2, "La limite de (x − 1)/(x + 2) quand x tend vers +∞ est :", "1", "−1/2", "+∞", "0",
 "Quotient des termes de plus haut degré : x/x = 1."),
(3, "La dérivée de f(x) = x² − 1/x sur ℝ* est :", "2x + 1/x²", "2x − 1/x²", "2x + 1/x", "2x",
 "(x²)′ = 2x et (−1/x)′ = −(−1/x²) = 1/x²."),
(3, "L'équation de la tangente à la courbe de f(x) = x³ au point d'abscisse 1 est :", "y = 3x − 2", "y = 3x + 2",
 "y = x", "y = 3x",
 "f(1) = 1, f′(x) = 3x² donc f′(1) = 3 : y = 3(x − 1) + 1 = 3x − 2."),
(2, "Huit amis se retrouvent à Yamoussoukro et se serrent la main deux à deux, une seule fois. Nombre de poignées de main :",
 "28", "56", "64", "16",
 "Une poignée de main = une paire non ordonnée : C₈² = (8 × 7)/2 = 28."),
(3, "La somme des 10 premiers termes de la suite arithmétique de premier terme 1 et de raison 2 (1 + 3 + … + 19) vaut :",
 "100", "110", "90", "200",
 "10 × (1 + 19)/2 = 100."),
(2, "La médiane de la série 3 ; 7 ; 8 ; 12 ; 20 est :", "8", "10", "7", "12",
 "5 valeurs rangées : la 3e, 8, partage la série en deux. 10 est la moyenne."),
(3, "A(0 ; 0), B(6 ; 0) et C(3 ; 6). L'isobarycentre G de A, B, C a pour coordonnées :", "(3 ; 2)", "(3 ; 3)",
 "(9 ; 6)", "(2 ; 3)",
 "G((0 + 6 + 3)/3 ; (0 + 0 + 6)/3) = (3 ; 2)."),
(3, "Pour tout réel x, sin(π + x) est égal à :", "−sin x", "sin x", "cos x", "−cos x",
 "Les points associés à x et π + x sont symétriques par rapport à O : coordonnées opposées."),
(3, "La composée r(O, π/3) ∘ r(O, 2π/3) est :", "la symétrie centrale de centre O", "l'identité",
 "la rotation de centre O et d'angle π/2", "une translation",
 "π/3 + 2π/3 = π : rotation d'angle π, c'est-à-dire la symétrie de centre O."),
(3, "Dans une base orthonormée, les vecteurs u⃗(1 ; 1 ; 0) et v⃗(1 ; −1 ; 5) sont :", "orthogonaux", "colinéaires",
 "de même norme", "opposés",
 "u⃗ · v⃗ = 1 − 1 + 0 = 0. Normes : √2 et √27."),
(4, "La distance du point A(2 ; 1) à la droite 4x − 3y + 5 = 0 est :", "2", "10", "10/7", "1",
 "d = |8 − 3 + 5| / √(16 + 9) = 10/5 = 2."),
(4, "f : [0 ; +∞[ → [1 ; +∞[, f(x) = x² + 1 est bijective. Sa réciproque est :", "f⁻¹(x) = √(x − 1)",
 "f⁻¹(x) = √x − 1", "f⁻¹(x) = 1/(x² + 1)", "f⁻¹(x) = √(x + 1)",
 "y = x² + 1 avec x ≥ 0 ⇔ x = √(y − 1) (y ≥ 1)."),
]),
]
