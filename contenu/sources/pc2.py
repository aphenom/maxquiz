NIVEAU, MATIERE = "2nde A", "Physique-Chimie"
NIVEAUX = ["2nde A", "2nde C"]

CHAPITRES = [
dict(
nom="L'élément chimique",
fiche="""## Mise en évidence : l'élément cuivre
On peut faire « voyager » le cuivre d'une espèce chimique à une autre :
• cuivre métal (rouge) chauffé à l'air → oxyde de cuivre II, solide noir : 2 Cu + O₂ → 2 CuO ;
• oxyde de cuivre II chauffé avec du carbone → cuivre métal et dioxyde de carbone : 2 CuO + C → 2 Cu + CO₂ ;
• lame de fer dans une solution bleue d'ions cuivre II → dépôt rouge de cuivre, la solution devient verte (ions Fe²⁺) : Cu²⁺ + Fe → Cu + Fe²⁺.
Le cuivre ne disparaît jamais : il change seulement de forme (métal, oxyde, ion).

## L'élément chimique
• Un élément chimique est ce qui est commun à un corps simple et à tous ses composés (métal, oxyde, ion…).
• Au cours d'une réaction chimique, les éléments se conservent : aucun élément ne disparaît, aucun n'apparaît.
• On connaît aujourd'hui 118 éléments chimiques ; certains sont naturels, d'autres fabriqués en laboratoire.

## Corps simples et corps composés
• Corps simple : formé d'un seul élément. Ex. : H₂, O₂, O₃, Cu, Fe, Ne.
• Corps composé : formé de plusieurs éléments. Ex. : H₂O, CO₂, NH₃, CH₄, CuO.

## Le symbole d'un élément
• Une lettre majuscule, parfois suivie d'une minuscule : C (carbone), O (oxygène), N (azote), S (soufre), Ca (calcium), Cl (chlore), Co (cobalt).
• Certains symboles viennent du nom latin ou ancien : Na (sodium), K (potassium), Fe (fer), Cu (cuivre), Ag (argent), Au (or), Hg (mercure), Pb (plomb), Sn (étain).

## Exemple résolu
On chauffe du sucre (saccharose) : il reste du charbon (élément carbone) et de la vapeur d'eau se dégage (éléments hydrogène et oxygène). Le sucre contient donc C, H et O : sa formule est C₁₂H₂₂O₁₁.

## Méthode : lire une formule
Repérer chaque majuscule : c'est un nouvel élément. Dans C₂H₆O (alcool) : 3 éléments (C, H, O) et 9 atomes.

## Pièges à éviter
• Ne pas confondre l'élément (le cuivre « en général ») et le corps simple (le métal cuivre).
• Co (cobalt) et CO (monoxyde de carbone) sont différents : la 2e lettre d'un symbole est toujours une minuscule.
• Mg (magnésium) ≠ Mn (manganèse) ; Ag (argent) ≠ Ar (argon).""",
questions=[
(1, "Ce qui est commun au cuivre métal, à l'oxyde de cuivre II et aux ions cuivre II s'appelle :", "l'élément cuivre", "le corps simple cuivre", "la molécule de cuivre", "le mélange cuivre",
 "L'élément cuivre est présent dans toutes ces espèces ; le corps simple, c'est seulement le métal."),
(1, "Le symbole de l'élément sodium est :", "Na", "So", "S", "Sd",
 "Na vient du nom latin natrium ; S est le symbole du soufre."),
(1, "Lequel de ces corps est un corps simple ?", "le dioxygène O₂", "l'eau H₂O", "le méthane CH₄", "l'ammoniac NH₃",
 "O₂ ne contient qu'un seul élément (l'oxygène) ; les autres en contiennent deux."),
(2, "Un corps composé est constitué :", "de plusieurs éléments chimiques différents", "d'un seul élément chimique", "uniquement d'atomes de carbone", "uniquement d'atomes métalliques",
 "Ex. : l'eau H₂O contient les éléments hydrogène et oxygène."),
(2, "Quand on chauffe du cuivre à l'air, il se recouvre d'une couche noire de :", "oxyde de cuivre II, CuO", "sulfate de cuivre II", "chlorure de cuivre", "cuivre métal pur",
 "Le cuivre réagit avec le dioxygène de l'air : 2 Cu + O₂ → 2 CuO (solide noir)."),
(2, "Une lame de fer plongée dans une solution bleue d'ions Cu²⁺ se recouvre d'un dépôt rouge. Ce dépôt est :", "du cuivre métal", "du fer métal", "du soufre", "de l'oxyde de cuivre II",
 "Cu²⁺ + Fe → Cu + Fe²⁺ : les ions cuivre II deviennent du cuivre métal, de couleur rouge."),
(2, "Combien d'éléments chimiques différents la formule du glucose C₆H₁₂O₆ contient-elle ?", "3", "6", "24", "12",
 "Trois symboles différents : C, H et O. 24 est le nombre total d'atomes."),
(2, "Le symbole de l'élément potassium est :", "K", "P", "Po", "Pt",
 "K vient du latin kalium ; P est le phosphore, Po le polonium, Pt le platine."),
(3, "On chauffe du sucre : il reste du charbon et de la vapeur d'eau se dégage. Le sucre contient donc les éléments :", "carbone, hydrogène et oxygène", "carbone seulement", "hydrogène et oxygène seulement", "carbone, azote et soufre",
 "Le charbon révèle le carbone, l'eau révèle l'hydrogène et l'oxygène."),
(3, "Le sulfure de fer, l'oxyde de fer II et le fer métal ont en commun :", "l'élément fer", "l'élément soufre", "l'élément oxygène", "le même corps simple",
 "Seul le fer est présent dans les trois espèces."),
(3, "Lors de la réaction Cu²⁺ + Fe → Cu + Fe²⁺, l'élément cuivre :", "se conserve : il passe de l'ion Cu²⁺ au métal Cu", "disparaît", "se transforme en élément fer", "est créé par la réaction",
 "Les éléments se conservent au cours d'une réaction chimique."),
(4, "Quel couple nom – symbole est correct ?", "mercure : Hg", "argent : Ar", "or : Or", "plomb : Po",
 "Argent : Ag (Ar est l'argon) ; or : Au ; plomb : Pb (Po est le polonium)."),
]),
dict(
nom="Structure de l'atome",
fiche="""## Constituants de l'atome
Un atome est formé d'un noyau très petit entouré d'électrons.
• Électron : charge −e, masse me ≈ 9,1 × 10⁻³¹ kg (e = 1,6 × 10⁻¹⁹ C, charge élémentaire).
• Le noyau contient des nucléons : protons (charge +e) et neutrons (charge nulle), de masse ≈ 1,67 × 10⁻²⁷ kg chacun (environ 1836 fois celle de l'électron).
[[schema:pc2-modele-atome|Modèle de l'atome de sodium (Z = 11) : noyau et couches électroniques]]

## Notation du noyau : ᴬ_Z X
• Z : numéro atomique = nombre de protons (= nombre d'électrons de l'atome).
• A : nombre de masse = nombre de nucléons. Nombre de neutrons : N = A − Z.
• L'atome est électriquement neutre : autant d'électrons que de protons. Charge du noyau : Q = Z × e.
• Isotopes : atomes de même Z mais de A différents (¹²₆C, ¹³₆C, ¹⁴₆C). Un élément chimique est caractérisé par Z.

## Masse et dimensions
• Masse de l'atome ≈ masse du noyau ≈ A × 1,67 × 10⁻²⁷ kg (les électrons sont très légers).
• Le rayon de l'atome est environ 100 000 fois celui du noyau : l'atome est essentiellement vide (structure lacunaire).

## Structure électronique
• Les électrons se répartissent sur des couches K, L, M… (de la plus proche du noyau à la plus éloignée).
• Une couche n contient au maximum 2n² électrons : K : 2 ; L : 8 ; M : 18 (mais 8 au plus comme couche externe pour Z ≤ 18).
• On remplit K, puis L, puis M. La dernière couche occupée est la couche externe.
Ex. : Al (Z = 13) : K² L⁸ M³ ; O (Z = 8) : K² L⁶.

## Représentation de Lewis d'un atome
On écrit le symbole entouré des électrons de la couche externe : un point = un électron célibataire, un tiret = un doublet (2 électrons).
[[schema:pc2-lewis-atomes|Représentations de Lewis de quelques atomes]]

## Exemple résolu
³⁵₁₇Cl : 17 protons, 35 − 17 = 18 neutrons, 17 électrons. Formule électronique : K² L⁸ M⁷ (7 électrons externes).

## Pièges à éviter
• A n'est pas le nombre de neutrons : N = A − Z.
• Ne pas mettre plus de 2 électrons sur K ni plus de 8 sur L.""",
questions=[
(1, "Le noyau d'un atome contient :", "des protons et des neutrons", "des électrons et des protons", "uniquement des électrons", "des électrons et des neutrons",
 "Les électrons sont autour du noyau ; protons et neutrons (nucléons) sont dans le noyau."),
(1, "Le numéro atomique Z d'un atome est :", "le nombre de protons de son noyau", "le nombre de neutrons de son noyau", "le nombre de nucléons de son noyau", "le nombre de couches électroniques",
 "Z = nombre de protons ; A = nombre de nucléons."),
(2, "Le noyau ³⁵₁₇Cl contient :", "17 protons et 18 neutrons", "17 protons et 35 neutrons", "35 protons et 17 neutrons", "18 protons et 17 neutrons",
 "Z = 17 protons ; N = A − Z = 35 − 17 = 18 neutrons."),
(2, "Un atome est électriquement neutre car :", "il a autant d'électrons que de protons", "il a autant de neutrons que de protons", "ses électrons n'ont pas de charge", "son noyau n'a pas de charge",
 "Les charges −e des Z électrons compensent les charges +e des Z protons."),
(2, "¹²₆C, ¹³₆C et ¹⁴₆C sont :", "des isotopes du carbone", "trois éléments chimiques différents", "des ions du carbone", "des molécules de carbone",
 "Même Z (6), nombres de masse différents : ce sont des isotopes du même élément."),
(2, "La couche L peut contenir au maximum :", "8 électrons", "2 électrons", "18 électrons", "32 électrons",
 "Couche n = 2 : 2n² = 2 × 4 = 8 électrons."),
(2, "D'après le modèle de l'atome de sodium, combien d'électrons sa couche externe contient-elle ?", "1", "2", "8", "11",
 "K² L⁸ M¹ : la couche externe M porte 1 électron.", "pc2-modele-atome"),
(3, "La formule électronique de l'aluminium (Z = 13) est :", "K² L⁸ M³", "K² L¹¹", "K³ L⁸ M²", "K² L⁸ M¹ N²",
 "On remplit K (2), puis L (8), puis M avec les 3 électrons restants."),
(3, "Dans la représentation de Lewis de l'oxygène (Z = 8), on dessine autour du symbole :", "2 doublets et 2 électrons célibataires", "4 électrons célibataires", "3 doublets et 1 électron célibataire", "4 doublets",
 "K² L⁶ : 6 électrons externes = 2 doublets + 2 électrons célibataires.", "pc2-lewis-atomes"),
(3, "La charge du noyau de l'atome d'oxygène ¹⁶₈O vaut (e = 1,6 × 10⁻¹⁹ C) :", "1,28 × 10⁻¹⁸ C", "1,6 × 10⁻¹⁹ C", "−1,28 × 10⁻¹⁸ C", "2,56 × 10⁻¹⁸ C",
 "Q = Z × e = 8 × 1,6 × 10⁻¹⁹ = 1,28 × 10⁻¹⁸ C (on compte les protons, pas les 16 nucléons)."),
(3, "Le rayon d'un atome est environ 100 000 fois celui de son noyau. On dit que la structure de l'atome est :", "lacunaire", "compacte", "pleine", "cristalline",
 "L'atome est essentiellement constitué de vide."),
(4, "Le noyau d'un atome porte une charge de 2,72 × 10⁻¹⁸ C (e = 1,6 × 10⁻¹⁹ C). Cet atome est :", "le chlore (Z = 17)", "le soufre (Z = 16)", "l'argon (Z = 18)", "le sodium (Z = 11)",
 "Z = Q / e = 2,72 × 10⁻¹⁸ / 1,6 × 10⁻¹⁹ = 17 : c'est le chlore."),
(4, "Masse approximative d'un atome de carbone ¹²₆C (masse d'un nucléon ≈ 1,67 × 10⁻²⁷ kg) :", "2,0 × 10⁻²⁶ kg", "1,0 × 10⁻²⁶ kg", "2,0 × 10⁻²⁷ kg", "1,67 × 10⁻²⁷ kg",
 "m ≈ A × mnucléon = 12 × 1,67 × 10⁻²⁷ ≈ 2,0 × 10⁻²⁶ kg."),
]),
dict(
nom="Classification périodique des éléments chimiques",
fiche="""## Présentation du tableau
• Tableau à double entrée : les lignes sont les périodes, les colonnes sont les groupes (ou familles).
• Le tableau complet a 7 périodes et 18 colonnes ; en Seconde, on utilise un tableau simplifié de 4 périodes et 8 colonnes.
• Chaque case donne le numéro atomique Z, le symbole, le nom (et souvent la masse molaire).
[[schema:pc2-tableau-periodique|Tableau simplifié : 4 périodes, 8 colonnes]]

## Règles de construction
• Règle 1 : les éléments sont rangés par numéro atomique Z croissant (une case par élément ; les isotopes sont dans la même case).
• Règle 2 : une période correspond au remplissage d'une couche : 1re période → K, 2e → L, 3e → M.
• Règle 3 : les éléments d'une même colonne ont le même nombre d'électrons sur la couche externe.
• Remarque : à partir de Z = 19 (potassium), la couche N commence à se remplir avant que M soit complète.

## Méthode : placer un élément
1) Écrire la formule électronique. 2) Le numéro de la couche externe donne la période. 3) Le nombre d'électrons externes donne la colonne.
Ex. : S (Z = 16) : K² L⁸ M⁶ → 3e période, 6e colonne. F (Z = 9) : K² L⁷ → 2e période, 7e colonne.

## Quelques familles
• Métaux alcalins (1re colonne, sauf H) : Li, Na, K… 1 électron externe ; métaux mous, très réactifs, réagissent vivement avec l'eau.
• Alcalino-terreux (2e colonne) : Be, Mg, Ca… 2 électrons externes ; réactifs.
• Halogènes (7e colonne ; colonne 17 du tableau complet) : F, Cl, Br, I… 7 électrons externes ; corps simples diatomiques (Cl₂).
• Gaz rares ou nobles (8e colonne ; colonne 18) : He, Ne, Ar, Kr… couche externe saturée (2 pour He, 8 pour les autres) ; gaz monoatomiques très peu réactifs.

## Intérêt
Les éléments d'une même famille ont des propriétés chimiques voisines : connaître la place d'un élément permet de prévoir son comportement.

## Repère historique
Mendeleïev (1869) classa les éléments par masse croissante en laissant des cases vides pour des éléments encore inconnus ; on les classe aujourd'hui par Z croissant.

## Pièges à éviter
• Période = ligne ; groupe = colonne.
• L'hydrogène est dans la 1re colonne mais n'est pas un métal alcalin.""",
questions=[
(1, "Dans le tableau de classification périodique, les lignes s'appellent :", "des périodes", "des groupes", "des familles", "des couches",
 "Lignes = périodes ; colonnes = groupes ou familles."),
(1, "Dans le tableau, les éléments sont rangés par :", "numéro atomique Z croissant", "nombre de neutrons croissant", "ordre alphabétique", "masse volumique croissante",
 "C'est la règle 1 de la classification actuelle."),
(2, "Les éléments d'une même colonne ont le même :", "nombre d'électrons sur la couche externe", "nombre de couches électroniques", "numéro atomique", "nombre de neutrons",
 "C'est la règle 3 ; le nombre de couches est commun aux éléments d'une même période."),
(2, "Le magnésium (Z = 12) se trouve :", "à la 3e période, 2e colonne", "à la 2e période, 3e colonne", "à la 2e période, 2e colonne", "à la 1re période, 2e colonne",
 "K² L⁸ M² : couche externe M (3e période) avec 2 électrons (2e colonne)."),
(2, "Le fluor, le chlore et le brome appartiennent à la famille des :", "halogènes", "gaz rares", "métaux alcalins", "alcalino-terreux",
 "Ils ont 7 électrons externes : c'est la famille des halogènes."),
(2, "Combien d'éléments compte la 2e période ?", "8", "2", "18", "10",
 "La 2e période correspond au remplissage de la couche L : de Li (Z = 3) à Ne (Z = 10), soit 8 éléments."),
(2, "Les gaz rares sont très peu réactifs car :", "leur couche externe est saturée", "leur noyau ne contient pas de neutrons", "ils n'ont pas d'électrons", "ils sont tous liquides",
 "Une couche externe complète (8 électrons, ou 2 pour He) est très stable."),
(3, "Quel élément du tableau se trouve à la 2e période et à la 6e colonne ?", "l'oxygène (Z = 8)", "le soufre (Z = 16)", "le carbone (Z = 6)", "le néon (Z = 10)",
 "2e période : couche externe L ; 6e colonne : 6 électrons externes → K² L⁶, Z = 8.", "pc2-tableau-periodique"),
(3, "Le potassium (Z = 19) a pour structure K² L⁸ M⁸ N¹. Il appartient à :", "la famille des alcalins, 4e période", "la famille des halogènes, 4e période", "la famille des alcalins, 3e période", "la famille des gaz rares, 4e période",
 "Couche externe N (4e période) avec 1 électron : 1re colonne, métaux alcalins."),
(3, "Le sodium réagit vivement avec l'eau. On peut prévoir un comportement semblable pour :", "le potassium", "le chlore", "l'argon", "le carbone",
 "Na et K sont dans la même famille (alcalins) : propriétés chimiques voisines."),
(4, "Un élément X a 3 couches électroniques occupées et 5 électrons sur sa couche externe. X est :", "le phosphore (Z = 15)", "l'azote (Z = 7)", "le soufre (Z = 16)", "le bore (Z = 5)",
 "K² L⁸ M⁵ : Z = 2 + 8 + 5 = 15, c'est le phosphore (3e période, 5e colonne)."),
(4, "Un ion X²⁺ a la structure électronique K² L⁸. L'élément X se trouve :", "à la 3e période, 2e colonne (magnésium)", "à la 2e période, 8e colonne (néon)", "à la 2e période, 2e colonne (béryllium)", "à la 3e période, 6e colonne (soufre)",
 "L'ion a 10 électrons et a perdu 2 électrons : l'atome en a 12 (K² L⁸ M²), c'est le magnésium."),
]),
dict(
nom="Ions et molécules",
fiche="""## Règles du duet et de l'octet
Les gaz rares sont stables (couche externe saturée). Au cours des réactions, les autres atomes tendent à acquérir la structure du gaz rare le plus proche :
• règle de l'octet : 8 électrons sur la couche externe ;
• règle du duet (H, Li, Be) : 2 électrons sur la couche K (structure de l'hélium).
Pour cela, l'atome perd, gagne ou met en commun des électrons.

## Les ions monoatomiques
Un ion est un atome (ou groupe d'atomes) qui a perdu ou gagné des électrons. Le noyau ne change pas.
• Cation (ion positif) : l'atome perd des électrons. Na → Na⁺ ; Mg → Mg²⁺ ; Al → Al³⁺ ; aussi Fe²⁺, Fe³⁺, Cu²⁺.
• Anion (ion négatif) : l'atome gagne des électrons. Cl → Cl⁻ ; F → F⁻ ; O → O²⁻ ; S → S²⁻.
• Nombre d'électrons d'un ion = Z − charge. Ex. : O²⁻ : 8 + 2 = 10 électrons ; Na⁺ : 11 − 1 = 10.

## Ions polyatomiques
NH₄⁺ (ammonium), H₃O⁺ (oxonium), OH⁻ (hydroxyde), NO₃⁻ (nitrate), SO₄²⁻ (sulfate), CO₃²⁻ (carbonate), PO₄³⁻ (phosphate), MnO₄⁻ (permanganate).

## Composés ioniques
Électriquement neutres ; la formule statistique donne les proportions des ions. On nomme l'anion puis le cation.
Ex. : Na⁺ et Cl⁻ → NaCl ; Ca²⁺ et Cl⁻ → CaCl₂ ; Fe³⁺ et O²⁻ → Fe₂O₃ ; Al³⁺ et SO₄²⁻ → Al₂(SO₄)₃ (sulfate d'aluminium).

## Les molécules
• Liaison covalente : mise en commun d'un doublet d'électrons entre deux atomes (chaque atome fournit 1 électron).
• Valence : nombre de liaisons d'un atome : H : 1 ; Cl : 1 ; O : 2 ; N : 3 ; C : 4.
• Liaisons simple, double (O=C=O) ou triple (N≡N). Les doublets non engagés sont des doublets non liants.
• Une molécule est un édifice neutre d'atomes liés par covalence ; sa formule brute indique le nombre d'atomes de chaque élément.
[[schema:pc2-lewis-molecules|Représentations de Lewis de quelques molécules]]

## Géométrie
Les doublets se repoussent au maximum : CH₄ tétraédrique (109°28') ; NH₃ pyramidale (107°) ; H₂O coudée (105°) ; CO₂ linéaire (180°).

## Pièges à éviter
• Un cation a PERDU des électrons (il n'a pas gagné de protons).
• NaCl n'est pas une molécule : c'est la formule statistique d'un composé ionique.""",
questions=[
(1, "Un cation est :", "un ion chargé positivement", "un ion chargé négativement", "un atome neutre", "une molécule neutre",
 "Cation = ion positif ; anion = ion négatif."),
(1, "Selon la règle de l'octet, un atome tend à avoir sur sa couche externe :", "8 électrons", "2 électrons dans tous les cas", "18 électrons", "1 électron",
 "C'est la structure des gaz rares (sauf He, qui a un duet)."),
(2, "L'atome de sodium (K² L⁸ M¹) donne l'ion :", "Na⁺", "Na⁻", "Na²⁺", "Na²⁻",
 "Il perd son unique électron externe et prend la structure du néon."),
(2, "Combien d'électrons possède l'ion O²⁻ (Z = 8) ?", "10", "6", "8", "16",
 "L'atome a 8 électrons et en gagne 2 : 8 + 2 = 10."),
(2, "L'ion SO₄²⁻ s'appelle :", "l'ion sulfate", "l'ion sulfure", "l'ion carbonate", "l'ion nitrate",
 "Sulfure : S²⁻ ; carbonate : CO₃²⁻ ; nitrate : NO₃⁻."),
(2, "La valence de l'atome de carbone dans le méthane CH₄ est :", "4", "1", "2", "3",
 "Le carbone (4 électrons externes) forme 4 liaisons covalentes."),
(3, "La formule statistique du composé formé d'ions Al³⁺ et Cl⁻ est :", "AlCl₃", "Al₃Cl", "AlCl", "Al₂Cl₃",
 "Il faut 3 charges négatives pour compenser 3 charges positives : 1 Al³⁺ pour 3 Cl⁻."),
(3, "D'après les représentations de Lewis, l'atome d'oxygène de la molécule d'eau porte :", "2 doublets non liants", "aucun doublet non liant", "1 doublet non liant", "4 doublets non liants",
 "O a 6 électrons externes : 2 forment les liaisons O–H, les 4 autres forment 2 doublets non liants.", "pc2-lewis-molecules"),
(3, "D'après les représentations de Lewis, dans le dioxyde de carbone, le carbone est lié à chaque oxygène par :", "une liaison double", "une liaison simple", "une liaison triple", "une liaison ionique",
 "O=C=O : le carbone forme 4 liaisons (2 doubles), chaque oxygène 2.", "pc2-lewis-molecules"),
(3, "La molécule de diazote N₂ contient :", "une liaison triple", "une liaison simple", "une liaison double", "deux liaisons doubles",
 "Chaque N (valence 3) partage 3 électrons : N≡N, avec un doublet non liant sur chaque atome."),
(4, "La formule statistique du sulfate d'aluminium (ions Al³⁺ et SO₄²⁻) est :", "Al₂(SO₄)₃", "Al₃(SO₄)₂", "AlSO₄", "Al(SO₄)₃",
 "2 Al³⁺ apportent 6 charges + et 3 SO₄²⁻ apportent 6 charges − : le composé est neutre."),
(4, "La molécule de méthane CH₄ a une forme :", "tétraédrique (angles de 109°28')", "plane carrée (angles de 90°)", "linéaire (angle de 180°)", "coudée (angle de 105°)",
 "Les 4 doublets liants se repoussent au maximum : ils pointent vers les sommets d'un tétraèdre."),
]),
dict(
nom="Mole et grandeurs molaires",
fiche="""## La mole
Pour compter des entités aussi petites que les atomes, on les regroupe par « paquets » comme on compte les œufs par plateaux.
• La mole (symbole mol) est l'unité de quantité de matière n.
• Une mole contient NA = 6,02 × 10²³ entités (atomes, molécules ou ions) : NA est la constante d'Avogadro (mol⁻¹).
• Nombre d'entités : N = n × NA, donc n = N / NA.

## Masse molaire M (en g/mol)
• Masse molaire atomique : lue dans le tableau (H = 1 ; C = 12 ; N = 14 ; O = 16 ; Na = 23 ; Cl = 35,5 ; Ca = 40 ; Fe = 56).
• Masse molaire moléculaire : somme des masses molaires des atomes. M(H₂O) = 2 × 1 + 16 = 18 g/mol ; M(CO₂) = 12 + 2 × 16 = 44 g/mol.
• Masse molaire d'un ion : on ignore la masse des électrons : M(Cl⁻) = 35,5 g/mol ; M(CO₃²⁻) = 60 g/mol.
• Relation : n = m / M (m en g) ; m = n × M.

## Volume molaire des gaz
• Loi d'Avogadro-Ampère : dans les mêmes conditions de température et de pression, une mole de n'importe quel gaz occupe le même volume Vm.
• Vm = 22,4 L/mol dans les conditions normales (0 °C ; 1,013 × 10⁵ Pa) ; Vm ≈ 24 L/mol à 20 °C.
• Pour un gaz : n = V / Vm.

## Densité d'un gaz par rapport à l'air
d = M / 29 (sans unité). Si d > 1, le gaz est plus lourd que l'air ; si d < 1, il est plus léger.
Ex. : butane C₄H₁₀ : M = 58 g/mol, d = 2 (il s'accumule au sol en cas de fuite d'une bouteille de gaz).

## Exemples résolus
• 9 g d'eau : n = 9 / 18 = 0,5 mol, soit N = 0,5 × 6,02 × 10²³ = 3,01 × 10²³ molécules.
• 0,1 mol de dioxygène dans les conditions normales : V = 0,1 × 22,4 = 2,24 L.

## Pièges à éviter
• Toujours préciser l'entité : une mole d'atomes d'oxygène (16 g) ≠ une mole de molécules O₂ (32 g).
• n = V / Vm ne s'applique qu'aux gaz.
• Convertir : 1 kg = 1 000 g ; 1 L = 1 000 mL = 1 000 cm³.""",
questions=[
(1, "L'unité de quantité de matière est :", "la mole (mol)", "le gramme (g)", "le litre (L)", "le gramme par mole (g/mol)",
 "Le gramme mesure une masse, le litre un volume, le g/mol une masse molaire."),
(1, "La constante d'Avogadro vaut environ :", "6,02 × 10²³ mol⁻¹", "6,02 × 10⁻²³ mol⁻¹", "22,4 mol⁻¹", "1,6 × 10⁻¹⁹ mol⁻¹",
 "Une mole contient 6,02 × 10²³ entités."),
(2, "La masse molaire de l'eau H₂O (H = 1 ; O = 16 g/mol) est :", "18 g/mol", "17 g/mol", "34 g/mol", "10 g/mol",
 "M = 2 × 1 + 16 = 18 g/mol."),
(2, "Quantité de matière contenue dans 9 g d'eau (M = 18 g/mol) :", "0,5 mol", "2 mol", "162 mol", "0,2 mol",
 "n = m / M = 9 / 18 = 0,5 mol."),
(2, "3,01 × 10²³ molécules de dioxygène correspondent à :", "0,5 mol", "2 mol", "3,01 mol", "1,81 × 10⁴⁷ mol",
 "n = N / NA = 3,01 × 10²³ / 6,02 × 10²³ = 0,5 mol."),
(2, "Dans les conditions normales (Vm = 22,4 L/mol), 0,5 mol de dihydrogène occupe :", "11,2 L", "22,4 L", "44,8 L", "1 L",
 "V = n × Vm = 0,5 × 22,4 = 11,2 L."),
(3, "Masse de 0,2 mol de chlorure de sodium NaCl (Na = 23 ; Cl = 35,5 g/mol) :", "11,7 g", "58,5 g", "292,5 g", "5,85 g",
 "M = 58,5 g/mol ; m = n × M = 0,2 × 58,5 = 11,7 g."),
(3, "La masse molaire du glucose C₆H₁₂O₆ (C = 12 ; H = 1 ; O = 16 g/mol) est :", "180 g/mol", "29 g/mol", "96 g/mol", "168 g/mol",
 "M = 6 × 12 + 12 × 1 + 6 × 16 = 72 + 12 + 96 = 180 g/mol."),
(3, "La densité du dioxyde de carbone CO₂ (M = 44 g/mol) par rapport à l'air vaut environ :", "1,52 : il est plus lourd que l'air", "0,66 : il est plus léger que l'air", "15 : il est quinze fois plus lourd que l'air", "44 : il est très lourd",
 "d = M / 29 = 44 / 29 ≈ 1,52 > 1."),
(3, "À 20 °C (Vm = 24 L/mol), 4,8 L de dioxygène contiennent :", "0,2 mol", "5 mol", "115,2 mol", "0,5 mol",
 "n = V / Vm = 4,8 / 24 = 0,2 mol."),
(4, "Une bouteille de gaz contient 11,6 kg de butane C₄H₁₀ (M = 58 g/mol). Quantité de matière de butane :", "200 mol", "0,2 mol", "672,8 mol", "2 000 mol",
 "m = 11 600 g ; n = 11 600 / 58 = 200 mol (penser à convertir les kg en g)."),
(4, "Un gaz a une densité d = 2 par rapport à l'air. Sa masse molaire est environ :", "58 g/mol", "14,5 g/mol", "31 g/mol", "2 g/mol",
 "M = 29 × d = 29 × 2 = 58 g/mol (c'est le cas du butane)."),
]),
dict(
nom="Équation-bilan d'une réaction chimique",
fiche="""## Écrire une équation-bilan
Une réaction chimique transforme des réactifs en produits. On la représente par une équation-bilan :
réactifs (à gauche) → produits (à droite). La flèche se lit « donne » ; le « + » se lit « réagit avec » à gauche, « et » à droite.
Ex. : combustion du carbone : C + O₂ → CO₂.

## Conservation de la matière
• Conservation des éléments : chaque élément présent dans les réactifs se retrouve dans les produits, avec le même nombre d'atomes.
• Loi de Lavoisier : la masse totale des produits formés est égale à la masse totale des réactifs consommés.
• On ajuste donc des coefficients stœchiométriques devant les formules (jamais à l'intérieur d'une formule).

## Méthode d'équilibrage
1) Commencer par l'élément qui apparaît dans un seul réactif et un seul produit. 2) Finir par O (ou H). 3) Vérifier élément par élément.
Ex. : CH₄ + 2 O₂ → CO₂ + 2 H₂O ; 2 H₂ + O₂ → 2 H₂O ; 2 Al + 3 S → Al₂S₃ ; 2 C₄H₁₀ + 13 O₂ → 8 CO₂ + 10 H₂O.

## Bilan molaire (stœchiométrie)
Pour a A + b B → c C + d D : n(A) / a = n(B) / b = n(C) / c = n(D) / d (quantités consommées ou formées).
• Proportions stœchiométriques : tous les réactifs sont entièrement consommés.
• Sinon, le réactif limitant (en défaut) est celui pour lequel n / coefficient est le plus petit ; l'autre est en excès.
• Bilan massique : m = n × M. Bilan volumique (gaz, mêmes conditions) : V = n × Vm.

## Exemple résolu
2 H₂ + O₂ → 2 H₂O avec 3 mol de H₂ et 1 mol de O₂.
n(H₂)/2 = 1,5 et n(O₂)/1 = 1 : O₂ est limitant. Il se forme 2 mol d'eau ; H₂ consommé : 2 mol ; il reste 1 mol de H₂.

## Exemple : combustion du méthane
0,1 mol de CH₄ consomme 0,2 mol de O₂ et donne 0,1 mol de CO₂ (4,4 g) et 0,2 mol d'eau (3,6 g).

## Pièges à éviter
• Ne jamais modifier une formule pour équilibrer (H₂O reste H₂O).
• Les coefficients portent sur des quantités de matière (mol), pas directement sur des masses.
• Le bilan volumique n'est valable que pour les gaz.""",
questions=[
(1, "Dans une équation-bilan, les réactifs sont écrits :", "à gauche de la flèche", "à droite de la flèche", "au-dessus de la flèche", "entre parenthèses",
 "Réactifs → produits."),
(1, "La loi de Lavoisier affirme qu'au cours d'une réaction chimique :", "la masse totale se conserve", "le volume total se conserve", "le nombre de molécules se conserve", "la température se conserve",
 "La masse des produits formés est égale à la masse des réactifs consommés."),
(2, "Coefficients qui équilibrent : … H₂ + … O₂ → … H₂O", "2 ; 1 ; 2", "1 ; 1 ; 1", "1 ; 2 ; 2", "2 ; 2 ; 1",
 "2 H₂ + O₂ → 2 H₂O : 4 H et 2 O de chaque côté."),
(2, "Quelle est l'équation équilibrée de la combustion du méthane ?", "CH₄ + 2 O₂ → CO₂ + 2 H₂O", "CH₄ + O₂ → CO₂ + H₂O", "CH₄ + 3 O₂ → CO₂ + 2 H₂O", "2 CH₄ + O₂ → CO₂ + 4 H₂O",
 "1 C, 4 H et 4 O de chaque côté."),
(2, "Coefficients qui équilibrent : … Al + … S → … Al₂S₃", "2 ; 3 ; 1", "3 ; 2 ; 1", "1 ; 1 ; 1", "2 ; 1 ; 3",
 "Al₂S₃ contient 2 Al et 3 S : 2 Al + 3 S → Al₂S₃."),
(3, "12 g de carbone brûlent entièrement avec 32 g de dioxygène. Masse de dioxyde de carbone formée :", "44 g", "20 g", "32 g", "12 g",
 "Loi de Lavoisier : 12 + 32 = 44 g."),
(3, "CH₄ + 2 O₂ → CO₂ + 2 H₂O. Quantité de dioxygène nécessaire pour brûler 0,3 mol de méthane :", "0,6 mol", "0,15 mol", "0,3 mol", "0,9 mol",
 "n(O₂) / 2 = n(CH₄) / 1, donc n(O₂) = 2 × 0,3 = 0,6 mol."),
(3, "Le réactif limitant est :", "le réactif entièrement consommé à la fin de la réaction", "le réactif en excès", "le produit formé en plus grande quantité", "le réactif de plus grande masse molaire",
 "Il est en défaut : quand il est épuisé, la réaction s'arrête."),
(3, "C₃H₈ + 5 O₂ → 3 CO₂ + 4 H₂O. La combustion de 0,5 mol de propane donne :", "1,5 mol de CO₂", "0,5 mol de CO₂", "3 mol de CO₂", "2,5 mol de CO₂",
 "n(CO₂) = 3 × n(C₃H₈) = 3 × 0,5 = 1,5 mol."),
(4, "2 H₂ + O₂ → 2 H₂O avec, au départ, 3 mol de H₂ et 1 mol de O₂. En fin de réaction :", "O₂ est limitant ; il se forme 2 mol d'eau et il reste 1 mol de H₂", "H₂ est limitant ; il se forme 3 mol d'eau", "les réactifs sont en proportions stœchiométriques", "O₂ est limitant ; il se forme 1 mol d'eau et il reste 2 mol de H₂",
 "n(H₂)/2 = 1,5 > n(O₂)/1 = 1 : O₂ limitant. 1 mol de O₂ consomme 2 mol de H₂ et donne 2 mol d'eau."),
(4, "Dans les mêmes conditions, volume de dioxygène nécessaire pour brûler 2,24 L de méthane (CH₄ + 2 O₂ → CO₂ + 2 H₂O) :", "4,48 L", "2,24 L", "1,12 L", "44,8 L",
 "Pour des gaz, les volumes sont proportionnels aux quantités de matière : V(O₂) = 2 × 2,24 = 4,48 L."),
(4, "Quelle est l'équation équilibrée de la combustion complète du butane ?", "2 C₄H₁₀ + 13 O₂ → 8 CO₂ + 10 H₂O", "C₄H₁₀ + 13 O₂ → 4 CO₂ + 5 H₂O", "2 C₄H₁₀ + 9 O₂ → 8 CO₂ + 10 H₂O", "C₄H₁₀ + 4 O₂ → 4 CO₂ + 5 H₂O",
 "8 C, 20 H et 26 O de chaque côté (16 + 10 = 26)."),
]),
dict(
nom="Le chlorure de sodium solide",
fiche="""## Un composé ionique de la vie courante
Le chlorure de sodium, de formule NaCl, est le sel de cuisine. On l'obtient par évaporation de l'eau de mer ou on l'extrait de gisements de sel gemme.

## Formation des ions
• Sodium Na (Z = 11, K² L⁸ M¹) : il perd 1 électron → Na⁺ (K² L⁸, structure du néon).
• Chlore Cl (Z = 17, K² L⁸ M⁷) : il gagne 1 électron → Cl⁻ (K² L⁸ M⁸, structure de l'argon).
• Synthèse : le sodium brûle dans le dichlore en donnant une fumée blanche de chlorure de sodium : 2 Na + Cl₂ → 2 NaCl.

## Le cristal de chlorure de sodium
• Le solide est un cristal ionique : un empilement régulier et compact d'ions Na⁺ et Cl⁻.
• La maille est cubique : chaque ion Na⁺ est entouré de 6 ions Cl⁻, et chaque ion Cl⁻ de 6 ions Na⁺.
• Une maille contient 4 ions Na⁺ et 4 ions Cl⁻ ; arête a ≈ 0,564 nm.
[[schema:pc2-cristal-nacl|Arrangement des ions dans le cristal de chlorure de sodium]]

## Cohésion et électroneutralité
• Les ions de signes contraires s'attirent : ces attractions électriques (liaison ionique) assurent la cohésion du cristal.
• Il n'y a pas de molécule NaCl : NaCl est une formule statistique ; elle indique qu'il y a autant d'ions Na⁺ que d'ions Cl⁻.
• Le cristal est électriquement neutre : autant de charges + que de charges −.

## Propriétés
• Solide blanc, dur et cassant ; il fond vers 801 °C.
• Très soluble dans l'eau (environ 360 g par litre d'eau à 20 °C).
• Il ne conduit pas le courant à l'état solide (ions immobiles) ; il conduit à l'état fondu ou dissous dans l'eau (ions mobiles).

## Exemple résolu
Masse d'une maille : 4 « unités » NaCl, soit 4 × 58,5 / (6,02 × 10²³) ≈ 3,9 × 10⁻²² g.

## Pièges à éviter
• Ne pas écrire « molécule de chlorure de sodium ».
• Na⁺ a PERDU un électron, Cl⁻ en a GAGNÉ un ; les noyaux ne changent pas.
• Le solide contient des ions mais ne conduit pas : il faut que les ions puissent se déplacer.""",
questions=[
(1, "Le chlorure de sodium solide est constitué :", "d'ions Na⁺ et d'ions Cl⁻", "de molécules NaCl", "d'atomes de sodium et de chlore neutres", "d'ions Na⁻ et d'ions Cl⁺",
 "C'est un cristal ionique ; il n'existe pas de molécule NaCl."),
(1, "Le chlorure de sodium est le nom chimique du :", "sel de cuisine", "sucre", "bicarbonate", "calcaire",
 "Le sel de table est du chlorure de sodium presque pur."),
(2, "En devenant l'ion Na⁺, l'atome de sodium :", "perd 1 électron et prend la structure du néon", "gagne 1 électron et prend la structure du néon", "perd 1 proton", "perd 1 électron et prend la structure de l'argon",
 "K² L⁸ M¹ → K² L⁸ : c'est la structure du néon ; le noyau ne change pas."),
(2, "En devenant l'ion Cl⁻, l'atome de chlore (K² L⁸ M⁷) :", "gagne 1 électron et prend la structure de l'argon", "perd 7 électrons", "gagne 1 proton", "perd 1 électron et prend la structure du néon",
 "K² L⁸ M⁷ + 1 électron → K² L⁸ M⁸ : structure de l'argon."),
(2, "Dans le cristal de chlorure de sodium (voir le schéma et sa légende), chaque ion Na⁺ est entouré de :", "6 ions Cl⁻", "4 ions Cl⁻", "8 ions Cl⁻", "6 ions Na⁺",
 "Dans la maille cubique, chaque ion a 6 voisins de signe contraire.", "pc2-cristal-nacl"),
(2, "Le chlorure de sodium solide conduit-il le courant électrique ?", "non, car ses ions ne peuvent pas se déplacer", "oui, car il contient des ions", "oui, car il contient des électrons libres", "non, car il ne contient pas d'ions",
 "Dans le solide, les ions sont fixes ; ils deviennent mobiles à l'état fondu ou en solution."),
(2, "Le chlorure de sodium fond à environ :", "801 °C", "100 °C", "0 °C", "37 °C",
 "Les attractions entre ions sont fortes : il faut une température élevée pour les vaincre."),
(3, "La formule NaCl est dite statistique car elle indique :", "les proportions des ions : autant de Na⁺ que de Cl⁻", "l'existence de molécules NaCl", "la masse d'un ion", "le nombre total d'ions du cristal",
 "Elle traduit seulement la proportion 1 pour 1 des ions dans le cristal."),
(3, "Le cristal de chlorure de sodium est électriquement neutre car :", "il contient autant de charges positives que de charges négatives", "ses ions n'ont pas de charge", "il contient plus d'ions Cl⁻ que d'ions Na⁺", "ses électrons sont dans les noyaux",
 "Autant d'ions Na⁺ (+e) que d'ions Cl⁻ (−e)."),
(3, "La cohésion du cristal de chlorure de sodium est assurée par :", "les attractions électriques entre ions de signes contraires", "des liaisons covalentes entre atomes", "la pesanteur", "des électrons libres comme dans un métal",
 "C'est la liaison ionique."),
(3, "La synthèse du chlorure de sodium à partir de ses corps simples s'écrit :", "2 Na + Cl₂ → 2 NaCl", "Na + Cl₂ → NaCl", "Na + Cl → NaCl₂", "2 Na + Cl → Na₂Cl",
 "Le dichlore est diatomique (Cl₂) ; il faut 2 Na pour 2 Cl."),
(4, "Une maille de NaCl contient 4 ions Na⁺ et 4 ions Cl⁻. Sa masse est (M(NaCl) = 58,5 g/mol ; NA = 6,02 × 10²³ mol⁻¹) :", "3,9 × 10⁻²² g", "9,7 × 10⁻²³ g", "234 g", "1,4 × 10²⁶ g",
 "m = 4 × 58,5 / 6,02 × 10²³ = 234 / 6,02 × 10²³ ≈ 3,9 × 10⁻²² g."),
]),
dict(
nom="Solutions aqueuses ioniques",
fiche="""## Vocabulaire
• Solution : mélange homogène obtenu en dissolvant un soluté (solide, liquide ou gaz) dans un solvant.
• Solution aqueuse : le solvant est l'eau. Solution ionique : elle contient des ions ; elle conduit le courant électrique.

## La dissolution d'un cristal ionique
1) Dislocation du cristal : l'eau rompt les attractions entre ions.
2) Hydratation (solvatation) : chaque ion s'entoure de molécules d'eau.
3) Dispersion : les ions hydratés se répartissent dans toute la solution.
Équation : NaCl (solide) → Na⁺ (aq) + Cl⁻ (aq).
Effet thermique : exothermique si la solution s'échauffe (soude NaOH), endothermique si elle se refroidit (NH₄Cl), athermique si la température ne change pas ; celle de NaCl, souvent dite « quasi athermique », est en fait très légèrement endothermique (la température baisse à peine).

## Concentrations
• Concentration molaire : C = n / V (mol/L), V volume de la solution en L.
• Concentration massique : Cm = m / V (g/L). Relation : Cm = C × M.
• Concentration d'un ion : [X] = n(X) / V. Ex. : CaCl₂ à C → [Ca²⁺] = C et [Cl⁻] = 2C.
• Électroneutralité : la solution est neutre ; ex. pour Na₂SO₄ : [Na⁺] = 2 [SO₄²⁻].

## Dilution
On ajoute de l'eau : la quantité de soluté ne change pas : C₁ × V₁ = C₂ × V₂.

## Saturation et solubilité
• Une solution est saturée quand le soluté ne peut plus se dissoudre (il reste du solide au fond).
• Solubilité : masse maximale de soluté que l'on peut dissoudre dans un litre de solvant (ex. NaCl : environ 360 g par litre d'eau à 20 °C) ; elle augmente en général avec la température.

## Électrolyse d'une solution de chlorure de sodium
Le courant électrique décompose la solution : dichlore Cl₂ à l'anode, dihydrogène H₂ à la cathode, et il se forme de la soude (Na⁺ + OH⁻). Application industrielle : fabrication de l'eau de Javel et de la soude.

## Exemple résolu
5,85 g de NaCl (M = 58,5 g/mol) dans 250 mL : n = 0,1 mol ; C = 0,1 / 0,250 = 0,4 mol/L ; Cm = 23,4 g/L.

## Pièges à éviter
• Convertir le volume en litres (250 mL = 0,250 L).
• Bien tenir compte des indices : 1 mol de CaCl₂ libère 2 mol de Cl⁻.""",
questions=[
(1, "Dans l'eau salée, l'eau est :", "le solvant", "le soluté", "le précipité", "le réactif limitant",
 "Le sel est le soluté ; l'eau, qui dissout, est le solvant."),
(1, "Une solution ionique conduit le courant électrique car elle contient :", "des ions mobiles", "seulement des molécules d'eau", "des électrons libres", "des neutrons",
 "Le courant est dû au déplacement des ions dans la solution."),
(2, "Lors de la dissolution d'un cristal ionique, les ions s'entourent de molécules d'eau. C'est :", "l'hydratation (ou solvatation)", "la fusion", "la précipitation", "l'électrolyse",
 "Après la dislocation du cristal, les ions sont hydratés puis dispersés."),
(2, "La dissolution de la soude NaOH dans l'eau échauffe nettement le tube. Elle est :", "exothermique", "endothermique", "athermique", "impossible",
 "Elle libère de la chaleur : elle est exothermique."),
(2, "On dissout 0,1 mol de soluté pour obtenir 500 mL de solution. La concentration molaire est :", "0,2 mol/L", "0,05 mol/L", "50 mol/L", "5 mol/L",
 "C = n / V = 0,1 / 0,5 = 0,2 mol/L."),
(2, "Concentration massique d'une solution de glucose à 0,1 mol/L (M = 180 g/mol) :", "18 g/L", "1 800 g/L", "0,18 g/L", "180 g/L",
 "Cm = C × M = 0,1 × 180 = 18 g/L."),
(3, "On dissout 5,85 g de NaCl (M = 58,5 g/mol) pour obtenir 250 mL de solution. C vaut :", "0,4 mol/L", "0,1 mol/L", "23,4 mol/L", "0,025 mol/L",
 "n = 5,85 / 58,5 = 0,1 mol ; C = 0,1 / 0,250 = 0,4 mol/L."),
(3, "Dans une solution de chlorure de calcium CaCl₂ à 0,1 mol/L :", "[Ca²⁺] = 0,1 mol/L et [Cl⁻] = 0,2 mol/L", "[Ca²⁺] = 0,2 mol/L et [Cl⁻] = 0,1 mol/L", "[Ca²⁺] = [Cl⁻] = 0,1 mol/L", "[Ca²⁺] = 0,1 mol/L et [Cl⁻] = 0,05 mol/L",
 "CaCl₂ → Ca²⁺ + 2 Cl⁻ : il y a deux fois plus d'ions chlorure."),
(3, "L'électroneutralité d'une solution de sulfate de sodium (ions Na⁺ et SO₄²⁻) s'écrit :", "[Na⁺] = 2 [SO₄²⁻]", "[Na⁺] = [SO₄²⁻]", "2 [Na⁺] = [SO₄²⁻]", "[Na⁺] + [SO₄²⁻] = 0",
 "Chaque SO₄²⁻ porte 2 charges négatives, compensées par 2 Na⁺."),
(3, "La solubilité du NaCl est d'environ 360 g par litre d'eau à 20 °C. On met 40 g de sel dans 100 mL d'eau à 20 °C :", "la solution est saturée et du sel reste au fond", "tout le sel se dissout", "la solution n'est pas saturée", "le sel se transforme en soude",
 "40 g dans 0,1 L correspondent à 400 g/L, plus que la solubilité : une partie ne se dissout pas."),
(4, "On prélève 10 mL d'une solution à 1 mol/L et on complète à 100 mL avec de l'eau. La nouvelle concentration est :", "0,1 mol/L", "10 mol/L", "1 mol/L", "0,01 mol/L",
 "C₂ = C₁ × V₁ / V₂ = 1 × 10 / 100 = 0,1 mol/L."),
(4, "Lors de l'électrolyse d'une solution de chlorure de sodium, on obtient :", "du dichlore, du dihydrogène et de la soude", "du sodium métal et du dioxygène", "du sel solide et de l'eau pure", "du dioxyde de carbone et du méthane",
 "Cl₂ à l'anode, H₂ à la cathode ; la solution s'enrichit en ions OH⁻ (soude)."),
]),
dict(
nom="Tests d'identification de quelques ions",
fiche="""## Couleur des solutions
Certains ions colorent les solutions : Cu²⁺ (bleu), Fe²⁺ (vert pâle), Fe³⁺ (jaune-orangé), MnO₄⁻ (violet). Mais une couleur ne suffit pas pour conclure : il faut un test chimique.

## Principe du test de précipitation
On ajoute quelques gouttes d'un réactif contenant un ion qui réagit avec l'ion recherché : il se forme un précipité (solide) de couleur caractéristique.
[[schema:pc2-tests-ions|Précipités caractéristiques de quelques ions]]

## Tests des cations
• Cu²⁺ + soude (OH⁻) → précipité bleu : Cu²⁺ + 2 OH⁻ → Cu(OH)₂.
• Fe²⁺ + soude → précipité vert : Fe²⁺ + 2 OH⁻ → Fe(OH)₂.
• Fe³⁺ + soude → précipité rouille : Fe³⁺ + 3 OH⁻ → Fe(OH)₃.
• Ag⁺ + ions chlorure → précipité blanc qui noircit à la lumière : Ag⁺ + Cl⁻ → AgCl.
• Test de flamme : Na⁺ donne une flamme jaune intense ; Cu²⁺ une flamme verte.

## Tests des anions
• Cl⁻ + nitrate d'argent (Ag⁺) → précipité blanc AgCl qui noircit à la lumière.
• SO₄²⁻ + chlorure de baryum (Ba²⁺) → précipité blanc : Ba²⁺ + SO₄²⁻ → BaSO₄.
• CO₃²⁻ + acide chlorhydrique → effervescence ; le gaz (CO₂) trouble l'eau de chaux : CO₃²⁻ + 2 H₃O⁺ → CO₂ + 3 H₂O.

## Ions spectateurs
Les ions présents qui ne participent pas à la réaction n'apparaissent pas dans l'équation (ex. Na⁺ et NO₃⁻ dans le test des ions chlorure).

## Exemple résolu
Une solution donne un précipité vert avec la soude (Fe²⁺) et un précipité blanc noircissant avec le nitrate d'argent (Cl⁻) : c'est une solution de chlorure de fer II, FeCl₂.

## Application : étiquette d'eau minérale
Les ions annoncés (Ca²⁺, Mg²⁺, Cl⁻, SO₄²⁻…) peuvent être vérifiés par ces tests.

## Pièges à éviter
• Ne pas confondre Fe²⁺ (précipité vert) et Fe³⁺ (précipité rouille).
• Le nitrate d'argent teste Cl⁻ ; le chlorure de baryum teste SO₄²⁻ ; l'acide teste CO₃²⁻.""",
questions=[
(1, "Pour mettre en évidence les ions Cu²⁺, on ajoute de la soude. On observe :", "un précipité bleu", "un précipité blanc", "un précipité rouille", "un dégagement gazeux",
 "Il se forme de l'hydroxyde de cuivre II Cu(OH)₂, bleu.", "pc2-tests-ions"),
(1, "Le réactif qui permet d'identifier les ions chlorure Cl⁻ est :", "le nitrate d'argent", "la soude", "le chlorure de baryum", "l'eau de chaux",
 "Ag⁺ + Cl⁻ → AgCl, précipité blanc."),
(2, "Avec la soude, une solution contenant des ions Fe³⁺ donne un précipité :", "rouille", "vert", "bleu", "blanc qui noircit à la lumière",
 "Fe³⁺ + 3 OH⁻ → Fe(OH)₃, de couleur rouille.", "pc2-tests-ions"),
(2, "Le précipité de chlorure d'argent AgCl est :", "blanc et noircit à la lumière", "bleu", "vert pâle", "rouille",
 "C'est le précipité caractéristique des ions Cl⁻ (ou Ag⁺)."),
(2, "Pour identifier les ions sulfate SO₄²⁻, on utilise :", "une solution de chlorure de baryum (ions Ba²⁺)", "la soude", "le nitrate d'argent", "l'eau de chaux",
 "Ba²⁺ + SO₄²⁻ → BaSO₄, précipité blanc."),
(2, "Une solution est bleue. Pour affirmer qu'elle contient des ions Cu²⁺, il faut :", "réaliser un test avec la soude", "se fier uniquement à sa couleur", "la goûter", "mesurer sa masse",
 "Une couleur ne prouve rien ; seul un test caractéristique permet de conclure."),
(2, "Au test de la flamme, les ions sodium Na⁺ donnent une flamme :", "jaune intense", "verte", "bleue", "violette",
 "La flamme verte est celle des ions cuivre II."),
(3, "L'équation du test des ions Fe²⁺ par la soude est :", "Fe²⁺ + 2 OH⁻ → Fe(OH)₂", "Fe²⁺ + OH⁻ → FeOH", "Fe³⁺ + 3 OH⁻ → Fe(OH)₃", "Fe²⁺ + 2 Cl⁻ → FeCl₂",
 "2 ions OH⁻ compensent les 2 charges de Fe²⁺ : précipité vert Fe(OH)₂."),
(3, "On verse de l'acide chlorhydrique sur un comprimé : le gaz dégagé trouble l'eau de chaux. Le comprimé contient des ions :", "carbonate CO₃²⁻", "chlorure Cl⁻", "sulfate SO₄²⁻", "cuivre II Cu²⁺",
 "Le gaz est le dioxyde de carbone, produit par la réaction des ions carbonate avec l'acide."),
(3, "On mélange une solution de nitrate d'argent et de l'eau salée (NaCl). Les ions Na⁺ et NO₃⁻ sont :", "des ions spectateurs", "les ions qui précipitent", "des réactifs limitants", "des molécules",
 "Seuls Ag⁺ et Cl⁻ réagissent : Ag⁺ + Cl⁻ → AgCl."),
(3, "Une solution donne un précipité vert avec la soude et un précipité blanc qui noircit avec le nitrate d'argent. C'est une solution de :", "chlorure de fer II", "sulfate de cuivre II", "chlorure de sodium", "sulfate de fer III",
 "Précipité vert → Fe²⁺ ; précipité blanc noircissant → Cl⁻ : FeCl₂."),
(4, "On veut précipiter tous les ions sulfate de 200 mL de Na₂SO₄ à 0,25 mol/L avec une solution d'ions Ba²⁺ à 0,125 mol/L. Volume nécessaire :", "400 mL", "100 mL", "200 mL", "800 mL",
 "n(SO₄²⁻) = 0,25 × 0,200 = 0,05 mol = n(Ba²⁺) ; V = 0,05 / 0,125 = 0,4 L."),
]),
dict(
nom="Le mouvement (série A)",
niveaux=["2nde A"],
fiche="""## Caractère relatif du mouvement
Un objet peut être immobile par rapport à un objet et en mouvement par rapport à un autre. Ex. : un passager assis dans un gbaka est immobile par rapport au véhicule, mais en mouvement par rapport à la route.
On décrit donc toujours un mouvement par rapport à un référentiel (objet de référence).
• Référentiel terrestre : le sol (mouvements sur Terre).
• Référentiel géocentrique : centre de la Terre (mouvement de la Lune, des satellites).
• Référentiel héliocentrique (de Copernic) : centre du Soleil (mouvement des planètes).

## Repérage d'un point mobile
• Repère d'espace lié au référentiel (origine O, axes) : la position de M est donnée par ses coordonnées.
• Repère de temps : origine des dates t = 0 et unité, la seconde (s).

## Trajectoire
Ensemble des positions successives du mobile : rectiligne, circulaire ou curviligne. Elle dépend du référentiel.
[[schema:pc2-trajectoires|Trois types de trajectoires]]

## Vitesses
• Vitesse moyenne : vm = d / Δt (d en m, Δt en s, vm en m/s). 1 m/s = 3,6 km/h.
• Vitesse instantanée : vitesse à un instant donné (indiquée par le compteur). Sur un enregistrement de durée τ entre deux points : vi = Mi−1Mi+1 / 2τ.
• Vecteur vitesse en un point : origine au point ; direction tangente à la trajectoire ; sens du mouvement ; valeur v.
[[schema:pc2c-chronophotographie|Enregistrements : écarts constants (1) puis croissants (2)]]

## Types de mouvements
• Rectiligne uniforme : trajectoire droite et vitesse constante (vecteur vitesse constant).
• Rectiligne varié : trajectoire droite, la vitesse change (accéléré si elle augmente, ralenti si elle diminue).
• Circulaire uniforme : trajectoire circulaire, valeur de la vitesse constante, mais la direction du vecteur vitesse change.

## Exemple résolu
Un car met 55 min pour parcourir les 60 km entre Bouaflé et Yamoussoukro.
vm = 60 000 m / (55 × 60 s) = 60 000 / 3 300 ≈ 18,2 m/s ≈ 65,5 km/h.

## Pièges à éviter
• Préciser le référentiel avant de dire « immobile » ou « en mouvement ».
• Convertir en unités SI : km → m, min → s, cm → m, ms → s.
• Vitesse moyenne sur un trajet en deux parties : distance totale / durée totale (pas la moyenne des deux vitesses).""",
questions=[
(1, "Le référentiel est :", "l'objet de référence par rapport auquel on étudie le mouvement", "la trajectoire du mobile", "la vitesse du mobile", "l'unité de temps",
 "Sans référentiel, on ne peut pas dire si un objet bouge."),
(1, "L'ensemble des positions successives occupées par un mobile s'appelle :", "sa trajectoire", "son référentiel", "sa vitesse", "son repère de temps",
 "La trajectoire peut être rectiligne, circulaire ou curviligne."),
(1, "Pour étudier le mouvement d'un taxi dans les rues de Bouaké, on choisit le référentiel :", "terrestre", "héliocentrique", "géocentrique", "lié au taxi",
 "Pour un mouvement sur Terre, on prend le sol comme référence (le taxi est immobile dans son propre référentiel)."),
(2, "Sur le schéma, la trajectoire du milieu, dont les points sont sur un cercle, est :", "circulaire", "rectiligne", "en zigzag", "impossible à préciser",
 "Les positions successives sont toutes sur un même cercle.", "pc2-trajectoires"),
(2, "Un taxi parcourt 18 km en 30 min. Sa vitesse moyenne est :", "36 km/h", "9 km/h", "0,6 km/h", "540 km/h",
 "vm = 18 km / 0,5 h = 36 km/h."),
(2, "36 km/h correspondent à :", "10 m/s", "129,6 m/s", "3,6 m/s", "100 m/s",
 "On divise par 3,6 : 36 / 3,6 = 10 m/s."),
(3, "Un car met 55 min pour parcourir les 60 km entre Bouaflé et Yamoussoukro. Sa vitesse moyenne vaut environ :", "18,2 m/s", "1,09 m/s", "65,5 m/s", "16,7 m/s",
 "vm = 60 000 / 3 300 ≈ 18,2 m/s (soit environ 65,5 km/h, et non 65,5 m/s)."),
(3, "En un point de la trajectoire, le vecteur vitesse a pour direction :", "la tangente à la trajectoire en ce point", "la perpendiculaire à la trajectoire", "toujours la verticale", "la droite qui joint ce point à l'origine du repère",
 "Le vecteur vitesse est tangent à la trajectoire et orienté dans le sens du mouvement."),
(3, "Sur un enregistrement, τ = 20 ms et M0M2 = 3,8 cm. La vitesse instantanée en M1 vaut :", "0,95 m/s", "1,9 m/s", "0,019 m/s", "95 m/s",
 "v1 = M0M2 / 2τ = 0,038 m / 0,040 s = 0,95 m/s."),
(3, "Dans l'enregistrement 2, la distance entre deux positions successives augmente. Le mouvement est :", "rectiligne accéléré", "rectiligne uniforme", "rectiligne ralenti", "circulaire uniforme",
 "Pendant des durées égales τ, le mobile parcourt des distances de plus en plus grandes.", "pc2c-chronophotographie"),
(4, "Dans un mouvement circulaire uniforme :", "la valeur de la vitesse est constante mais le vecteur vitesse change de direction", "le vecteur vitesse est constant", "la valeur de la vitesse augmente régulièrement", "le vecteur vitesse est toujours dirigé vers le centre",
 "Le vecteur vitesse reste tangent au cercle : sa direction change à chaque instant."),
(4, "Un élève fait 1,2 km à vélo en 15 min, puis 1,2 km en 5 min. Sa vitesse moyenne sur tout le trajet est :", "2 m/s", "2,67 m/s", "1,2 m/s", "0,12 m/s",
 "Distance totale 2 400 m, durée totale 20 min = 1 200 s : 2 400 / 1 200 = 2 m/s (et non la moyenne des deux vitesses)."),
]),
dict(
nom="Actions mécaniques ou forces (série A)",
niveaux=["2nde A"],
fiche="""## Actions mécaniques et leurs effets
Un objet exerce une action mécanique sur un autre quand il peut :
• effet dynamique : le mettre en mouvement ou modifier son mouvement (vitesse, direction) ;
• effet statique : le déformer ou le maintenir en équilibre.
Ex. : le pied qui frappe un ballon (dynamique) ; la main qui écrase une éponge (statique).

## Différentes actions
• Actions de contact : main, corde, table, sol… Elles peuvent être localisées (en un point) ou réparties (sur une surface).
• Actions à distance : attraction de la Terre, d'un aimant, d'un corps électrisé.

## La force
Une action mécanique est modélisée par une force, représentée par un vecteur. Ses 4 caractéristiques :
• point d'application ; • droite d'action (direction) ; • sens ; • intensité, en newton (N), mesurée avec un dynamomètre.
On la dessine à l'échelle, par exemple 1 cm ↔ 10 N.
[[schema:pc2c-vecteur-force|Les quatre caractéristiques d'une force]]

## Forces usuelles
• Poids P : action à distance de la Terre ; appliqué au centre de gravité G ; vertical ; vers le bas ; P = m × g (m en kg ; g ≈ 10 N/kg sur Terre ; g ≈ 1,6 N/kg sur la Lune).
• Tension d'un fil : appliquée au point où le fil est accroché à l'objet ; le long du fil ; dirigée de l'objet vers le point de suspension.
• Réaction d'un support : perpendiculaire au support s'il n'y a pas de frottement ; dirigée vers l'objet.
• Poussée d'Archimède : exercée par un liquide sur un objet immergé (totalement ou en partie), verticale, vers le haut.

## Masse et poids
• La masse (kg) mesure la quantité de matière : elle ne dépend pas du lieu. On la mesure avec une balance.
• Le poids (N) est une force : il dépend du lieu (de g).

## Principe des actions réciproques
Si A exerce une force sur B, alors B exerce sur A une force de même droite d'action, de même intensité et de sens opposé.

## Exemple résolu
Régime de bananes de 12 kg : P = 12 × 10 = 120 N. À l'échelle 1 cm ↔ 40 N : flèche verticale de 3 cm, vers le bas, à partir de G.

## Pièges à éviter
• Convertir les grammes en kilogrammes : 450 g = 0,45 kg.
• Ne pas dire « je pèse 60 kg » en physique : la masse est 60 kg, le poids 600 N.""",
questions=[
(1, "L'intensité d'une force s'exprime en :", "newtons (N)", "kilogrammes (kg)", "mètres par seconde (m/s)", "newtons par kilogramme (N/kg)",
 "Le N/kg est l'unité de g, pas celle d'une force."),
(1, "Un footballeur frappe le ballon, qui part. L'action du pied a un effet :", "dynamique", "statique", "thermique", "chimique",
 "Elle met le ballon en mouvement."),
(1, "Laquelle de ces actions est une action à distance ?", "l'attraction d'un aimant sur un clou", "la poussée d'une main sur une brouette", "la tension d'une corde", "la réaction du sol sur un pied",
 "L'aimant agit sans contact ; les autres actions sont des actions de contact."),
(2, "Les quatre caractéristiques d'une force sont :", "point d'application, droite d'action, sens, intensité", "masse, volume, sens, couleur", "vitesse, trajectoire, durée, intensité", "point d'application, masse, poids, durée",
 "Ce sont les caractéristiques du vecteur qui représente la force.", "pc2c-vecteur-force"),
(2, "Poids d'un régime de bananes de 12 kg (g = 10 N/kg) :", "120 N", "12 N", "1,2 N", "22 N",
 "P = m × g = 12 × 10 = 120 N."),
(2, "Avec l'échelle 1 cm ↔ 20 N, une force de 50 N est représentée par une flèche de :", "2,5 cm", "5 cm", "0,4 cm", "25 cm",
 "50 / 20 = 2,5 cm."),
(2, "La masse d'un objet :", "ne dépend pas du lieu où il se trouve", "est plus petite sur la Lune", "s'exprime en newtons", "se mesure avec un dynamomètre",
 "C'est le poids qui varie avec le lieu ; la masse (kg) se mesure avec une balance."),
(3, "Un astronaute a une masse de 70 kg. Sur la Lune (g = 1,6 N/kg), son poids vaut :", "112 N", "700 N", "70 N", "43,75 N",
 "P = m × g = 70 × 1,6 = 112 N ; sa masse reste 70 kg."),
(3, "Un dynamomètre indique 4,5 N quand on y suspend un sac d'arachides. Masse du sac (g = 10 N/kg) :", "450 g", "45 g", "4,5 kg", "45 kg",
 "m = P / g = 4,5 / 10 = 0,45 kg = 450 g."),
(3, "La tension d'un fil qui retient un objet est dirigée :", "le long du fil, de l'objet vers le point de suspension", "verticalement vers le bas dans tous les cas", "perpendiculairement au fil", "le long du fil, du point de suspension vers l'objet",
 "Le fil « tire » l'objet vers son point de suspension."),
(3, "Une mangue se détache et tombe du manguier. La force qui la fait tomber est :", "son poids, exercé par la Terre", "la réaction de l'air", "la tension de la branche", "la poussée d'Archimède",
 "Une fois détachée, la mangue n'est plus soumise qu'à son poids (on néglige l'air)."),
(4, "Un colis de 2 kg est posé sur une table (g = 10 N/kg). La force du colis sur la table et celle de la table sur le colis :", "ont même droite d'action, des sens opposés et la même intensité, 20 N", "ont le même sens et valent 20 N chacune", "valent respectivement 2 N et 20 N", "sont toutes deux dirigées vers le bas",
 "Principe des actions réciproques ; ici chacune vaut le poids du colis, 2 × 10 = 20 N."),
]),
dict(
nom="Équilibre d'un solide soumis à deux puis à trois forces (série A)",
niveaux=["2nde A"],
fiche="""## Méthode d'étude
1) Choisir le système (le solide étudié). 2) Faire le bilan des forces extérieures qu'il subit. 3) Écrire la condition d'équilibre. 4) Calculer et représenter les forces à l'échelle.

## Solide soumis à deux forces
Un solide soumis à deux forces F₁ et F₂ est en équilibre si :
• elles ont la même droite d'action ; • des sens opposés ; • la même intensité.
Relation vectorielle : F₁ + F₂ = 0.
[[schema:pc2-livre-table|Livre posé sur une table : P et R se compensent]]

## Exemples (g = 10 N/kg)
• Dictionnaire de 500 g sur une table : P = 0,5 × 10 = 5 N, donc R = 5 N, verticale vers le haut.
• Sphère de 100 g suspendue à un fil : P = 1 N, donc T = 1 N, verticale vers le haut.
• Seau d'eau de 15 kg porté immobile sur la tête : la tête exerce R = 150 N vers le haut.
• Bouchon qui flotte immobile : la poussée d'Archimède compense le poids.
[[schema:pc2c-equilibre-deux-forces|Solide suspendu à un fil ou à un ressort]]

## Types d'équilibre
• Stable : écarté légèrement, le solide revient à sa position (bille au fond d'un bol, objet suspendu sous son point d'attache).
• Instable : écarté, il s'éloigne de sa position (bille au sommet d'un dôme).
• Indifférent : écarté, il reste en équilibre dans sa nouvelle position (bille sur une table horizontale).
[[schema:pc2-types-equilibre|Les trois types d'équilibre]]

## Solide soumis à trois forces non parallèles
S'il est en équilibre :
• les trois forces sont dans un même plan et leurs droites d'action se coupent en un même point (concourantes) ;
• F₁ + F₂ + F₃ = 0 : mises bout à bout, les trois flèches forment un triangle fermé (polygone des forces).
[[schema:pc2-trois-forces-fils|Lampe suspendue à deux fils et polygone des forces]]

## Exemple résolu
Lampe de 2 kg suspendue par deux fils faisant chacun 60° avec la verticale : P = 20 N. Le triangle des forces a ses trois angles égaux à 60° : il est équilatéral, donc T1 = T2 = P = 20 N.

## Pièges à éviter
• Le poids s'applique en G ; la réaction s'applique à la surface de contact.
• Deux forces égales et opposées mais sur des droites différentes ne donnent pas l'équilibre (le solide tourne).""",
questions=[
(1, "Un solide soumis à deux forces est en équilibre si ces forces ont :", "même droite d'action, des sens opposés et la même intensité", "le même sens et la même intensité", "des droites d'action perpendiculaires", "même droite d'action, même sens et des intensités différentes",
 "Condition d'équilibre : F₁ + F₂ = 0."),
(2, "Un dictionnaire de 500 g est posé sur une table (g = 10 N/kg). La réaction de la table vaut :", "5 N, verticale vers le haut", "500 N, verticale vers le haut", "5 N, verticale vers le bas", "0,5 N, verticale vers le haut",
 "P = 0,5 × 10 = 5 N ; à l'équilibre R compense P.", "pc2-livre-table"),
(2, "Une sphère de 100 g est suspendue, immobile, à un fil (g = 10 N/kg). La tension du fil vaut :", "1 N", "100 N", "10 N", "0,1 N",
 "T = P = 0,1 × 10 = 1 N."),
(2, "Une commerçante porte sur la tête un seau d'eau de 15 kg, immobile. La force exercée par sa tête sur le seau vaut :", "150 N, vers le haut", "15 N, vers le haut", "150 N, vers le bas", "1 500 N, vers le haut",
 "Elle compense le poids : 15 × 10 = 150 N, de sens opposé (vers le haut)."),
(2, "Une bille posée au fond d'un bol est en équilibre :", "stable", "instable", "indifférent", "impossible",
 "Écartée, elle revient au fond du bol.", "pc2-types-equilibre"),
(2, "Une bille posée au sommet d'un dôme est en équilibre :", "instable", "stable", "indifférent", "rompu",
 "La moindre poussée l'éloigne définitivement de sa position.", "pc2-types-equilibre"),
(3, "Un bouchon de 20 g flotte, immobile, sur l'eau (g = 10 N/kg). La poussée d'Archimède vaut :", "0,2 N", "20 N", "2 N", "0 N",
 "Elle compense le poids : 0,020 × 10 = 0,2 N."),
(3, "Avec l'échelle 1 cm ↔ 2,5 N, le poids de 5 N d'un dictionnaire est représenté par une flèche de :", "2 cm", "12,5 cm", "0,5 cm", "5 cm",
 "5 / 2,5 = 2 cm."),
(3, "Pour un solide en équilibre sous l'action de trois forces non parallèles, les droites d'action sont :", "dans un même plan et concourantes", "parallèles entre elles", "toujours perpendiculaires entre elles", "toutes verticales",
 "Elles se coupent en un même point et sont coplanaires."),
(3, "Pour un solide en équilibre soumis à trois forces, les flèches des forces mises bout à bout forment :", "une ligne polygonale fermée (un triangle)", "une ligne ouverte", "une seule droite", "un cercle",
 "F₁ + F₂ + F₃ = 0 : on revient au point de départ.", "pc2-trois-forces-fils"),
(4, "Lampe de 2 kg suspendue par deux fils faisant chacun 60° avec la verticale : le triangle des forces est équilatéral. Chaque tension vaut :", "20 N", "10 N", "40 N", "2 N",
 "P = 2 × 10 = 20 N ; triangle équilatéral : T1 = T2 = P = 20 N.", "pc2-trois-forces-fils"),
(4, "Un solide suspendu à un fil, sous son point d'attache, est en équilibre stable car, si on l'écarte légèrement :", "son poids et la tension du fil le ramènent vers sa position initiale", "il s'éloigne de plus en plus de sa position", "il reste immobile dans sa nouvelle position", "la tension du fil devient nulle",
 "Les deux forces ne sont plus sur la même droite et le ramènent vers la verticale."),
]),
dict(
nom="Révision de l'année",
fiche="""## L'élément chimique et l'atome
• Élément : ce qui est commun à un corps simple et à ses composés ; il se conserve au cours des réactions. Symbole : majuscule (+ minuscule).
• Atome : noyau (Z protons, A − Z neutrons) + Z électrons. Isotopes : même Z, A différents.
• Couches K (2), L (8), M (8 au plus en couche externe pour Z ≤ 18). Lewis : électrons externes (points et tirets).

## Classification périodique
• Z croissant ; période = couche externe ; colonne = nombre d'électrons externes.
• Familles : alcalins (1), alcalino-terreux (2), halogènes (7), gaz rares (8).

## Ions et molécules
• Octet / duet. Cations (perte d'électrons) : Na⁺, Mg²⁺, Al³⁺ ; anions (gain) : Cl⁻, O²⁻, S²⁻.
• Composé ionique neutre : formule statistique (CaCl₂, Al₂(SO₄)₃).
• Liaison covalente = doublet commun ; valences H 1, O 2, N 3, C 4.

## Mole et grandeurs molaires
• N = n × NA (NA = 6,02 × 10²³ mol⁻¹) ; n = m / M ; n = V / Vm (gaz ; 22,4 L/mol dans les conditions normales) ; d = M / 29.

## Réaction chimique
• Équation équilibrée : conservation des éléments et de la masse (Lavoisier).
• Bilan molaire : n(A)/a = n(B)/b = … ; réactif limitant = plus petit rapport n / coefficient.

## Chlorure de sodium solide
• Cristal ionique : Na⁺ et Cl⁻ alternés, chaque ion entouré de 6 ions de signe contraire ; formule statistique NaCl ; ne conduit pas à l'état solide.

## Solutions aqueuses ioniques
• Dissolution : dislocation, hydratation, dispersion. C = n / V ; Cm = m / V = C × M ; [ions] selon les indices ; électroneutralité ; dilution C₁V₁ = C₂V₂.

## Tests d'ions
• Soude : Cu²⁺ bleu, Fe²⁺ vert, Fe³⁺ rouille. Nitrate d'argent : Cl⁻ blanc noircissant. Chlorure de baryum : SO₄²⁻ blanc. Acide : CO₃²⁻ (gaz qui trouble l'eau de chaux).
• pH : à 25 °C, acide si pH < 7, neutre si pH = 7, basique si pH > 7 ; mesure au papier pH ou au pH-mètre ; BBT jaune / vert / bleu ; diluer rapproche le pH de 7.

## Conseils
• Toujours écrire la formule littérale, puis convertir (g, L), puis calculer avec l'unité.
• Vérifier un résultat par un ordre de grandeur.""",
questions=[
(1, "Le symbole Ca désigne l'élément :", "calcium", "carbone", "cuivre", "chlore",
 "Carbone : C ; cuivre : Cu ; chlore : Cl."),
(2, "L'atome de soufre ³²₁₆S possède :", "16 protons, 16 neutrons et 16 électrons", "16 protons, 32 neutrons et 16 électrons", "32 protons, 16 neutrons et 32 électrons", "16 protons, 16 neutrons et 32 électrons",
 "Z = 16 protons et 16 électrons ; N = 32 − 16 = 16 neutrons."),
(2, "La formule électronique du soufre (Z = 16) est :", "K² L⁸ M⁶", "K² L⁶ M⁸", "K² L⁸ M⁸", "K⁸ L⁸",
 "On remplit K (2), L (8), puis M avec les 6 électrons restants."),
(2, "Le soufre (K² L⁸ M⁶) est placé dans le tableau :", "à la 3e période, 6e colonne", "à la 6e période, 3e colonne", "à la 2e période, 6e colonne", "à la 3e période, 8e colonne",
 "Couche externe M (3e période) avec 6 électrons (6e colonne)."),
(2, "Selon la règle de l'octet, le soufre (K² L⁸ M⁶) donne l'ion :", "S²⁻", "S²⁺", "S⁶⁺", "S⁻",
 "Il gagne 2 électrons pour avoir 8 électrons externes."),
(3, "La masse molaire du carbonate de calcium CaCO₃ (Ca = 40 ; C = 12 ; O = 16 g/mol) est :", "100 g/mol", "68 g/mol", "84 g/mol", "116 g/mol",
 "M = 40 + 12 + 3 × 16 = 100 g/mol."),
(3, "Nombre de molécules contenues dans 0,25 mol d'eau (NA = 6,02 × 10²³ mol⁻¹) :", "1,505 × 10²³", "2,4 × 10²⁴", "6,02 × 10²³", "4,15 × 10⁻²⁵",
 "N = n × NA = 0,25 × 6,02 × 10²³ = 1,505 × 10²³."),
(3, "Coefficients qui équilibrent : … Fe + … O₂ → … Fe₃O₄", "3 ; 2 ; 1", "1 ; 1 ; 1", "3 ; 1 ; 1", "2 ; 3 ; 1",
 "3 Fe + 2 O₂ → Fe₃O₄ : 3 Fe et 4 O de chaque côté."),
(3, "Dans le cristal de chlorure de sodium, les ions Na⁺ et Cl⁻ sont :", "en nombres égaux et rangés de façon régulière", "regroupés en molécules NaCl isolées", "deux fois plus nombreux pour Na⁺", "disposés au hasard comme dans un liquide",
 "Cristal ionique : empilement régulier, autant de Na⁺ que de Cl⁻."),
(3, "Une eau minérale donne un précipité blanc avec le chlorure de baryum. Elle contient des ions :", "sulfate", "chlorure", "cuivre II", "fer III",
 "Ba²⁺ + SO₄²⁻ → BaSO₄, précipité blanc."),
(4, "On dissout 14,2 g de sulfate de sodium Na₂SO₄ (M = 142 g/mol) pour obtenir 500 mL de solution. Concentration en ions Na⁺ :", "0,4 mol/L", "0,2 mol/L", "0,1 mol/L", "28,4 mol/L",
 "n = 0,1 mol ; C = 0,1 / 0,5 = 0,2 mol/L ; Na₂SO₄ libère 2 Na⁺ : [Na⁺] = 0,4 mol/L."),
(4, "La combustion de 0,2 mol de méthane (CH₄ + 2 O₂ → CO₂ + 2 H₂O) produit une masse d'eau de (M(H₂O) = 18 g/mol) :", "7,2 g", "3,6 g", "0,4 g", "14,4 g",
 "n(H₂O) = 2 × 0,2 = 0,4 mol ; m = 0,4 × 18 = 7,2 g."),
(2, "Le vinaigre a un pH d'environ 3 et l'eau de Javel un pH d'environ 12. On peut dire que :", "le vinaigre est acide et l'eau de Javel basique", "le vinaigre est basique et l'eau de Javel acide", "les deux solutions sont neutres", "les deux solutions sont acides",
 "pH < 7 : acide ; pH > 7 : basique."),
(3, "Quelques gouttes de BBT dans une eau minérale de pH 7,0 lui donnent une teinte :", "verte", "jaune", "bleue", "rose",
 "Le BBT est vert dans sa zone de virage, entre pH 6,0 et 7,6."),
]),
]
