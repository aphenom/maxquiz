NIVEAU, MATIERE = "1ère C", "Physique-Chimie"
NIVEAUX = ["1ère C", "1ère D"]

CHAPITRES = [
dict(
nom="Généralités sur la chimie organique",
fiche="""## Un peu d'histoire
• Jusqu'au début du XIXe siècle, on pensait que les composés organiques ne pouvaient être fabriqués que par les êtres vivants (théorie de la « force vitale »).
• En 1828, Wöhler synthétise l'urée à partir d'un composé minéral (le cyanate d'ammonium) : la frontière entre minéral et organique tombe.

## Définition
• La chimie organique est la chimie des composés du carbone.
• Exceptions classées en chimie minérale : CO, CO₂, carbonates (CO₃²⁻), cyanures (CN⁻).
• Éléments les plus fréquents : C, H, O, N ; le carbone est tétravalent (4 liaisons).

## Mise en évidence des éléments (analyse qualitative)
• Carbone : la combustion donne du CO₂ qui trouble l'eau de chaux.
• Hydrogène : la combustion donne de l'eau qui bleuit le sulfate de cuivre anhydre (blanc).

## Écritures d'une molécule
• Formule brute : nombre d'atomes de chaque élément (C₄H₁₀).
• Formule développée plane : toutes les liaisons sont dessinées.
• Formule semi-développée : les liaisons C–H ne sont pas dessinées (CH₃–CH₂–CH₂–CH₃).
• Formule topologique : ligne brisée ; chaque sommet ou extrémité est un carbone, les H portés par les C ne sont pas écrits.
[[schema:c1c-formules-ecriture|Formules semi-développée et topologique du 2-méthylbutane]]

## Chaînes carbonées et isomérie
• Chaîne linéaire, ramifiée ou cyclique ; saturée (uniquement des liaisons simples) ou insaturée (au moins une liaison double ou triple).
• Isomères : même formule brute, formules développées différentes (enchaînement différent des atomes).

## Analyse quantitative : déterminer une formule brute CxHyOz
• Pourcentages massiques : 12x / %C = y / %H = 16z / %O = M / 100.
• Par combustion de m grammes : n(C) = n(CO₂) = m(CO₂) / 44 ; n(H) = 2 × n(H₂O) = 2 × m(H₂O) / 18.
• Masse molaire d'un gaz à partir de sa densité par rapport à l'air : M = 29 × d.

## Exemple résolu
Un composé CxHy a pour composition %C = 85,7 % et %H = 14,3 %, et M = 56 g/mol.
x = 0,857 × 56 / 12 = 4 ; y = 0,143 × 56 / 1 = 8 → C₄H₈.

## Pièges à éviter
• Dans n(H), ne pas oublier le facteur 2 : une molécule H₂O contient 2 atomes H.
• CO₂ contient du carbone mais n'est pas un composé organique.
• Deux formules dessinées différemment (chaîne « pliée ») peuvent représenter la même molécule : ce ne sont pas des isomères.""",
questions=[
(1, "En 1828, Wöhler a synthétisé à partir d'un composé minéral :", "l'urée", "l'éthanol", "le glucose", "le méthane",
 "La synthèse de l'urée à partir du cyanate d'ammonium a remis en cause la théorie de la force vitale."),
(1, "L'élément présent dans tous les composés organiques est :", "le carbone", "l'oxygène", "l'azote", "le chlore",
 "La chimie organique est la chimie des composés du carbone."),
(1, "Parmi ces composés, lequel n'est PAS un composé organique ?", "le dioxyde de carbone CO₂", "le méthane CH₄", "l'éthanol C₂H₆O", "l'acide éthanoïque C₂H₄O₂",
 "CO₂, CO, les carbonates et les cyanures sont classés en chimie minérale."),
(1, "Le sulfate de cuivre anhydre blanc qui devient bleu au contact des produits de combustion met en évidence :", "l'eau, donc l'élément hydrogène", "le dioxyde de carbone, donc le carbone", "l'élément oxygène", "l'élément azote",
 "Le sulfate de cuivre anhydre bleuit en présence d'eau, formée à partir de l'hydrogène du composé."),
(2, "Une chaîne carbonée saturée ne contient :", "que des liaisons simples entre atomes de carbone", "que des liaisons doubles", "au moins une liaison triple", "aucun atome d'hydrogène",
 "Saturée signifie uniquement des liaisons simples C–C."),
(2, "D'après ce schéma, combien d'atomes de carbone compte la molécule représentée en formule topologique ?", "5", "4", "3", "6",
 "4 sommets et extrémités sur la chaîne + 1 extrémité de la ramification : 5 carbones (2-méthylbutane).", "c1c-formules-ecriture"),
(2, "Un gaz organique a une densité par rapport à l'air d = 2,0. Sa masse molaire vaut :", "58 g/mol", "29 g/mol", "14,5 g/mol", "31 g/mol",
 "M = 29 × d = 29 × 2,0 = 58 g/mol."),
(2, "Des isomères sont des composés qui ont :", "la même formule brute mais des formules développées différentes", "la même formule développée mais des formules brutes différentes", "des masses molaires différentes", "obligatoirement les mêmes propriétés chimiques",
 "C'est la définition de l'isomérie de constitution."),
(3, "Le pourcentage massique de carbone dans l'éthanol C₂H₆O vaut environ (C = 12 ; H = 1 ; O = 16 g/mol) :", "52,2 %", "13,0 %", "34,8 %", "26,1 %",
 "M = 46 g/mol ; %C = 24 / 46 × 100 ≈ 52,2 %."),
(3, "Un hydrocarbure CxHy de masse molaire 56 g/mol contient 85,7 % de carbone. Sa formule brute est :", "C₄H₈", "C₄H₁₀", "C₃H₈", "C₅H₁₂",
 "x = 0,857 × 56 / 12 = 4 et y = 56 − 48 = 8."),
(4, "La combustion complète d'un hydrocarbure donne 8,8 g de CO₂ et 4,5 g d'eau ; sa masse molaire est 58 g/mol. Sa formule brute est :", "C₄H₁₀", "C₂H₅", "C₄H₈", "C₅H₁₂",
 "n(C) = 8,8 / 44 = 0,2 mol ; n(H) = 2 × 4,5 / 18 = 0,5 mol ; C:H = 2:5, soit (C₂H₅)k avec 29k = 58 : k = 2."),
(4, "Pour un composé CxHyOz, la relation exacte entre les pourcentages massiques et la masse molaire M est :", "12x / %C = y / %H = 16z / %O = M / 100", "x / %C = y / %H = z / %O = M / 100", "12x × %C = y × %H = 16z × %O = 100M", "12x / %C = y / %H = 16z / %O = 100 / M",
 "La masse de chaque élément dans une mole est proportionnelle à son pourcentage : 12x / %C = M / 100, etc."),
]),

dict(
nom="Alcanes : structure, nomenclature et réactions",
fiche="""## Définition et structure
• Alcanes : hydrocarbures saturés à chaîne ouverte, de formule générale CnH2n+2.
• Chaque carbone est tétraédrique : angles HCH = 109°28′ ; d(C–H) = 110 pm ; d(C–C) = 154 pm.
• Libre rotation autour des liaisons simples C–C.
[[schema:c1c-methane-tetraedre|Le méthane : un carbone tétraédrique]]

## Nomenclature
• Alcanes linéaires : méthane (1 C), éthane (2), propane (3), butane (4), pentane (5), hexane (6), heptane (7), octane (8), nonane (9), décane (10).
• Groupes alkyles : méthyle –CH₃, éthyle –CH₂–CH₃, propyle…
• Alcane ramifié : 1) chaîne la plus longue = nom de base ; 2) numéroter pour avoir les plus petits indices ; 3) groupes classés par ordre alphabétique, préfixes di-, tri- s'ils se répètent.
• Exemples : CH₃–CH(CH₃)–CH₂–CH₃ → 2-méthylbutane ; CH₃–C(CH₃)₂–CH₃ → 2,2-diméthylpropane.

## Propriétés physiques
• De C1 à C4 : gaz ; de C5 à C16 : liquides ; au-delà : solides. Insolubles dans l'eau.

## Combustion
• Complète : CnH2n+2 + (3n+1)/2 O₂ → n CO₂ + (n+1) H₂O.
• Incomplète (manque de dioxygène) : formation de CO (gaz mortel) ou de carbone (suie).

## Substitution photochimique (à la lumière)
• CH₄ + Cl₂ → CH₃Cl + HCl (chlorométhane).
• Substitutions successives : CH₂Cl₂ (dichlorométhane), CHCl₃ (trichlorométhane ou chloroforme), CCl₄ (tétrachlorométhane).
• Un atome H est remplacé par un atome Cl : la chaîne carbonée n'est pas modifiée.

## Cycloalcanes
• Chaîne fermée saturée : CnH2n (cyclohexane C₆H₁₂).

## Exemple résolu
Masse de CO₂ produite par la combustion complète de 58 g de butane (M = 58 g/mol) :
n(C₄H₁₀) = 1 mol → n(CO₂) = 4 mol → m = 4 × 44 = 176 g.

## Pièges à éviter
• Chercher la chaîne la plus longue même si elle est « pliée » : CH₃–CH₂–CH(CH₂–CH₃)–CH₃ est le 3-méthylpentane.
• Un cycloalcane a la même formule générale qu'un alcène (CnH2n) mais il est saturé.""",
questions=[
(1, "La formule générale des alcanes (chaîne ouverte) est :", "CnH2n+2", "CnH2n", "CnH2n−2", "CnH2n+1",
 "Alcanes : hydrocarbures saturés, CnH2n+2."),
(1, "D'après ce schéma, l'angle entre deux liaisons C–H du méthane vaut :", "109°28′", "120°", "90°", "180°",
 "Les 4 liaisons pointent vers les sommets d'un tétraèdre régulier.", "c1c-methane-tetraedre"),
(1, "L'alcane à 3 atomes de carbone est :", "le propane C₃H₈", "le propane C₃H₆", "le butane C₄H₁₀", "l'éthane C₂H₆",
 "n = 3 : C₃H(2×3+2) = C₃H₈."),
(2, "Un alcane a pour masse molaire 72 g/mol. Sa formule brute est :", "C₅H₁₂", "C₆H₁₄", "C₄H₁₀", "C₅H₁₀",
 "14n + 2 = 72 donne n = 5."),
(2, "Le nom de l'alcane CH₃–CH(CH₃)–CH₂–CH₃ est :", "2-méthylbutane", "3-méthylbutane", "1,1-diméthylpropane", "2-éthylpropane",
 "Chaîne la plus longue : 4 C ; méthyle sur le carbone 2 (plus petit indice)."),
(2, "La réaction du méthane avec le dichlore à la lumière est une réaction de :", "substitution", "addition", "polymérisation", "déshydratation",
 "Un atome H est remplacé par un atome Cl : CH₄ + Cl₂ → CH₃Cl + HCl."),
(2, "La formule brute du cyclohexane est :", "C₆H₁₂", "C₆H₁₄", "C₆H₆", "C₆H₁₀",
 "Un cycloalcane a pour formule CnH2n."),
(3, "La combustion complète d'une mole de propane consomme :", "5 mol de dioxygène", "3 mol de dioxygène", "4 mol de dioxygène", "10 mol de dioxygène",
 "(3n + 1)/2 = (9 + 1)/2 = 5 : C₃H₈ + 5 O₂ → 3 CO₂ + 4 H₂O."),
(3, "Le nom de CH₃–C(CH₃)₂–CH₃ est :", "2,2-diméthylpropane", "2-méthylbutane", "pentane", "1,1-diméthylpropane",
 "Chaîne principale de 3 C, deux méthyles sur le carbone 2."),
(3, "La combustion complète de 58 g de butane C₄H₁₀ produit une masse de CO₂ égale à :", "176 g", "44 g", "88 g", "232 g",
 "n(butane) = 58 / 58 = 1 mol → 4 mol de CO₂ → 4 × 44 = 176 g."),
(4, "Le nom correct de CH₃–CH₂–CH(CH₂–CH₃)–CH₃ est :", "3-méthylpentane", "2-éthylbutane", "3-éthylbutane", "2-méthylpentane",
 "La chaîne la plus longue compte 5 C (en passant par le groupe éthyle) ; le méthyle est sur le carbone 3."),
(4, "La monochloration photochimique du méthane suivie d'une deuxième substitution donne :", "le dichlorométhane CH₂Cl₂", "le chloroforme CHCl₃", "le chloroéthane C₂H₅Cl", "le 1,2-dichloroéthane",
 "CH₄ → CH₃Cl → CH₂Cl₂ : deux atomes H remplacés par deux atomes Cl."),
]),

dict(
nom="Alcènes et alcynes",
fiche="""## Définitions et structure
• Alcènes : hydrocarbures insaturés avec une liaison double C=C ; formule CnH2n (n ≥ 2).
• Éthylène (éthène) C₂H₄ : molécule plane, angles de 120°, d(C=C) = 134 pm.
• Alcynes : une liaison triple C≡C ; formule CnH2n−2. Acétylène (éthyne) C₂H₂ : molécule linéaire, d(C≡C) = 120 pm.
[[schema:c1c-acetylene|L'acétylène, molécule linéaire]]

## Nomenclature
• Suffixe -ène (alcène) ou -yne (alcyne), précédé de l'indice le plus petit de la liaison multiple.
• CH₂=CH–CH₂–CH₃ : but-1-ène ; CH₃–CH=CH–CH₃ : but-2-ène ; CH≡C–CH₃ : propyne.

## Isomérie Z/E
• Possible si chaque carbone de la double liaison porte deux groupes différents (pas de rotation autour de C=C).
• Z : groupes les plus importants du même côté ; E : de part et d'autre.
[[schema:c1c-isomerie-ze|Les deux isomères du but-2-ène]]

## Préparations
• Éthylène : déshydratation de l'éthanol (H₂SO₄ concentré, chauffage) : C₂H₅OH → C₂H₄ + H₂O.
• Acétylène : CaC₂ + 2 H₂O → C₂H₂ + Ca(OH)₂.

## Réactions d'addition (la liaison multiple s'ouvre)
• Hydrogénation : C₂H₄ + H₂ → C₂H₆ (catalyseur Ni, Pt ou Pd) ; un alcyne donne un alcane, ou s'arrête à l'alcène avec le palladium désactivé (catalyseur de Lindlar).
• Halogénation : C₂H₄ + Br₂ → CH₂Br–CH₂Br (1,2-dibromoéthane) : l'eau de brome orange se décolore (test des insaturations).
• Hydracides HX et eau (catalyseur acide) : C₂H₄ + H₂O → C₂H₅OH.
• Règle de Markovnikov : sur un alcène dissymétrique, H se fixe sur le carbone le plus hydrogéné. Propène + HCl → 2-chloropropane (majoritaire).

## Polymérisation
• n CH₂=CH₂ → –(CH₂–CH₂)n– : polyéthylène (PE). Chlorure de vinyle CH₂=CHCl → PVC ; styrène → polystyrène (PS).
• Indice (degré) de polymérisation : n = M(polymère) / M(monomère).

## Exemple résolu
Un polyéthylène a M = 56 000 g/mol ; M(C₂H₄) = 28 g/mol → n = 56 000 / 28 = 2 000.

## Pièges à éviter
• Le but-1-ène et le propène n'ont pas d'isomères Z/E (un carbone porte deux H).
• Combustion d'un alcène : CnH2n + 3n/2 O₂ → n CO₂ + n H₂O.""",
questions=[
(1, "La formule générale des alcènes est :", "CnH2n", "CnH2n+2", "CnH2n−2", "CnHn",
 "Une double liaison C=C retire 2 atomes H par rapport à l'alcane."),
(1, "La formule générale des alcynes est :", "CnH2n−2", "CnH2n", "CnH2n+2", "CnH2n+1",
 "Une triple liaison retire 4 atomes H par rapport à l'alcane."),
(1, "D'après ce schéma, la molécule d'éthylène est :", "plane, avec des angles de 120°", "linéaire, avec des angles de 180°", "tétraédrique, avec des angles de 109°", "pyramidale",
 "Les 6 atomes de C₂H₄ sont dans un même plan, angles d'environ 120°.", "pc1a-ethylene"),
(1, "D'après ce schéma, la molécule d'acétylène C₂H₂ est :", "linéaire", "plane en forme de V", "tétraédrique", "cyclique",
 "Les 4 atomes de l'acétylène sont alignés (angles de 180°).", "c1c-acetylene"),
(2, "Le nom de CH₂=CH–CH₂–CH₃ est :", "but-1-ène", "but-2-ène", "but-3-ène", "butyne",
 "La double liaison commence au carbone 1 (indice le plus petit)."),
(2, "Le but-2-ène dont les deux groupes CH₃ sont du même côté de la double liaison s'appelle :", "le (Z)-but-2-ène", "le (E)-but-2-ène", "le but-1-ène", "le 2-méthylpropène",
 "Z (de l'allemand zusammen, « ensemble ») : les groupes CH₃ sont du même côté de la double liaison."),
(2, "Lequel de ces alcènes présente une isomérie Z/E ?", "le but-2-ène", "le but-1-ène", "le propène", "le 2-méthylpropène",
 "Dans le but-2-ène, chaque carbone de C=C porte deux groupes différents (H et CH₃)."),
(2, "Un alcène décolore l'eau de brome car il subit :", "une addition de dibrome sur la double liaison", "une substitution d'un atome H", "une combustion", "une polymérisation",
 "Br₂ s'additionne sur C=C : C₂H₄ + Br₂ → CH₂Br–CH₂Br."),
(3, "D'après la règle de Markovnikov, l'addition de HCl sur le propène donne majoritairement :", "le 2-chloropropane", "le 1-chloropropane", "le 1,2-dichloropropane", "le chloroéthane",
 "H se fixe sur le carbone le plus hydrogéné (CH₂) et Cl sur le carbone central."),
(3, "Le catalyseur de Lindlar (palladium désactivé) permet de transformer un alcyne en :", "alcène", "alcane", "alcool", "cycloalcane",
 "Avec ce catalyseur, l'hydrogénation s'arrête au stade de l'alcène."),
(3, "L'acétylène se prépare au laboratoire par action de l'eau sur :", "le carbure de calcium CaC₂", "le carbonate de calcium CaCO₃", "l'éthanol", "le méthane",
 "CaC₂ + 2 H₂O → C₂H₂ + Ca(OH)₂."),
(3, "Le monomère du PVC est :", "le chlorure de vinyle CH₂=CHCl", "l'éthylène CH₂=CH₂", "le styrène", "le propène",
 "PVC = polychlorure de vinyle, obtenu par polymérisation de CH₂=CHCl."),
(4, "Un polyéthylène a une masse molaire de 56 000 g/mol (C = 12 ; H = 1). Son indice de polymérisation vaut :", "2 000", "4 000", "1 000", "56 000",
 "n = M(polymère) / M(C₂H₄) = 56 000 / 28 = 2 000."),
(4, "L'hydratation de l'éthylène (catalyseur acide) donne :", "l'éthanol", "l'éthanal", "l'acide éthanoïque", "l'éthane",
 "C₂H₄ + H₂O → CH₃–CH₂OH : addition d'eau sur la double liaison."),
]),

dict(
nom="Benzène et composés aromatiques",
fiche="""## Structure du benzène
• Formule brute C₆H₆ ; liquide incolore, odeur caractéristique, toxique.
• Molécule plane : les 6 carbones forment un hexagone régulier ; toutes les liaisons C–C ont la même longueur, 140 pm, intermédiaire entre C–C (154 pm) et C=C (134 pm).
• Les 6 électrons des « doubles liaisons » sont délocalisés sur tout le cycle : on représente un cercle dans l'hexagone.
[[schema:c1c-benzene|Représentations du benzène]]

## Réactions de substitution (les plus faciles : le cycle est conservé)
• Halogénation (catalyseur AlCl₃ ou FeCl₃) : C₆H₆ + Cl₂ → C₆H₅Cl + HCl (chlorobenzène).
• Nitration (HNO₃ + H₂SO₄ concentrés) : C₆H₆ + HNO₃ → C₆H₅NO₂ + H₂O (nitrobenzène).
• Sulfonation (H₂SO₄ fumant) : C₆H₆ + H₂SO₄ → C₆H₅SO₃H + H₂O.
• Alkylation (AlCl₃) : C₆H₆ + CH₃Cl → C₆H₅–CH₃ + HCl (toluène ou méthylbenzène).

## Réactions d'addition (plus difficiles)
• Hydrogénation (Ni, chauffage, pression) : C₆H₆ + 3 H₂ → C₆H₁₂ (cyclohexane).
• Addition de dichlore à la lumière (UV) : C₆H₆ + 3 Cl₂ → C₆H₆Cl₆ (hexachlorocyclohexane, ancien insecticide).

## Dérivés disubstitués
• Positions 1,2 (ortho), 1,3 (méta), 1,4 (para) : il existe 3 isomères du dichlorobenzène.

## Combustion
• 2 C₆H₆ + 15 O₂ → 12 CO₂ + 6 H₂O ; dans l'air, flamme fuligineuse (beaucoup de suie) car la molécule est riche en carbone.

## Toxicité
• Le benzène est cancérigène : au laboratoire, on le remplace par le toluène, moins toxique.

## Exemple résolu
Nitration de 7,8 g de benzène (M = 78 g/mol) : n = 0,1 mol → 0,1 mol de nitrobenzène (M = 123 g/mol), soit 12,3 g au maximum.

## Pièges à éviter
• Malgré l'écriture avec 3 doubles liaisons, le benzène ne décolore pas facilement l'eau de brome : il préfère la substitution.
• Substitution : C₆H₆ devient C₆H₅–X ; addition : le nombre d'atomes H ne diminue pas.""",
questions=[
(1, "La formule brute du benzène est :", "C₆H₆", "C₆H₁₂", "C₆H₁₄", "C₆H₁₀",
 "Le benzène est un cycle de 6 carbones portant chacun un hydrogène."),
(1, "La molécule de benzène est :", "plane", "linéaire", "tétraédrique", "pyramidale",
 "Les 12 atomes du benzène sont dans un même plan."),
(2, "D'après ce schéma, dans le benzène, toutes les liaisons carbone-carbone mesurent :", "140 pm, valeur intermédiaire entre simple et double liaison", "154 pm comme une liaison simple", "134 pm comme une liaison double", "alternativement 154 pm et 134 pm",
 "Les électrons délocalisés rendent les 6 liaisons identiques (140 pm).", "c1c-benzene"),
(2, "La réaction C₆H₆ + Cl₂ → C₆H₅Cl + HCl (catalyseur AlCl₃) est une :", "substitution", "addition", "élimination", "polymérisation",
 "Un atome H du cycle est remplacé par un atome Cl ; le cycle est conservé."),
(2, "L'hydrogénation totale du benzène (Ni, chauffage) donne :", "le cyclohexane", "l'hexane", "le cyclohexène", "le toluène",
 "C₆H₆ + 3 H₂ → C₆H₁₂ (cyclohexane)."),
(2, "Le toluène est :", "le méthylbenzène C₆H₅–CH₃", "l'éthylbenzène", "le chlorobenzène", "le cyclohexane",
 "Toluène = benzène portant un groupe méthyle."),
(2, "La flamme du benzène qui brûle à l'air est très fuligineuse parce que :", "la molécule est riche en carbone", "le benzène contient de l'oxygène", "le benzène est un gaz", "la combustion est toujours complète",
 "Le rapport C/H élevé (1 pour 1) favorise la formation de suie."),
(3, "La nitration du benzène se fait avec :", "un mélange d'acide nitrique et d'acide sulfurique concentrés", "de l'acide nitrique dilué seul", "du dichlore à la lumière", "du dihydrogène sur nickel",
 "HNO₃ + H₂SO₄ concentrés : C₆H₆ + HNO₃ → C₆H₅NO₂ + H₂O."),
(3, "L'addition du dichlore sur le benzène, à la lumière, donne :", "C₆H₆Cl₆", "C₆H₅Cl", "C₆Cl₆", "C₆H₄Cl₂",
 "C₆H₆ + 3 Cl₂ → C₆H₆Cl₆ : les 6 atomes H sont conservés, 6 Cl s'ajoutent."),
(3, "Le nombre d'isomères du dichlorobenzène C₆H₄Cl₂ est :", "3", "2", "4", "6",
 "Positions ortho (1,2), méta (1,3) et para (1,4)."),
(4, "La nitration de 7,8 g de benzène donne au maximum une masse de nitrobenzène de (C = 12 ; H = 1 ; N = 14 ; O = 16) :", "12,3 g", "7,8 g", "123 g", "6,15 g",
 "n = 7,8 / 78 = 0,1 mol ; M(C₆H₅NO₂) = 123 g/mol ; m = 12,3 g."),
(4, "On remplace le benzène par le toluène comme solvant au laboratoire parce que le benzène :", "est cancérigène", "ne dissout rien", "est un gaz à température ambiante", "explose au contact de l'eau",
 "Le benzène est classé cancérigène ; le toluène est nettement moins toxique."),
]),

dict(
nom="Pétrole et gaz naturel",
fiche="""## Origine et composition
• Le pétrole et le gaz naturel proviennent de la lente transformation de matières organiques (planctons) enfouies dans les sédiments pendant des millions d'années.
• Pétrole brut : mélange complexe d'hydrocarbures (alcanes surtout, cycloalcanes, aromatiques) avec un peu de soufre.
• Gaz naturel : surtout du méthane CH₄, avec un peu d'éthane, de propane et de butane.
• En Côte d'Ivoire : gisements en mer (offshore), raffinage à Abidjan ; le gaz naturel alimente une grande partie des centrales électriques.

## Distillation fractionnée (raffinage)
• Le pétrole chauffé est séparé dans une colonne selon les températures d'ébullition : les plus volatils sortent en haut.
[[schema:c1c-colonne-distillation|Distillation fractionnée du pétrole]]
• Gaz (C1 à C4) → essences → kérosène → gazole → fioul et bitumes (en bas).

## Craquage et vapocraquage
• Craquage : casser les grosses molécules en molécules plus petites, plus demandées (essences).
• Exemple : C₁₀H₂₂ → C₈H₁₈ + C₂H₄.
• Vapocraquage (en présence de vapeur d'eau, vers 800 °C) : production d'éthylène et de propène pour les matières plastiques.

## Reformage catalytique
• Transforme les alcanes linéaires en alcanes ramifiés, cycliques ou aromatiques : il augmente l'indice d'octane et produit du dihydrogène.

## Indice d'octane
• Mesure la résistance d'une essence à l'auto-inflammation (cliquetis).
• 2,2,4-triméthylpentane (« iso-octane ») : indice 100 ; heptane : indice 0.
• Une essence d'indice 95 se comporte comme un mélange de 95 % d'iso-octane et 5 % d'heptane.

## Produits dérivés
• GPL (propane, butane) des bouteilles de gaz ; carburants ; lubrifiants ; bitume des routes ; matières plastiques, solvants, engrais.

## Impact sur l'environnement
• Combustion : CO₂, gaz à effet de serre (réchauffement climatique).
• Soufre → SO₂ → pluies acides : on désulfure les carburants.
• Marées noires lors d'accidents en mer.

## Pièges à éviter
• La distillation sépare sans transformer les molécules ; le craquage et le reformage les transforment.
• Un indice d'octane élevé ne signifie pas une essence contenant plus d'octane, mais une meilleure résistance au cliquetis.""",
questions=[
(1, "Le pétrole brut est essentiellement un mélange :", "d'hydrocarbures", "d'alcools", "d'acides carboxyliques", "de sels minéraux",
 "Le pétrole contient surtout des alcanes, des cycloalcanes et des aromatiques."),
(1, "Le constituant principal du gaz naturel est :", "le méthane", "le butane", "le propane", "l'éthylène",
 "Le gaz naturel est composé en grande majorité de méthane CH₄."),
(1, "Le gaz des bouteilles domestiques (GPL) est principalement constitué de :", "propane et butane", "méthane et éthane", "dihydrogène", "dioxyde de carbone",
 "GPL : gaz de pétrole liquéfiés, propane et butane."),
(2, "La distillation fractionnée du pétrole sépare les constituants selon :", "leur température d'ébullition", "leur couleur", "leur solubilité dans l'eau", "leur masse volumique uniquement",
 "Chaque fraction est recueillie dans un intervalle de températures d'ébullition."),
(2, "D'après ce schéma, la fraction recueillie en haut de la colonne est :", "les gaz (C1 à C4)", "le gazole", "le bitume", "le kérosène",
 "La température décroît vers le haut : les composés les plus volatils sortent en haut.", "c1c-colonne-distillation"),
(2, "Le craquage permet de :", "casser les grosses molécules en molécules plus petites", "assembler de petites molécules en polymères", "séparer les fractions par ébullition", "éliminer le soufre",
 "On obtient davantage d'essences à partir des fractions lourdes."),
(2, "Le vapocraquage est surtout utilisé pour produire :", "de l'éthylène et du propène", "du bitume", "du fioul lourd", "du méthane pur",
 "Ces alcènes sont les matières premières des plastiques."),
(3, "Complète l'équation de craquage : C₁₀H₂₂ → C₈H₁₈ + …", "C₂H₄", "C₂H₆", "C₂H₂", "CH₄",
 "Conservation : C 10 − 8 = 2 et H 22 − 18 = 4, soit C₂H₄."),
(3, "Le reformage catalytique a pour but principal :", "d'augmenter l'indice d'octane des essences", "de produire du bitume", "de désulfurer le gazole", "de liquéfier le gaz naturel",
 "Il transforme les alcanes linéaires en composés ramifiés, cycliques ou aromatiques."),
(3, "Une essence d'indice d'octane 95 se comporte comme un mélange contenant :", "95 % d'iso-octane et 5 % d'heptane", "95 % d'heptane et 5 % d'iso-octane", "95 % d'octane linéaire et 5 % d'eau", "95 % de benzène et 5 % de toluène",
 "Iso-octane : indice 100 ; heptane : indice 0."),
(4, "On désulfure les carburants pour limiter :", "les pluies acides dues au dioxyde de soufre", "l'effet de serre dû au dioxyde de carbone", "les marées noires", "le cliquetis du moteur",
 "Le soufre brûle en SO₂, qui forme des acides dans l'atmosphère."),
(4, "Le composé de référence d'indice d'octane 100 est :", "le 2,2,4-triméthylpentane", "l'octane linéaire", "l'heptane", "le méthane",
 "Le 2,2,4-triméthylpentane, très ramifié, résiste bien à l'auto-inflammation."),
]),

dict(
nom="Composés organiques oxygénés",
fiche="""## Groupes fonctionnels
[[schema:c1c-groupes-fonctionnels|Les principales familles de composés oxygénés]]
• Formules ci-dessous pour des composés saturés à chaîne ouverte.
• Alcool R–OH (groupe hydroxyle) ; éther-oxyde R–O–R′ ; tous deux de formule CnH2n+2O.
• Aldéhyde R–CHO ; cétone R–CO–R′ (groupe carbonyle) ; formule CnH2nO.
• Acide carboxylique R–COOH (groupe carboxyle) ; ester R–COO–R′ ; formule CnH2nO₂.

## Nomenclature (chaîne principale contenant le groupe fonctionnel)
• Alcool : suffixe -ol avec l'indice du carbone fonctionnel : CH₃–CH₂–CH₂OH propan-1-ol ; CH₃–CHOH–CH₃ propan-2-ol.
• Aldéhyde : suffixe -al (carbone 1) : CH₃–CHO éthanal.
• Cétone : suffixe -one : CH₃–CO–CH₃ propanone (acétone).
• Acide : acide …-oïque : HCOOH acide méthanoïque ; CH₃COOH acide éthanoïque.
• Ester R–COO–R′ : …-oate de …-yle : CH₃–COO–CH₂–CH₃ éthanoate d'éthyle.

## Classes d'alcools
• Primaire : le carbone fonctionnel est lié à 1 seul atome de carbone (éthanol, propan-1-ol).
• Secondaire : lié à 2 carbones (propan-2-ol).
• Tertiaire : lié à 3 carbones (2-méthylpropan-2-ol).

## Tests d'identification
• 2,4-DNPH : précipité jaune-orangé avec les aldéhydes ET les cétones (groupe carbonyle).
• Réactif de Schiff : coloration rose-violacé avec les aldéhydes seulement.
• Liqueur de Fehling chauffée : précipité rouge brique (Cu₂O) avec les aldéhydes seulement.
• Réactif de Tollens (nitrate d'argent ammoniacal) : miroir d'argent avec les aldéhydes seulement.
• Acide carboxylique : solution acide (le BBT vire au jaune).

## Méthode : identifier un composé carbonylé
1. DNPH positif → aldéhyde ou cétone.
2. Fehling, Tollens ou Schiff positif → aldéhyde ; négatif → cétone.

## Exemple
Un composé C₃H₆O donne un précipité jaune avec la DNPH mais rien avec la liqueur de Fehling : c'est la propanone CH₃–CO–CH₃.

## Pièges à éviter
• Propanal et propanone ont la même formule C₃H₆O : ce sont des isomères de fonction.
• Le nom d'un ester commence par la partie venant de l'acide.""",
questions=[
(1, "Le groupe caractéristique des alcools est :", "le groupe hydroxyle –OH", "le groupe carbonyle C=O", "le groupe carboxyle –COOH", "le groupe –COO–",
 "Un alcool possède un groupe –OH lié à un carbone tétragonal."),
(1, "Le nom de CH₃–CHO est :", "éthanal", "éthanol", "méthanal", "acide éthanoïque",
 "Aldéhyde à 2 carbones : suffixe -al."),
(1, "Le nom de CH₃–CO–CH₃ est :", "propanone", "propanal", "propan-2-ol", "acide propanoïque",
 "Cétone à 3 carbones : suffixe -one (acétone)."),
(2, "Le propan-2-ol CH₃–CHOH–CH₃ est un alcool :", "secondaire", "primaire", "tertiaire", "quaternaire",
 "Le carbone fonctionnel est lié à deux atomes de carbone."),
(2, "Le 2-méthylpropan-2-ol est un alcool :", "tertiaire", "primaire", "secondaire", "aromatique",
 "Son carbone fonctionnel est lié à trois atomes de carbone."),
(2, "Le nom de CH₃–COO–CH₂–CH₃ est :", "éthanoate d'éthyle", "éthanoate de méthyle", "propanoate de méthyle", "butanoate d'éthyle",
 "Partie acide CH₃–CO– : éthanoate ; partie alcool –CH₂–CH₃ : éthyle."),
(2, "Avec un aldéhyde, la liqueur de Fehling chauffée donne :", "un précipité rouge brique", "un miroir d'argent", "une coloration rose", "un précipité blanc",
 "Les ions Cu²⁺ sont réduits en oxyde de cuivre(I) Cu₂O, rouge brique."),
(2, "Le réactif de Tollens donne un miroir d'argent avec :", "les aldéhydes seulement", "les cétones seulement", "les aldéhydes et les cétones", "les alcools tertiaires",
 "Les aldéhydes réduisent les ions Ag⁺ en argent métallique."),
(3, "Un composé donne un précipité jaune avec la DNPH mais un test de Fehling négatif. C'est :", "une cétone", "un aldéhyde", "un alcool", "un acide carboxylique",
 "DNPH : groupe carbonyle ; Fehling négatif : ce n'est pas un aldéhyde."),
(3, "Le propanal et la propanone sont :", "des isomères de fonction", "le même composé", "des isomères Z/E", "deux alcools",
 "Même formule C₃H₆O mais groupes fonctionnels différents (aldéhyde et cétone)."),
(3, "L'éthanol C₂H₅OH a pour isomère de fonction :", "le méthoxyméthane CH₃–O–CH₃", "l'éthanal CH₃–CHO", "le méthanol CH₃OH", "l'éthane C₂H₆",
 "L'éther-oxyde CH₃–O–CH₃ a la même formule brute C₂H₆O."),
(4, "Un acide carboxylique saturé CnH2nO₂ a pour masse molaire 88 g/mol (C = 12 ; H = 1 ; O = 16). Sa formule brute est :", "C₄H₈O₂", "C₃H₆O₂", "C₅H₁₀O₂", "C₄H₈O",
 "14n + 32 = 88 donne n = 4."),
]),

dict(
nom="Éthanol : obtention, oxydation et dangers",
fiche="""## Obtention de l'éthanol
• Fermentation alcoolique des sucres (levures) : C₆H₁₂O₆ → 2 C₂H₅OH + 2 CO₂. C'est ainsi que se forme l'alcool du bangui (vin de palme), du tchapalo ou du vin.
• La distillation du vin de palme fermenté donne des boissons plus fortes (koutoukou).
• Industriellement : hydratation de l'éthylène (catalyseur acide) : C₂H₄ + H₂O → C₂H₅OH.

## Degré alcoolique
• Volume (en mL) d'éthanol pur contenu dans 100 mL de boisson. Masse volumique de l'éthanol : 0,79 g/mL.

## Combustion
• C₂H₅OH + 3 O₂ → 2 CO₂ + 3 H₂O : l'éthanol est un combustible (réchauds, biocarburant).

## Oxydation ménagée (le squelette carboné est conservé)
• Oxydant : dichromate de potassium acidifié (orange → vert, ions Cr³⁺) ou permanganate.
• Alcool primaire → aldéhyde (oxydant en défaut) → acide carboxylique (oxydant en excès).
  Éthanol → éthanal → acide éthanoïque (vinaigre).
• Alcool secondaire → cétone : propan-2-ol → propanone.
• Alcool tertiaire : pas d'oxydation ménagée.
• Oxydation catalytique par l'air sur du cuivre chauffé : éthanol → éthanal (lampe sans flamme).

## Dangers de la consommation abusive
• L'alcool agit sur le cerveau : baisse de vigilance, accidents de la route, violences.
• Consommé régulièrement en excès : maladies du foie (cirrhose), dépendance (alcoolisme), troubles cardiaques.
• Les boissons artisanales mal distillées peuvent contenir du méthanol, très toxique (cécité, mort).
• L'alcootest utilise la couleur du dichromate qui vire au vert en présence d'éthanol.

## Exemple résolu
Masse d'éthanol dans 1 L de vin à 12° : V = 12 × 10 = 120 mL ; m = 120 × 0,79 ≈ 95 g.

## Pièges à éviter
• Le degré alcoolique est un pourcentage en volume, pas en masse.
• Oxydation ménagée (squelette conservé) ≠ combustion (destruction de la molécule en CO₂ et H₂O).""",
questions=[
(1, "La fermentation alcoolique du glucose produit :", "de l'éthanol et du dioxyde de carbone", "de l'éthanol et du dioxygène", "du méthanol et de l'eau", "de l'acide éthanoïque et du dihydrogène",
 "C₆H₁₂O₆ → 2 C₂H₅OH + 2 CO₂."),
(1, "Une boisson à 12° contient :", "12 mL d'éthanol pur pour 100 mL de boisson", "12 g d'éthanol pour 100 g de boisson", "12 mL d'éthanol par litre", "12 % d'eau",
 "Le degré alcoolique est un pourcentage en volume."),
(1, "La consommation abusive d'alcool atteint particulièrement :", "le foie", "les os", "les dents", "la peau",
 "L'alcool est transformé par le foie ; l'excès provoque notamment la cirrhose."),
(2, "La combustion complète d'une mole d'éthanol consomme :", "3 mol de dioxygène", "2 mol de dioxygène", "3,5 mol de dioxygène", "6 mol de dioxygène",
 "C₂H₆O + 3 O₂ → 2 CO₂ + 3 H₂O."),
(2, "Dans l'industrie pétrochimique, on prépare l'éthanol par :", "hydratation de l'éthylène", "déshydratation de l'éthane", "craquage du méthane", "oxydation de l'éthanal",
 "C₂H₄ + H₂O → C₂H₅OH en présence d'un catalyseur acide."),
(2, "Lors de l'oxydation ménagée d'un alcool par le dichromate acidifié, la solution passe :", "de l'orange au vert", "du vert à l'orange", "du violet à l'incolore", "du bleu au rouge brique",
 "Les ions dichromate (orange) sont réduits en ions Cr³⁺ (verts)."),
(3, "L'oxydation ménagée de l'éthanol par un excès d'oxydant donne :", "l'acide éthanoïque", "l'éthanal", "la propanone", "l'éthylène",
 "Alcool primaire → aldéhyde → acide carboxylique quand l'oxydant est en excès."),
(3, "L'oxydation ménagée du propan-2-ol donne :", "la propanone", "le propanal", "l'acide propanoïque", "le propène",
 "Un alcool secondaire s'oxyde en cétone."),
(3, "Le 2-méthylpropan-2-ol traité par le dichromate acidifié :", "ne subit pas d'oxydation ménagée", "donne un aldéhyde", "donne une cétone", "donne un acide carboxylique",
 "Un alcool tertiaire n'a pas d'atome H sur son carbone fonctionnel : pas d'oxydation ménagée."),
(3, "Certaines boissons artisanales mal distillées sont dangereuses car elles peuvent contenir :", "du méthanol, qui peut rendre aveugle", "de l'eau pure", "du glucose", "du dioxyde de carbone dissous",
 "Le méthanol est très toxique : cécité, voire mort."),
(4, "La masse d'éthanol contenue dans 1 L de vin à 12° vaut environ (masse volumique de l'éthanol : 0,79 g/mL) :", "95 g", "120 g", "12 g", "152 g",
 "V = 120 mL d'éthanol ; m = 120 × 0,79 ≈ 95 g."),
(4, "L'oxydation ménagée de l'éthanol avec un défaut d'oxydant donne surtout :", "l'éthanal", "l'acide éthanoïque", "le dioxyde de carbone", "l'éthanoate d'éthyle",
 "Si l'oxydant manque, l'oxydation s'arrête au stade de l'aldéhyde."),
]),

dict(
nom="Estérification et hydrolyse d'un ester",
fiche="""## Estérification
• Réaction entre un acide carboxylique et un alcool : acide + alcool ⇌ ester + eau.
• R–COOH + R′–OH ⇌ R–COO–R′ + H₂O.
• Exemple : CH₃COOH + C₂H₅OH ⇌ CH₃COOC₂H₅ + H₂O (éthanoate d'éthyle, odeur fruitée).
• Caractéristiques : lente, limitée, athermique (pas d'effet thermique notable).

## Hydrolyse d'un ester
• Réaction inverse : ester + eau ⇌ acide + alcool ; elle aussi lente, limitée et athermique.

## Équilibre chimique
• Les deux réactions inverses se produisent simultanément : on atteint un état d'équilibre où les quantités ne varient plus.
• Le même équilibre est atteint en partant de 1 mol d'acide + 1 mol d'alcool ou de 1 mol d'ester + 1 mol d'eau.
[[schema:c1c-esterification-courbe|Évolution de la quantité d'ester au cours du temps]]

## Rendement (mélange équimolaire acide + alcool)
• r = n(ester obtenu) / n(ester attendu si la réaction était totale).
• Alcool primaire : 67 % ; secondaire : 60 % ; tertiaire : environ 5 %.

## Facteurs cinétiques et amélioration du rendement
• Chauffage et catalyseur (acide sulfurique) : l'équilibre est atteint plus vite, mais le rendement n'est pas modifié.
• Pour augmenter le rendement : utiliser un réactif en excès ou éliminer un produit (l'eau ou l'ester) au fur et à mesure.

## Exemple résolu
0,5 mol d'acide éthanoïque + 0,5 mol d'éthanol (primaire) : à l'équilibre, n(ester) = 0,67 × 0,5 ≈ 0,33 mol ; il reste 0,17 mol d'acide.

## Pièges à éviter
• Le catalyseur ne change pas la limite de la réaction, seulement sa vitesse.
• Nom de l'ester : partie acide en premier (éthanoate), partie alcool ensuite (d'éthyle).""",
questions=[
(1, "L'estérification est la réaction entre :", "un acide carboxylique et un alcool", "un aldéhyde et une cétone", "un alcane et le dichlore", "un ester et l'eau",
 "Acide + alcool ⇌ ester + eau."),
(1, "Les produits d'une estérification sont :", "un ester et de l'eau", "un ester et du dihydrogène", "un acide et un alcool", "un aldéhyde et de l'eau",
 "R–COOH + R′–OH ⇌ R–COO–R′ + H₂O."),
(1, "L'estérification est une réaction :", "lente, limitée et athermique", "rapide, totale et exothermique", "rapide, limitée et endothermique", "lente, totale et explosive",
 "Ce sont les trois caractéristiques de l'estérification (et de l'hydrolyse)."),
(2, "L'hydrolyse d'un ester donne :", "un acide carboxylique et un alcool", "un ester et de l'eau", "un aldéhyde et une cétone", "un alcane et de l'eau",
 "C'est la réaction inverse de l'estérification."),
(2, "Dans une estérification, l'acide sulfurique ajouté joue le rôle de :", "catalyseur", "réactif principal", "produit", "solvant inerte qui augmente le rendement",
 "Il accélère la réaction sans modifier l'état d'équilibre final."),
(2, "L'acide éthanoïque réagit avec le méthanol. L'ester obtenu est :", "l'éthanoate de méthyle", "le méthanoate d'éthyle", "l'éthanoate d'éthyle", "le propanoate de méthyle",
 "Partie acide : éthanoate ; partie alcool : méthyle."),
(2, "D'après cette courbe (mélange équimolaire avec un alcool primaire), le rendement final vaut :", "67 %", "100 %", "33 %", "5 %",
 "La quantité d'ester plafonne à 0,67 mol pour 1 mol de chaque réactif.", "c1c-esterification-courbe"),
(3, "Pour un mélange équimolaire d'acide et d'alcool secondaire, le rendement de l'estérification vaut environ :", "60 %", "67 %", "5 %", "100 %",
 "Primaire 67 %, secondaire 60 %, tertiaire environ 5 %."),
(3, "Le propanoate d'éthyle est obtenu à partir de :", "l'acide propanoïque et l'éthanol", "l'acide éthanoïque et le propan-1-ol", "l'acide propanoïque et le méthanol", "l'acide éthanoïque et l'éthanol",
 "Propanoate : acide propanoïque ; éthyle : éthanol."),
(3, "Pour augmenter le rendement d'une estérification, on peut :", "mettre un des réactifs en excès", "ajouter davantage de catalyseur", "remplacer l'alcool primaire par un alcool tertiaire", "ajouter de l'eau au départ",
 "Un excès de réactif (ou l'élimination d'un produit) déplace l'équilibre ; le catalyseur ne change que la vitesse ; un alcool tertiaire donne un rendement bien plus faible."),
(4, "On mélange 0,5 mol d'acide éthanoïque et 0,5 mol d'éthanol. À l'équilibre, la quantité d'ester vaut environ :", "0,33 mol", "0,50 mol", "0,17 mol", "0,25 mol",
 "Rendement de 67 % : 0,67 × 0,5 ≈ 0,33 mol."),
(4, "On part de 1 mol d'éthanoate d'éthyle et 1 mol d'eau. À l'équilibre, il reste environ :", "0,67 mol d'ester", "0,33 mol d'ester", "0 mol d'ester", "1 mol d'ester",
 "On atteint le même équilibre qu'en partant de 1 mol d'acide et 1 mol d'éthanol : 0,67 mol d'ester ; seuls 33 % de l'ester sont hydrolysés."),
]),

dict(
nom="Oxydoréduction : couples ion métallique/métal",
fiche="""## Expérience de référence
• Une lame de zinc plongée dans une solution bleue de sulfate de cuivre(II) se recouvre d'un dépôt rouge de cuivre ; la solution se décolore et contient des ions Zn²⁺.
• Bilan : Zn + Cu²⁺ → Zn²⁺ + Cu.
• De même, un fil de cuivre dans une solution de nitrate d'argent se couvre d'argent et la solution bleuit : Cu + 2 Ag⁺ → Cu²⁺ + 2 Ag.

## Définitions
• Oxydation : perte d'électrons. Zn → Zn²⁺ + 2 e⁻.
• Réduction : gain d'électrons. Cu²⁺ + 2 e⁻ → Cu.
• Réducteur : espèce capable de céder des électrons (Zn) ; oxydant : espèce capable de capter des électrons (Cu²⁺).
• Réaction d'oxydoréduction : transfert d'électrons du réducteur d'un couple vers l'oxydant d'un autre couple.

## Couple oxydant/réducteur
• Un ion métallique et le métal correspondant forment un couple Mⁿ⁺/M : Mⁿ⁺ + n e⁻ ⇌ M (demi-équation électronique).
• Exemples : Cu²⁺/Cu, Zn²⁺/Zn, Fe²⁺/Fe, Ag⁺/Ag, Al³⁺/Al, Pb²⁺/Pb.

## Écrire l'équation bilan
1. Écrire les deux demi-équations dans le sens où elles se produisent.
2. Multiplier pour que le nombre d'électrons cédés soit égal au nombre d'électrons captés.
3. Additionner : les électrons n'apparaissent pas dans le bilan.
Exemple : 2 × (Al → Al³⁺ + 3 e⁻) et 3 × (Cu²⁺ + 2 e⁻ → Cu) donnent 2 Al + 3 Cu²⁺ → 2 Al³⁺ + 3 Cu.

## Identifier les ions par la soude (ions HO⁻)
• Cu²⁺ : précipité bleu Cu(OH)₂ ; Fe²⁺ : précipité vert Fe(OH)₂ ; Fe³⁺ : précipité rouille Fe(OH)₃ ; Zn²⁺ et Al³⁺ : précipité blanc.

## Exemple résolu
Zinc en excès dans 100 mL de solution de Cu²⁺ à 0,10 mol/L : n(Cu²⁺) = 0,010 mol → 0,010 mol de cuivre déposé, soit m = 0,010 × 63,5 = 0,635 g.

## Pièges à éviter
• Le réducteur est l'espèce qui est oxydée ; l'oxydant est l'espèce qui est réduite.
• Dans le bilan, les charges doivent aussi être conservées : Cu + Ag⁺ → Cu²⁺ + Ag est faux.""",
questions=[
(1, "Une oxydation est :", "une perte d'électrons", "un gain d'électrons", "un gain de protons", "une réaction avec le dioxygène uniquement",
 "Le réducteur s'oxyde en cédant des électrons."),
(1, "Un oxydant est une espèce chimique capable de :", "capter des électrons", "céder des électrons", "céder des protons", "capter des protons",
 "L'oxydant gagne des électrons : il est réduit."),
(1, "La demi-équation électronique du couple Cu²⁺/Cu s'écrit :", "Cu²⁺ + 2 e⁻ ⇌ Cu", "Cu + 2 e⁻ ⇌ Cu²⁺", "Cu²⁺ ⇌ Cu + 2 e⁻", "Cu²⁺ + e⁻ ⇌ Cu",
 "L'oxydant Cu²⁺ capte 2 électrons pour donner le réducteur Cu."),
(2, "Une lame de zinc plongée dans une solution de sulfate de cuivre(II) :", "se recouvre d'un dépôt rouge de cuivre", "se recouvre d'un dépôt blanc de zinc", "ne subit aucune transformation", "dégage du dihydrogène",
 "Zn + Cu²⁺ → Zn²⁺ + Cu : le cuivre se dépose sur la lame."),
(2, "Dans la réaction Zn + Cu²⁺ → Zn²⁺ + Cu, le réducteur est :", "Zn", "Cu²⁺", "Zn²⁺", "Cu",
 "Le zinc cède 2 électrons : c'est le réducteur, il est oxydé."),
(2, "Un fil de cuivre plongé dans une solution de nitrate d'argent provoque :", "un dépôt d'argent et une coloration bleue de la solution", "un dépôt de cuivre et une décoloration", "un dégagement gazeux", "aucune réaction",
 "Cu + 2 Ag⁺ → Cu²⁺ + 2 Ag : les ions Cu²⁺ formés colorent la solution en bleu."),
(2, "Avec la soude, une solution contenant des ions Fe³⁺ donne un précipité :", "rouille", "vert", "bleu", "blanc",
 "Fe³⁺ + 3 HO⁻ → Fe(OH)₃, précipité rouille."),
(3, "Avec la soude, les ions Fe²⁺ donnent un précipité :", "vert", "rouille", "bleu", "rouge brique",
 "Fe²⁺ + 2 HO⁻ → Fe(OH)₂, précipité vert."),
(3, "L'équation correctement équilibrée de la réaction entre le cuivre et les ions argent est :", "Cu + 2 Ag⁺ → Cu²⁺ + 2 Ag", "Cu + Ag⁺ → Cu²⁺ + Ag", "Cu²⁺ + 2 Ag → Cu + 2 Ag⁺", "2 Cu + Ag⁺ → 2 Cu²⁺ + Ag",
 "Le cuivre cède 2 électrons, chaque ion Ag⁺ en capte 1 : il faut 2 Ag⁺ (charges : 2+ de chaque côté)."),
(3, "Dans la réaction Fe + Cu²⁺ → Fe²⁺ + Cu, l'espèce réduite est :", "l'ion Cu²⁺", "le fer Fe", "l'ion Fe²⁺", "le cuivre Cu",
 "Cu²⁺ gagne 2 électrons : il est réduit (c'est l'oxydant)."),
(4, "Du zinc en excès réagit avec 100 mL de solution de Cu²⁺ à 0,10 mol/L. La masse de cuivre déposée vaut (Cu = 63,5 g/mol) :", "0,635 g", "6,35 g", "0,0635 g", "1,27 g",
 "n(Cu) = n(Cu²⁺) = 0,10 × 0,100 = 0,010 mol ; m = 0,010 × 63,5 = 0,635 g."),
(4, "Les coefficients de l'équation … Al + … Cu²⁺ → … Al³⁺ + … Cu sont :", "2 ; 3 ; 2 ; 3", "1 ; 1 ; 1 ; 1", "3 ; 2 ; 3 ; 2", "1 ; 3 ; 1 ; 3",
 "Al cède 3 e⁻ et Cu²⁺ en capte 2 : il faut 6 électrons, donc 2 Al et 3 Cu²⁺."),
]),

dict(
nom="Classification qualitative des couples rédox",
fiche="""## Principe
• On compare les couples en observant quelles réactions se produisent spontanément.
• Le fer réagit avec Cu²⁺ (dépôt de cuivre) mais le cuivre ne réagit pas avec Fe²⁺ : le fer est plus réducteur que le cuivre, Cu²⁺ est plus oxydant que Fe²⁺.
• Le zinc réagit avec Fe²⁺ : le zinc est plus réducteur que le fer.

## Action des acides sur les métaux (couple H⁺/H₂)
• Le fer, le zinc, l'aluminium sont attaqués par l'acide chlorhydrique avec dégagement de dihydrogène :
  Fe + 2 H⁺ → Fe²⁺ + H₂ ; Zn + 2 H⁺ → Zn²⁺ + H₂.
• Le cuivre, l'argent et l'or ne sont pas attaqués : ils sont moins réducteurs que H₂.
• Test du dihydrogène : petite détonation à l'approche d'une flamme.

## Classification (pouvoir oxydant croissant vers le haut)
[[schema:pc1a-classification-redox|Classification qualitative de quelques couples]]
• Oxydants les plus forts en haut à gauche (Ag⁺), réducteurs les plus forts en bas à droite (Zn).

## Prévoir une réaction : règle du gamma
• L'oxydant le plus fort réagit avec le réducteur le plus fort.
• On trace un γ : de l'oxydant (en haut, à gauche) vers le réducteur (en bas, à droite).
• Exemple : Ag⁺ (au-dessus) réagit avec Cu (en dessous) : 2 Ag⁺ + Cu → 2 Ag + Cu²⁺.
• Au contraire, Cu ne réagit pas avec Zn²⁺ (Zn²⁺ est un oxydant plus faible que Cu²⁺).

## Méthode : placer un couple inconnu
1. Noter avec quels ions le métal réagit et avec lesquels il ne réagit pas.
2. Le placer au-dessous des couples dont il réduit l'oxydant, au-dessus des autres.

## Exemple
Un métal M est attaqué par l'acide chlorhydrique, réduit les ions Pb²⁺ mais pas les ions Zn²⁺ : le couple M²⁺/M se situe entre Zn²⁺/Zn et Pb²⁺/Pb (c'est le cas du fer).

## Pièges à éviter
• Plus un réducteur est fort, plus son oxydant conjugué est faible.
• Une classification qualitative ne dit pas la vitesse de la réaction (le plomb est attaqué très lentement par les acides).""",
questions=[
(1, "L'action de l'acide chlorhydrique sur le fer produit un dégagement de :", "dihydrogène", "dioxygène", "dichlore", "dioxyde de carbone",
 "Fe + 2 H⁺ → Fe²⁺ + H₂."),
(1, "On reconnaît le dihydrogène car :", "il produit une petite détonation à l'approche d'une flamme", "il trouble l'eau de chaux", "il rallume une bûchette incandescente", "il bleuit le sulfate de cuivre anhydre",
 "Le dihydrogène brûle avec une légère explosion (« aboiement »)."),
(1, "Selon la règle du gamma, une réaction spontanée se produit entre :", "l'oxydant le plus fort et le réducteur le plus fort", "l'oxydant le plus faible et le réducteur le plus faible", "deux oxydants", "deux réducteurs",
 "L'oxydant le plus fort capte les électrons du réducteur le plus fort."),
(2, "Le cuivre plongé dans l'acide chlorhydrique :", "n'est pas attaqué", "est attaqué avec dégagement de dihydrogène", "se recouvre de zinc", "dégage du dichlore",
 "Le cuivre est moins réducteur que le dihydrogène : H⁺ ne l'oxyde pas."),
(2, "D'après cette classification, l'oxydant le plus fort est :", "Ag⁺", "Cu²⁺", "Fe²⁺", "Zn²⁺",
 "L'oxydant le plus fort est en haut de la classification.", "pc1a-classification-redox"),
(2, "D'après cette classification, le réducteur le plus fort est :", "Zn", "Fe", "Cu", "Ag",
 "Le réducteur le plus fort est en bas de la classification.", "pc1a-classification-redox"),
(2, "Parmi ces métaux, lequel n'est PAS attaqué par l'acide chlorhydrique ?", "l'argent", "le zinc", "le fer", "l'aluminium",
 "L'argent est moins réducteur que H₂ ; Zn, Fe et Al sont plus réducteurs."),
(3, "D'après cette classification, quelle réaction se produit spontanément ?", "Cu + 2 Ag⁺ → Cu²⁺ + 2 Ag", "Cu + Zn²⁺ → Cu²⁺ + Zn", "2 Ag + Cu²⁺ → 2 Ag⁺ + Cu", "Cu + 2 H⁺ → Cu²⁺ + H₂",
 "Ag⁺ est au-dessus de Cu²⁺ : il oxyde Cu (règle du gamma).", "pc1a-classification-redox"),
(3, "Le fer réagit avec les ions Cu²⁺ mais le cuivre ne réagit pas avec les ions Fe²⁺. On en déduit que :", "le fer est plus réducteur que le cuivre", "le cuivre est plus réducteur que le fer", "Fe²⁺ est plus oxydant que Cu²⁺", "les deux métaux ont le même pouvoir réducteur",
 "Le fer cède ses électrons à Cu²⁺ : il est le réducteur le plus fort des deux."),
(3, "De la poudre de zinc est ajoutée à une solution de sulfate de fer(II). Il se produit :", "Zn + Fe²⁺ → Zn²⁺ + Fe", "Fe + Zn²⁺ → Fe²⁺ + Zn", "aucune réaction", "un simple dégagement de dihydrogène",
 "Le zinc est plus réducteur que le fer : il réduit les ions Fe²⁺."),
(4, "Un métal M est attaqué par l'acide chlorhydrique, réduit les ions Pb²⁺ mais ne réagit pas avec les ions Zn²⁺. Le couple M²⁺/M se place :", "entre Zn²⁺/Zn et Pb²⁺/Pb", "au-dessus de Cu²⁺/Cu", "entre H⁺/H₂ et Cu²⁺/Cu", "au-dessous de Zn²⁺/Zn",
 "M est plus réducteur que Pb (et que H₂) mais moins réducteur que Zn."),
(4, "L'or n'est attaqué ni par l'acide chlorhydrique ni par l'air. Dans une classification, le couple Au³⁺/Au se place :", "tout en haut : Au est un réducteur très faible", "tout en bas : Au est un réducteur très fort", "juste au-dessous de H⁺/H₂", "entre Zn²⁺/Zn et Fe²⁺/Fe",
 "Un métal difficile à oxyder est un réducteur très faible ; son ion Au³⁺ est un oxydant très fort."),
]),

dict(
nom="Classification quantitative : potentiels standard et piles",
fiche="""## La pile Daniell
• Deux demi-piles : lame de zinc dans Zn²⁺ et lame de cuivre dans Cu²⁺, reliées par un pont salin (K⁺, NO₃⁻).
• Pôle négatif (zinc) : oxydation Zn → Zn²⁺ + 2 e⁻. Pôle positif (cuivre) : réduction Cu²⁺ + 2 e⁻ → Cu.
• Dans le circuit extérieur, les électrons vont du zinc vers le cuivre ; le courant va du cuivre vers le zinc.
• Le pont salin ferme le circuit et maintient l'électroneutralité des solutions.
• Notation : (−) Zn | Zn²⁺ ‖ Cu²⁺ | Cu (+) ; f.é.m. ≈ 1,10 V (solutions à 1 mol/L).
[[schema:pc1a-pile-daniell|La pile Daniell]]

## Potentiel standard E°
• Référence : électrode standard à hydrogène (ESH), E°(H⁺/H₂) = 0 V.
• E° d'un couple = f.é.m. de la pile formée avec l'ESH, le signe indiquant la polarité (conditions standard : 25 °C, concentrations 1 mol/L).
• Valeurs : Ag⁺/Ag 0,80 V ; Cu²⁺/Cu 0,34 V ; Pb²⁺/Pb −0,13 V ; Fe²⁺/Fe −0,44 V ; Zn²⁺/Zn −0,76 V ; Al³⁺/Al −1,66 V.
[[schema:c1c-echelle-potentiels|Échelle des potentiels standard]]

## Utiliser les potentiels
• Plus E° est grand, plus l'oxydant est fort ; plus E° est petit, plus le réducteur est fort.
• Pile : le pôle + est la borne du couple de plus grand E° ; f.é.m. E = E°(+) − E°(−).
• Prévision : l'oxydant du couple de plus grand E° réagit avec le réducteur du couple de plus petit E° ; la réaction est pratiquement totale si l'écart dépasse environ 0,3 V.

## Autres piles usuelles
• Pile saline (Leclanché) et pile alcaline : zinc / dioxyde de manganèse, 1,5 V.
• Accumulateur au plomb : 2 V par élément ; une batterie de voiture de 12 V compte 6 éléments.

## Exemples résolus
• Pile argent-cuivre : pôle + = argent ; E = 0,80 − 0,34 = 0,46 V.
• Pile zinc-argent : E = 0,80 − (−0,76) = 1,56 V.

## Bilan de matière d'une pile
• Quantité d'électricité : Q = I × t = n(e⁻) × F, avec F = 96 500 C/mol.

## Pièges à éviter
• La f.é.m. est toujours positive : E°(+) − E°(−), jamais l'inverse.
• Le pôle négatif d'une pile est celui où se produit l'oxydation.""",
questions=[
(1, "Dans la pile Daniell, le pôle négatif est :", "la lame de zinc", "la lame de cuivre", "le pont salin", "la solution de sulfate de cuivre",
 "Le zinc, réducteur le plus fort, s'oxyde : c'est le pôle négatif."),
(1, "Le potentiel standard de référence, égal à 0 V, est celui du couple :", "H⁺/H₂", "Cu²⁺/Cu", "Zn²⁺/Zn", "O₂/H₂O",
 "L'électrode standard à hydrogène sert de référence : E°(H⁺/H₂) = 0 V."),
(1, "Le rôle du pont salin est :", "de fermer le circuit et d'assurer l'électroneutralité des solutions", "de fournir des électrons au circuit", "de mélanger les deux solutions", "d'empêcher le passage du courant",
 "Ses ions migrent et compensent les charges apparues dans chaque demi-pile."),
(2, "D'après ce schéma, dans le circuit extérieur de la pile Daniell, les électrons circulent :", "de la lame de zinc vers la lame de cuivre", "de la lame de cuivre vers la lame de zinc", "dans le pont salin uniquement", "dans les deux sens alternativement",
 "Les électrons sont produits par l'oxydation du zinc et consommés à la lame de cuivre.", "pc1a-pile-daniell"),
(2, "À la lame de cuivre de la pile Daniell, il se produit :", "Cu²⁺ + 2 e⁻ → Cu", "Cu → Cu²⁺ + 2 e⁻", "Zn → Zn²⁺ + 2 e⁻", "2 H⁺ + 2 e⁻ → H₂",
 "Au pôle positif, les ions Cu²⁺ sont réduits : la lame de cuivre s'épaissit."),
(2, "Avec E°(Cu²⁺/Cu) = 0,34 V et E°(Zn²⁺/Zn) = −0,76 V, la f.é.m. standard de la pile Daniell vaut :", "1,10 V", "0,42 V", "−1,10 V", "0,26 V",
 "E = E°(+) − E°(−) = 0,34 − (−0,76) = 1,10 V."),
(2, "D'après cette échelle, lequel de ces oxydants est le plus fort ?", "MnO₄⁻", "Fe³⁺", "Cu²⁺", "Zn²⁺",
 "Le plus grand potentiel standard (1,51 V) correspond à l'oxydant le plus fort.", "c1c-echelle-potentiels"),
(3, "Une pile argent-cuivre (E°(Ag⁺/Ag) = 0,80 V ; E°(Cu²⁺/Cu) = 0,34 V) a pour pôle positif et pour f.é.m. :", "l'argent ; 0,46 V", "le cuivre ; 0,46 V", "l'argent ; 1,14 V", "le cuivre ; 1,14 V",
 "Pôle + : couple de plus grand E° (Ag) ; E = 0,80 − 0,34 = 0,46 V."),
(3, "Une pile formée avec la demi-pile Cu²⁺/Cu (pôle +) et une demi-pile M²⁺/M a une f.é.m. de 0,78 V. Le couple M²⁺/M est :", "Fe²⁺/Fe (−0,44 V)", "Zn²⁺/Zn (−0,76 V)", "Pb²⁺/Pb (−0,13 V)", "Ag⁺/Ag (0,80 V)",
 "E°(M²⁺/M) = 0,34 − 0,78 = −0,44 V."),
(3, "La notation conventionnelle de la pile Daniell est :", "(−) Zn | Zn²⁺ ‖ Cu²⁺ | Cu (+)", "(−) Cu | Cu²⁺ ‖ Zn²⁺ | Zn (+)", "(+) Zn | Zn²⁺ ‖ Cu²⁺ | Cu (−)", "(−) Zn²⁺ | Zn ‖ Cu | Cu²⁺ (+)",
 "On écrit le pôle négatif à gauche ; ‖ représente le pont salin."),
(4, "Avec E°(Pb²⁺/Pb) = −0,13 V et E°(Cu²⁺/Cu) = 0,34 V, que se passe-t-il quand on plonge du plomb dans une solution de Cu²⁺ ?", "Pb + Cu²⁺ → Pb²⁺ + Cu, réaction pratiquement totale", "Cu + Pb²⁺ → Cu²⁺ + Pb", "aucune réaction", "dégagement de dihydrogène",
 "Cu²⁺ (E° le plus grand) oxyde Pb ; l'écart de 0,47 V dépasse 0,3 V."),
(4, "Une pile Daniell débite 0,10 A pendant 1 930 s (F = 96 500 C/mol ; Zn = 65,4 g/mol). La masse de zinc consommée vaut environ :", "65 mg", "131 mg", "33 mg", "6,5 mg",
 "Q = 193 C ; n(e⁻) = 2,0 × 10⁻³ mol ; n(Zn) = 1,0 × 10⁻³ mol ; m ≈ 65 mg."),
]),

dict(
nom="Généralisation de l'oxydoréduction en solution aqueuse",
fiche="""## Définitions générales
• Un couple oxydant/réducteur est formé de deux espèces conjuguées : Ox + n e⁻ ⇌ Red.
• Ces couples ne sont pas seulement du type ion métallique/métal : Fe³⁺/Fe²⁺, I₂/I⁻, MnO₄⁻/Mn²⁺, Cr₂O₇²⁻/Cr³⁺, S₄O₆²⁻/S₂O₃²⁻, H₂O₂/H₂O, O₂/H₂O₂, SO₄²⁻/SO₂.

## Équilibrer une demi-équation en milieu acide
1. Équilibrer l'élément principal (autre que O et H).
2. Équilibrer les atomes O avec des molécules H₂O.
3. Équilibrer les atomes H avec des ions H⁺.
4. Équilibrer les charges avec des électrons e⁻.
Exemple : MnO₄⁻ + 8 H⁺ + 5 e⁻ ⇌ Mn²⁺ + 4 H₂O.

## Demi-équations à connaître
• Fe³⁺ + e⁻ ⇌ Fe²⁺ ; I₂ + 2 e⁻ ⇌ 2 I⁻ ; S₄O₆²⁻ + 2 e⁻ ⇌ 2 S₂O₃²⁻.
• Cr₂O₇²⁻ + 14 H⁺ + 6 e⁻ ⇌ 2 Cr³⁺ + 7 H₂O.
• H₂O₂ + 2 H⁺ + 2 e⁻ ⇌ 2 H₂O ; SO₄²⁻ + 4 H⁺ + 2 e⁻ ⇌ SO₂ + 2 H₂O.

## Écrire une équation bilan
• Multiplier les demi-équations pour égaliser les électrons, puis additionner et simplifier (H⁺, H₂O).
• MnO₄⁻ + 5 Fe²⁺ + 8 H⁺ → Mn²⁺ + 5 Fe³⁺ + 4 H₂O.
• Cr₂O₇²⁻ + 6 Fe²⁺ + 14 H⁺ → 2 Cr³⁺ + 6 Fe³⁺ + 7 H₂O.
• I₂ + 2 S₂O₃²⁻ → 2 I⁻ + S₄O₆²⁻.

## Prévoir une réaction avec les potentiels standard
• MnO₄⁻/Mn²⁺ 1,51 V ; Cr₂O₇²⁻/Cr³⁺ 1,33 V ; Fe³⁺/Fe²⁺ 0,77 V ; I₂/I⁻ 0,54 V ; S₄O₆²⁻/S₂O₃²⁻ 0,08 V.
• L'oxydant le plus fort réagit avec le réducteur le plus fort : Fe³⁺ oxyde I⁻ (2 Fe³⁺ + 2 I⁻ → 2 Fe²⁺ + I₂), mais I₂ n'oxyde pas Fe²⁺.

## Espèces amphotères
• Une même espèce peut être oxydant dans un couple et réducteur dans un autre : Fe²⁺ (Fe³⁺/Fe²⁺ et Fe²⁺/Fe), H₂O₂ (O₂/H₂O₂ et H₂O₂/H₂O).

## Pièges à éviter
• Vérifier à la fin la conservation des éléments ET des charges.
• Les ions H⁺ et les électrons ne doivent pas rester des deux côtés de l'équation bilan.""",
questions=[
(1, "La demi-équation d'un couple oxydant/réducteur s'écrit de façon générale :", "Ox + n e⁻ ⇌ Red", "Red + n e⁻ ⇌ Ox", "Ox + Red ⇌ n e⁻", "Ox + n H⁺ ⇌ Red",
 "L'oxydant capte des électrons pour donner son réducteur conjugué."),
(1, "La demi-équation du couple I₂/I⁻ est :", "I₂ + 2 e⁻ ⇌ 2 I⁻", "I₂ + e⁻ ⇌ I⁻", "I⁻ + 2 e⁻ ⇌ I₂", "I₂ ⇌ 2 I⁻ + 2 e⁻",
 "Une molécule I₂ capte 2 électrons pour donner 2 ions I⁻."),
(2, "Pour équilibrer une demi-équation en milieu acide, on équilibre les atomes d'oxygène avec :", "des molécules H₂O", "des ions H⁺", "des électrons", "des molécules O₂",
 "Ordre : élément principal, O avec H₂O, H avec H⁺, charges avec e⁻."),
(2, "Dans la demi-équation MnO₄⁻ + 8 H⁺ + … e⁻ ⇌ Mn²⁺ + 4 H₂O, le nombre d'électrons est :", "5", "8", "7", "2",
 "Charges : à gauche −1 + 8 = +7 ; à droite +2 ; il faut 5 électrons."),
(2, "Dans la demi-équation du couple Cr₂O₇²⁻/Cr³⁺, le nombre d'ions H⁺ est :", "14", "7", "6", "12",
 "Cr₂O₇²⁻ + 14 H⁺ + 6 e⁻ ⇌ 2 Cr³⁺ + 7 H₂O : 7 H₂O nécessitent 14 H."),
(3, "L'équation de la réaction entre le diiode et les ions thiosulfate est :", "I₂ + 2 S₂O₃²⁻ → 2 I⁻ + S₄O₆²⁻", "I₂ + S₂O₃²⁻ → 2 I⁻ + S₄O₆²⁻", "2 I⁻ + S₄O₆²⁻ → I₂ + 2 S₂O₃²⁻", "I₂ + 2 S₂O₃²⁻ → I⁻ + S₄O₆²⁻",
 "I₂ capte 2 e⁻ ; 2 S₂O₃²⁻ en cèdent 2 en formant S₄O₆²⁻."),
(3, "Dans l'équation de l'oxydation des ions Fe²⁺ par les ions permanganate, le coefficient des ions Fe²⁺ (pour 1 MnO₄⁻) est :", "5", "1", "8", "2",
 "MnO₄⁻ capte 5 e⁻ et chaque Fe²⁺ en cède 1 : MnO₄⁻ + 5 Fe²⁺ + 8 H⁺ → Mn²⁺ + 5 Fe³⁺ + 4 H₂O."),
(3, "Un ion dichromate Cr₂O₇²⁻ peut oxyder :", "6 ions Fe²⁺", "5 ions Fe²⁺", "2 ions Fe²⁺", "3 ions Fe²⁺",
 "Le dichromate capte 6 électrons, chaque Fe²⁺ en cède 1."),
(3, "Dans la demi-équation SO₄²⁻ + … H⁺ + 2 e⁻ ⇌ SO₂ + 2 H₂O, le nombre d'ions H⁺ est :", "4", "2", "6", "8",
 "2 H₂O contiennent 4 H ; charges : −2 + 4 − 2 = 0 à gauche, 0 à droite."),
(3, "L'eau oxygénée H₂O₂ est dite amphotère rédox car elle :", "peut jouer le rôle d'oxydant ou de réducteur", "est à la fois un acide et une base", "ne réagit jamais", "contient de l'hydrogène et de l'oxygène",
 "Elle est oxydant dans H₂O₂/H₂O et réducteur dans O₂/H₂O₂."),
(4, "Avec E°(Fe³⁺/Fe²⁺) = 0,77 V et E°(I₂/I⁻) = 0,54 V, on mélange des ions Fe³⁺ et des ions I⁻. Il se produit :", "2 Fe³⁺ + 2 I⁻ → 2 Fe²⁺ + I₂", "2 Fe²⁺ + I₂ → 2 Fe³⁺ + 2 I⁻", "aucune réaction", "Fe³⁺ + I⁻ → Fe + I₂",
 "L'oxydant le plus fort (Fe³⁺) oxyde le réducteur le plus fort (I⁻)."),
(4, "L'équation de l'oxydation de l'acide oxalique par le permanganate en milieu acide est :", "2 MnO₄⁻ + 5 H₂C₂O₄ + 6 H⁺ → 2 Mn²⁺ + 10 CO₂ + 8 H₂O", "MnO₄⁻ + H₂C₂O₄ + 8 H⁺ → Mn²⁺ + 2 CO₂ + 4 H₂O", "2 MnO₄⁻ + 5 H₂C₂O₄ → 2 Mn²⁺ + 10 CO₂ + 8 H₂O", "5 MnO₄⁻ + 2 H₂C₂O₄ + 6 H⁺ → 5 Mn²⁺ + 4 CO₂ + 8 H₂O",
 "H₂C₂O₄ → 2 CO₂ + 2 H⁺ + 2 e⁻ (×5) et MnO₄⁻ + 8 H⁺ + 5 e⁻ → Mn²⁺ + 4 H₂O (×2) ; il reste 6 H⁺ à gauche."),
]),

dict(
nom="Dosage d'oxydoréduction",
fiche="""## Principe
• Doser une espèce, c'est déterminer sa concentration grâce à une réaction rapide, totale et unique avec un réactif titrant de concentration connue.
• Le réactif titrant est dans la burette ; la solution à doser (volume connu V₁) est dans le bécher.
[[schema:c1c-dosage-permanganate|Montage d'un dosage par le permanganate]]

## Équivalence
• À l'équivalence, les réactifs ont été mélangés dans les proportions stœchiométriques de l'équation.
• Pour a Ox + b Red → … : n(Ox) / a = n(Red) / b.

## Dosage des ions Fe²⁺ par le permanganate (manganimétrie)
• MnO₄⁻ + 5 Fe²⁺ + 8 H⁺ → Mn²⁺ + 5 Fe³⁺ + 4 H₂O.
• Milieu acidifié par l'acide sulfurique (pas l'acide chlorhydrique, car Cl⁻ serait oxydé par MnO₄⁻).
• Avant l'équivalence, chaque goutte violette se décolore (MnO₄⁻ réduit en Mn²⁺ incolore). L'équivalence est repérée par la persistance de la teinte violette : le permanganate est son propre indicateur.
• Relation : C(Fe²⁺) × V₁ = 5 × C(MnO₄⁻) × V_E.

## Dosage du diiode par le thiosulfate (iodométrie)
• I₂ + 2 S₂O₃²⁻ → 2 I⁻ + S₄O₆²⁻ ; à l'équivalence : n(I₂) = n(S₂O₃²⁻) / 2.
• Indicateur : empois d'amidon (ou thiodène), bleu foncé en présence de I₂ ; l'équivalence correspond à la disparition de la couleur bleue.

## Dosage par le dichromate
• Cr₂O₇²⁻ + 6 Fe²⁺ + 14 H⁺ → 2 Cr³⁺ + 6 Fe³⁺ + 7 H₂O ; C(Fe²⁺) × V₁ = 6 × C(Cr₂O₇²⁻) × V_E.

## Exemple résolu
V₁ = 20,0 mL de Fe²⁺ ; C(MnO₄⁻) = 0,020 mol/L ; V_E = 16,0 mL.
C(Fe²⁺) = 5 × 0,020 × 16,0 / 20,0 = 0,080 mol/L.

## Pièges à éviter
• Ne pas oublier les coefficients stœchiométriques (5 pour Fe²⁺ face à MnO₄⁻).
• Garder la même unité de volume (mL ou L) dans toute la relation.""",
questions=[
(1, "À l'équivalence d'un dosage, les réactifs ont été mélangés :", "dans les proportions stœchiométriques", "en quantités de matière toujours égales", "en volumes égaux", "en masses égales",
 "C'est la définition de l'équivalence."),
(1, "Dans un dosage, la burette contient :", "la solution titrante de concentration connue", "la solution à doser", "l'indicateur coloré seulement", "de l'eau distillée",
 "On verse le réactif titrant, de concentration connue, dans la solution à doser."),
(2, "D'après ce schéma, l'équivalence du dosage des ions Fe²⁺ par le permanganate est repérée par :", "la persistance de la teinte violette", "l'apparition d'une couleur bleue", "un dégagement gazeux", "la formation d'un précipité blanc",
 "Après l'équivalence, MnO₄⁻ n'est plus consommé : sa couleur violette persiste.", "c1c-dosage-permanganate"),
(2, "Avant l'équivalence, chaque goutte de permanganate versée se décolore parce que :", "les ions MnO₄⁻ sont réduits en ions Mn²⁺ par les ions Fe²⁺ en excès", "les ions MnO₄⁻ sont oxydés", "l'eau détruit les ions MnO₄⁻", "les ions Fe³⁺ sont violets",
 "Tant qu'il reste des ions Fe²⁺, MnO₄⁻ est consommé et transformé en Mn²⁺ quasi incolore."),
(2, "Dans le dosage d'une solution de diiode par le thiosulfate, l'indicateur utilisé est :", "l'empois d'amidon (ou thiodène)", "le bleu de bromothymol", "la phénolphtaléine", "le permanganate",
 "L'amidon donne une couleur bleu foncé avec I₂ ; sa disparition marque l'équivalence."),
(3, "On acidifie la solution de Fe²⁺ avec l'acide sulfurique plutôt qu'avec l'acide chlorhydrique parce que :", "les ions chlorure seraient oxydés par le permanganate", "l'acide chlorhydrique est une base", "l'acide sulfurique colore la solution", "les ions Fe²⁺ réagissent avec les ions sulfate",
 "Cl⁻ est oxydé par MnO₄⁻ : on fausserait le volume équivalent."),
(3, "V₁ = 20,0 mL d'une solution de Fe²⁺ sont dosés par du permanganate à 0,020 mol/L ; V_E = 16,0 mL. La concentration en Fe²⁺ vaut :", "0,080 mol/L", "0,016 mol/L", "0,0032 mol/L", "0,40 mol/L",
 "C(Fe²⁺) = 5 × 0,020 × 16,0 / 20,0 = 0,080 mol/L."),
(3, "10,0 mL d'une solution de diiode sont dosés par du thiosulfate à 0,10 mol/L ; V_E = 12,0 mL. La concentration en diiode vaut :", "0,060 mol/L", "0,12 mol/L", "0,24 mol/L", "0,030 mol/L",
 "n(I₂) = 0,10 × 12,0 × 10⁻³ / 2 = 6,0 × 10⁻⁴ mol ; C = 6,0 × 10⁻⁴ / 0,0100 = 0,060 mol/L."),
(3, "Quel volume de permanganate à 0,020 mol/L faut-il verser pour atteindre l'équivalence avec 10,0 mL de Fe²⁺ à 0,10 mol/L ?", "10,0 mL", "50,0 mL", "2,0 mL", "5,0 mL",
 "n(Fe²⁺) = 1,0 × 10⁻³ mol ; n(MnO₄⁻) = 2,0 × 10⁻⁴ mol ; V = 2,0 × 10⁻⁴ / 0,020 = 10,0 mL."),
(4, "10,0 mL de Fe²⁺ sont dosés par du dichromate à 0,010 mol/L ; V_E = 15,0 mL. La concentration en Fe²⁺ vaut :", "0,090 mol/L", "0,015 mol/L", "0,075 mol/L", "0,030 mol/L",
 "C(Fe²⁺) = 6 × 0,010 × 15,0 / 10,0 = 0,090 mol/L."),
(4, "Un comprimé contenant des ions Fe²⁺ est dissous puis dosé : V_E = 10,0 mL de permanganate à 0,020 mol/L. La masse de fer dans le comprimé vaut (Fe = 56 g/mol) :", "56 mg", "11 mg", "280 mg", "5,6 mg",
 "n(MnO₄⁻) = 2,0 × 10⁻⁴ mol ; n(Fe²⁺) = 5 × 2,0 × 10⁻⁴ = 1,0 × 10⁻³ mol ; m = 56 mg."),
]),

dict(
nom="Oxydoréduction par voie sèche et nombre d'oxydation",
fiche="""## Réactions par voie sèche
• Réactions d'oxydoréduction sans solution aqueuse, souvent à haute température.
• Exemples : réduction de l'oxyde de cuivre par le dihydrogène CuO + H₂ → Cu + H₂O ; aluminothermie Fe₂O₃ + 2 Al → Al₂O₃ + 2 Fe ; haut fourneau Fe₂O₃ + 3 CO → 2 Fe + 3 CO₂ ; combustion du magnésium 2 Mg + O₂ → 2 MgO.
• Dans ces réactions, il n'y a pas toujours d'ions visibles : on utilise le nombre d'oxydation pour repérer les transferts d'électrons.

## Nombre d'oxydation (n.o.) : règles
• Corps simple (Fe, O₂, H₂, Cl₂…) : n.o. = 0.
• Ion monoatomique : n.o. = charge de l'ion (Fe³⁺ : +III ; Cl⁻ : −I).
• Dans un composé, l'oxygène a le n.o. −II (sauf dans les peroxydes comme H₂O₂ : −I) ; l'hydrogène a le n.o. +I (sauf dans les hydrures métalliques comme NaH : −I).
• La somme des n.o. des atomes est égale à la charge de l'édifice (0 pour une molécule).
• On écrit le n.o. en chiffres romains.

## Exemples de calcul
• MnO₄⁻ : x + 4 × (−2) = −1 → x = +VII. Cr₂O₇²⁻ : 2x − 14 = −2 → x = +VI.
• SO₄²⁻ : S = +VI ; NH₃ : N = −III ; HNO₃ : N = +V ; Fe₂O₃ : Fe = +III.

## Oxydation, réduction et n.o.
• Oxydation : augmentation du n.o. ; réduction : diminution du n.o.
• Le réducteur contient l'élément dont le n.o. augmente ; l'oxydant, celui dont le n.o. diminue.
• Exemple : CuO + H₂ → Cu + H₂O : Cu passe de +II à 0 (réduit, CuO est l'oxydant) ; H passe de 0 à +I (oxydé, H₂ est le réducteur).

## Équilibrer avec les n.o.
• La somme des augmentations de n.o. est égale à la somme des diminutions.
• Exemple : CuO + C → Cu + CO₂. Cu : −2 par atome ; C : +4. Il faut 2 CuO pour 1 C : 2 CuO + C → 2 Cu + CO₂.

## Applications
• Métallurgie : obtention du fer au haut fourneau (CO réducteur), soudure des rails par aluminothermie.

## Pièges à éviter
• Le n.o. n'est pas une vraie charge : c'est un outil de comptage des électrons.
• Ne pas oublier de multiplier le n.o. de l'oxygène par le nombre d'atomes O.""",
questions=[
(1, "Le nombre d'oxydation d'un élément dans un corps simple (comme Fe ou O₂) vaut :", "0", "+I", "−II", "+II",
 "Dans un corps simple, aucun électron n'est transféré : n.o. = 0."),
(1, "Dans la plupart des composés, le nombre d'oxydation de l'oxygène vaut :", "−II", "+II", "−I", "0",
 "Sauf dans les peroxydes (−I) ; dans le corps simple O₂, il vaut 0."),
(1, "Une oxydation correspond à :", "une augmentation du nombre d'oxydation", "une diminution du nombre d'oxydation", "un nombre d'oxydation qui reste nul", "un gain d'électrons",
 "L'élément oxydé perd des électrons : son n.o. augmente."),
(2, "Le nombre d'oxydation du manganèse dans l'ion MnO₄⁻ est :", "+VII", "+VI", "+II", "−I",
 "x + 4 × (−2) = −1 donne x = +7."),
(2, "Le nombre d'oxydation du chrome dans l'ion Cr₂O₇²⁻ est :", "+VI", "+VII", "+III", "+XII",
 "2x + 7 × (−2) = −2 donne x = +6."),
(2, "Le nombre d'oxydation de l'azote dans l'ammoniac NH₃ est :", "−III", "+III", "0", "+V",
 "x + 3 × (+1) = 0 donne x = −3."),
(2, "Le nombre d'oxydation de l'oxygène dans l'eau oxygénée H₂O₂ est :", "−I", "−II", "0", "+I",
 "2 × (+1) + 2x = 0 donne x = −1 : cas particulier des peroxydes."),
(3, "Dans la réaction CuO + H₂ → Cu + H₂O, l'oxydant est :", "CuO", "H₂", "Cu", "H₂O",
 "Le n.o. du cuivre diminue de +II à 0 : CuO est réduit, c'est l'oxydant."),
(3, "Dans l'aluminothermie Fe₂O₃ + 2 Al → Al₂O₃ + 2 Fe, le réducteur est :", "l'aluminium Al", "l'oxyde de fer Fe₂O₃", "le fer Fe", "l'alumine Al₂O₃",
 "Le n.o. de Al passe de 0 à +III : Al est oxydé, c'est le réducteur."),
(3, "Le nombre d'oxydation du soufre dans l'ion sulfate SO₄²⁻ est :", "+VI", "+IV", "−II", "+II",
 "x + 4 × (−2) = −2 donne x = +6."),
(4, "Les coefficients de l'équation … CuO + … C → … Cu + … CO₂ sont :", "2 ; 1 ; 2 ; 1", "1 ; 1 ; 1 ; 1", "1 ; 2 ; 1 ; 2", "2 ; 2 ; 2 ; 1",
 "Cu : variation −2 par atome ; C : +4. Il faut 2 Cu pour 1 C."),
(4, "Au haut fourneau, Fe₂O₃ + 3 CO → 2 Fe + 3 CO₂. Le monoxyde de carbone :", "est oxydé : le n.o. du carbone passe de +II à +IV", "est réduit : le n.o. du carbone passe de +IV à +II", "est oxydé : le n.o. du carbone passe de 0 à +IV", "ne subit aucune transformation rédox",
 "Dans CO, C = +II ; dans CO₂, C = +IV : CO est le réducteur."),
]),

dict(
nom="Électrolyse des solutions aqueuses",
fiche="""## Définitions
• Électrolyse : transformation chimique forcée, provoquée par un courant électrique imposé par un générateur.
• Électrolyte : solution ionique conductrice. Les électrodes plongent dans l'électrolyte.
• Anode : électrode reliée au pôle + du générateur, siège d'une oxydation.
• Cathode : électrode reliée au pôle − du générateur, siège d'une réduction.
• Dans la solution, les cations migrent vers la cathode et les anions vers l'anode.
[[schema:c1c-electrolyse|Cellule d'électrolyse]]
• L'électrolyse ne démarre qu'au-delà d'une tension minimale (tension seuil) ; c'est l'inverse d'une réaction spontanée.

## Exemples (électrodes inattaquables en graphite ou platine)
• Acide sulfurique dilué : cathode 2 H⁺ + 2 e⁻ → H₂ ; anode 2 H₂O → O₂ + 4 H⁺ + 4 e⁻. Bilan : 2 H₂O → 2 H₂ + O₂ (volume de H₂ double de celui de O₂).
• Chlorure d'étain(II) : cathode Sn²⁺ + 2 e⁻ → Sn (dépôt) ; anode 2 Cl⁻ → Cl₂ + 2 e⁻.
• Chlorure de sodium : cathode 2 H₂O + 2 e⁻ → H₂ + 2 HO⁻ ; anode 2 Cl⁻ → Cl₂ + 2 e⁻ ; on obtient dichlore, dihydrogène et soude ; si le dichlore réagit avec la soude formée, on obtient de l'eau de Javel.

## Électrolyse à anode soluble
• Sulfate de cuivre avec anode en cuivre : à l'anode Cu → Cu²⁺ + 2 e⁻ ; à la cathode Cu²⁺ + 2 e⁻ → Cu.
• Le cuivre passe de l'anode à la cathode ; la concentration de la solution ne change pas : purification (raffinage) du cuivre.

## Applications
• Galvanoplastie (dorure, argenture, nickelage, zingage) : l'objet à recouvrir est la cathode.
• Production d'aluminium (électrolyse de l'alumine fondue), de dichlore et de soude ; affinage des métaux.

## Bilan quantitatif
• Q = I × t = n(e⁻) × F, avec F = 96 500 C/mol (charge d'une mole d'électrons).
• Pour un dépôt Mⁿ⁺ + n e⁻ → M : n(M) = I × t / (n × F) et m = n(M) × M.

## Exemple résolu
Dépôt de cuivre avec I = 2,0 A pendant 965 s : Q = 1 930 C ; n(e⁻) = 0,020 mol ; n(Cu) = 0,010 mol ; m = 0,635 g.

## Pièges à éviter
• Dans une pile, l'anode est le pôle − ; dans un électrolyseur, l'anode est reliée au pôle +. Dans les deux cas, l'anode est le siège de l'oxydation.
• Dans l'eau salée, ce n'est pas le sodium qui se dépose à la cathode mais du dihydrogène qui se dégage.""",
questions=[
(1, "Dans un électrolyseur, l'anode est :", "l'électrode reliée au pôle + où se produit une oxydation", "l'électrode reliée au pôle − où se produit une réduction", "l'électrode reliée au pôle + où se produit une réduction", "l'électrode reliée au pôle − où se produit une oxydation",
 "Anode : pôle +, oxydation ; cathode : pôle −, réduction."),
(1, "Une électrolyse est une réaction :", "forcée par un générateur", "spontanée", "qui produit de l'électricité", "sans transfert d'électrons",
 "Le générateur impose le courant et force la réaction."),
(2, "D'après ce schéma, dans la solution, les cations migrent vers :", "la cathode", "l'anode", "le générateur", "aucune électrode",
 "Les cations (positifs) sont attirés par la cathode reliée au pôle −.", "c1c-electrolyse"),
(2, "Lors de l'électrolyse de l'acide sulfurique dilué, le gaz recueilli à la cathode est :", "le dihydrogène", "le dioxygène", "le dioxyde de soufre", "le dichlore",
 "À la cathode : 2 H⁺ + 2 e⁻ → H₂."),
(2, "Lors de l'électrolyse de l'eau acidifiée, le volume de dihydrogène obtenu est :", "le double de celui du dioxygène", "égal à celui du dioxygène", "la moitié de celui du dioxygène", "le triple de celui du dioxygène",
 "Bilan : 2 H₂O → 2 H₂ + O₂."),
(2, "Lors de l'électrolyse d'une solution de chlorure d'étain(II), on observe :", "un dépôt d'étain à la cathode et du dichlore à l'anode", "un dépôt d'étain à l'anode et du dichlore à la cathode", "du dihydrogène aux deux électrodes", "un dépôt de chlore à la cathode",
 "Sn²⁺ est réduit à la cathode ; Cl⁻ est oxydé à l'anode."),
(3, "Lors de l'électrolyse d'une solution de chlorure de sodium, il se forme à la cathode :", "du dihydrogène et des ions hydroxyde", "du sodium métallique", "du dichlore", "du dioxygène",
 "L'eau est réduite plutôt que Na⁺ : 2 H₂O + 2 e⁻ → H₂ + 2 HO⁻."),
(3, "Dans l'électrolyse d'une solution de sulfate de cuivre avec une anode en cuivre :", "l'anode se dissout et du cuivre se dépose à la cathode", "du dioxygène se dégage à la cathode", "la solution se décolore complètement", "du dihydrogène se dégage à l'anode",
 "Cu → Cu²⁺ + 2 e⁻ à l'anode ; Cu²⁺ + 2 e⁻ → Cu à la cathode : la concentration reste constante."),
(3, "Pour argenter une cuillère par électrolyse, la cuillère doit être placée :", "à la cathode", "à l'anode", "hors de la solution", "indifféremment à l'anode ou à la cathode",
 "Les ions Ag⁺ sont réduits en argent à la cathode : la cuillère se recouvre d'argent."),
(4, "On dépose du cuivre (Cu²⁺ + 2 e⁻ → Cu) avec I = 2,0 A pendant 965 s (F = 96 500 C/mol ; Cu = 63,5 g/mol). La masse déposée vaut :", "0,635 g", "1,27 g", "0,318 g", "6,35 g",
 "Q = 1 930 C ; n(e⁻) = 0,020 mol ; n(Cu) = 0,010 mol ; m = 0,635 g."),
(4, "Quelle durée faut-il pour déposer 0,10 mol d'argent (Ag⁺ + e⁻ → Ag) avec un courant de 5,0 A (F = 96 500 C/mol) ?", "1 930 s", "965 s", "3 860 s", "193 s",
 "Q = 0,10 × 96 500 = 9 650 C ; t = Q / I = 9 650 / 5,0 = 1 930 s (environ 32 min)."),
]),

dict(
nom="Corrosion et protection des métaux",
fiche="""## La corrosion
• Corrosion : oxydation lente d'un métal par son environnement (dioxygène, eau, ions).
• Rouille du fer : en présence d'eau et de dioxygène, Fe → Fe²⁺ + 2 e⁻ puis oxydation en fer(III) ; la rouille est un oxyde de fer(III) hydraté, poreux, qui n'arrête pas la corrosion.
• Réduction du dioxygène à la surface du métal : O₂ + 2 H₂O + 4 e⁻ → 4 HO⁻.
• Corrosion électrochimique : au contact de deux métaux différents dans un électrolyte, il se forme une pile ; le métal le plus réducteur est oxydé.
• L'eau salée (bord de mer, Grand-Bassam, Abidjan) est très conductrice : elle accélère la corrosion des tôles et des véhicules.
• Certains métaux (aluminium, zinc) se couvrent d'une couche d'oxyde imperméable qui les protège (passivation).

## Protection par revêtement
• Revêtement non métallique : peinture, vernis, graisse, matière plastique (isolent le métal de l'eau et du dioxygène).
• Galvanisation : dépôt de zinc (tôles des toits). Le zinc, plus réducteur que le fer, s'oxyde à sa place même si le revêtement est rayé.
• Étamage : dépôt d'étain (boîtes de conserve). L'étain est moins réducteur que le fer : en cas de rayure, le fer est attaqué encore plus vite.
• Chromage, nickelage par électrolyse.

## Protection électrochimique
• Anode sacrificielle : on relie la pièce de fer à un bloc d'un métal plus réducteur (zinc, magnésium) qui s'oxyde à sa place (coques de bateaux, canalisations enterrées, cuves).
• Protection par courant imposé : la pièce à protéger est reliée au pôle − d'un générateur ; elle devient une cathode et n'est pas oxydée.

## Méthode
• Pour protéger un métal M, choisir un métal plus réducteur que M (E° plus petit) comme anode sacrificielle.

## Exemple
Fer (E° = −0,44 V) protégé par le zinc (E° = −0,76 V) : c'est le zinc qui s'oxyde ; le cuivre (E° = 0,34 V) ne pourrait pas protéger le fer.

## Pièges à éviter
• L'anode sacrificielle s'use : il faut la remplacer régulièrement.
• Un revêtement par un métal moins réducteur ne protège que tant qu'il reste intact.""",
questions=[
(1, "La corrosion du fer est :", "une oxydation du fer", "une réduction du fer", "une fusion du fer", "une dissolution sans transfert d'électrons",
 "Fe → Fe²⁺ + 2 e⁻ : le fer perd des électrons."),
(1, "Pour rouiller, le fer a besoin :", "d'eau et de dioxygène", "de dihydrogène seulement", "de diazote", "d'un vide parfait",
 "La rouille se forme en présence d'eau et de dioxygène."),
(1, "Peindre une grille en fer la protège de la corrosion parce que la peinture :", "isole le métal de l'eau et du dioxygène", "rend le fer plus réducteur", "transforme le fer en zinc", "produit un courant électrique",
 "Le revêtement empêche le contact avec les agents corrosifs."),
(2, "Au bord de la mer, les tôles rouillent plus vite parce que :", "l'eau salée est conductrice et accélère la corrosion", "le sel protège le fer", "il n'y a pas de dioxygène", "le sable réduit le fer",
 "Les ions de l'eau de mer facilitent le fonctionnement des piles de corrosion."),
(2, "La galvanisation consiste à recouvrir le fer de :", "zinc", "étain", "cuivre", "argent",
 "Les tôles galvanisées sont recouvertes de zinc."),
(2, "La demi-équation de la réduction du dioxygène lors de la corrosion est :", "O₂ + 2 H₂O + 4 e⁻ → 4 HO⁻", "O₂ → 2 O²⁻ + 4 e⁻", "4 HO⁻ + 4 e⁻ → O₂ + 2 H₂O", "O₂ + 2 e⁻ → 2 HO⁻",
 "Le dioxygène capte des électrons cédés par le fer."),
(3, "Une tôle galvanisée rayée ne rouille pas parce que :", "le zinc, plus réducteur que le fer, s'oxyde à sa place", "le zinc est moins réducteur que le fer", "la rayure se referme seule", "le fer ne s'oxyde jamais",
 "Le zinc joue le rôle d'anode sacrificielle."),
(3, "Une boîte de conserve en fer étamé (recouverte d'étain) est rayée. Alors :", "le fer est attaqué rapidement car il est plus réducteur que l'étain", "l'étain protège le fer en s'oxydant", "rien ne se passe", "l'étain se dépose sur la rayure",
 "L'étain étant moins réducteur, c'est le fer qui s'oxyde dans la pile formée."),
(3, "Parmi ces métaux, lequel ne peut PAS servir d'anode sacrificielle pour protéger le fer ?", "le cuivre", "le zinc", "le magnésium", "l'aluminium",
 "Le cuivre (E° = 0,34 V) est moins réducteur que le fer (−0,44 V)."),
(3, "L'aluminium résiste bien à la corrosion à l'air parce que :", "il se couvre d'une fine couche d'alumine imperméable", "il n'est pas réducteur", "il est plus noble que l'or", "il ne contient pas d'électrons",
 "La couche d'oxyde Al₂O₃ protège le métal : c'est la passivation."),
(4, "Dans la protection par courant imposé, la pièce de fer est reliée :", "au pôle − du générateur et devient une cathode", "au pôle + du générateur et devient une anode", "à un bloc de cuivre", "à la terre sans générateur",
 "À la cathode se produit une réduction : le fer n'est pas oxydé."),
(4, "Sur la coque d'un bateau en acier, on fixe des blocs de zinc. Avec le temps, ces blocs :", "s'usent et doivent être remplacés", "grossissent", "se transforment en fer", "restent intacts indéfiniment",
 "Le zinc s'oxyde à la place de l'acier : l'anode sacrificielle se consomme."),
]),

dict(
nom="Révision de chimie",
fiche="""## Chimie organique : l'essentiel
• Formules générales : alcanes CnH2n+2 ; alcènes et cycloalcanes CnH2n ; alcynes CnH2n−2 ; benzène C₆H₆.
• Géométrie : méthane tétraédrique (109°28′) ; éthylène plan (120°) ; acétylène linéaire (180°) ; benzène plan (C–C = 140 pm).
• Alcanes : combustion et substitution (à la lumière). Alcènes et alcynes : addition (H₂, X₂, HX, H₂O ; règle de Markovnikov) et polymérisation. Benzène : substitution surtout, addition plus difficile.
• Formule brute : M = 29 d ; n(C) = n(CO₂) ; n(H) = 2 n(H₂O).
• Pétrole : distillation fractionnée, craquage, reformage (indice d'octane).
• Composés oxygénés : alcool –OH, aldéhyde –CHO, cétone –CO–, acide –COOH, ester –COO–.
• Tests : DNPH (aldéhydes et cétones) ; Fehling, Tollens, Schiff (aldéhydes seulement).
• Oxydation ménagée : alcool primaire → aldéhyde → acide ; secondaire → cétone ; tertiaire : rien.
• Estérification : lente, limitée (67 % avec un alcool primaire), athermique.

## Oxydoréduction : l'essentiel
• Oxydation = perte d'électrons (augmentation du n.o.) ; réduction = gain d'électrons.
• Couple Ox/Red : Ox + n e⁻ ⇌ Red. Demi-équation en milieu acide : élément, O (H₂O), H (H⁺), charges (e⁻).
• Règle du gamma : l'oxydant le plus fort réagit avec le réducteur le plus fort.
• Pile : pôle + = couple de plus grand E° ; E = E°(+) − E°(−). Daniell : 1,10 V.
• Dosage : à l'équivalence, n(Ox)/a = n(Red)/b ; MnO₄⁻ avec Fe²⁺ : C₁V₁ = 5 C₂V_E.
• Électrolyse : anode (+) oxydation, cathode (−) réduction ; Q = I t = n(e⁻) F.
• Protection du fer : peinture, galvanisation, anode sacrificielle en zinc ou magnésium.

## Conseils pour les exercices
• Toujours écrire l'équation équilibrée avant de calculer.
• Passer par les quantités de matière (mol) : n = m / M ; n = C × V.
• Vérifier les unités et l'ordre de grandeur du résultat.

## Pièges fréquents
• Confondre addition (alcènes, alcynes) et substitution (alcanes, benzène).
• Oublier le coefficient 5 (MnO₄⁻/Fe²⁺) ou 6 (Cr₂O₇²⁻/Fe²⁺) dans les dosages.
• Inverser les pôles : dans une pile, l'oxydation a lieu au pôle − ; dans un électrolyseur, à l'anode reliée au pôle +.""",
questions=[
(1, "La formule brute du propène est :", "C₃H₆", "C₃H₈", "C₃H₄", "C₂H₄",
 "Alcène à 3 carbones : CnH2n avec n = 3."),
(1, "Dans un électrolyseur, la cathode est le siège :", "d'une réduction", "d'une oxydation", "d'une combustion", "d'une estérification",
 "Cathode (reliée au pôle −) : réduction."),
(2, "Le test qui distingue un aldéhyde d'une cétone est :", "la liqueur de Fehling", "la 2,4-DNPH", "l'eau de chaux", "le sulfate de cuivre anhydre",
 "Fehling est positif avec les aldéhydes seulement ; la DNPH réagit avec les deux."),
(2, "La réaction caractéristique des alcanes avec le dichlore à la lumière est :", "une substitution", "une addition", "une polymérisation", "une estérification",
 "Les alcanes saturés ne peuvent pas subir d'addition."),
(2, "L'oxydation ménagée d'un alcool secondaire donne :", "une cétone", "un aldéhyde", "un acide carboxylique", "un ester",
 "Exemple : propan-2-ol → propanone."),
(2, "Dans une pile, le pôle positif correspond au couple :", "de plus grand potentiel standard", "de plus petit potentiel standard", "H⁺/H₂ obligatoirement", "dont le métal est le plus réducteur",
 "Au pôle + se produit la réduction de l'oxydant le plus fort."),
(3, "La combustion complète d'une mole de butane C₄H₁₀ consomme :", "6,5 mol de dioxygène", "4 mol de dioxygène", "13 mol de dioxygène", "5 mol de dioxygène",
 "(3n + 1)/2 = 13/2 = 6,5 : C₄H₁₀ + 6,5 O₂ → 4 CO₂ + 5 H₂O."),
(3, "Le nombre d'oxydation du fer dans Fe₂O₃ est :", "+III", "+II", "+VI", "−III",
 "2x + 3 × (−2) = 0 donne x = +3."),
(3, "Avec E°(Ag⁺/Ag) = 0,80 V et E°(Zn²⁺/Zn) = −0,76 V, la f.é.m. de la pile zinc-argent vaut :", "1,56 V", "0,04 V", "−1,56 V", "0,80 V",
 "E = 0,80 − (−0,76) = 1,56 V."),
(3, "L'addition d'eau sur le propène donne majoritairement :", "le propan-2-ol", "le propan-1-ol", "la propanone", "l'acide propanoïque",
 "Règle de Markovnikov : H se fixe sur le CH₂, OH sur le carbone central."),
(4, "20,0 mL de Fe²⁺ sont dosés par du permanganate à 0,010 mol/L ; V_E = 12,0 mL. La concentration en Fe²⁺ vaut :", "0,030 mol/L", "0,0060 mol/L", "0,012 mol/L", "0,15 mol/L",
 "C = 5 × 0,010 × 12,0 / 20,0 = 0,030 mol/L."),
(4, "Un hydrocarbure gazeux a une densité d = 1,93 par rapport à l'air et décolore l'eau de brome. C'est (C = 12 ; H = 1) :", "un alcène de formule C₄H₈", "le butane C₄H₁₀", "le propène C₃H₆", "le cyclobutane C₄H₈",
 "M = 29 × 1,93 ≈ 56 g/mol : C₄H₈ ; il décolore l'eau de brome, donc il possède une double liaison (le cyclobutane est saturé)."),
]),
]
