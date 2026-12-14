NIVEAU, MATIERE = "1ère A", "Physique-Chimie"

CHAPITRES = [
dict(
nom="Le résistor, un dipôle passif",
fiche="""## Dipôle passif
• Un dipôle passif ne produit pas de courant : la tension à ses bornes est nulle quand il n'est traversé par aucun courant.
• Le résistor (ou conducteur ohmique) est un dipôle passif non polarisé : on peut le brancher dans les deux sens.

## Valeur d'une résistance : le code des couleurs
• Les deux premiers anneaux donnent les deux premiers chiffres, le troisième le multiplicateur (puissance de 10), le quatrième la tolérance.
• Noir 0, marron 1, rouge 2, orange 3, jaune 4, vert 5, bleu 6, violet 7, gris 8, blanc 9.
• Anneau de tolérance : or ± 5 %, argent ± 10 %.
[[schema:pc1a-code-couleurs|Lecture du code des couleurs d'un résistor]]

## Loi d'Ohm
• U = R × I avec U en volts (V), I en ampères (A), R en ohms (Ω).
• La caractéristique U = f(I) est une droite qui passe par l'origine : sa pente (coefficient directeur) est égale à R.
• Conductance : G = 1 / R, en siemens (S).

## Associations de résistors
• En série : Réq = R1 + R2 (la résistance équivalente est plus grande que chacune).
• En parallèle (dérivation) : 1 / Réq = 1 / R1 + 1 / R2, soit Réq = (R1 × R2) / (R1 + R2) pour deux résistors.
• Deux résistors identiques R en parallèle : Réq = R / 2.

## Méthode
1. Convertir les intensités en ampères (1 mA = 0,001 A).
2. Choisir la bonne forme de la loi : U = R × I, R = U / I ou I = U / R.

## Exemples résolus
• Rouge, orange, marron, or : 2 et 3, puis × 10 → R = 230 Ω à ± 5 % près.
• U = 6 V et I = 20 mA = 0,02 A : R = 6 / 0,02 = 300 Ω.
• R1 = 20 Ω et R2 = 30 Ω en parallèle : Réq = 600 / 50 = 12 Ω ; en série : 50 Ω.

## Pièges à éviter
• Le troisième anneau n'est pas un chiffre mais le nombre de zéros à ajouter.
• En parallèle, la résistance équivalente est plus petite que la plus petite des résistances.
• Oublier de convertir les mA en A fausse le résultat d'un facteur 1 000.""",
questions=[
(1, "Un résistor est un dipôle :", "passif", "actif", "polarisé", "générateur",
 "Un résistor ne produit pas de courant : c'est un dipôle passif, non polarisé."),
(1, "La loi d'Ohm pour un résistor s'écrit :", "U = R × I", "U = R / I", "U = I / R", "U = R + I",
 "La tension aux bornes d'un résistor est proportionnelle à l'intensité : U = R × I."),
(1, "L'unité de la conductance G est :", "le siemens (S)", "l'ohm (Ω)", "le volt (V)", "le watt (W)",
 "G = 1 / R s'exprime en siemens."),
(2, "D'après ce schéma, quelle est la valeur de la résistance lue sur les anneaux rouge, orange, marron, or ?", "230 Ω", "23 Ω", "2 300 Ω", "320 Ω",
 "Rouge = 2, orange = 3, marron = × 10 : 23 × 10 = 230 Ω.", "pc1a-code-couleurs"),
(2, "Un résistor de 50 Ω a une conductance égale à :", "0,02 S", "50 S", "0,5 S", "0,2 S",
 "G = 1 / R = 1 / 50 = 0,02 S."),
(2, "Un résistor parcouru par un courant de 0,2 A a une tension de 10 V à ses bornes. Sa résistance vaut :", "50 Ω", "2 Ω", "0,02 Ω", "10,2 Ω",
 "R = U / I = 10 / 0,2 = 50 Ω."),
(2, "Deux résistors de 100 Ω et 220 Ω sont montés en série. La résistance équivalente vaut :", "320 Ω", "120 Ω", "68,75 Ω", "22 000 Ω",
 "En série, les résistances s'additionnent : 100 + 220 = 320 Ω."),
(3, "Deux résistors de 20 Ω et 30 Ω sont montés en parallèle. La résistance équivalente vaut :", "12 Ω", "50 Ω", "25 Ω", "10 Ω",
 "Réq = (20 × 30) / (20 + 30) = 600 / 50 = 12 Ω."),
(3, "Un résistor porte les anneaux marron, noir, rouge. Sa résistance vaut :", "1 000 Ω", "102 Ω", "100 Ω", "10 000 Ω",
 "Marron = 1, noir = 0, rouge = × 100 : 10 × 100 = 1 000 Ω = 1 kΩ."),
(3, "Une tension de 6 V est appliquée à un résistor de 300 Ω. L'intensité du courant vaut :", "20 mA", "1 800 mA", "50 mA", "2 mA",
 "I = U / R = 6 / 300 = 0,02 A = 20 mA."),
(4, "La caractéristique U = f(I) d'un résistor passe par le point (0,1 A ; 4 V). Sa résistance vaut :", "40 Ω", "0,4 Ω", "4 Ω", "400 Ω",
 "La pente de la droite est R = U / I = 4 / 0,1 = 40 Ω."),
(4, "Deux résistors identiques de 100 Ω en parallèle sont placés en série avec un résistor de 50 Ω. La résistance équivalente du montage vaut :", "100 Ω", "250 Ω", "150 Ω", "40 Ω",
 "Les deux 100 Ω en parallèle valent 50 Ω ; en série avec 50 Ω : 50 + 50 = 100 Ω."),
]),

dict(
nom="La pile, un dipôle actif",
fiche="""## Dipôle actif
• Un dipôle actif présente une tension à ses bornes même lorsqu'il ne débite aucun courant.
• La pile est un dipôle actif polarisé : elle a une borne positive P et une borne négative N.
• Le courant sort de la pile par la borne P et y rentre par la borne N.

## Caractéristiques d'une pile
• Force électromotrice (f.é.m.) E, en volts : tension aux bornes de la pile en circuit ouvert (I = 0).
• Résistance interne r, en ohms : elle explique la baisse de tension quand la pile débite.

## Loi d'Ohm pour une pile
• U_PN = E − r × I.
• La caractéristique U_PN = f(I) est une droite décroissante qui coupe l'axe des tensions en U = E ; sa pente vaut −r.
• Le terme r × I représente la « chute de tension » due à la résistance interne.

## Intensité de court-circuit
• On relie P et N par un fil : U_PN = 0, donc I_cc = E / r.
• Le court-circuit est dangereux : il use rapidement la pile et peut l'échauffer fortement.

## Méthode : trouver E et r à partir de deux mesures
1. Écrire U1 = E − r × I1 et U2 = E − r × I2.
2. Soustraire : r = (U1 − U2) / (I2 − I1), puis E = U1 + r × I1.

## Exemples résolus
• E = 4,5 V, r = 1,5 Ω, I = 0,2 A : U_PN = 4,5 − 1,5 × 0,2 = 4,2 V.
• E = 1,5 V et U = 1,2 V pour I = 0,6 A : r = (1,5 − 1,2) / 0,6 = 0,5 Ω, puis I_cc = 1,5 / 0,5 = 3 A.
• E = 12 V, r = 2 Ω, U_PN = 10 V : I = (12 − 10) / 2 = 1 A.

## Pièges à éviter
• E n'est égale à U_PN que lorsque la pile ne débite pas (I = 0).
• Plus la pile débite, plus la tension à ses bornes diminue.
• Ne pas confondre r (résistance interne de la pile) et R (résistance du circuit extérieur).""",
questions=[
(1, "Une pile est un dipôle :", "actif", "passif", "non polarisé", "récepteur",
 "Une pile présente une tension à ses bornes sans débiter : c'est un dipôle actif."),
(1, "La force électromotrice d'une pile est la tension à ses bornes lorsque :", "elle ne débite aucun courant", "elle est en court-circuit", "elle débite son courant maximal", "elle est usée",
 "En circuit ouvert, I = 0 et U_PN = E."),
(1, "La relation entre la tension et l'intensité pour une pile s'écrit :", "U_PN = E − r × I", "U_PN = E + r × I", "U_PN = r × I", "U_PN = E × r × I",
 "La résistance interne provoque une chute de tension r × I."),
(2, "Pour une pile, l'intensité de court-circuit vaut :", "I_cc = E / r", "I_cc = r / E", "I_cc = E × r", "I_cc = E − r",
 "En court-circuit U_PN = 0, donc E − r × I_cc = 0 et I_cc = E / r."),
(2, "Une pile a pour f.é.m. E = 4,5 V et pour résistance interne r = 1,5 Ω. Pour I = 0,2 A, la tension à ses bornes vaut :", "4,2 V", "4,8 V", "0,3 V", "4,5 V",
 "U_PN = 4,5 − 1,5 × 0,2 = 4,5 − 0,3 = 4,2 V."),
(2, "La caractéristique U_PN = f(I) d'une pile est :", "une droite décroissante", "une droite passant par l'origine", "une droite horizontale", "une droite croissante",
 "U_PN = E − r × I : droite de pente −r qui part de U = E."),
(2, "Une pile de f.é.m. 9 V a une résistance interne de 3 Ω. Son intensité de court-circuit vaut :", "3 A", "27 A", "0,33 A", "6 A",
 "I_cc = E / r = 9 / 3 = 3 A."),
(3, "Une pile de f.é.m. 1,5 V délivre 1,2 V quand elle débite 0,6 A. Sa résistance interne vaut :", "0,5 Ω", "2 Ω", "0,3 Ω", "2,5 Ω",
 "r = (E − U) / I = 0,3 / 0,6 = 0,5 Ω."),
(3, "Une batterie de f.é.m. 12 V et de résistance interne 2 Ω a une tension de 10 V à ses bornes. Elle débite :", "1 A", "5 A", "6 A", "11 A",
 "I = (E − U) / r = (12 − 10) / 2 = 1 A."),
(3, "Quand l'intensité débitée par une pile augmente, la tension à ses bornes :", "diminue", "augmente", "reste égale à E", "devient nulle immédiatement",
 "U_PN = E − r × I diminue quand I augmente."),
(4, "Une pile donne U = 4 V pour I = 0,5 A et U = 3,5 V pour I = 1 A. Sa f.é.m. vaut :", "4,5 V", "4 V", "7,5 V", "3,75 V",
 "r = (4 − 3,5) / (1 − 0,5) = 1 Ω, puis E = 4 + 1 × 0,5 = 4,5 V."),
]),

dict(
nom="Loi de Pouillet et point de fonctionnement",
fiche="""## Circuit étudié
On branche un résistor de résistance R aux bornes d'un générateur (pile) de f.é.m. E et de résistance interne r.
• Aux bornes de la pile : U_PN = E − r × I.
• Aux bornes du résistor : U_AB = R × I.
• Les deux dipôles sont reliés entre eux : U_PN = U_AB.

## Loi de Pouillet
• E − r × I = R × I, donc I = E / (R + r).
• Généralisation (circuit série) : I = ΣE / ΣR, somme des f.é.m. divisée par la somme de toutes les résistances (internes et externes).
• Piles en série (même sens) : les f.é.m. s'ajoutent et les résistances internes aussi.

## Point de fonctionnement
• Sur un même graphique, on trace la caractéristique de la pile et celle du résistor.
• Leur point d'intersection P donne l'intensité I et la tension U réellement obtenues dans le circuit.
[[schema:pc1a-point-fonctionnement|Point de fonctionnement d'un circuit pile-résistor]]

## Méthode
1. Relever E et r (sur la pile ou par la caractéristique) et la résistance R.
2. Calculer I = E / (R + r).
3. En déduire U = R × I et vérifier avec U = E − r × I.

## Exemples résolus
• E = 4,5 V, r = 1,5 Ω, R = 7,5 Ω : I = 4,5 / 9 = 0,5 A et U = 7,5 × 0,5 = 3,75 V (vérification : 4,5 − 1,5 × 0,5 = 3,75 V).
• Sur le graphique : pile U = 6 − 2 I et résistor U = 4 I. 6 − 2 I = 4 I donne I = 1 A et U = 4 V.
• Deux piles (1,5 V ; 0,5 Ω) en série avec R = 5 Ω : I = 3 / 6 = 0,5 A.
• Lecture : U_PN = 4,52 − 1,3 × I donne E = 4,52 V et r = 1,3 Ω.

## Pièges à éviter
• Ne pas oublier la résistance interne r dans la somme des résistances.
• Le point de fonctionnement n'est pas le point où une courbe coupe un axe.""",
questions=[
(1, "La loi de Pouillet pour un circuit pile-résistor s'écrit :", "I = E / (R + r)", "I = E × (R + r)", "I = (R + r) / E", "I = E / R − r",
 "En égalant E − r × I et R × I, on obtient I = E / (R + r)."),
(1, "Dans le circuit pile-résistor, la tension aux bornes de la pile est égale :", "à la tension aux bornes du résistor", "à la f.é.m. E", "à zéro", "au double de la tension du résistor",
 "Les deux dipôles sont reliés par leurs bornes : U_PN = U_AB."),
(2, "D'après ce graphique, le point de fonctionnement du circuit correspond à :", "I = 1 A et U = 4 V", "I = 3 A et U = 0 V", "I = 0 A et U = 6 V", "I = 1,5 A et U = 6 V",
 "Le point de fonctionnement est l'intersection des deux caractéristiques : P (1 A ; 4 V).", "pc1a-point-fonctionnement"),
(2, "Une pile (E = 4,5 V ; r = 1,5 Ω) alimente un résistor R = 7,5 Ω. L'intensité vaut :", "0,5 A", "0,6 A", "3 A", "0,75 A",
 "I = 4,5 / (7,5 + 1,5) = 4,5 / 9 = 0,5 A."),
(2, "Le point de fonctionnement d'un circuit est :", "l'intersection des caractéristiques du générateur et du récepteur", "le point où la caractéristique de la pile coupe l'axe des tensions", "le point de court-circuit de la pile", "l'origine du repère",
 "C'est le seul point qui vérifie à la fois les deux caractéristiques."),
(2, "La caractéristique d'une pile a pour équation U_PN = 4,52 − 1,3 × I. Sa f.é.m. vaut :", "4,52 V", "1,3 V", "5,82 V", "3,22 V",
 "Par identification avec U_PN = E − r × I : E = 4,52 V et r = 1,3 Ω."),
(3, "Une pile (E = 6 V ; r = 1 Ω) alimente un résistor de 11 Ω. La tension aux bornes du résistor vaut :", "5,5 V", "6 V", "0,5 V", "11 V",
 "I = 6 / 12 = 0,5 A et U = 11 × 0,5 = 5,5 V."),
(3, "Deux piles identiques (1,5 V ; 0,5 Ω) en série alimentent un résistor de 5 Ω. L'intensité vaut :", "0,5 A", "0,25 A", "0,3 A", "0,6 A",
 "ΣE = 3 V, ΣR = 0,5 + 0,5 + 5 = 6 Ω : I = 3 / 6 = 0,5 A."),
(3, "Pour une pile de caractéristique U = 6 − 2 I branchée sur un résistor de caractéristique U = 4 I, on résout :", "6 − 2 I = 4 I", "6 + 2 I = 4 I", "6 − 2 I = 0", "4 I = 0",
 "Au point de fonctionnement les deux tensions sont égales : 6 − 2 I = 4 I, soit I = 1 A."),
(4, "Une pile de f.é.m. 9 V débite 0,5 A dans un résistor de 16 Ω. Sa résistance interne vaut :", "2 Ω", "18 Ω", "1 Ω", "4,5 Ω",
 "R + r = E / I = 9 / 0,5 = 18 Ω, donc r = 18 − 16 = 2 Ω."),
(4, "Si l'on remplace le résistor d'un circuit pile-résistor par un résistor de plus grande résistance, l'intensité :", "diminue", "augmente", "ne change pas", "devient égale à I_cc",
 "I = E / (R + r) diminue quand R augmente."),
]),

dict(
nom="Puissance et énergie électriques. Effet Joule",
fiche="""## Puissance électrique
• Un appareil soumis à une tension U et traversé par un courant I reçoit la puissance P = U × I.
• P en watts (W), U en volts (V), I en ampères (A). 1 kW = 1 000 W.
• La puissance nominale est inscrite sur l'appareil (ex. : lampe « 220 V – 100 W »).

## Énergie électrique
• W = P × t = U × I × t.
• En joules (J) si P est en W et t en secondes ; en kilowattheures (kWh) si P est en kW et t en heures.
• 1 kWh = 1 000 W × 3 600 s = 3 600 000 J = 3,6 × 10⁶ J.
• Le compteur électrique mesure l'énergie consommée en kWh ; la facture = nombre de kWh × prix du kWh.

## Effet Joule
• Un conducteur traversé par un courant s'échauffe : c'est l'effet Joule.
• Pour un résistor : P = R × I² = U² / R et l'énergie dissipée en chaleur vaut Q = R × I² × t.
• Applications : fer à repasser, chauffe-eau, bouilloire, fusible. Inconvénients : pertes dans les lignes, échauffement des appareils.

## Méthode
1. Relever P et U sur l'appareil.
2. Calculer I = P / U, puis R = U² / P si l'appareil est un résistor.
3. Pour l'énergie, choisir des unités cohérentes (W et s, ou kW et h).

## Exemples résolus
• Lampe 220 V – 100 W : I = 100 / 220 ≈ 0,45 A ; R = 220² / 100 = 484 Ω.
• Lampe 220 V – 40 W : R = 48 400 / 40 = 1 210 Ω.
• Fer à repasser de 1 000 W utilisé 2 h : W = 1 kW × 2 h = 2 kWh. À 80 F CFA le kWh, cela coûte 160 F CFA.
• R = 10 Ω, I = 2 A pendant 1 min : Q = 10 × 4 × 60 = 2 400 J.

## Pièges à éviter
• L'effet Joule fait intervenir I au carré : doubler I quadruple la chaleur produite.
• Ne pas mélanger W et kW, secondes et heures dans un même calcul.""",
questions=[
(1, "La puissance électrique reçue par un appareil s'écrit :", "P = U × I", "P = U / I", "P = U + I", "P = I / U",
 "La puissance est le produit de la tension par l'intensité."),
(1, "Le dégagement de chaleur dans un conducteur parcouru par un courant s'appelle :", "l'effet Joule", "l'effet Ohm", "l'induction", "la polarisation",
 "Tout conducteur traversé par un courant s'échauffe : effet Joule."),
(1, "Le compteur électrique d'une maison mesure l'énergie consommée en :", "kilowattheures (kWh)", "kilowatts (kW)", "volts (V)", "ampères (A)",
 "La facture d'électricité est calculée à partir des kWh consommés."),
(2, "Une lampe porte l'indication « 220 V – 100 W ». L'intensité du courant qui la traverse en fonctionnement normal est environ :", "0,45 A", "2,2 A", "22 000 A", "120 A",
 "I = P / U = 100 / 220 ≈ 0,45 A."),
(2, "1 kWh correspond à :", "3 600 000 J", "1 000 J", "3 600 J", "60 000 J",
 "1 kWh = 1 000 W × 3 600 s = 3,6 × 10⁶ J."),
(2, "Un fer à repasser de 1 000 W fonctionne pendant 2 h. L'énergie consommée vaut :", "2 kWh", "2 000 kWh", "0,5 kWh", "1 002 kWh",
 "W = P × t = 1 kW × 2 h = 2 kWh."),
(2, "La résistance d'une lampe « 220 V – 100 W » vaut :", "484 Ω", "2,2 Ω", "22 000 Ω", "0,45 Ω",
 "R = U² / P = 48 400 / 100 = 484 Ω."),
(3, "Un résistor de 10 Ω est traversé par un courant de 2 A pendant 60 s. La chaleur dégagée vaut :", "2 400 J", "1 200 J", "40 J", "120 J",
 "Q = R × I² × t = 10 × 4 × 60 = 2 400 J."),
(3, "Un ventilateur de 50 W fonctionne 10 h par jour pendant 30 jours. Si le kWh coûte 80 F CFA, la dépense est :", "1 200 F CFA", "120 F CFA", "12 000 F CFA", "40 000 F CFA",
 "W = 0,05 kW × 300 h = 15 kWh ; 15 × 80 = 1 200 F CFA."),
(3, "Si l'intensité du courant dans un résistor double, la puissance dissipée par effet Joule :", "est multipliée par 4", "double", "reste la même", "est divisée par 2",
 "P = R × I² : avec 2I, on obtient R × 4I²."),
(4, "Un lave-linge de 2 700 W fonctionne sous 220 V. L'intensité du courant qu'il absorbe est environ :", "12,3 A", "0,08 A", "594 A", "2,7 A",
 "I = P / U = 2 700 / 220 ≈ 12,3 A."),
(4, "Sous la même tension de 220 V, une lampe de 40 W a une résistance :", "plus grande que celle d'une lampe de 100 W", "plus petite que celle d'une lampe de 100 W", "égale à celle d'une lampe de 100 W", "nulle",
 "R = U² / P : 1 210 Ω pour 40 W contre 484 Ω pour 100 W."),
]),

dict(
nom="La tension alternative sinusoïdale",
fiche="""## Production
• Un alternateur produit une tension alternative : un aimant tourne devant une bobine (ou l'inverse).
• Une tension alternative change périodiquement de valeur et de signe.
• Le courant du secteur fourni par le réseau électrique ivoirien est alternatif sinusoïdal : 220 V, 50 Hz.

## Grandeurs caractéristiques
• Période T (en s) : durée d'un motif complet.
• Fréquence f (en hertz, Hz) : nombre de motifs par seconde, f = 1 / T.
• Tension maximale U_max : plus grande valeur de la tension.
• Tension crête à crête : U_cc = 2 × U_max.
• Tension efficace : U_eff = U_max / √2 ≈ U_max / 1,41. C'est elle que mesure un voltmètre en position alternative (AC).

## Lecture d'un oscillogramme
• Sensibilité verticale (V/div) : U_max = nombre de divisions verticales × sensibilité.
• Balayage horizontal (ms/div) : T = nombre de divisions d'une période × balayage.
[[schema:pc1a-oscillogramme|Oscillogramme d'une tension sinusoïdale]]

## Exemple résolu (oscillogramme ci-dessus)
• Le sommet est à 3 divisions de l'axe : U_max = 3 × 2 = 6 V ; U_eff = 6 / 1,41 ≈ 4,2 V.
• Une période occupe 4 divisions : T = 4 × 5 = 20 ms = 0,02 s ; f = 1 / 0,02 = 50 Hz.

## Autres exemples
• Secteur : U_eff = 220 V, donc U_max = 220 × 1,41 ≈ 311 V ; T = 1 / 50 = 0,02 s.
• U_eff = 2 V : U_max = 2 × 1,41 ≈ 2,83 V.
• f = 2 kHz = 2 000 Hz : T = 1 / 2 000 = 0,000 5 s = 0,5 ms.

## Pièges à éviter
• Le « 220 V » du secteur est une valeur efficace, pas la valeur maximale.
• Convertir les ms en s avant de calculer f.
• U_max se mesure depuis l'axe central, pas d'un sommet à l'autre (c'est U_cc).""",
questions=[
(1, "Une tension alternative :", "change périodiquement de signe", "garde toujours le même signe", "est toujours nulle", "est produite par une pile",
 "Elle prend alternativement des valeurs positives et négatives."),
(1, "La fréquence f et la période T sont liées par :", "f = 1 / T", "f = T", "f = 2 × T", "f = T / 2",
 "La fréquence est l'inverse de la période."),
(1, "L'appareil qui produit une tension alternative dans une centrale électrique est :", "l'alternateur", "la pile", "l'accumulateur", "le résistor",
 "L'alternateur transforme un mouvement de rotation en tension alternative."),
(2, "La tension du secteur en Côte d'Ivoire a pour fréquence :", "50 Hz", "220 Hz", "60 Hz", "1 Hz",
 "Le réseau fournit une tension de 220 V et de fréquence 50 Hz."),
(2, "La tension efficace est liée à la tension maximale par :", "U_eff = U_max / √2", "U_eff = U_max × √2", "U_eff = 2 × U_max", "U_eff = U_max / 2",
 "Pour une tension sinusoïdale, U_eff = U_max / √2."),
(2, "D'après cet oscillogramme, la période de la tension vaut :", "20 ms", "5 ms", "4 ms", "10 ms",
 "Une période occupe 4 divisions à 5 ms/div : T = 20 ms.", "pc1a-oscillogramme"),
(3, "D'après cet oscillogramme, la tension maximale vaut :", "6 V", "3 V", "12 V", "2 V",
 "Le sommet est à 3 divisions de l'axe central, à 2 V/div : U_max = 6 V.", "pc1a-oscillogramme"),
(3, "Une tension sinusoïdale a pour période T = 0,02 s. Sa fréquence vaut :", "50 Hz", "0,02 Hz", "20 Hz", "500 Hz",
 "f = 1 / T = 1 / 0,02 = 50 Hz."),
(3, "La tension maximale du secteur (220 V efficaces) vaut environ :", "311 V", "156 V", "220 V", "440 V",
 "U_max = U_eff × √2 = 220 × 1,41 ≈ 311 V."),
(3, "Une tension sinusoïdale a une tension maximale de 10 V. Sa tension crête à crête vaut :", "20 V", "10 V", "7,1 V", "5 V",
 "U_cc = 2 × U_max = 20 V."),
(4, "Une tension a une fréquence de 2 kHz. Sa période vaut :", "0,5 ms", "2 ms", "500 ms", "0,2 ms",
 "T = 1 / 2 000 = 0,000 5 s = 0,5 ms."),
(4, "Un voltmètre en position alternative affiche 2 V. La tension maximale est environ :", "2,83 V", "1,41 V", "4 V", "2 V",
 "Le voltmètre indique la valeur efficace : U_max = 2 × 1,41 ≈ 2,83 V."),
]),

dict(
nom="Travail et puissance d'une force constante",
fiche="""## Travail d'une force constante
• Une force travaille quand son point d'application se déplace.
• Pour une force constante F dont le point d'application va de A à B : W(F) = F × AB × cos α, où α est l'angle entre la force et le déplacement.
• W en joules (J), F en newtons (N), AB en mètres (m).
[[schema:pc1a-plan-incline|Travail d'une force sur un plan incliné]]

## Signe du travail
• 0 ≤ α < 90° : W > 0, travail moteur (la force aide le mouvement).
• α = 90° : W = 0, la force ne travaille pas (ex. : réaction d'un sol horizontal, poids lors d'un déplacement horizontal).
• 90° < α ≤ 180° : W < 0, travail résistant (ex. : frottements).
• Cas particulier α = 0 : W = F × AB.

## Travail du poids
• Il ne dépend que de la différence d'altitude h entre le départ et l'arrivée, pas du chemin suivi.
• Le solide descend de h : W(P) = + m × g × h. Le solide monte de h : W(P) = − m × g × h.
• On prend g = 10 N/kg.

## Puissance moyenne
• P = W / Δt, en watts (W), avec W en J et Δt en s.
• Pour une force parallèle au déplacement à vitesse constante v : P = F × v.

## Exemples résolus
• Un cheval tire avec 1 500 N sur 1 km, force parallèle au chemin : W = 1 500 × 1 000 = 1 500 000 J = 1,5 MJ.
• F = 100 N, AB = 10 m, α = 60° (cos 60° = 0,5) : W = 100 × 10 × 0,5 = 500 J.
• Une grue soulève 1 200 kg de 15 m en 20 s : W = 1 200 × 10 × 15 = 180 000 J ; P = 180 000 / 20 = 9 000 W.
• Une bille de 0,5 kg tombe de 20 m en 2 s : W(P) = 0,5 × 10 × 20 = 100 J ; P = 50 W.

## Pièges à éviter
• Masse en kg et distance en m avant tout calcul.
• Le poids d'un objet qui monte effectue un travail négatif.""",
questions=[
(1, "L'unité du travail d'une force est :", "le joule (J)", "le watt (W)", "le newton (N)", "le kilogramme (kg)",
 "Le travail est une énergie : il s'exprime en joules."),
(1, "Le travail d'une force constante sur un déplacement AB s'écrit :", "W = F × AB × cos α", "W = F × AB × sin α", "W = F / AB", "W = F + AB",
 "α est l'angle entre la force et le déplacement."),
(1, "La puissance moyenne d'une force est :", "le travail divisé par la durée", "le travail multiplié par la durée", "la force divisée par la distance", "la masse multipliée par g",
 "P = W / Δt, en watts."),
(2, "Une force perpendiculaire au déplacement effectue un travail :", "nul", "moteur", "résistant", "maximal",
 "cos 90° = 0, donc W = 0."),
(2, "Les forces de frottement qui s'opposent au mouvement effectuent un travail :", "résistant (négatif)", "moteur (positif)", "toujours nul", "égal au travail du poids",
 "Elles sont opposées au déplacement : α = 180° et W < 0."),
(2, "Un cheval tire une charrette avec une force de 1 500 N parallèle au chemin, sur 1 km. Le travail de cette force vaut :", "1 500 000 J", "1 500 J", "1 501 J", "15 000 J",
 "W = F × AB = 1 500 × 1 000 = 1,5 × 10⁶ J."),
(3, "Une force de 100 N fait un angle de 60° avec un déplacement de 10 m. Son travail vaut (cos 60° = 0,5) :", "500 J", "1 000 J", "866 J", "50 J",
 "W = 100 × 10 × 0,5 = 500 J."),
(3, "Sur ce schéma, le solide monte de A à B. Le travail de son poids P est :", "négatif et égal à − m × g × h", "positif et égal à + m × g × h", "nul car le chemin est incliné", "égal à F × AB",
 "Le solide s'élève de h : le poids est résistant, W(P) = − m × g × h.", "pc1a-plan-incline"),
(3, "Un objet de 2 kg descend de 5 m. Le travail de son poids vaut :", "100 J", "− 100 J", "10 J", "20 J",
 "W(P) = + m × g × h = 2 × 10 × 5 = 100 J (l'objet descend)."),
(4, "Une grue soulève une charge de 1 200 kg de 15 m en 20 s. Sa puissance moyenne vaut :", "9 000 W", "180 000 W", "900 W", "600 W",
 "W = 1 200 × 10 × 15 = 180 000 J ; P = 180 000 / 20 = 9 000 W."),
(4, "Une bille de 0,5 kg tombe de 20 m en 2 s. La puissance moyenne de son poids vaut :", "50 W", "100 W", "200 W", "5 W",
 "W = 0,5 × 10 × 20 = 100 J ; P = 100 / 2 = 50 W."),
]),

dict(
nom="L'énergie cinétique",
fiche="""## Définition
• L'énergie cinétique est l'énergie que possède un corps du fait de sa vitesse.
• Pour un solide en translation : Ec = ½ × m × v².
• Ec en joules (J), m en kilogrammes (kg), v en mètres par seconde (m/s).
• Un corps immobile a une énergie cinétique nulle.

## Conversion des vitesses
• 1 m/s = 3,6 km/h ; pour passer des km/h aux m/s, on divise par 3,6.
• 36 km/h = 10 m/s ; 72 km/h = 20 m/s ; 90 km/h = 25 m/s ; 108 km/h = 30 m/s.

## Propriétés
• Ec est proportionnelle à la masse : masse double → Ec double.
• Ec est proportionnelle au carré de la vitesse : vitesse double → Ec multipliée par 4.
• Calcul de la vitesse : v = √(2 × Ec / m).

## Théorème de l'énergie cinétique
• La variation d'énergie cinétique d'un solide entre deux instants est égale à la somme des travaux des forces extérieures : Ec(B) − Ec(A) = ΣW.
• Si le travail total est positif, le solide accélère ; s'il est négatif, il ralentit.

## Exemples résolus
• Un élève de 50 kg court à 10 m/s : Ec = ½ × 50 × 100 = 2 500 J.
• Une voiture de 1 000 kg roule à 90 km/h = 25 m/s : Ec = ½ × 1 000 × 625 = 312 500 J.
• Freinage : une voiture de 1 500 kg roule à 72 km/h (20 m/s), Ec = 300 000 J. Une force de freinage de 6 000 N l'arrête : 0 − 300 000 = − 6 000 × d, donc d = 50 m.
• Chute libre de 5 m sans vitesse initiale : ½ × m × v² = m × g × h, v = √(2 × 10 × 5) = 10 m/s.

## Pièges à éviter
• Toujours convertir la vitesse en m/s et la masse en kg (1 t = 1 000 kg, 1 g = 0,001 kg).
• Ne pas oublier le carré sur la vitesse ni le facteur ½.
• Pour un freinage, la variation d'Ec est négative.""",
questions=[
(1, "L'énergie cinétique d'un solide en translation s'écrit :", "Ec = ½ × m × v²", "Ec = m × g × h", "Ec = m × v", "Ec = ½ × m × v",
 "L'énergie cinétique dépend de la masse et du carré de la vitesse."),
(1, "Un corps immobile possède une énergie cinétique :", "nulle", "maximale", "négative", "égale à son poids",
 "v = 0 donne Ec = 0."),
(1, "Une vitesse de 72 km/h correspond à :", "20 m/s", "72 m/s", "259 m/s", "2 m/s",
 "72 / 3,6 = 20 m/s."),
(2, "Un élève de 50 kg court à 10 m/s. Son énergie cinétique vaut :", "2 500 J", "500 J", "250 J", "5 000 J",
 "Ec = ½ × 50 × 10² = 2 500 J."),
(2, "Si la vitesse d'un véhicule double, son énergie cinétique :", "est multipliée par 4", "double", "est divisée par 2", "ne change pas",
 "Ec est proportionnelle à v² : (2v)² = 4v²."),
(2, "D'après le théorème de l'énergie cinétique, la variation d'énergie cinétique est égale :", "à la somme des travaux des forces extérieures", "au poids du solide", "à la puissance du moteur", "à la masse multipliée par la vitesse",
 "Ec(B) − Ec(A) = ΣW(forces extérieures)."),
(3, "Une voiture de 1 000 kg roule à 90 km/h. Son énergie cinétique vaut :", "312 500 J", "45 000 J", "4 050 000 J", "625 000 J",
 "v = 25 m/s ; Ec = ½ × 1 000 × 625 = 312 500 J."),
(3, "Un ballon de 0,4 kg a une énergie cinétique de 20 J. Sa vitesse vaut :", "10 m/s", "50 m/s", "100 m/s", "8 m/s",
 "v = √(2 × 20 / 0,4) = √100 = 10 m/s."),
(3, "Une pierre tombe en chute libre de 5 m sans vitesse initiale. Elle arrive au sol à la vitesse de :", "10 m/s", "50 m/s", "100 m/s", "5 m/s",
 "½ m v² = m g h donne v = √(2 × 10 × 5) = 10 m/s."),
(4, "Une voiture de 1 500 kg roulant à 20 m/s s'arrête sous l'effet d'une force de freinage constante de 6 000 N. La distance de freinage vaut :", "50 m", "5 m", "100 m", "25 m",
 "ΔEc = − 300 000 J = − 6 000 × d, donc d = 50 m."),
(4, "Lors d'un freinage, le travail total des forces extérieures est :", "négatif, car l'énergie cinétique diminue", "positif, car la voiture avance", "nul, car la voiture s'arrête", "égal à l'énergie cinétique initiale",
 "ΔEc = Ec(finale) − Ec(initiale) < 0, donc ΣW < 0."),
]),

dict(
nom="L'énergie potentielle",
fiche="""## Énergie potentielle de pesanteur
• Un corps situé en hauteur possède de l'énergie du fait de sa position : il peut la restituer en tombant.
• Epp = m × g × h, avec m en kg, g = 10 N/kg, h en m (altitude par rapport au niveau de référence), Epp en J.
• Le niveau de référence (h = 0, Epp = 0) est choisi librement (souvent le sol).
• Un corps situé sous le niveau de référence a une énergie potentielle négative.

## Variation de l'énergie potentielle
• ΔEpp = m × g × (h_final − h_initial) : elle ne dépend pas du niveau de référence choisi.
• Elle est liée au travail du poids : ΔEpp = − W(P). Quand un corps monte, Epp augmente et le travail du poids est négatif.

## Méthode
1. Choisir le niveau de référence.
2. Mesurer l'altitude h du corps par rapport à ce niveau, en mètres.
3. Appliquer Epp = m × g × h (masse en kg).

## Exemples résolus
• Une pierre de 70 g à 20 m du sol : Epp = 0,07 × 10 × 20 = 14 J.
• Un sac de riz de 50 kg monté du sol sur un camion de 1,2 m : ΔEpp = 50 × 10 × 1,2 = 600 J.
• Une pompe élève 100 L d'eau (100 kg) à 6 m : ΔEpp = 100 × 10 × 6 = 6 000 J.

## Pièges à éviter
• Convertir les g en kg et les cm en m.
• La valeur de Epp dépend du niveau de référence, mais pas sa variation.""",
questions=[
(1, "L'énergie potentielle de pesanteur s'écrit :", "Epp = m × g × h", "Epp = ½ × m × v²", "Epp = ½ × k × x²", "Epp = m / (g × h)",
 "Elle dépend de la masse, de g et de l'altitude."),
(1, "L'énergie potentielle de pesanteur d'un corps situé au niveau de référence est :", "nulle", "maximale", "égale à son énergie cinétique", "égale à 10 J",
 "Au niveau de référence, h = 0 donc Epp = 0."),
(1, "L'énergie potentielle de pesanteur s'exprime en :", "joules (J)", "watts (W)", "newtons (N)", "mètres (m)",
 "Comme toute énergie, Epp s'exprime en joules."),
(2, "Une pierre de 70 g est à 20 m au-dessus du sol (référence). Son énergie potentielle vaut :", "14 J", "14 000 J", "1 400 J", "1,4 J",
 "Epp = 0,07 × 10 × 20 = 14 J."),
(2, "Quand un corps monte, son énergie potentielle de pesanteur :", "augmente", "diminue", "reste constante", "devient négative",
 "Epp augmente avec l'altitude."),
(2, "La variation d'énergie potentielle de pesanteur d'un corps :", "ne dépend pas du niveau de référence choisi", "dépend du niveau de référence choisi", "est toujours nulle", "dépend de la vitesse du corps",
 "ΔEpp = m × g × (h2 − h1) : la différence d'altitude ne change pas avec la référence."),
(3, "Un sac de riz de 50 kg est monté du sol sur un camion haut de 1,2 m. Son énergie potentielle augmente de :", "600 J", "60 J", "6 000 J", "51,2 J",
 "ΔEpp = 50 × 10 × 1,2 = 600 J."),
(3, "Une mangue de 200 g est accrochée à 4 m au-dessus du sol (référence). Son énergie potentielle de pesanteur vaut :", "8 J", "8 000 J", "800 J", "0,8 J",
 "Epp = 0,2 × 10 × 4 = 8 J (masse convertie en kg)."),
(3, "Un objet situé 3 m sous le niveau de référence a une énergie potentielle de pesanteur :", "négative", "positive", "nulle", "infinie",
 "h = − 3 m, donc Epp = m × g × h < 0."),
(4, "Une pompe élève 100 L d'eau (1 L d'eau a une masse de 1 kg) à 6 m de hauteur. L'énergie potentielle de l'eau augmente de :", "6 000 J", "600 J", "60 000 J", "1 060 J",
 "m = 100 kg ; ΔEpp = 100 × 10 × 6 = 6 000 J."),
(4, "Un corps de 2 kg monte de 5 m. Le travail de son poids et la variation de son énergie potentielle valent :", "− 100 J et + 100 J", "+ 100 J et + 100 J", "− 100 J et − 100 J", "+ 100 J et − 100 J",
 "W(P) = − m g h = − 100 J et ΔEpp = − W(P) = + 100 J."),
]),

dict(
nom="L'énergie mécanique et sa conservation",
fiche="""## Définition
• L'énergie mécanique d'un système est la somme de son énergie cinétique et de son énergie potentielle : Em = Ec + Ep.
• Elle s'exprime en joules (J).

## Conservation de l'énergie mécanique
• En l'absence de frottements, l'énergie mécanique se conserve : Em(A) = Em(B).
• L'énergie cinétique et l'énergie potentielle se transforment l'une en l'autre.
• Lors d'une chute, Ep diminue et Ec augmente ; lors d'une montée, c'est l'inverse.
[[schema:pc1a-echanges-energie|Échanges entre énergie potentielle et énergie cinétique]]

## Avec frottements
• L'énergie mécanique diminue : une partie se transforme en chaleur.
• La perte d'énergie mécanique est égale au travail (négatif) des forces de frottement : ΔEm = W(frottements).

## Formules utiles (sans frottements, g = 10 N/kg)
• Vitesse au sol après une chute de hauteur h sans vitesse initiale : v = √(2 × g × h).
• Hauteur maximale atteinte par un objet lancé verticalement à la vitesse v : h = v² / (2 × g).

## Exemples résolus
• Une balle lâchée de 20 m : v = √(2 × 10 × 20) = √400 = 20 m/s au sol.
• Une balle lancée verticalement à 10 m/s : h max = 100 / 20 = 5 m.
• Un rocher de 200 kg tombe d'une falaise de 200 m : Em = Ep = 200 × 10 × 200 = 400 000 J ; au sol, Ec = 400 000 J.
• Un objet de 1 kg lâché de 10 m arrive au sol à 12 m/s : Ec = 72 J alors que Em initiale = 100 J. Les frottements ont dissipé 28 J.
• Une balle de 2,2 g tirée verticalement à 500 m/s : Ec = ½ × 0,0022 × 250 000 = 275 J ; sans air, elle monterait à environ 12 500 m, mais l'air la freine beaucoup.

## Pièges à éviter
• La masse n'intervient pas dans la vitesse d'une chute libre sans frottements.
• Préciser le niveau de référence avant d'écrire Ep.
• Conservation seulement sans frottements.""",
questions=[
(1, "L'énergie mécanique d'un système est égale à :", "Ec + Ep", "Ec − Ep", "Ec × Ep", "Ep / Ec",
 "Em est la somme des énergies cinétique et potentielle."),
(1, "En l'absence de frottements, l'énergie mécanique d'un solide :", "se conserve", "augmente toujours", "diminue toujours", "est toujours nulle",
 "Sans frottements, Em reste constante."),
(2, "Lors de la chute libre d'une mangue, son énergie potentielle :", "se transforme en énergie cinétique", "augmente", "se transforme en énergie électrique", "reste constante",
 "Ep diminue et Ec augmente d'autant."),
(2, "D'après ce diagramme, à mi-hauteur d'une chute sans frottements :", "Ec et Ep sont égales", "Ec est nulle", "Ep est nulle", "Em a diminué de moitié",
 "À mi-hauteur, la moitié de l'énergie potentielle s'est transformée en énergie cinétique.", "pc1a-echanges-energie"),
(2, "En présence de frottements, l'énergie mécanique :", "diminue", "augmente", "se conserve", "devient infinie",
 "Une partie de l'énergie mécanique est transformée en chaleur."),
(3, "Une balle lâchée sans vitesse de 20 m de haut (sans frottements) arrive au sol à :", "20 m/s", "400 m/s", "200 m/s", "10 m/s",
 "v = √(2 × 10 × 20) = √400 = 20 m/s."),
(3, "Une balle est lancée verticalement vers le haut à 10 m/s (sans frottements). Elle monte de :", "5 m", "10 m", "50 m", "1 m",
 "h = v² / (2g) = 100 / 20 = 5 m."),
(3, "Un rocher de 200 kg tombe d'une falaise de 200 m (sans frottements). Son énergie cinétique au sol vaut :", "400 000 J", "40 000 J", "4 000 J", "200 000 J",
 "Ec(sol) = Ep(départ) = 200 × 10 × 200 = 400 000 J."),
(3, "Sans frottements, une bille de 10 g et une boule de 1 kg lâchées de la même hauteur arrivent au sol :", "avec la même vitesse", "la bille plus vite", "la boule plus vite", "avec la même énergie cinétique",
 "v = √(2gh) ne dépend pas de la masse (mais Ec en dépend)."),
(4, "Un objet de 1 kg lâché de 10 m arrive au sol à 12 m/s. L'énergie perdue à cause des frottements vaut :", "28 J", "72 J", "100 J", "12 J",
 "Em initiale = 1 × 10 × 10 = 100 J ; Ec finale = ½ × 1 × 144 = 72 J ; perte = 28 J."),
(4, "Une balle de 2,2 g est tirée à 500 m/s. Son énergie cinétique au départ vaut :", "275 J", "550 J", "275 000 J", "1,1 J",
 "Ec = ½ × 0,0022 × 500² = 0,0011 × 250 000 = 275 J."),
]),

dict(
nom="Les alcanes : formule, nomenclature et isomérie",
fiche="""## Définition
• Les alcanes sont des hydrocarbures saturés : ils ne contiennent que des atomes de carbone et d'hydrogène liés par des liaisons simples.
• Formule générale : CnH2n+2 (chaîne ouverte). Cycloalcanes (chaîne fermée) : CnH2n.

## Géométrie
• Chaque carbone est tétravalent et lié à 4 atomes disposés en tétraèdre : angles d'environ 109°.
• Longueurs de liaison : C–H = 0,109 nm ; C–C = 0,154 nm.
• Méthane CH₄ : molécule tétraédrique.

## Nomenclature des alcanes linéaires
• n = 1 méthane CH₄ ; n = 2 éthane C₂H₆ ; n = 3 propane C₃H₈ ; n = 4 butane C₄H₁₀.
• Puis pentane (5), hexane (6), heptane (7), octane (8), nonane (9), décane (10).
• Groupes alkyles : méthyle –CH₃, éthyle –C₂H₅.

## Nommer un alcane ramifié
1. Chercher la chaîne carbonée la plus longue : elle donne le nom de base.
2. Numéroter cette chaîne pour donner aux ramifications les plus petits numéros.
3. Écrire numéro + nom du groupe (sans le « e » final), puis le nom de la chaîne. Préfixes di-, tri- si un groupe se répète.
Exemple : CH₃–CH(CH₃)–CH₂–CH₃ → 2-méthylbutane.

## Isomérie
• Des isomères ont la même formule brute mais des formules développées différentes.
• C₄H₁₀ a 2 isomères (butane et méthylpropane) ; C₅H₁₂ en a 3.
[[schema:pc1a-isomeres-c5h12|Les trois isomères de formule C₅H₁₂]]

## Combustion
• Combustion complète : alcane + dioxygène → dioxyde de carbone + eau.
• CH₄ + 2 O₂ → CO₂ + 2 H₂O ; 2 C₄H₁₀ + 13 O₂ → 8 CO₂ + 10 H₂O (gaz butane des cuisines).
• Combustion incomplète (manque d'air) : formation de monoxyde de carbone CO, gaz très toxique, et de carbone (suie).

## Pièges à éviter
• La chaîne la plus longue n'est pas toujours écrite en ligne droite.
• Un groupe méthyle en bout de chaîne fait partie de la chaîne principale : « 1-méthylbutane » n'existe pas, c'est le pentane.""",
questions=[
(1, "La formule générale des alcanes est :", "CnH2n+2", "CnH2n", "CnH2n−2", "CnHn",
 "Les alcanes à chaîne ouverte ont pour formule CnH2n+2."),
(1, "L'alcane qui possède 3 atomes de carbone s'appelle :", "le propane", "le butane", "l'éthane", "le pentane",
 "Méthane (1), éthane (2), propane (3), butane (4)."),
(1, "Dans un alcane, les atomes de carbone sont liés par des liaisons :", "simples", "doubles", "triples", "ioniques",
 "Les alcanes sont saturés : uniquement des liaisons simples."),
(2, "La formule brute du butane est :", "C₄H₁₀", "C₄H₈", "C₄H₁₂", "C₃H₈",
 "n = 4 : C₄H(2 × 4 + 2) = C₄H₁₀."),
(2, "Dans la molécule de méthane, les angles entre les liaisons C–H valent environ :", "109°", "90°", "120°", "180°",
 "Les 4 liaisons du carbone sont dirigées vers les sommets d'un tétraèdre."),
(2, "Deux isomères ont :", "la même formule brute et des formules développées différentes", "la même formule développée et des formules brutes différentes", "le même nom", "des masses molaires différentes",
 "C'est la définition de l'isomérie."),
(2, "La combustion complète d'un alcane produit :", "du dioxyde de carbone et de l'eau", "du monoxyde de carbone et de l'eau", "du dihydrogène et du carbone", "de l'éthylène et de l'eau",
 "Avec suffisamment de dioxygène, tout le carbone devient CO₂ et l'hydrogène devient H₂O."),
(1, "D'après ce schéma, combien d'isomères la formule C₅H₁₂ possède-t-elle ?", "3", "2", "4", "5",
 "Pentane, 2-méthylbutane et 2,2-diméthylpropane.", "pc1a-isomeres-c5h12"),
(3, "Le nom de l'alcane CH₃–CH(CH₃)–CH₂–CH₃ est :", "2-méthylbutane", "3-méthylbutane", "pentane", "2-éthylpropane",
 "Chaîne la plus longue de 4 carbones, groupe méthyle porté par le carbone 2."),
(3, "Dans une cuisine mal aérée, la combustion incomplète du butane est dangereuse car elle produit :", "du monoxyde de carbone, gaz toxique", "du dioxygène", "de la vapeur d'eau uniquement", "du dihydrogène",
 "Le monoxyde de carbone CO est inodore et mortel à forte dose."),
(4, "Quels coefficients équilibrent la combustion complète du butane : … C₄H₁₀ + … O₂ → … CO₂ + … H₂O ?", "2 ; 13 ; 8 ; 10", "1 ; 13 ; 4 ; 5", "2 ; 9 ; 8 ; 10", "1 ; 6 ; 4 ; 5",
 "2 C₄H₁₀ + 13 O₂ → 8 CO₂ + 10 H₂O : 8 C, 20 H et 26 O de chaque côté."),
(4, "Un alcane a pour masse molaire 44 g/mol (C = 12 g/mol ; H = 1 g/mol). C'est :", "le propane C₃H₈", "le butane C₄H₁₀", "l'éthane C₂H₆", "le méthane CH₄",
 "14n + 2 = 44 donne n = 3 : C₃H₈ (3 × 12 + 8 = 44)."),
]),

dict(
nom="Les alcènes : cas de l'éthylène",
fiche="""## Définition
• Les alcènes sont des hydrocarbures insaturés : ils possèdent une double liaison C=C.
• Formule générale : CnH2n (avec n ≥ 2).
• Le plus simple est l'éthylène (nom officiel : éthène), C₂H₄, de formule développée CH₂=CH₂.
• Nom : on remplace la terminaison « -ane » de l'alcane par « -ène » (propène C₃H₆, butène C₄H₈).

## Géométrie de l'éthylène
• Les 6 atomes sont dans un même plan ; angles d'environ 120°.
• La double liaison C=C (0,134 nm) est plus courte que la liaison simple C–C (0,154 nm).
[[schema:pc1a-ethylene|La molécule d'éthylène, plane]]

## Combustion
• Complète : C₂H₄ + 3 O₂ → 2 CO₂ + 2 H₂O.
• Incomplète : formation en plus de monoxyde de carbone CO et/ou de carbone C.

## Réactions d'addition (la double liaison s'ouvre)
• Avec le dihydrogène (catalyseur Ni ou Pt) : CH₂=CH₂ + H₂ → CH₃–CH₃ (éthane).
• Avec le dichlore : CH₂=CH₂ + Cl₂ → CH₂Cl–CH₂Cl (1,2-dichloroéthane). Avec le dibrome : 1,2-dibromoéthane.
• Avec le chlorure d'hydrogène : CH₂=CH₂ + HCl → CH₃–CH₂Cl (chloroéthane).
• Avec l'eau (en milieu acide H₂SO₄) : CH₂=CH₂ + H₂O → CH₃–CH₂OH (éthanol).
• Test : l'eau de brome (orangée) est décolorée par un alcène, pas par un alcane.

## Polymérisation
• Des milliers de molécules d'un monomère s'additionnent pour former une macromolécule : le polymère.
• n CH₂=CH₂ → (–CH₂–CH₂–)n : le polyéthylène, utilisé pour les sachets plastiques, bidons et films d'emballage.
• Autres polymères : PVC (tuyaux), polystyrène, polypropylène.

## Pièges à éviter
• Une addition donne un seul produit : aucun atome n'est perdu.
• Il n'existe pas d'alcène avec n = 1 : un alcène a au moins 2 carbones (le plus simple est l'éthylène).
• Les plastiques jetés dans la nature se dégradent très lentement : il faut les collecter et les recycler.""",
questions=[
(1, "Les alcènes possèdent :", "une double liaison C=C", "uniquement des liaisons simples", "une triple liaison C≡C", "un atome d'oxygène",
 "La double liaison C=C caractérise les alcènes."),
(1, "La formule brute de l'éthylène est :", "C₂H₄", "C₂H₆", "C₂H₂", "CH₄",
 "Éthylène : CH₂=CH₂, soit C₂H₄."),
(1, "La formule générale des alcènes est :", "CnH2n", "CnH2n+2", "CnH2n−2", "CnH2n+1",
 "Un alcène possède deux atomes d'hydrogène de moins que l'alcane correspondant."),
(2, "D'après ce schéma, la molécule d'éthylène est :", "plane, avec des angles d'environ 120°", "tétraédrique, avec des angles de 109°", "linéaire, avec des angles de 180°", "pyramidale, avec des angles de 90°",
 "Les 6 atomes de l'éthylène sont dans un même plan.", "pc1a-ethylene"),
(2, "L'addition du dihydrogène sur l'éthylène (catalyseur nickel) donne :", "l'éthane", "l'éthanol", "le méthane", "le chloroéthane",
 "CH₂=CH₂ + H₂ → CH₃–CH₃."),
(2, "L'addition d'eau sur l'éthylène en milieu acide donne :", "l'éthanol", "l'éthane", "le 1,2-dichloroéthane", "le polyéthylène",
 "CH₂=CH₂ + H₂O → CH₃–CH₂OH."),
(2, "Le polymère obtenu par polymérisation de l'éthylène s'appelle :", "le polyéthylène", "le polystyrène", "le PVC", "l'éthanol",
 "n CH₂=CH₂ → (–CH₂–CH₂–)n : polyéthylène."),
(3, "L'addition du dichlore sur l'éthylène donne :", "le 1,2-dichloroéthane", "le chloroéthane", "le chlorure d'hydrogène", "le dichlorométhane",
 "Chaque atome de chlore se fixe sur un carbone de la double liaison : CH₂Cl–CH₂Cl."),
(3, "L'addition du chlorure d'hydrogène HCl sur l'éthylène donne :", "le chloroéthane CH₃–CH₂Cl", "le 1,2-dichloroéthane", "l'éthane et du dichlore", "le chlorométhane CH₃Cl",
 "H se fixe sur un carbone et Cl sur l'autre."),
(3, "Pour distinguer un alcène d'un alcane, on utilise :", "l'eau de brome, décolorée par l'alcène", "l'eau de chaux, troublée par l'alcène", "le papier pH", "la flamme d'une allumette",
 "Le dibrome s'additionne sur la double liaison : l'eau de brome orangée se décolore."),
(4, "Quels coefficients équilibrent la combustion complète de l'éthylène : C₂H₄ + … O₂ → … CO₂ + … H₂O ?", "3 ; 2 ; 2", "2 ; 2 ; 2", "3 ; 2 ; 1", "4 ; 2 ; 2",
 "C₂H₄ + 3 O₂ → 2 CO₂ + 2 H₂O : 6 atomes O de chaque côté."),
(4, "La formule brute du propène est :", "C₃H₆", "C₃H₈", "C₃H₄", "C₂H₄",
 "Alcène à 3 carbones : CnH2n avec n = 3, soit C₃H₆."),
]),

dict(
nom="Le pétrole et le gaz naturel",
fiche="""## Origine
• Le pétrole et le gaz naturel proviennent de la lente transformation de restes d'êtres vivants (surtout du plancton) enfouis dans les sédiments, pendant des millions d'années.
• Ce sont des ressources fossiles, non renouvelables à l'échelle humaine.
• On les trouve dans des roches poreuses (roches-réservoirs), sur terre ou en mer (gisements offshore).

## Composition
• Le pétrole brut est un mélange de très nombreux hydrocarbures, surtout des alcanes, du plus léger au plus lourd.
• Le gaz naturel est composé surtout de méthane (70 à 95 % en volume), avec un peu d'éthane, de propane et de butane.
• Ils contiennent aussi des impuretés : dérivés soufrés (H₂S), dioxyde de carbone, eau.

## Production et réserves
• Le Moyen-Orient détient les plus grandes réserves de pétrole du monde.
• La Côte d'Ivoire produit du pétrole et du gaz naturel au large de ses côtes et raffine le pétrole à Abidjan (Vridi).
• Le gaz naturel ivoirien alimente surtout les centrales thermiques qui produisent de l'électricité.

## Transport et stockage
• Pétrole : oléoducs (pipe-lines) et navires pétroliers ; stockage dans de grandes cuves.
• Gaz naturel : gazoducs et navires méthaniers (gaz liquéfié à très basse température) ; stockage dans des réservoirs, souvent sphériques.
• Le butane et le propane sont vendus liquéfiés sous pression en bouteilles (gaz de cuisine).

## Exemple résolu : combustion de l'octane
• Équation : 2 C₈H₁₈ + 25 O₂ → 16 CO₂ + 18 H₂O.
• Un réservoir de 50 L d'essence assimilée à de l'octane (700 kg/m³, soit 0,7 kg/L) contient 50 × 0,7 = 35 kg de carburant.
• Masse molaire de l'octane : 8 × 12 + 18 × 1 = 114 g/mol. Une mole d'octane brûlée libère 8 moles de CO₂.

## Enjeux
• La combustion des hydrocarbures rejette du CO₂, gaz à effet de serre responsable du réchauffement climatique.
• Les marées noires polluent les côtes et tuent la faune marine.

## Pièges à éviter
• Le pétrole n'est pas un corps pur mais un mélange.
• Le gaz de cuisine (butane) et le gaz naturel (méthane) sont différents.""",
questions=[
(1, "Le gaz naturel est composé principalement de :", "méthane", "butane", "dioxyde de carbone", "dihydrogène",
 "Le méthane représente 70 à 95 % du volume du gaz naturel."),
(1, "Le pétrole brut est :", "un mélange d'hydrocarbures", "un corps pur", "un alcool", "un métal liquide",
 "Il contient de très nombreux hydrocarbures, surtout des alcanes."),
(1, "Le pétrole et le gaz naturel sont des ressources :", "fossiles et non renouvelables", "renouvelables chaque année", "d'origine minérale volcanique", "inépuisables",
 "Ils se forment en des millions d'années : on les épuise bien plus vite."),
(2, "Les navires spécialisés dans le transport du gaz naturel liquéfié s'appellent :", "des méthaniers", "des pétroliers", "des chalutiers", "des minéraliers",
 "Le gaz naturel liquéfié (méthane) est transporté par des méthaniers."),
(2, "Les canalisations qui transportent le pétrole sur de longues distances s'appellent :", "des oléoducs (pipe-lines)", "des gazoducs", "des aqueducs", "des collecteurs d'égout",
 "Le pétrole circule dans les oléoducs, le gaz dans les gazoducs."),
(2, "La région du monde qui possède les plus grandes réserves de pétrole est :", "le Moyen-Orient", "l'Europe de l'Ouest", "l'Océanie", "l'Afrique australe",
 "Le Moyen-Orient détient les plus grandes réserves prouvées de pétrole."),
(2, "En Côte d'Ivoire, le gaz naturel sert surtout à :", "produire de l'électricité dans des centrales thermiques", "remplir les bouteilles de gaz de cuisine", "fabriquer du ciment", "alimenter les avions",
 "Le gaz naturel alimente les centrales thermiques ; les bouteilles de cuisine contiennent du butane."),
(3, "La combustion des hydrocarbures contribue au réchauffement climatique car elle rejette :", "du dioxyde de carbone", "du dioxygène", "du diazote", "de l'eau liquide uniquement",
 "Le CO₂ est un gaz à effet de serre."),
(3, "Un réservoir contient 50 L d'essence de masse volumique 0,7 kg/L. La masse d'essence vaut :", "35 kg", "71,4 kg", "50 kg", "3,5 kg",
 "m = 50 × 0,7 = 35 kg."),
(3, "La masse molaire de l'octane C₈H₁₈ vaut (C = 12 g/mol ; H = 1 g/mol) :", "114 g/mol", "26 g/mol", "96 g/mol", "112 g/mol",
 "8 × 12 + 18 × 1 = 96 + 18 = 114 g/mol."),
(4, "D'après l'équation 2 C₈H₁₈ + 25 O₂ → 16 CO₂ + 18 H₂O, la combustion de 2 mol d'octane produit :", "16 mol de CO₂", "8 mol de CO₂", "25 mol de CO₂", "2 mol de CO₂",
 "Les coefficients indiquent 16 mol de CO₂ pour 2 mol d'octane."),
(4, "Le gaz contenu dans les bouteilles utilisées pour la cuisine est surtout :", "du butane liquéfié sous pression", "du méthane gazeux", "du dioxyde de carbone", "du dihydrogène",
 "Le butane se liquéfie facilement sous pression, d'où son usage en bouteilles."),
]),

dict(
nom="Le traitement du pétrole : distillation, craquage et reformage",
fiche="""## La distillation fractionnée
• Le pétrole brut, chauffé vers 400 °C, est envoyé à la base d'une colonne de distillation.
• La température diminue du bas vers le haut de la colonne.
• Les constituants les plus légers (petites molécules, faibles températures d'ébullition) montent le plus haut ; les plus lourds restent en bas.
• On recueille ainsi des fractions (ou coupes) à différentes hauteurs.
[[schema:pc1a-distillation|Colonne de distillation fractionnée du pétrole]]

## Les principales fractions
• Gaz (C1 à C4) : méthane, éthane, propane, butane → gaz de cuisine.
• Essences (C5 à C10) → carburant des voitures à moteur essence.
• Kérosène (C10 à C14) → carburant des avions, pétrole lampant.
• Gazole (C14 à C20) → carburant des moteurs diesel (camions, gbakas, groupes électrogènes).
• Résidus : fioul lourd (navires, centrales), huiles, paraffines, bitume (goudron des routes).

## Le raffinage : transformer les fractions
• La distillation donne trop de produits lourds et pas assez d'essence : on transforme donc les molécules.
• Craquage : on casse les longues chaînes en chaînes plus courtes (chaleur, pression, catalyseur). On obtient un alcane plus court et un alcène.
  Exemple : C₈H₁₈ → C₄H₁₀ + C₄H₈ (octane → butane + butène).
• Reformage : on modifie la structure des molécules sans diminuer le nombre d'atomes de carbone, pour améliorer la qualité de l'essence.
  Exemple d'isomérisation : CH₃–CH₂–CH₂–CH₃ → CH₃–CH(CH₃)–CH₃ (butane → méthylpropane).
• Le craquage fournit aussi l'éthylène et le propène, matières premières des plastiques (pétrochimie).

## Traitement du gaz naturel
• Avant usage, on le sèche (élimination de l'eau), puis on élimine le dioxyde de carbone et le sulfure d'hydrogène H₂S, toxique et corrosif.

## Pièges à éviter
• La distillation sépare les constituants sans les transformer ; le craquage et le reformage les transforment.
• Dans une équation de craquage, le nombre total d'atomes de C et de H est conservé.""",
questions=[
(1, "La distillation fractionnée du pétrole sépare ses constituants selon :", "leur température d'ébullition", "leur couleur", "leur odeur", "leur prix",
 "Les constituants se vaporisent et se condensent à des températures différentes."),
(1, "Dans une colonne de distillation, les produits les plus légers sont recueillis :", "en haut de la colonne", "en bas de la colonne", "au milieu seulement", "dans le four",
 "Les petites molécules, très volatiles, montent jusqu'au sommet, le plus froid."),
(1, "Le bitume utilisé pour goudronner les routes provient :", "des résidus de la distillation", "des gaz de tête de colonne", "des essences", "du kérosène",
 "Le bitume fait partie des fractions les plus lourdes, restées en bas de la colonne."),
(2, "D'après ce schéma, le kérosène, carburant des avions, contient des molécules ayant :", "de 10 à 14 atomes de carbone", "de 1 à 4 atomes de carbone", "de 5 à 10 atomes de carbone", "plus de 40 atomes de carbone",
 "Le kérosène correspond à la fraction C10 à C14.", "pc1a-distillation"),
(2, "Le craquage consiste à :", "casser les longues chaînes carbonées en chaînes plus courtes", "séparer les constituants par ébullition", "assembler des petites molécules en polymères", "éliminer l'eau du gaz naturel",
 "Le craquage produit des molécules plus courtes, utiles pour l'essence."),
(2, "Le gazole est le carburant :", "des moteurs diesel", "des avions à réaction", "des réchauds à gaz", "des briquets",
 "Camions, gbakas et groupes électrogènes diesel fonctionnent au gazole."),
(3, "Le craquage de l'octane C₈H₁₈ donne du butane C₄H₁₀ et :", "du butène C₄H₈", "du butane C₄H₁₀", "du méthane CH₄", "de l'octène C₈H₁₆",
 "C₈H₁₈ → C₄H₁₀ + C₄H₈ : 8 C et 18 H de chaque côté."),
(3, "La transformation du butane en méthylpropane est un exemple :", "de reformage (isomérisation)", "de craquage", "de distillation", "de combustion",
 "Le nombre de carbones ne change pas, seule la structure de la chaîne est modifiée."),
(3, "On fait subir au pétrole un craquage parce que la distillation fournit :", "trop de fractions lourdes et pas assez d'essence", "trop d'essence et pas assez de bitume", "uniquement des gaz", "des produits déjà parfaits",
 "Le craquage transforme les fractions lourdes en produits légers plus demandés."),
(3, "Avant d'utiliser le gaz naturel, on élimine le sulfure d'hydrogène H₂S car il est :", "toxique et corrosif", "trop léger", "incolore", "un excellent combustible",
 "H₂S est un gaz toxique qui attaque les canalisations."),
(4, "Dans une colonne de distillation, la température :", "diminue du bas vers le haut", "augmente du bas vers le haut", "est la même partout", "est maximale au sommet",
 "Le pétrole est chauffé à la base ; le sommet est la partie la plus froide."),
(4, "Lequel de ces procédés transforme les molécules sans changer leur nombre d'atomes de carbone ?", "Le reformage", "Le craquage", "La combustion", "La distillation fractionnée",
 "Le reformage modifie la structure ; la distillation, elle, ne transforme pas les molécules."),
]),

dict(
nom="Classification qualitative des couples oxydant/réducteur",
fiche="""## Oxydant, réducteur, couple
• Un oxydant est une espèce chimique capable de capter des électrons. Ex. : ion cuivre II Cu²⁺.
• Un réducteur est une espèce chimique capable de céder des électrons. Ex. : métal zinc Zn.
• Oxydation : perte d'électrons ; réduction : gain d'électrons.
• Un couple oxydant/réducteur se note Ox/Red : Cu²⁺/Cu, Zn²⁺/Zn, Fe²⁺/Fe, Ag⁺/Ag, Pb²⁺/Pb, H⁺/H₂.
• Demi-équation : Ox + n e⁻ ⇌ Red. Ex. : Cu²⁺ + 2 e⁻ ⇌ Cu.

## Expériences de référence
• Lame de zinc dans une solution de sulfate de cuivre (bleue) : dépôt rouge de cuivre, la solution se décolore. Zn + Cu²⁺ → Zn²⁺ + Cu.
• Clou de fer dans du sulfate de cuivre : dépôt de cuivre, la solution devient verdâtre. Fe + Cu²⁺ → Fe²⁺ + Cu.
• Fil de cuivre dans du nitrate d'argent : dépôt d'argent, la solution bleuit. Cu + 2 Ag⁺ → Cu²⁺ + 2 Ag.
• Lame de cuivre dans une solution de sulfate de zinc : rien ne se passe.
• Fer ou zinc dans l'acide chlorhydrique : dégagement de dihydrogène. Fe + 2 H⁺ → Fe²⁺ + H₂. Le cuivre et l'argent ne réagissent pas.

## Classification
• On range les couples sur un axe, par pouvoir oxydant croissant de bas en haut :
  Zn²⁺/Zn < Fe²⁺/Fe < Pb²⁺/Pb < H⁺/H₂ < Cu²⁺/Cu < Ag⁺/Ag.
• Plus l'oxydant est placé haut, plus il est fort ; plus le réducteur est placé bas, plus il est fort.
[[schema:pc1a-classification-redox|Classification de quelques couples oxydant/réducteur]]

## Règle du gamma (γ)
• L'oxydant le plus fort réagit avec le réducteur le plus fort : l'oxydant d'un couple placé en haut réagit avec le réducteur d'un couple placé plus bas.
• Ce réducteur s'oxyde, cet oxydant se réduit.
• Méthode : placer les deux couples, relier l'oxydant du haut au réducteur du bas : si on trace un γ, la réaction a lieu.

## Pièges à éviter
• Un métal ne réduit pas l'ion d'un métal plus réducteur que lui : le cuivre ne réduit pas les ions Zn²⁺.
• Les métaux placés au-dessus de H⁺/H₂ (cuivre, argent) ne sont pas attaqués par l'acide chlorhydrique.""",
questions=[
(1, "Un oxydant est une espèce chimique capable de :", "capter des électrons", "céder des électrons", "céder des protons", "capter des neutrons",
 "L'oxydant capte des électrons et se réduit."),
(1, "Une oxydation correspond à :", "une perte d'électrons", "un gain d'électrons", "un gain de protons", "une perte de neutrons",
 "Oxydation = perte d'électrons ; réduction = gain d'électrons."),
(1, "Dans le couple Cu²⁺/Cu, l'oxydant est :", "l'ion Cu²⁺", "le métal Cu", "l'électron", "l'ion SO₄²⁻",
 "On écrit toujours un couple sous la forme Ox/Red."),
(2, "Une lame de zinc plongée dans une solution de sulfate de cuivre se recouvre :", "d'un dépôt rouge de cuivre", "d'un dépôt de zinc", "de bulles de dihydrogène", "d'un dépôt d'argent",
 "Zn + Cu²⁺ → Zn²⁺ + Cu : le cuivre métallique se dépose."),
(2, "La demi-équation du couple Ag⁺/Ag s'écrit :", "Ag⁺ + e⁻ ⇌ Ag", "Ag⁺ + 2 e⁻ ⇌ Ag", "Ag + e⁻ ⇌ Ag⁺", "Ag⁺ ⇌ Ag + e⁻ + H⁺",
 "L'ion argent capte un électron pour donner le métal argent."),
(2, "D'après cette classification, l'oxydant le plus fort est :", "Ag⁺", "Zn²⁺", "H⁺", "Fe²⁺",
 "Ag⁺ est placé le plus haut sur l'axe.", "pc1a-classification-redox"),
(2, "D'après cette classification, le réducteur le plus fort est :", "Zn", "Ag", "Cu", "H₂",
 "Zn est placé le plus bas du côté des réducteurs.", "pc1a-classification-redox"),
(3, "Parmi ces métaux, lequel n'est pas attaqué par l'acide chlorhydrique ?", "Le cuivre", "Le fer", "Le zinc", "L'aluminium",
 "Le couple Cu²⁺/Cu est au-dessus de H⁺/H₂ : le cuivre ne réduit pas les ions H⁺."),
(3, "On plonge une lame de cuivre dans une solution de sulfate de zinc. On observe :", "aucune réaction", "un dépôt de zinc", "un dégagement de dihydrogène", "une coloration bleue immédiate",
 "Zn²⁺ est un oxydant plus faible que Cu²⁺ : il ne peut pas oxyder le cuivre."),
(3, "Un clou de fer plongé dans du sulfate de cuivre donne l'équation :", "Fe + Cu²⁺ → Fe²⁺ + Cu", "Cu + Fe²⁺ → Cu²⁺ + Fe", "Fe²⁺ + Cu²⁺ → Fe + Cu", "Fe + Cu → Fe²⁺ + Cu²⁺",
 "Règle du γ : Cu²⁺ (oxydant plus fort) oxyde Fe (réducteur plus fort)."),
(4, "Un fil de cuivre plongé dans une solution de nitrate d'argent :", "se couvre d'argent et la solution devient bleue", "se couvre de zinc et la solution devient verte", "ne réagit pas", "dégage du dihydrogène",
 "Cu + 2 Ag⁺ → Cu²⁺ + 2 Ag : les ions Cu²⁺ formés colorent la solution en bleu."),
(4, "Selon la règle du gamma, la réaction naturelle entre les couples Pb²⁺/Pb et Ag⁺/Ag a lieu entre :", "Ag⁺ et Pb", "Pb²⁺ et Ag", "Ag⁺ et Pb²⁺", "Pb et Ag",
 "L'oxydant le plus fort (Ag⁺) réagit avec le réducteur le plus fort (Pb)."),
]),

dict(
nom="Classification quantitative des couples oxydant/réducteur",
fiche="""## Pourquoi une classification chiffrée ?
• La classification qualitative dit si une réaction est possible ; on veut maintenant un nombre qui mesure la force de chaque couple.
• On associe à chaque couple Ox/Red un potentiel standard E°, en volts.

## Potentiel standard
• Référence : le couple H⁺/H₂, auquel on attribue E° = 0,00 V.
• E° se mesure grâce à une pile formée avec l'électrode de référence (électrode à hydrogène).
• Valeurs : Ag⁺/Ag : + 0,80 V ; Cu²⁺/Cu : + 0,34 V ; H⁺/H₂ : 0,00 V ; Pb²⁺/Pb : − 0,13 V ; Fe²⁺/Fe : − 0,44 V ; Zn²⁺/Zn : − 0,76 V.
• Plus E° est grand, plus l'oxydant du couple est fort ; plus E° est petit, plus le réducteur est fort.

## Prévoir une réaction
• L'oxydant du couple de plus grand E° réagit avec le réducteur du couple de plus petit E° (règle du γ).
• Écrire l'équation-bilan : additionner les deux demi-équations en égalisant le nombre d'électrons.
  Cu²⁺ + 2 e⁻ → Cu et Zn → Zn²⁺ + 2 e⁻ donnent Zn + Cu²⁺ → Zn²⁺ + Cu.
  Ag⁺ + e⁻ → Ag (× 2) et Cu → Cu²⁺ + 2 e⁻ donnent Cu + 2 Ag⁺ → Cu²⁺ + 2 Ag.

## Force électromotrice d'une pile
• Une pile associe deux couples. Le pôle + est le métal du couple de plus grand E°.
• f.é.m. : E = E°(pôle +) − E°(pôle −).
• Ex. : pile cuivre-argent : E = 0,80 − 0,34 = 0,46 V.

## Exemple résolu : calcul de masses
• On ajoute du zinc en poudre à 50 mL de sulfate de cuivre à 0,1 mol/L.
• n(Cu²⁺) = C × V = 0,1 × 0,050 = 0,005 mol.
• Zn + Cu²⁺ → Zn²⁺ + Cu : il faut 0,005 mol de zinc, soit 0,005 × 65,4 = 0,327 g, et il se forme 0,005 × 63,5 = 0,317 5 g de cuivre.

## Pièges à éviter
• Convertir le volume en litres (50 mL = 0,050 L).
• La f.é.m. est toujours positive : E°(+) − E°(−), jamais l'inverse.
• Égaliser les électrons avant d'additionner les demi-équations.""",
questions=[
(1, "Le couple de référence auquel on attribue un potentiel standard nul est :", "H⁺/H₂", "Cu²⁺/Cu", "Zn²⁺/Zn", "Ag⁺/Ag",
 "Par convention, E°(H⁺/H₂) = 0,00 V."),
(1, "Le potentiel standard d'un couple s'exprime en :", "volts (V)", "ampères (A)", "moles (mol)", "joules (J)",
 "C'est une tension, mesurée à l'aide d'une pile."),
(2, "Plus le potentiel standard d'un couple est grand :", "plus son oxydant est fort", "plus son réducteur est fort", "plus son oxydant est faible", "plus le métal est attaqué par les acides",
 "Les couples de grand E° ont des oxydants forts (Ag⁺, Cu²⁺)."),
(2, "D'après cette classification, le potentiel standard du couple Fe²⁺/Fe vaut :", "− 0,44 V", "+ 0,44 V", "− 0,13 V", "+ 0,34 V",
 "Lecture directe : E°(Fe²⁺/Fe) = − 0,44 V.", "pc1a-classification-redox"),
(2, "En additionnant Cu²⁺ + 2 e⁻ → Cu et Zn → Zn²⁺ + 2 e⁻, on obtient :", "Zn + Cu²⁺ → Zn²⁺ + Cu", "Cu + Zn²⁺ → Cu²⁺ + Zn", "Zn + Cu → Zn²⁺ + Cu²⁺", "Zn²⁺ + Cu²⁺ → Zn + Cu",
 "Les 2 électrons s'éliminent."),
(3, "La f.é.m. d'une pile cuivre-argent vaut (E°(Ag⁺/Ag) = 0,80 V ; E°(Cu²⁺/Cu) = 0,34 V) :", "0,46 V", "1,14 V", "0,34 V", "− 0,46 V",
 "E = E°(+) − E°(−) = 0,80 − 0,34 = 0,46 V."),
(3, "L'équation de la réaction entre le cuivre et les ions argent est :", "Cu + 2 Ag⁺ → Cu²⁺ + 2 Ag", "Cu + Ag⁺ → Cu²⁺ + Ag", "Cu²⁺ + 2 Ag → Cu + 2 Ag⁺", "2 Cu + Ag⁺ → 2 Cu²⁺ + Ag",
 "Il faut 2 ions Ag⁺ (1 électron chacun) pour les 2 électrons cédés par Cu."),
(3, "La f.é.m. d'une pile fer-cuivre vaut (E°(Cu²⁺/Cu) = 0,34 V ; E°(Fe²⁺/Fe) = − 0,44 V) :", "0,78 V", "0,10 V", "− 0,78 V", "0,34 V",
 "E = 0,34 − (− 0,44) = 0,78 V."),
(3, "Dans 50 mL de sulfate de cuivre à 0,1 mol/L, la quantité d'ions Cu²⁺ vaut :", "0,005 mol", "5 mol", "0,5 mol", "0,05 mol",
 "n = C × V = 0,1 × 0,050 = 0,005 mol."),
(4, "Le zinc réduit 0,005 mol d'ions Cu²⁺. La masse de cuivre déposée vaut (M(Cu) = 63,5 g/mol) :", "0,317 5 g", "3,175 g", "0,327 g", "12,7 g",
 "n(Cu) = n(Cu²⁺) = 0,005 mol ; m = 0,005 × 63,5 = 0,317 5 g."),
(4, "Une pile zinc-argent a pour f.é.m. (E°(Ag⁺/Ag) = 0,80 V ; E°(Zn²⁺/Zn) = − 0,76 V) :", "1,56 V", "0,04 V", "1,10 V", "0,80 V",
 "E = 0,80 − (− 0,76) = 1,56 V ; le pôle + est l'argent."),
]),

dict(
nom="La pile Daniell",
fiche="""## Constitution
• Une lame de zinc plonge dans une solution de sulfate de zinc (Zn²⁺ + SO₄²⁻) : demi-pile Zn²⁺/Zn.
• Une lame de cuivre plonge dans une solution de sulfate de cuivre (Cu²⁺ + SO₄²⁻, bleue) : demi-pile Cu²⁺/Cu.
• Un pont salin (solution de nitrate ou de chlorure de potassium) relie les deux solutions : il ferme le circuit et assure la neutralité électrique des solutions.
[[schema:pc1a-pile-daniell|La pile Daniell]]

## Fonctionnement
• Pôle − : le zinc s'oxyde. Zn → Zn²⁺ + 2 e⁻ (la lame de zinc s'use).
• Pôle + : les ions cuivre se réduisent. Cu²⁺ + 2 e⁻ → Cu (dépôt de cuivre sur la lame).
• Bilan : Zn + Cu²⁺ → Zn²⁺ + Cu.
• Dans le circuit extérieur, les électrons vont du zinc vers le cuivre ; le courant électrique circule en sens inverse, du cuivre (+) vers le zinc (−).
• Dans les solutions et le pont salin, ce sont les ions qui assurent le passage du courant.

## Notation conventionnelle
• On écrit le pôle − à gauche : Zn | Zn²⁺ || Cu²⁺ | Cu.
• « | » sépare métal et solution ; « || » représente le pont salin.

## Force électromotrice
• E = E°(Cu²⁺/Cu) − E°(Zn²⁺/Zn) = 0,34 − (− 0,76) = 1,10 V.
• C'est la tension mesurée par un voltmètre branché aux bornes de la pile qui ne débite pas.

## Usure de la pile
• Au cours du fonctionnement, la lame de zinc maigrit, la lame de cuivre s'épaissit et la solution de sulfate de cuivre se décolore (les ions Cu²⁺ disparaissent).
• La pile est usée quand l'un des réactifs (zinc ou ions Cu²⁺) est épuisé.

## Pièges à éviter
• L'oxydation a lieu au pôle −, la réduction au pôle +.
• Sans pont salin, la pile ne débite pas.
• Le pôle + est le métal du couple de plus grand potentiel standard.""",
questions=[
(1, "Dans la pile Daniell, le pôle négatif est :", "la lame de zinc", "la lame de cuivre", "le pont salin", "la solution de sulfate de cuivre",
 "Le zinc, meilleur réducteur, s'oxyde et libère des électrons : c'est le pôle −."),
(1, "La force électromotrice de la pile Daniell vaut :", "1,10 V", "1,50 V", "0,34 V", "0,76 V",
 "E = 0,34 − (− 0,76) = 1,10 V."),
(1, "Le rôle du pont salin est :", "de fermer le circuit et d'assurer la neutralité des solutions", "de fournir les électrons", "de produire du cuivre", "de chauffer les solutions",
 "Les ions du pont salin circulent et maintiennent l'électroneutralité."),
(2, "La réaction qui a lieu au pôle négatif de la pile Daniell est :", "Zn → Zn²⁺ + 2 e⁻", "Cu²⁺ + 2 e⁻ → Cu", "Zn²⁺ + 2 e⁻ → Zn", "Cu → Cu²⁺ + 2 e⁻",
 "Au pôle −, le zinc s'oxyde."),
(2, "La réaction qui a lieu au pôle positif de la pile Daniell est :", "Cu²⁺ + 2 e⁻ → Cu", "Zn → Zn²⁺ + 2 e⁻", "Cu → Cu²⁺ + 2 e⁻", "2 H⁺ + 2 e⁻ → H₂",
 "Au pôle +, les ions Cu²⁺ se réduisent en cuivre métallique."),
(2, "D'après ce schéma, dans le circuit extérieur, les électrons circulent :", "du zinc vers le cuivre", "du cuivre vers le zinc", "dans le pont salin uniquement", "dans les deux sens alternativement",
 "Les électrons partent du pôle − (zinc) ; le courant va en sens inverse.", "pc1a-pile-daniell"),
(2, "La notation conventionnelle de la pile Daniell est :", "Zn | Zn²⁺ || Cu²⁺ | Cu", "Cu | Cu²⁺ || Zn²⁺ | Zn", "Zn²⁺ | Zn || Cu | Cu²⁺", "Zn | Cu²⁺ || Zn²⁺ | Cu",
 "Pôle − à gauche, chaque métal à côté de son ion, le pont salin au milieu."),
(3, "L'équation-bilan du fonctionnement de la pile Daniell est :", "Zn + Cu²⁺ → Zn²⁺ + Cu", "Cu + Zn²⁺ → Cu²⁺ + Zn", "Zn + Cu → Zn²⁺ + Cu²⁺", "Zn²⁺ + Cu²⁺ → Zn + Cu",
 "Somme de l'oxydation du zinc et de la réduction des ions cuivre."),
(3, "Lorsque la pile Daniell fonctionne longtemps, la solution de sulfate de cuivre :", "se décolore progressivement", "devient de plus en plus bleue", "devient rouge", "ne change pas",
 "Les ions Cu²⁺, responsables de la couleur bleue, sont consommés."),
(3, "Au cours du fonctionnement de la pile, la masse de la lame de zinc :", "diminue", "augmente", "reste constante", "double",
 "Le zinc passe en solution sous forme d'ions Zn²⁺."),
(4, "Si l'on retire le pont salin d'une pile Daniell en fonctionnement :", "le courant cesse de circuler", "la f.é.m. double", "le courant change de sens", "le cuivre devient le pôle −",
 "Le circuit n'est plus fermé : la pile ne débite plus."),
(4, "Dans le circuit extérieur de la pile Daniell, le courant électrique circule :", "du cuivre vers le zinc", "du zinc vers le cuivre", "du pont salin vers le zinc", "dans aucun sens, car seuls les électrons se déplacent",
 "Le courant sort par le pôle + (cuivre) et rentre par le pôle − (zinc)."),
]),

dict(
nom="Révision de l'année",
fiche="""## Électricité
• Résistor : U = R × I ; G = 1 / R. Série : Réq = R1 + R2 ; parallèle : 1 / Réq = 1 / R1 + 1 / R2.
• Code des couleurs : 2 chiffres, puis multiplicateur, puis tolérance (or ± 5 %).
• Pile : U_PN = E − r × I ; I_cc = E / r.
• Loi de Pouillet : I = E / (R + r) ; point de fonctionnement = intersection des caractéristiques.
• Puissance : P = U × I ; énergie : W = P × t ; 1 kWh = 3,6 × 10⁶ J ; effet Joule : Q = R × I² × t.
• Tension sinusoïdale : f = 1 / T ; U_eff = U_max / √2 ; secteur : 220 V, 50 Hz.

## Mécanique (g = 10 N/kg)
• Travail : W = F × AB × cos α ; poids : W = ± m × g × h ; puissance : P = W / Δt.
• Énergie cinétique : Ec = ½ × m × v² ; théorème : ΔEc = ΣW.
• Énergie potentielle de pesanteur : Epp = m × g × h.
• Énergie mécanique : Em = Ec + Ep, conservée sans frottements ; v = √(2gh).

## Chimie organique
• Alcanes CnH2n+2 (liaisons simples, 109°) ; isomères : même formule brute.
• Alcènes CnH2n (double liaison C=C, éthylène plan) : additions, polymérisation (polyéthylène).
• Pétrole : mélange d'hydrocarbures ; gaz naturel : surtout du méthane.
• Distillation fractionnée (séparation), craquage (chaînes plus courtes), reformage (même nombre de C).

## Oxydoréduction
• Oxydant : capte des électrons ; réducteur : en cède. Couple Ox/Red : Ox + n e⁻ ⇌ Red.
• Règle du γ : l'oxydant le plus fort réagit avec le réducteur le plus fort.
• E° : Ag⁺/Ag 0,80 V ; Cu²⁺/Cu 0,34 V ; H⁺/H₂ 0 V ; Pb²⁺/Pb − 0,13 V ; Fe²⁺/Fe − 0,44 V ; Zn²⁺/Zn − 0,76 V.
• Pile Daniell : Zn (−) | Zn²⁺ || Cu²⁺ | Cu (+) ; E = 1,10 V.

## Conseils
• Toujours convertir : mA → A, km/h → m/s, g → kg, cm → m, mL → L.
• Vérifier les unités du résultat (Ω, A, V, W, J).""",
questions=[
(1, "La résistance équivalente de deux résistors de 40 Ω et 60 Ω montés en série vaut :", "100 Ω", "24 Ω", "20 Ω", "2 400 Ω",
 "En série : 40 + 60 = 100 Ω."),
(1, "La formule brute de l'éthane est :", "C₂H₆", "C₂H₄", "CH₄", "C₃H₈",
 "Alcane à 2 carbones : C₂H(2 × 2 + 2) = C₂H₆."),
(2, "Une pile de f.é.m. 6 V et de résistance interne 2 Ω a une intensité de court-circuit de :", "3 A", "12 A", "4 A", "0,33 A",
 "I_cc = E / r = 6 / 2 = 3 A."),
(2, "Un appareil de 2 kW fonctionne pendant 3 h. Il consomme :", "6 kWh", "1,5 kWh", "5 kWh", "6 000 kWh",
 "W = P × t = 2 kW × 3 h = 6 kWh."),
(2, "Le gaz principal du gaz naturel est :", "le méthane", "le propane", "l'éthylène", "le dioxygène",
 "Le méthane représente 70 à 95 % du gaz naturel."),
(2, "Dans un couple oxydant/réducteur, le réducteur est l'espèce qui :", "cède des électrons", "capte des électrons", "capte des protons", "ne réagit jamais",
 "Le réducteur cède des électrons : il s'oxyde."),
(3, "Une pile (E = 9 V ; r = 1 Ω) alimente un résistor de 8 Ω. L'intensité du courant vaut :", "1 A", "1,125 A", "9 A", "0,89 A",
 "Loi de Pouillet : I = 9 / (8 + 1) = 1 A."),
(3, "Un objet de 4 kg se déplace à 5 m/s. Son énergie cinétique vaut :", "50 J", "10 J", "100 J", "20 J",
 "Ec = ½ × 4 × 25 = 50 J."),
(3, "Un seau d'eau de 10 kg est remonté d'un puits de 8 m de profondeur. Le travail de son poids vaut :", "− 800 J", "+ 800 J", "− 80 J", "+ 18 J",
 "Le seau monte : W(P) = − m g h = − 10 × 10 × 8 = − 800 J."),
(3, "Une tension sinusoïdale a une période de 10 ms. Sa fréquence vaut :", "100 Hz", "10 Hz", "0,1 Hz", "1 000 Hz",
 "f = 1 / 0,010 = 100 Hz."),
(4, "Sans frottements, une pierre lâchée de 45 m de haut arrive au sol à la vitesse de :", "30 m/s", "45 m/s", "900 m/s", "9,5 m/s",
 "v = √(2 × 10 × 45) = √900 = 30 m/s."),
(4, "Une pile plomb-cuivre a pour f.é.m. (E°(Cu²⁺/Cu) = 0,34 V ; E°(Pb²⁺/Pb) = − 0,13 V) :", "0,47 V", "0,21 V", "− 0,47 V", "0,34 V",
 "E = 0,34 − (− 0,13) = 0,47 V ; le cuivre est le pôle +."),
]),
]
