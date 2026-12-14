NIVEAU, MATIERE = "2nde A", "Physique-Chimie"
NIVEAUX = ["2nde A", "2nde C"]

CHAPITRES = [
dict(
nom="Solutions acides et basiques. Mesures de pH",
fiche="""## Le pH d'une solution aqueuse
• Le pH est un nombre sans unité qui indique si une solution aqueuse est acide, neutre ou basique.
• À 25 °C, il est compris entre 0 et 14.
[[schema:pc2s-echelle-ph|Échelle de pH et quelques solutions de la vie courante]]

## Solutions acides, neutres et basiques (à 25 °C)
• Solution acide : pH < 7. Elle contient plus d'ions oxonium H₃O⁺ que d'ions hydroxyde OH⁻. Ex. : jus de citron (pH ≈ 2), vinaigre (≈ 3), jus de bissap, acide chlorhydrique.
• Solution neutre : pH = 7. Elle contient autant d'ions H₃O⁺ que d'ions OH⁻. Ex. : eau pure, eau salée.
• Solution basique : pH > 7. Elle contient plus d'ions OH⁻ que d'ions H₃O⁺. Ex. : eau savonneuse (≈ 10), eau de Javel, soude (hydroxyde de sodium).
• Plus le pH est petit, plus la solution est acide ; plus il est grand, plus elle est basique.
• Plus la concentration en ions H₃O⁺ est grande, plus le pH est petit : pH = 2 correspond à [H₃O⁺] = 10⁻² mol/L ; pH = 3 à [H₃O⁺] = 10⁻³ mol/L.

## Mesurer le pH
• Papier pH : on dépose une goutte de solution avec un agitateur en verre, puis on compare la teinte obtenue à l'échelle de teintes de la boîte. Mesure rapide mais approximative (à une unité près).
• pH-mètre : sonde (électrode) plongée dans la solution, valeur lue sur l'écran au dixième près. On l'étalonne avant usage et on rince la sonde à l'eau distillée entre deux mesures.

## Les indicateurs colorés
Un indicateur coloré change de teinte selon le pH ; il a une teinte intermédiaire dans sa zone de virage.
• Hélianthine : rouge (pH < 3,1), orange (3,1 à 4,4), jaune (pH > 4,4).
• Bleu de bromothymol (BBT) : jaune (pH < 6,0), vert (6,0 à 7,6), bleu (pH > 7,6).
• Phénolphtaléine : incolore (pH < 8,2), rose pâle (8,2 à 10), rose franc (pH > 10).
[[schema:pc2s-indicateurs|Teintes de trois indicateurs colorés selon le pH]]
Le jus de chou rouge est un indicateur naturel.

## Dilution et pH
• Diluer une solution acide : son pH augmente et se rapproche de 7, sans jamais le dépasser.
• Diluer une solution basique : son pH diminue et se rapproche de 7, sans jamais descendre en dessous.
• Pour l'acide chlorhydrique, une dilution par 10 augmente le pH d'une unité (pH 2 → pH 3).

## Sécurité
Acides et bases concentrés sont corrosifs : blouse, lunettes et gants. Pour diluer, on verse toujours l'acide lentement dans l'eau, jamais l'eau dans l'acide (projections brûlantes).

## Exemple résolu
Une solution donne une teinte bleue avec le BBT et reste incolore avec la phénolphtaléine : pH > 7,6 et pH < 8,2. La solution est légèrement basique.

## Pièges à éviter
• Une solution neutre contient des ions H₃O⁺ et OH⁻ (en quantités égales) : elle n'en est pas dépourvue.
• Diluer un acide ne le rend jamais basique.""",
questions=[
(1, "D'après cette échelle, une solution de pH = 3 à 25 °C est :", "acide", "basique", "neutre", "saturée",
 "pH < 7 : la solution est acide.", "pc2s-echelle-ph"),
(1, "Pour mesurer le pH au dixième près, on utilise :", "un pH-mètre", "du papier pH", "un ampèremètre", "un thermomètre",
 "Le papier pH donne une valeur approchée ; le pH-mètre affiche le pH au dixième."),
(1, "À 25 °C, l'eau pure a un pH égal à :", "7", "0", "14", "1",
 "L'eau pure est neutre : pH = 7."),
(2, "Une solution acide contient :", "plus d'ions H₃O⁺ que d'ions OH⁻", "plus d'ions OH⁻ que d'ions H₃O⁺", "autant d'ions H₃O⁺ que d'ions OH⁻", "uniquement des ions Na⁺",
 "Dans une solution acide, les ions oxonium H₃O⁺ sont majoritaires."),
(2, "D'après ce document, le BBT prend une teinte bleue dans une solution de :", "pH supérieur à 7,6", "pH inférieur à 6,0", "pH compris entre 6,0 et 7,6", "pH égal à 7",
 "Le BBT est jaune en milieu acide, vert dans sa zone de virage et bleu au-delà de 7,6.", "pc2s-indicateurs"),
(2, "On ajoute quelques gouttes de phénolphtaléine dans une solution de soude de pH 12. La solution :", "devient rose", "reste incolore", "devient jaune", "devient bleue",
 "La phénolphtaléine est rose franc pour pH > 10."),
(2, "Jus de citron (pH 2,4), lait (pH 6,6), eau savonneuse (pH 9,5) : la solution la plus acide est :", "le jus de citron", "le lait", "l'eau savonneuse", "aucune, car elles ont toutes le même caractère",
 "La plus acide est celle qui a le plus petit pH."),
(3, "On ajoute de l'eau à une solution d'acide chlorhydrique de pH 2. Son pH :", "augmente en restant inférieur à 7", "diminue", "devient supérieur à 7", "reste égal à 2",
 "Diluer un acide fait monter son pH vers 7 sans jamais l'atteindre ni le dépasser."),
(3, "On ajoute de l'eau à une solution de soude de pH 12. Son pH :", "diminue en restant supérieur à 7", "augmente", "devient inférieur à 7", "reste égal à 12",
 "Diluer une base fait baisser son pH vers 7 sans passer en dessous."),
(3, "Quelques gouttes d'hélianthine dans une solution de pH 2 lui donnent une teinte :", "rouge", "jaune", "bleue", "rose",
 "L'hélianthine est rouge pour pH < 3,1.", "pc2s-indicateurs"),
(3, "Pour préparer une solution diluée à partir d'un acide concentré, il faut :", "verser l'acide lentement dans l'eau", "verser l'eau rapidement dans l'acide", "chauffer l'acide avant d'ajouter l'eau", "travailler sans lunettes pour mieux voir",
 "Verser l'eau dans l'acide concentré provoque un fort échauffement et des projections."),
(4, "Une solution est bleue avec le BBT et reste incolore avec la phénolphtaléine. Son pH est compris entre :", "7,6 et 8,2", "6,0 et 7,6", "8,2 et 14", "0 et 6,0",
 "BBT bleu : pH > 7,6 ; phénolphtaléine incolore : pH < 8,2."),
(4, "On dilue 10 fois une solution d'acide chlorhydrique de pH 2. Le nouveau pH vaut :", "3", "1", "20", "0,2",
 "Pour l'acide chlorhydrique, diluer 10 fois augmente le pH d'une unité : il passe de 2 à 3, toujours inférieur à 7."),
]),
dict(
nom="Réaction acido-basique. Dosage",
niveaux=["2nde C"],
fiche="""## Les deux solutions
• Acide chlorhydrique : solution de chlorure d'hydrogène, contient des ions H₃O⁺ et Cl⁻ (pH < 7).
• Soude : solution d'hydroxyde de sodium, contient des ions Na⁺ et OH⁻ (pH > 7).

## La réaction entre l'acide chlorhydrique et la soude
• On mélange les deux solutions : la température s'élève (réaction exothermique) et le pH évolue.
• Équation-bilan : H₃O⁺ + OH⁻ → 2 H₂O.
• Les ions Na⁺ et Cl⁻ ne participent pas à la réaction : ce sont des ions spectateurs.
• Si l'on évapore le mélange obtenu à l'équivalence, il reste des cristaux de chlorure de sodium NaCl.

## Doser une solution
Doser (ou titrer) une solution, c'est déterminer sa concentration inconnue grâce à une réaction avec une solution de concentration connue (solution titrante).
[[schema:pc2s-montage-dosage|Montage de dosage colorimétrique]]
• Burette graduée : contient la solution titrante (ex. soude de concentration Cb), versée goutte à goutte.
• Bécher : contient un volume Va de la solution à doser (acide de concentration Ca) et quelques gouttes d'indicateur coloré (BBT).
• Agitateur magnétique et barreau aimanté : rendent le mélange homogène.

## L'équivalence
• À l'équivalence, les ions H₃O⁺ et OH⁻ ont été mélangés dans les proportions de l'équation : n(H₃O⁺) initial = n(OH⁻) versé.
• Relation à l'équivalence : Ca × Va = Cb × VbE (VbE : volume de soude versé à l'équivalence).
• Repérage avec le BBT : la solution est jaune (acide en excès), devient verte à l'équivalence, puis bleue (soude en excès).
• Pour l'acide chlorhydrique et la soude, le pH à l'équivalence vaut 7 à 25 °C.
[[schema:courbe-dosage|Évolution du pH pendant le dosage]]

## Méthode
1) Écrire Ca·Va = Cb·VbE. 2) Isoler l'inconnue. 3) Les volumes peuvent rester en mL des deux côtés.

## Exemple résolu
Va = 20 mL d'acide chlorhydrique, Cb = 0,1 mol/L, VbE = 15 mL.
Ca = Cb × VbE / Va = 0,1 × 15 / 20 = 0,075 mol/L.

## Pièges à éviter
• Ne pas confondre le volume versé à l'équivalence et le volume total du mélange.
• Le BBT ne vire au vert qu'à l'équivalence : on verse goutte à goutte à l'approche du virage.""",
questions=[
(1, "L'équation-bilan de la réaction entre l'acide chlorhydrique et la soude est :", "H₃O⁺ + OH⁻ → 2 H₂O", "Na⁺ + Cl⁻ → NaCl", "H₃O⁺ + Cl⁻ → HCl + H₂O", "Na⁺ + OH⁻ → NaOH",
 "Seuls les ions H₃O⁺ et OH⁻ réagissent pour former de l'eau."),
(1, "Lors de la réaction entre l'acide chlorhydrique et la soude, les ions spectateurs sont :", "Na⁺ et Cl⁻", "H₃O⁺ et OH⁻", "Na⁺ et OH⁻", "H₃O⁺ et Cl⁻",
 "Na⁺ et Cl⁻ sont présents avant et après la réaction sans y participer."),
(1, "Dans ce montage de dosage, le barreau aimanté sert à :", "rendre le mélange homogène", "mesurer le pH", "chauffer la solution", "indiquer l'équivalence",
 "Entraîné par l'agitateur magnétique, il mélange la solution du bécher.", "pc2s-montage-dosage"),
(2, "À l'équivalence du dosage de l'acide chlorhydrique par la soude :", "n(H₃O⁺) initial = n(OH⁻) versé", "le volume de soude versé est toujours égal au volume d'acide", "la solution est encore acide", "le pH vaut 14",
 "Les réactifs ont été mélangés dans les proportions de l'équation (1 pour 1)."),
(2, "Dosage d'un acide avec du BBT : l'équivalence est atteinte quand la solution du bécher devient :", "verte", "bleue", "jaune", "rose",
 "Jaune en excès d'acide, verte à l'équivalence, bleue en excès de soude."),
(2, "Le mélange d'acide chlorhydrique et de soude s'échauffe. La réaction est :", "exothermique", "endothermique", "athermique", "lente et sans effet",
 "La réaction libère de la chaleur."),
(2, "On dose Va = 10 mL d'acide chlorhydrique par de la soude à Cb = 0,1 mol/L ; VbE = 20 mL. La concentration Ca vaut :", "0,2 mol/L", "0,05 mol/L", "0,1 mol/L", "2 mol/L",
 "Ca = Cb × VbE / Va = 0,1 × 20 / 10 = 0,2 mol/L."),
(3, "On dose 20 mL d'acide chlorhydrique à 0,05 mol/L par de la soude à 0,1 mol/L. Le volume de soude versé à l'équivalence vaut :", "10 mL", "40 mL", "20 mL", "5 mL",
 "VbE = Ca × Va / Cb = 0,05 × 20 / 0,1 = 10 mL."),
(3, "Sur cette courbe, avant l'équivalence, le pH du mélange reste inférieur à 7 car :", "les ions H₃O⁺ sont en excès", "les ions OH⁻ sont en excès", "les ions Na⁺ sont en excès", "il n'y a plus aucun ion",
 "Tant que l'équivalence n'est pas atteinte, tout l'acide n'a pas réagi.", "courbe-dosage"),
(3, "On dose 10 mL de soude par de l'acide chlorhydrique à 0,1 mol/L ; l'équivalence est obtenue pour 12,5 mL d'acide. La concentration de la soude vaut :", "0,125 mol/L", "0,08 mol/L", "1,25 mol/L", "0,0125 mol/L",
 "Cb × Vb = Ca × VaE, donc Cb = 0,1 × 12,5 / 10 = 0,125 mol/L."),
(3, "On évapore la solution obtenue à l'équivalence. Il reste :", "des cristaux de chlorure de sodium", "de la soude solide", "de l'acide chlorhydrique solide", "rien du tout",
 "La solution contient les ions Na⁺ et Cl⁻ : on récupère du sel NaCl."),
(4, "On neutralise exactement 20 mL d'acide chlorhydrique à 0,1 mol/L par de la soude. Masse de NaCl obtenue après évaporation (M = 58,5 g/mol) :", "0,117 g", "1,17 g", "0,0585 g", "0,234 g",
 "n = Ca × Va = 0,1 × 0,020 = 2 × 10⁻³ mol ; m = 2 × 10⁻³ × 58,5 = 0,117 g."),
]),
dict(
nom="Le courant électrique et son intensité (série A)",
niveaux=["2nde A"],
fiche="""## Le circuit électrique
• Un circuit comprend un générateur (pile, batterie), des récepteurs (lampe, moteur, résistor…), des fils de connexion et souvent un interrupteur.
• Le courant ne circule que si le circuit est fermé (boucle sans coupure).
• Conducteurs : métaux, graphite, eau salée. Isolants : plastique, verre, bois sec, caoutchouc.
[[schema:symboles-electriques|Symboles normalisés]]

## Nature et sens du courant
• Dans un métal : déplacement d'ensemble des électrons libres.
• Dans une solution ionique : déplacement des ions (cations et anions en sens opposés).
• Sens conventionnel : à l'extérieur du générateur, le courant va de la borne + vers la borne −. Les électrons circulent en sens inverse.
• Effets du courant : thermique (fer à repasser), lumineux (lampe), chimique (électrolyse), magnétique (électroaimant).

## Intensité du courant
• Symbole I, unité l'ampère (A). 1 mA = 0,001 A ; 1 A = 1 000 mA.
• Mesure : ampèremètre branché EN SÉRIE, le courant entrant par la borne A (ou mA) et sortant par la borne COM.
• On commence par le plus grand calibre, puis on choisit le plus petit calibre supérieur à la valeur mesurée.
• Appareil à aiguille : I = calibre × lecture / nombre total de divisions.
[[schema:pc2s-cadran|Lecture d'un ampèremètre à aiguille]]

## Lois des intensités
• Circuit série : l'intensité est la même en tout point.
• Circuit avec dérivations : l'intensité du courant principal est égale à la somme des intensités des branches (loi des nœuds) : I = I1 + I2.
[[schema:circuit-derivation|Deux lampes en dérivation]]

## Quantité d'électricité
Q = I × t (Q en coulombs C, I en A, t en s).

## Exemple résolu
Calibre 300 mA, aiguille sur la division 40 d'une échelle de 100 : I = 300 × 40 / 100 = 120 mA = 0,12 A.

## Pièges à éviter
• Un ampèremètre en dérivation peut être détruit : il se branche toujours en série.
• Convertir les mA en A avant de calculer Q.""",
questions=[
(1, "Pour que le courant circule dans un circuit, celui-ci doit être :", "fermé", "ouvert", "coupé par un isolant", "relié au sol",
 "Le courant ne passe que dans une boucle complète, sans coupure."),
(1, "Lequel de ces matériaux est un isolant électrique ?", "le plastique", "le cuivre", "le fer", "le graphite",
 "Le plastique ne laisse pas passer le courant ; les autres sont conducteurs."),
(1, "L'unité de l'intensité du courant électrique est :", "l'ampère", "le volt", "l'ohm", "le watt",
 "L'intensité I s'exprime en ampères (A)."),
(1, "L'ampèremètre se branche dans un circuit :", "en série avec le dipôle étudié", "en dérivation aux bornes du dipôle", "à la place du générateur", "en dehors du circuit",
 "Le courant à mesurer doit traverser l'ampèremètre."),
(2, "À l'extérieur du générateur, le courant électrique circule conventionnellement :", "de la borne + vers la borne −", "de la borne − vers la borne +", "dans les deux sens", "seulement dans les lampes",
 "C'est le sens conventionnel ; les électrons, eux, vont en sens inverse."),
(2, "Une intensité de 250 mA correspond à :", "0,25 A", "2,5 A", "25 A", "250 000 A",
 "250 mA = 250 / 1 000 A = 0,25 A."),
(2, "L'effet du courant utilisé dans un fer à repasser est l'effet :", "thermique", "magnétique", "chimique", "lumineux",
 "Le courant chauffe la semelle du fer : effet thermique."),
(2, "Dans un circuit série, une lampe est traversée par 0,3 A. Le moteur placé dans la même boucle est traversé par :", "0,3 A", "0,15 A", "0,6 A", "0 A",
 "Dans un circuit série, l'intensité est la même en tout point."),
(3, "Sur cet ampèremètre (calibre 300 mA, 100 divisions), l'intensité mesurée vaut :", "120 mA", "40 mA", "300 mA", "12 mA",
 "I = 300 × 40 / 100 = 120 mA.", "pc2s-cadran"),
(3, "Le courant principal vaut 0,8 A ; la lampe L1 est traversée par 0,3 A. L'intensité dans la lampe L2 vaut :", "0,5 A", "1,1 A", "0,3 A", "0,8 A",
 "Loi des nœuds : I = I1 + I2, donc I2 = 0,8 − 0,3 = 0,5 A.", "circuit-derivation"),
(3, "Une intensité de 0,2 A est mesurée ; quel calibre de l'ampèremètre est le mieux adapté ?", "300 mA", "100 mA", "10 A", "30 mA",
 "On prend le plus petit calibre supérieur à 200 mA : 300 mA (100 mA et 30 mA sont trop petits)."),
(4, "Un courant de 0,5 A circule pendant 1 minute dans une lampe. La quantité d'électricité qui la traverse vaut :", "30 C", "0,5 C", "120 C", "3 000 C",
 "Q = I × t = 0,5 × 60 = 30 C."),
]),
dict(
nom="La tension électrique (série A)",
niveaux=["2nde A"],
fiche="""## La tension électrique
• Une tension existe entre deux points d'un circuit, par exemple entre les bornes d'un dipôle. Symbole U, unité le volt (V) ; 1 kV = 1 000 V ; 1 mV = 0,001 V.
• UAB désigne la tension entre les points A et B ; on la représente par une flèche dont la pointe est en A. UBA = −UAB.
• Une pile isolée a une tension à ses bornes ; un fil de connexion ou un interrupteur fermé a une tension quasi nulle.
• Valeurs courantes : pile ronde 1,5 V ; pile plate 4,5 V ; batterie d'auto 12 V ; prise du secteur 220 V.

## Mesure de la tension
• Voltmètre branché EN DÉRIVATION aux bornes du dipôle : borne V du côté de A, borne COM du côté de B pour lire UAB.
• Comme pour l'ampèremètre : commencer par le plus grand calibre.
• Oscilloscope : pour une tension continue, U = sensibilité verticale (V/div) × nombre de divisions de déviation.
[[schema:amperemetre-voltmetre|Ampèremètre en série, voltmètre en dérivation]]

## Lois des tensions
• Circuit série (loi d'additivité) : la tension aux bornes du générateur est égale à la somme des tensions aux bornes des récepteurs : UPN = U1 + U2.
• Dipôles en dérivation : ils ont tous la même tension à leurs bornes.
[[schema:pc2s-circuit-tensions|Additivité des tensions dans un circuit série]]

## Tension et fonctionnement d'un appareil
La tension nominale est inscrite sur l'appareil (ex. lampe « 6 V »). Sous une tension trop faible, la lampe brille peu ; trop forte, elle grille.

## Exemple résolu
Un générateur de 6 V alimente deux lampes en série ; U1 = 2,5 V. Additivité : U2 = 6 − 2,5 = 3,5 V.

## Pièges à éviter
• Le voltmètre se branche toujours en dérivation, jamais en série.
• Dans un circuit série, la tension se partage ; en dérivation, elle est la même pour toutes les branches.
• Ne pas confondre tension (V) et intensité (A).""",
questions=[
(1, "La tension électrique se mesure avec :", "un voltmètre", "un ampèremètre", "un ohmmètre", "une balance",
 "Le voltmètre mesure la tension, l'ampèremètre l'intensité."),
(1, "Une pile plate porte l'indication 4,5 V. Cette valeur est :", "une tension", "une intensité", "une résistance", "une quantité d'électricité",
 "Le volt est l'unité de la tension."),
(1, "Pour mesurer la tension aux bornes d'une lampe, le voltmètre se branche :", "en dérivation aux bornes de la lampe", "en série avec la lampe", "à la place de la lampe", "à la place de l'interrupteur",
 "Les bornes du voltmètre sont reliées aux deux bornes de la lampe."),
(2, "La tension aux bornes d'un interrupteur fermé est pratiquement :", "nulle", "égale à celle du générateur", "égale à 220 V", "infinie",
 "Un interrupteur fermé se comporte comme un fil de connexion."),
(2, "Si UAB = 9 V, alors UBA vaut :", "−9 V", "9 V", "0 V", "18 V",
 "Inverser l'ordre des lettres change le signe de la tension."),
(2, "Une tension de 1,2 kV correspond à :", "1 200 V", "120 V", "12 V", "0,0012 V",
 "1 kV = 1 000 V, donc 1,2 kV = 1 200 V."),
(2, "Deux lampes en dérivation sont branchées aux bornes d'une batterie de 12 V. La tension aux bornes de chaque lampe vaut :", "12 V", "6 V", "24 V", "0 V",
 "Des dipôles en dérivation ont la même tension à leurs bornes."),
(3, "Dans ce circuit série, la tension U2 aux bornes de la lampe L2 vaut :", "3,5 V", "8,5 V", "2,5 V", "6 V",
 "Additivité : UPN = U1 + U2, donc U2 = 6 − 2,5 = 3,5 V.", "pc2s-circuit-tensions"),
(3, "Trois lampes identiques en série sont alimentées par une batterie de 12 V. La tension aux bornes de chaque lampe vaut :", "4 V", "12 V", "36 V", "3 V",
 "Les trois tensions identiques s'ajoutent : 3 U = 12 V, donc U = 4 V."),
(3, "À l'oscilloscope, une tension continue dévie le spot de 4 divisions avec une sensibilité de 2 V/div. Cette tension vaut :", "8 V", "2 V", "0,5 V", "6 V",
 "U = 2 V/div × 4 div = 8 V."),
(4, "Une lampe porte l'indication « 6 V ». On la branche seule sur une batterie de 12 V. Elle risque de :", "griller, car la tension est trop forte", "briller faiblement", "fonctionner normalement", "ne pas s'allumer du tout car la tension est trop faible",
 "12 V est le double de sa tension nominale : le filament surchauffe."),
(4, "Un générateur de 9 V alimente une lampe et un moteur en série ; la tension aux bornes du moteur vaut 5,5 V. Celle de la lampe vaut :", "3,5 V", "14,5 V", "5,5 V", "9 V",
 "UPN = Ulampe + Umoteur, donc Ulampe = 9 − 5,5 = 3,5 V."),
]),
dict(
nom="Étude expérimentale de quelques dipôles passifs (série A)",
niveaux=["2nde A"],
fiche="""## Dipôle et caractéristique
• Un dipôle est un composant à deux bornes. Un dipôle passif ne fait circuler aucun courant tout seul : sans courant, la tension à ses bornes est nulle.
• Sa caractéristique est la courbe U = f(I) (ou I = f(U)) tracée à partir de mesures (ampèremètre en série, voltmètre en dérivation, générateur réglable).
• La caractéristique d'un dipôle passif passe par l'origine.

## Le résistor (conducteur ohmique)
• Caractéristique : droite passant par l'origine. Loi d'Ohm : U = R × I (U en V, I en A, R en ohms Ω).
• R se mesure directement avec un ohmmètre, hors du circuit. 1 kΩ = 1 000 Ω.
• Le résistor est symétrique : il fonctionne de la même manière dans les deux sens.
[[schema:loi-ohm|Caractéristique d'un résistor]]
• Résistors en série : Réq = R1 + R2. Deux résistors identiques R en dérivation : Réq = R / 2.

## La lampe à incandescence
Caractéristique courbée, passant par l'origine : la lampe ne suit pas la loi d'Ohm (son filament chauffe et sa résistance augmente).

## La diode
• Dipôle polarisé, non symétrique : il laisse passer le courant dans un seul sens (sens passant) quand la tension dépasse sa tension de seuil (≈ 0,6 V) ; dans l'autre sens (sens bloqué), I = 0.
• La diode électroluminescente (DEL) émet de la lumière dans le sens passant ; on la protège par un résistor en série.
[[schema:pc2s-diode|Caractéristique d'une diode]]

## Dipôles sensibles
• Photorésistance : sa résistance diminue quand l'éclairement augmente (éclairage automatique).
• Thermistance (CTN) : sa résistance diminue quand la température augmente (thermomètre électronique).

## Exemple résolu
Un résistor est traversé par 0,2 A sous 10 V : R = U / I = 10 / 0,2 = 50 Ω.

## Pièges à éviter
• Appliquer U = R × I avec I en ampères (convertir les mA).
• La loi d'Ohm ne s'applique pas à une lampe ni à une diode.""",
questions=[
(1, "La loi d'Ohm relie la tension U, l'intensité I et la résistance R d'un résistor par :", "U = R × I", "U = R + I", "I = U × R", "R = U + I",
 "Pour un résistor, la tension est proportionnelle à l'intensité."),
(1, "L'unité de la résistance électrique est :", "l'ohm (Ω)", "le volt (V)", "l'ampère (A)", "le coulomb (C)",
 "La résistance s'exprime en ohms, symbole Ω."),
(1, "On mesure directement la résistance d'un résistor, hors circuit, avec :", "un ohmmètre", "un voltmètre", "un pH-mètre", "un oscilloscope",
 "L'ohmmètre (ou le multimètre en position Ω) mesure la résistance."),
(2, "D'après cette caractéristique, quelle tension correspond à une intensité de 0,3 A ?", "6 V", "3 V", "0,3 V", "20 V",
 "Lecture sur la droite (ou U = 20 × 0,3) : U = 6 V.", "loi-ohm"),
(2, "Un résistor de 100 Ω est traversé par un courant de 0,1 A. La tension à ses bornes vaut :", "10 V", "1 000 V", "100,1 V", "0,001 V",
 "U = R × I = 100 × 0,1 = 10 V."),
(2, "Une diode branchée dans le sens bloqué :", "ne laisse pas passer le courant", "laisse passer un courant très intense", "se comporte comme un fil", "émet toujours de la lumière",
 "Dans le sens bloqué, I = 0.", "pc2s-diode"),
(2, "La caractéristique d'une lampe à incandescence est :", "une courbe passant par l'origine", "une droite passant par l'origine", "une droite horizontale", "une courbe ne passant pas par l'origine",
 "La lampe est un dipôle passif non linéaire : sa caractéristique est courbée."),
(3, "Un résistor soumis à une tension de 9 V est traversé par 0,3 A. Sa résistance vaut :", "30 Ω", "2,7 Ω", "0,03 Ω", "9,3 Ω",
 "R = U / I = 9 / 0,3 = 30 Ω."),
(3, "Deux résistors de 220 Ω et 330 Ω sont montés en série. La résistance équivalente vaut :", "550 Ω", "110 Ω", "132 Ω", "275 Ω",
 "En série, les résistances s'additionnent : 220 + 330 = 550 Ω."),
(3, "Dans un éclairage public automatique, le composant qui détecte la baisse de lumière est :", "une photorésistance", "une thermistance", "une diode bloquée", "un interrupteur ordinaire",
 "La résistance d'une photorésistance varie avec l'éclairement."),
(3, "On place un résistor en série avec une diode électroluminescente (DEL) pour :", "limiter l'intensité du courant qui la traverse", "augmenter la tension à ses bornes", "inverser le sens du courant", "mesurer la tension",
 "Sans résistor de protection, l'intensité serait trop grande et détruirait la DEL."),
(4, "Un résistor de 1,5 kΩ est traversé par un courant de 4 mA. La tension à ses bornes vaut :", "6 V", "6 000 V", "0,006 V", "375 V",
 "U = R × I = 1 500 × 0,004 = 6 V."),
]),
dict(
nom="Étude expérimentale d'un dipôle actif. Point de fonctionnement (série A)",
niveaux=["2nde A"],
fiche="""## Dipôle actif
• Un dipôle actif peut faire circuler un courant dans un circuit : pile, batterie, photopile (panneau solaire), dynamo.
• Même quand il ne débite pas (I = 0), il existe une tension à ses bornes : sa caractéristique ne passe pas par l'origine.

## Caractéristique d'une pile
On branche la pile sur un résistor réglable (rhéostat), un ampèremètre en série et un voltmètre aux bornes de la pile. Quand I augmente, la tension U aux bornes de la pile diminue.
La caractéristique est une droite décroissante : U = E − r × I.
• E : force électromotrice (f.é.m.) en volts, tension à vide (lue pour I = 0).
• r : résistance interne en ohms ; r × I est la « chute de tension » dans la pile.
• Intensité de court-circuit (U = 0) : Icc = E / r. Le court-circuit use la pile très vite et peut la faire chauffer.

## Point de fonctionnement
• Quand une pile alimente un résistor R, le circuit fonctionne en un point P unique : l'intersection des caractéristiques de la pile et du résistor.
• On lit P sur le graphique ; on peut aussi le calculer : U = E − r × I et U = R × I donnent I = E / (R + r).
[[schema:pc2c-caracteristique-generateur|Caractéristiques d'une pile (orange) et d'un résistor (bleu)]]

## Associer des piles en série
Borne + de l'une reliée à la borne − de la suivante : les f.é.m. s'additionnent (deux piles de 1,5 V donnent 3 V), ainsi que les résistances internes.

## Exemple résolu
Pile E = 9 V, r = 1 Ω, débitant 0,5 A : U = 9 − 1 × 0,5 = 8,5 V. Court-circuit : Icc = 9 / 1 = 9 A.

## Pièges à éviter
• E se lit sur l'axe des tensions, à I = 0 ; Icc se lit sur l'axe des intensités, à U = 0.
• La tension aux bornes d'une pile qui débite est inférieure à sa f.é.m.
• Ne jamais relier directement les deux bornes d'une pile par un fil.""",
questions=[
(1, "Lequel de ces dipôles est un dipôle actif ?", "une pile", "une lampe", "un résistor", "une diode",
 "Seule la pile peut faire circuler un courant ; les autres sont passifs."),
(1, "La caractéristique d'un dipôle actif :", "ne passe pas par l'origine", "passe toujours par l'origine", "est toujours une droite croissante", "est une droite verticale",
 "À I = 0, la tension à ses bornes n'est pas nulle (elle vaut E)."),
(1, "La force électromotrice E d'une pile se mesure avec un voltmètre :", "lorsque la pile ne débite pas de courant", "lorsque la pile est en court-circuit", "branché en série avec la pile", "lorsque la pile alimente une lampe",
 "À vide (I = 0), U = E."),
(2, "Quand l'intensité débitée par une pile augmente, la tension à ses bornes :", "diminue", "augmente", "reste toujours égale à E", "devient négative",
 "U = E − r × I : plus I est grand, plus U est petit."),
(2, "Une pile (E = 9 V ; r = 1 Ω) débite 0,5 A. La tension à ses bornes vaut :", "8,5 V", "9,5 V", "9 V", "4,5 V",
 "U = E − r × I = 9 − 0,5 = 8,5 V."),
(2, "D'après ce graphique, la f.é.m. E de la pile vaut :", "6 V", "4 V", "2 V", "1 V",
 "E se lit sur l'axe des tensions pour I = 0 : 6 V.", "pc2c-caracteristique-generateur"),
(2, "Deux piles de 1,5 V sont associées en série (+ de l'une relié au − de l'autre). La f.é.m. de l'ensemble vaut :", "3 V", "1,5 V", "0,75 V", "2,25 V",
 "En série, les f.é.m. s'additionnent : 1,5 + 1,5 = 3 V."),
(3, "Sur ce graphique, l'intensité de court-circuit de la pile vaut :", "6 A", "2 A", "4 A", "0 A",
 "Icc se lit pour U = 0, sur l'axe des intensités : 6 A.", "pc2c-caracteristique-generateur"),
(3, "D'après ce graphique, la résistance du résistor (droite bleue) vaut :", "2 Ω", "0,5 Ω", "4 Ω", "8 Ω",
 "Au point P, U = 4 V et I = 2 A : R = U / I = 4 / 2 = 2 Ω.", "pc2c-caracteristique-generateur"),
(3, "Une pile (E = 4,5 V ; r = 0,5 Ω) est mise en court-circuit. L'intensité de court-circuit vaut :", "9 A", "2,25 A", "5 A", "4 A",
 "Icc = E / r = 4,5 / 0,5 = 9 A."),
(3, "Le point de fonctionnement d'un circuit pile + résistor est :", "l'intersection des caractéristiques de la pile et du résistor", "le point où la caractéristique de la pile coupe l'axe des tensions", "toujours l'origine du repère", "le point où I est maximale",
 "C'est le seul point qui convient à la fois à la pile et au résistor."),
(4, "D'après ce graphique, au point de fonctionnement P, la pile débite une intensité de :", "2 A", "4 A", "6 A", "3 A",
 "P est l'intersection des deux caractéristiques ; on lit I = 2 A (et U = 4 V) sur l'axe des intensités.", "pc2c-caracteristique-generateur"),
]),
dict(
nom="Le transistor : un amplificateur de courant. La chaîne électronique",
niveaux=["2nde C"],
fiche="""## Le transistor NPN
• Composant électronique à trois bornes : la base B, le collecteur C et l'émetteur E.
• Symbole : la flèche est portée par l'émetteur ; pour un NPN, elle sort du transistor.
[[schema:pc2s-transistor-npn|Transistor NPN et ses trois courants]]
• En fonctionnement normal, le courant entre par la base (IB) et par le collecteur (IC) et sort par l'émetteur (IE).

## Relations entre les intensités
• Loi des nœuds appliquée au transistor : IE = IB + IC.
• Effet transistor (amplification) : IC = β × IB, où β est le coefficient d'amplification en courant (sans unité, souvent entre 100 et 300).
• Un faible courant de base commande un courant de collecteur beaucoup plus intense : le transistor est un amplificateur de courant. Comme IB est très petit, IE ≈ IC.
• Le transistor ne crée pas d'énergie : elle est fournie par le générateur du circuit.

## Transistor bloqué ou passant
• Bloqué : IB = 0, donc IC = 0 ; entre C et E, il se comporte comme un interrupteur ouvert.
• Passant : IB ≠ 0, un courant IC circule ; quand IB est assez grand, IC atteint sa valeur maximale fixée par le circuit (transistor saturé) et le transistor se comporte comme un interrupteur fermé.
• Le transistor est donc un interrupteur commandé par le courant de base.
[[schema:pc2s-transistor-interrupteur|Le transistor utilisé en interrupteur commandé]]
• Le résistor RB limite le courant de base ; RC protège la DEL.

## La chaîne électronique
Capteur → traitement → actionneur.
• Capteur : transforme une grandeur physique en signal électrique (photorésistance pour la lumière, thermistance pour la température, microphone pour le son).
• Traitement : le transistor (ou un circuit intégré) amplifie ou commande.
• Actionneur : produit l'effet voulu (lampe, DEL, moteur, sonnerie, haut-parleur).
Ex. : éclairage automatique ; à la tombée de la nuit, la photorésistance commande la base et le transistor allume la lampe.

## Exemple résolu
β = 150 et IB = 0,2 mA : IC = 150 × 0,2 = 30 mA ; IE = 0,2 + 30 = 30,2 mA.

## Pièges à éviter
• IC = β × IB, et non IB = β × IC.
• Garder les mêmes unités (mA) pour IB, IC et IE.
• Si IB = 0, aucun courant de collecteur ne circule.""",
questions=[
(1, "Les trois bornes d'un transistor s'appellent :", "base, collecteur et émetteur", "anode, cathode et grille", "phase, neutre et terre", "entrée, sortie et masse",
 "B : base ; C : collecteur ; E : émetteur."),
(1, "Sur le symbole d'un transistor NPN, la flèche est portée par :", "l'émetteur", "la base", "le collecteur", "aucune des trois bornes",
 "La flèche est sur l'émetteur ; pour un NPN, elle est dirigée vers l'extérieur."),
(1, "Dans une chaîne électronique, l'ordre des éléments est :", "capteur → traitement → actionneur", "actionneur → traitement → capteur", "traitement → capteur → actionneur", "capteur → actionneur → traitement",
 "Le capteur détecte, le traitement décide ou amplifie, l'actionneur agit."),
(2, "Sur ce schéma, IB = 0,2 mA et IC = 20 mA. L'intensité IE vaut :", "20,2 mA", "19,8 mA", "20 mA", "4 mA",
 "IE = IB + IC = 0,2 + 20 = 20,2 mA.", "pc2s-transistor-npn"),
(2, "Un transistor a IB = 1 mA et IC = 150 mA. Son coefficient d'amplification β vaut :", "150", "151", "149", "0,0067",
 "β = IC / IB = 150 / 1 = 150."),
(2, "Un transistor de coefficient β = 100 reçoit un courant de base IB = 0,5 mA. Le courant de collecteur vaut :", "50 mA", "5 mA", "100,5 mA", "0,005 mA",
 "IC = β × IB = 100 × 0,5 = 50 mA."),
(2, "Un transistor est bloqué lorsque :", "son courant de base est nul", "son courant de collecteur est maximal", "son courant de base est très grand", "la tension du générateur est très grande",
 "Si IB = 0, alors IC = 0 : le transistor se comporte comme un interrupteur ouvert."),
(3, "Dans ce montage, l'interrupteur K est ouvert. La DEL :", "est éteinte, car le transistor est bloqué", "brille, car le générateur est branché", "brille faiblement, car IB est petit", "grille, car IC devient trop grand",
 "K ouvert : IB = 0, donc IC = 0 et aucun courant ne traverse la DEL.", "pc2s-transistor-interrupteur"),
(3, "On dit que le transistor est un amplificateur de courant car :", "un faible courant de base commande un courant de collecteur beaucoup plus intense", "il fabrique de l'énergie électrique", "il augmente la tension du générateur", "le courant de base est toujours supérieur au courant de collecteur",
 "IC = β × IB avec β de l'ordre de 100 ; l'énergie vient du générateur."),
(3, "Dans un éclairage public qui s'allume automatiquement la nuit, le capteur est :", "la photorésistance", "la lampe", "le transistor", "le générateur",
 "La photorésistance détecte la baisse de lumière ; la lampe est l'actionneur."),
(3, "Une alarme sonne quand la température d'une pièce devient trop élevée. L'actionneur est :", "la sonnerie", "la thermistance", "le transistor", "le résistor de base",
 "La thermistance est le capteur, le transistor assure le traitement, la sonnerie agit."),
(4, "Un transistor a un coefficient β = 200 et reçoit IB = 0,1 mA. L'intensité du courant d'émetteur vaut :", "20,1 mA", "20 mA", "200,1 mA", "2,01 mA",
 "IC = 200 × 0,1 = 20 mA ; IE = IB + IC = 0,1 + 20 = 20,1 mA."),
]),
]
