NIVEAU, MATIERE = "2nde A", "SVT"

CHAPITRES = [
dict(
nom="La structure d'une cellule",
fiche="""## La cellule, unité du vivant
• Tout être vivant est formé d'une ou de plusieurs cellules.
• Unicellulaire : une seule cellule (paramécie, levure, bactérie). Pluricellulaire : des milliards de cellules (Homme, manguier).
• La cellule est très petite : on la mesure en micromètres (1 µm = 0,001 mm). On l'observe au microscope.

## Observer au microscope optique
• Grossissement = grossissement de l'oculaire × grossissement de l'objectif. Exemple : oculaire ×10 et objectif ×40 → grossissement ×400.
• Cellules de l'épiderme d'oignon : on les colore à l'eau iodée ou au rouge neutre.
• Cellules de la muqueuse buccale (joue) : on les colore au bleu de méthylène.
• Le colorant rend visibles le noyau et les limites de la cellule.

## Éléments communs à toutes les cellules (eucaryotes)
• Membrane plasmique : fine enveloppe qui limite la cellule et contrôle les échanges avec le milieu.
• Cytoplasme : milieu intérieur contenant les organites (mitochondries pour la respiration, ribosomes…).
• Noyau : contient les chromosomes (ADN), porteurs de l'information héréditaire ; il dirige la vie de la cellule.
[[schema:sv2a-cellules|Cellule animale et cellule végétale]]

## Éléments propres à la cellule végétale
• Paroi en cellulose (pectocellulosique) : rigide, elle donne une forme géométrique à la cellule.
• Chloroplastes : contiennent la chlorophylle ; siège de la photosynthèse.
• Grande vacuole : poche remplie de suc vacuolaire (eau, sels, pigments).
La cellule animale n'a ni paroi, ni chloroplastes ; sa forme est souvent arrondie ou variable.

## Exemple résolu
On observe une cellule avec un noyau, une membrane, une paroi épaisse et des grains verts.
→ C'est une cellule végétale chlorophyllienne (paroi + chloroplastes).

## Pièges à éviter
• Ne pas confondre membrane plasmique (toutes les cellules) et paroi (seulement chez les végétaux).
• Le globule rouge mûr de l'Homme n'a pas de noyau : c'est une exception.
• Toutes les cellules végétales n'ont pas de chloroplastes : les cellules de racine ou de bulbe d'oignon n'en ont pas.""",
questions=[
(1, "La plus petite unité vivante d'un organisme est :", "la cellule", "l'organe", "le tissu", "la molécule",
 "Tout être vivant est fait d'une ou de plusieurs cellules."),
(1, "L'élément qui contient l'information héréditaire de la cellule est :", "le noyau", "la vacuole", "la paroi", "la membrane plasmique",
 "Le noyau renferme les chromosomes faits d'ADN."),
(1, "Un être vivant formé d'une seule cellule est dit :", "unicellulaire", "pluricellulaire", "végétal", "invertébré",
 "Exemples : paramécie, levure, bactérie."),
(2, "Quel élément est présent dans la cellule végétale mais absent de la cellule animale ?", "la paroi en cellulose", "le noyau", "le cytoplasme", "la membrane plasmique",
 "Noyau, cytoplasme et membrane existent dans les deux types de cellules.", "sv2a-cellules"),
(2, "Les chloroplastes sont le siège :", "de la photosynthèse", "de la respiration", "de la digestion", "de la division du noyau",
 "Ils contiennent la chlorophylle qui capte la lumière."),
(2, "Le rôle de la membrane plasmique est :", "de limiter la cellule et contrôler ses échanges", "de rendre la cellule rigide", "de fabriquer la chlorophylle", "de stocker les chromosomes",
 "La rigidité est due à la paroi, pas à la membrane."),
(2, "Pour colorer les cellules de la muqueuse buccale, on utilise :", "le bleu de méthylène", "l'eau de chaux", "l'alcool iodé chaud", "le jus de citron",
 "Le bleu de méthylène colore le noyau en bleu foncé."),
(3, "Avec un oculaire ×10 et un objectif ×40, le grossissement du microscope est :", "×400", "×50", "×40", "×4 000",
 "Grossissement = 10 × 40 = 400."),
(3, "Une cellule de bulbe d'oignon observée au microscope ne montre pas :", "de chloroplastes", "de paroi", "de noyau", "de vacuole",
 "Le bulbe d'oignon se forme sous terre, à l'abri de la lumière : ses cellules n'ont pas de chloroplastes."),
(3, "Les mitochondries sont des organites du cytoplasme qui assurent :", "la respiration cellulaire", "la photosynthèse", "la fabrication de la paroi", "la coloration des cellules",
 "Elles produisent l'énergie à partir des nutriments et du dioxygène."),
(4, "Une cellule de 0,05 mm de long mesure en micromètres :", "50 µm", "5 µm", "500 µm", "0,5 µm",
 "1 mm = 1 000 µm, donc 0,05 mm = 0,05 × 1 000 = 50 µm."),
(4, "Une cellule sans paroi, avec un noyau et sans chloroplastes, appartient probablement :", "à un animal", "à une feuille de manguier", "à une plante verte", "à une algue verte",
 "L'absence de paroi est caractéristique de la cellule animale."),
]),

dict(
nom="La reproduction conforme ou mitose",
fiche="""## Définition
• La mitose est la division d'une cellule mère en deux cellules filles identiques entre elles et identiques à la cellule mère.
• On parle de reproduction conforme car le nombre et la forme des chromosomes sont conservés.
• Elle assure la croissance, le renouvellement des cellules (peau, sang) et la cicatrisation.
• Observation classique : extrémité de racine d'oignon (zone de croissance), colorée au carmin acétique ou à l'orcéine.

## Les chromosomes
• Bâtonnets visibles dans le noyau pendant la division, faits d'ADN.
• Chaque espèce a un nombre fixe de chromosomes : 46 chez l'Homme (2n = 46, soit 23 paires).
• Avant la mitose, pendant l'interphase, l'ADN est copié : chaque chromosome a alors 2 chromatides identiques.

## Les quatre phases
[[schema:sv2a-mitose|Les phases de la mitose]]
• Prophase : les chromosomes s'épaississent et deviennent visibles ; l'enveloppe du noyau disparaît.
• Métaphase : les chromosomes se placent au centre de la cellule et forment la plaque équatoriale.
• Anaphase : les chromatides de chaque chromosome se séparent et migrent vers les deux pôles opposés.
• Télophase : deux noyaux se reforment, puis le cytoplasme se partage (cytodiérèse).

## Partage du cytoplasme
• Cellule animale : par étranglement au milieu de la cellule.
• Cellule végétale : par formation d'une nouvelle paroi (cloison) entre les deux cellules filles.

## Exemple résolu
Une cellule humaine (46 chromosomes) subit trois mitoses successives.
→ 1 → 2 → 4 → 8 cellules, chacune avec 46 chromosomes.

## Pièges à éviter
• La mitose ne divise pas par deux le nombre de chromosomes : il reste identique.
• Ordre des phases : Prophase, Métaphase, Anaphase, Télophase (moyen mnémotechnique : « PMAT »).
• Le doublement de l'ADN se fait avant la mitose (interphase), pas pendant l'anaphase.""",
questions=[
(1, "La mitose donne, à partir d'une cellule mère :", "deux cellules filles identiques", "quatre cellules différentes", "une seule cellule plus grosse", "deux cellules avec moitié moins de chromosomes",
 "C'est une reproduction conforme."),
(1, "Le nombre de chromosomes d'une cellule humaine ordinaire est :", "46", "23", "48", "92",
 "23 paires, soit 46 chromosomes."),
(1, "La phase où les chromosomes forment la plaque équatoriale est :", "la métaphase", "la prophase", "l'anaphase", "la télophase",
 "Les chromosomes sont alignés au centre de la cellule.", "sv2a-mitose"),
(2, "L'ordre correct des phases de la mitose est :", "prophase, métaphase, anaphase, télophase", "métaphase, prophase, télophase, anaphase", "anaphase, prophase, métaphase, télophase", "prophase, anaphase, métaphase, télophase",
 "Moyen mnémotechnique : PMAT."),
(2, "Pendant l'anaphase :", "les chromatides se séparent et migrent vers les pôles", "l'enveloppe du noyau se reforme", "les chromosomes deviennent visibles", "l'ADN se duplique",
 "Chaque pôle reçoit un lot complet de chromatides."),
(2, "La mitose permet chez l'Homme :", "la croissance et la cicatrisation", "la formation des spermatozoïdes", "la digestion des aliments", "la transmission du message nerveux",
 "Les gamètes sont formés par un autre type de division (méiose)."),
(2, "Pour observer des mitoses chez l'oignon, on prélève :", "l'extrémité d'une jeune racine", "une écaille sèche du bulbe", "une vieille feuille", "la peau extérieure du bulbe",
 "La zone de croissance de la racine contient beaucoup de cellules en division."),
(3, "Chez une cellule végétale, le cytoplasme se partage :", "par la formation d'une nouvelle paroi", "par étranglement", "par éclatement de la cellule", "sans séparation",
 "La paroi rigide empêche l'étranglement ; une cloison se forme."),
(3, "Une cellule à 46 chromosomes subit 3 mitoses successives. On obtient :", "8 cellules à 46 chromosomes", "6 cellules à 46 chromosomes", "8 cellules à 23 chromosomes", "3 cellules à 46 chromosomes",
 "1 → 2 → 4 → 8 ; le nombre de chromosomes est conservé."),
(3, "Avant la mitose, au cours de l'interphase, chaque chromosome :", "double sa quantité d'ADN et a 2 chromatides", "perd la moitié de son ADN", "disparaît définitivement", "se colle à la paroi",
 "La copie de l'ADN prépare la répartition égale aux deux cellules filles."),
(4, "Une cellule à 2 chromosomes en métaphase compte au total :", "4 chromatides", "2 chromatides", "8 chromatides", "1 chromatide",
 "En métaphase, chaque chromosome possède 2 chromatides : 2 × 2 = 4."),
(4, "On dit que la mitose est une reproduction « conforme » parce que :", "les cellules filles ont la même information génétique que la cellule mère", "elle se fait toujours dans les racines", "elle produit des gamètes", "elle augmente le nombre de chromosomes",
 "Même nombre de chromosomes et même ADN que la cellule mère."),
]),

dict(
nom="La diversité des comportements alimentaires de l'Homme",
fiche="""## Aliments et nutriments
• Un aliment est ce que l'on mange ou boit (riz, attiéké, poisson, mangue, lait…).
• Les aliments contiennent des nutriments : glucides, lipides, protides (protéines), sels minéraux, vitamines et eau.
• Valeur énergétique : 1 g de glucides ≈ 17 kJ ; 1 g de protides ≈ 17 kJ ; 1 g de lipides ≈ 38 kJ.

## Les trois groupes d'aliments
[[schema:sv2a-groupes-aliments|Les trois groupes d'aliments]]
• Énergétiques (riches en glucides et lipides) : riz, igname, manioc, banane plantain, huile, sucre → fournissent l'énergie.
• Bâtisseurs ou constructeurs (riches en protides) : viande, poisson, œufs, lait, haricot, arachide → construisent le corps.
• Protecteurs ou fonctionnels (vitamines, sels minéraux) : fruits, légumes, feuilles → protègent contre les maladies.

## Les régimes alimentaires de l'Homme
• L'Homme est omnivore : il mange des aliments d'origine animale et végétale.
• Végétarien : pas de viande ni de poisson, mais œufs et lait possibles.
• Végétalien (végan) : aucun produit d'origine animale.

## Les facteurs de la diversité alimentaire
• Région et climat : dans le nord, tô, mil, sorgho, igname ; dans le sud, attiéké, foutou, placali, alloco.
• Culture et traditions : plats de fête, interdits alimentaires, totems familiaux.
• Religion : pas de porc ni d'alcool chez les musulmans ; jeûne du Ramadan, carême chez les chrétiens.
• Âge, sexe, activité physique et état de santé (femme enceinte, sportif, malade).
• Revenus et prix des aliments.

## Les besoins varient
Un adolescent en croissance ou un travailleur de force a besoin de plus d'énergie qu'un adulte sédentaire.
La ration alimentaire est la quantité d'aliments nécessaire à une personne en 24 heures.

## Exemple résolu
Un repas contient 50 g de glucides, 20 g de protides et 10 g de lipides.
Énergie = 50 × 17 + 20 × 17 + 10 × 38 = 850 + 340 + 380 = 1 570 kJ.

## Pièges à éviter
• Les lipides apportent plus de deux fois plus d'énergie que les glucides, à masse égale.
• Végétarien et végétalien ne sont pas synonymes.""",
questions=[
(1, "L'Homme, qui mange des aliments d'origine animale et végétale, est :", "omnivore", "herbivore", "carnivore", "granivore",
 "Il a un régime alimentaire varié."),
(1, "Parmi ces aliments, lequel est surtout énergétique ?", "l'igname", "le poisson", "l'orange", "le gombo",
 "L'igname est riche en amidon (glucide).", "sv2a-groupes-aliments"),
(1, "Les aliments bâtisseurs sont riches en :", "protides", "glucides", "eau", "fibres",
 "Les protides (protéines) servent à construire le corps."),
(2, "Une personne qui ne consomme aucun produit d'origine animale est :", "végétalienne", "végétarienne", "omnivore", "carnivore",
 "Le végétarien peut encore consommer œufs et lait."),
(2, "Le nutriment qui fournit le plus d'énergie par gramme est :", "le lipide", "le glucide", "le protide", "la vitamine",
 "Environ 38 kJ/g contre 17 kJ/g pour glucides et protides."),
(2, "Les fruits et légumes appartiennent surtout au groupe des aliments :", "protecteurs", "énergétiques", "bâtisseurs", "gras",
 "Ils apportent vitamines et sels minéraux."),
(2, "Le refus de consommer du porc chez les musulmans est un facteur de diversité alimentaire lié :", "à la religion", "au climat", "à l'âge", "à l'activité physique",
 "C'est un interdit religieux."),
(3, "Le tô de mil est un plat surtout consommé dans le nord de la Côte d'Ivoire. Ce choix est lié principalement :", "à la région et aux cultures agricoles locales", "à la religion", "à l'âge des consommateurs", "au sexe des consommateurs",
 "Le mil et le sorgho sont cultivés dans les zones de savane du nord."),
(3, "La ration alimentaire est :", "la quantité d'aliments nécessaire à une personne en 24 heures", "un seul repas de midi", "la quantité d'eau bue par jour", "la liste des aliments interdits",
 "Elle couvre les besoins d'une journée."),
(3, "Un repas apporte 40 g de glucides et 10 g de lipides. Son énergie est :", "1 060 kJ", "850 kJ", "550 kJ", "1 300 kJ",
 "40 × 17 + 10 × 38 = 680 + 380 = 1 060 kJ."),
(4, "Qui a, en général, les plus grands besoins énergétiques ?", "un docker qui porte des charges toute la journée", "un employé de bureau sédentaire", "une personne âgée au repos", "un enfant de 3 ans",
 "L'activité physique intense augmente beaucoup les dépenses d'énergie."),
]),

dict(
nom="Les habitudes alimentaires et la santé de l'Homme",
fiche="""## Une alimentation équilibrée
• Elle apporte chaque jour des aliments des trois groupes, en quantité adaptée aux besoins.
• Elle est variée, prise à heures régulières, avec de l'eau potable.
• Le petit déjeuner est important, surtout pour l'élève.

## Les maladies par carence (manque)
• Malnutrition protéique : kwashiorkor (ventre gonflé, œdèmes, cheveux décolorés), surtout chez le jeune enfant sevré.
• Marasme : manque global d'aliments → maigreur extrême.
• Anémie : manque de fer (fatigue, pâleur).
• Goitre : manque d'iode (gonflement du cou) ; d'où le sel iodé.
• Scorbut : manque de vitamine C (saignement des gencives).
• Rachitisme : manque de vitamine D et de calcium (os déformés).
• Héméralopie, puis cécité : manque de vitamine A.

## Les maladies par excès
• Obésité : excès d'aliments gras et sucrés, manque d'activité physique.
• Diabète de type 2 : favorisé par l'obésité et l'excès de sucre.
• Hypertension artérielle : excès de sel (cube, sel de table) ; risque d'accident vasculaire cérébral.
• Excès de cholestérol : graisses dans les artères, maladies du cœur.
• Caries dentaires : excès de sucreries. Cirrhose du foie : abus d'alcool.

## L'indice de masse corporelle (IMC)
• IMC = masse (kg) ÷ taille² (m²).
• Normal : de 18,5 à moins de 25 ; surpoids : de 25 à moins de 30 ; obésité : 30 et plus ; maigreur : moins de 18,5.

## Hygiène alimentaire
• Laver les mains, les fruits et légumes ; bien cuire viande et poisson ; conserver les aliments au frais et couverts.
• Éviter les aliments avariés : risque d'intoxication alimentaire (vomissements, diarrhée).
• Limiter sucre, sel, graisses et boissons sucrées ; manger des fruits et légumes chaque jour.

## Exemple résolu
Kouadio pèse 90 kg et mesure 1,75 m. IMC = 90 ÷ (1,75 × 1,75) = 90 ÷ 3,0625 ≈ 29,4 → surpoids.

## Pièges à éviter
• Le kwashiorkor est dû surtout au manque de protides, pas de glucides.
• Être bien nourri ne veut pas dire manger beaucoup : l'excès est aussi une malnutrition.""",
questions=[
(1, "Le goitre est dû à un manque :", "d'iode", "de fer", "de vitamine C", "de sucre",
 "On le prévient avec le sel iodé."),
(1, "Le kwashiorkor est une malnutrition due surtout au manque de :", "protides", "lipides", "glucides", "eau",
 "Il touche surtout le jeune enfant après le sevrage."),
(1, "L'excès de sel dans l'alimentation favorise :", "l'hypertension artérielle", "le goitre", "le scorbut", "l'anémie",
 "Le sel augmente la pression du sang dans les artères."),
(2, "Le scorbut, qui fait saigner les gencives, est dû à un manque de :", "vitamine C", "vitamine D", "fer", "iode",
 "On trouve la vitamine C dans les agrumes, la goyave, la mangue."),
(2, "Une anémie (fatigue, pâleur) peut être causée par un manque de :", "fer", "iode", "vitamine A", "sel",
 "Le fer est indispensable à l'hémoglobine des globules rouges."),
(2, "Une alimentation équilibrée comporte :", "des aliments des trois groupes chaque jour", "surtout des aliments énergétiques", "uniquement de la viande et du poisson", "un seul repas copieux par jour",
 "Les trois groupes se complètent."),
(2, "Le rachitisme, qui déforme les os de l'enfant, est lié à un manque de :", "vitamine D et de calcium", "vitamine C", "fer", "sucre",
 "La vitamine D permet de fixer le calcium dans les os."),
(3, "Une personne de 64 kg mesurant 1,60 m a un IMC de :", "25", "40", "16", "20",
 "IMC = 64 ÷ (1,6 × 1,6) = 64 ÷ 2,56 = 25."),
(3, "Une personne de 1,70 m a un IMC de 32. Elle est en situation :", "d'obésité", "de corpulence normale", "de maigreur", "de surpoids léger seulement",
 "Un IMC de 30 ou plus correspond à l'obésité."),
(3, "Parmi ces habitudes, laquelle favorise le diabète de type 2 ?", "boire beaucoup de boissons sucrées et ne pas bouger", "manger des légumes chaque jour", "boire de l'eau potable", "marcher régulièrement",
 "Sucre en excès et sédentarité favorisent l'obésité et le diabète."),
(4, "Un enfant au ventre gonflé, aux jambes enflées et aux cheveux décolorés souffre probablement :", "de kwashiorkor", "d'obésité", "de goitre", "de carie dentaire",
 "Ce sont les signes typiques de la carence en protides."),
(4, "Pour éviter une intoxication alimentaire, il faut surtout :", "bien cuire et conserver les aliments au frais", "manger les restes de la veille laissés à l'air", "laver les aliments à l'eau sale", "réchauffer plusieurs fois le même plat",
 "Les microbes se multiplient dans les aliments mal conservés."),
]),

dict(
nom="La transmission d'un message nerveux",
fiche="""## Le système nerveux
• Système nerveux central : encéphale (cerveau, cervelet, bulbe rachidien) protégé par le crâne, et moelle épinière protégée par la colonne vertébrale.
• Système nerveux périphérique : les nerfs, qui relient les organes aux centres nerveux.
• Un nerf est un ensemble de fibres nerveuses (prolongements de neurones).

## Le neurone
[[schema:neurone|Le neurone, cellule nerveuse]]
• Cellule nerveuse : corps cellulaire (avec le noyau), dendrites, axone (souvent entouré de myéline), terminaisons.
• Le message nerveux circule dans un seul sens : des dendrites vers le corps cellulaire, puis le long de l'axone.

## Nature du message nerveux
• Le long d'un neurone, le message est électrique (il peut être enregistré avec un oscilloscope).
• Au niveau de la synapse (zone de contact entre deux neurones ou entre un neurone et un muscle), le message devient chimique : le neurone libère un neurotransmetteur (exemple : l'acétylcholine).
• Certaines drogues et médicaments agissent sur les synapses.

## Le réflexe et l'arc réflexe
[[schema:sv2a-arc-reflexe|L'arc réflexe]]
• Un réflexe est une réponse involontaire, rapide et automatique à une stimulation (retirer la main d'un objet brûlant, réflexe rotulien).
• Arc réflexe : récepteur → neurone sensitif (message afférent) → centre nerveux (moelle épinière) → neurone moteur (message efférent) → effecteur (muscle).
• L'acte volontaire (écrire, saisir un objet) est commandé par le cerveau.

## Exemple résolu
Un influx parcourt 1 m en 0,02 s. Vitesse = 1 ÷ 0,02 = 50 m/s.

## Hygiène du système nerveux
• Dormir suffisamment ; éviter alcool, tabac, drogues et excitants en excès.
• Porter un casque à moto : un choc à la tête ou à la colonne vertébrale peut provoquer une paralysie.

## Pièges à éviter
• Le neurone sensitif va vers le centre nerveux ; le neurone moteur part du centre nerveux vers le muscle.
• Un réflexe médullaire a pour centre la moelle épinière, pas le cerveau.""",
questions=[
(1, "La cellule du système nerveux s'appelle :", "le neurone", "le globule rouge", "la fibre musculaire", "le chloroplaste",
 "Elle conduit le message nerveux."),
(1, "Le système nerveux central est formé de :", "l'encéphale et la moelle épinière", "des nerfs seulement", "du cœur et des vaisseaux", "des muscles et des os",
 "Les nerfs forment le système nerveux périphérique."),
(1, "Retirer brusquement la main d'une marmite brûlante est :", "un réflexe", "un acte volontaire réfléchi", "une réaction hormonale", "un mouvement appris en classe",
 "C'est une réponse involontaire, rapide et automatique."),
(2, "Le long d'un neurone, le message nerveux est de nature :", "électrique", "chimique uniquement", "mécanique", "lumineuse",
 "Il devient chimique seulement au niveau des synapses."),
(2, "La zone de contact entre deux neurones s'appelle :", "la synapse", "la dendrite", "la myéline", "le nerf",
 "Le message y passe grâce à un neurotransmetteur."),
(2, "Dans un arc réflexe, le neurone qui conduit le message du récepteur vers la moelle épinière est :", "le neurone sensitif", "le neurone moteur", "le muscle", "l'axone moteur",
 "Il transmet un message afférent (vers le centre).", "sv2a-arc-reflexe"),
(2, "Dans un arc réflexe, l'effecteur est :", "le muscle", "la peau", "la moelle épinière", "le neurone sensitif",
 "C'est l'organe qui réalise la réponse.", "sv2a-arc-reflexe"),
(3, "L'ordre correct des éléments d'un arc réflexe est :", "récepteur, neurone sensitif, centre nerveux, neurone moteur, effecteur", "effecteur, neurone moteur, centre nerveux, neurone sensitif, récepteur", "récepteur, neurone moteur, centre nerveux, neurone sensitif, effecteur", "centre nerveux, récepteur, effecteur, neurone sensitif, neurone moteur",
 "Le message part du récepteur et aboutit au muscle."),
(3, "L'acétylcholine est :", "un neurotransmetteur libéré au niveau des synapses", "une hormone du pancréas", "une vitamine", "une partie de l'encéphale",
 "Elle transmet chimiquement le message d'une cellule à l'autre."),
(3, "Un message nerveux parcourt 2 m en 0,04 s. Sa vitesse est :", "50 m/s", "80 m/s", "0,08 m/s", "20 m/s",
 "v = 2 ÷ 0,04 = 50 m/s."),
(4, "Après un accident, une personne a la moelle épinière sectionnée au niveau du dos. Ses jambes :", "ne peuvent plus être commandées volontairement", "fonctionnent normalement", "deviennent plus rapides", "sont commandées par les hormones",
 "Les messages du cerveau ne peuvent plus descendre vers les muscles des jambes."),
(4, "Écrire une lettre est un acte volontaire, dont le centre nerveux est :", "le cerveau", "la moelle épinière seule", "le muscle de la main", "la peau des doigts",
 "Les actes volontaires sont commandés par le cerveau."),
]),

dict(
nom="La transmission d'un message hormonal",
fiche="""## Hormones et glandes endocrines
• Une hormone est une substance chimique produite par une glande endocrine, libérée dans le sang, et qui agit à distance sur des organes cibles.
• Un organe cible possède des récepteurs spécifiques de l'hormone.
• Glande endocrine : déverse sa sécrétion dans le sang (thyroïde, hypophyse, surrénales).
• Glande exocrine : déverse sa sécrétion par un canal, vers l'extérieur du corps ou dans une cavité comme la bouche ou l'intestin (glandes salivaires, glandes sudoripares).
• Le pancréas est une glande mixte : exocrine (suc pancréatique) et endocrine (insuline, glucagon).

## Quelques hormones
• Insuline (pancréas) : fait baisser la glycémie → hormone hypoglycémiante.
• Glucagon (pancréas) : fait monter la glycémie → hormone hyperglycémiante.
• Adrénaline (glandes surrénales) : prépare l'organisme à l'effort ou au danger (cœur qui s'accélère).
• Thyroxine (thyroïde) : règle le métabolisme et la croissance ; elle contient de l'iode.
• Hormone de croissance (hypophyse).
• Testostérone (testicules) ; œstrogènes et progestérone (ovaires) : caractères sexuels.

## Un exemple : la régulation de la glycémie
[[schema:sv2a-glycemie|Régulation de la glycémie par le pancréas]]
• La glycémie est le taux de glucose dans le sang ; elle reste proche de 1 g/L.
• Après un repas, la glycémie monte → le pancréas libère de l'insuline → le glucose est stocké (foie, muscles).
• Pendant un jeûne, la glycémie baisse → le pancréas libère du glucagon → le foie libère du glucose.
• Diabète : glycémie à jeun supérieure ou égale à 1,26 g/L (à vérifier deux fois). Le diabète de type 1 est dû à un manque d'insuline.
• Expérience historique : l'ablation du pancréas chez un chien provoque un diabète ; une greffe de pancréas le corrige.

## Comparaison avec le message nerveux
• Message nerveux : voie = neurones ; rapide ; effet bref et localisé.
• Message hormonal : voie = sang ; plus lent ; effet plus durable et souvent diffus.

## Pièges à éviter
• L'insuline fait baisser la glycémie ; le glucagon la fait monter : ne pas les inverser.
• Le message hormonal est transporté par le sang, pas par les nerfs.""",
questions=[
(1, "Une hormone est transportée vers ses organes cibles par :", "le sang", "les nerfs", "l'air", "les muscles",
 "Elle est libérée dans le sang par une glande endocrine."),
(1, "L'insuline est produite par :", "le pancréas", "la thyroïde", "l'estomac", "le cœur",
 "Elle est sécrétée par des cellules endocrines du pancréas."),
(1, "La glycémie est :", "le taux de glucose dans le sang", "le taux d'eau dans le corps", "la quantité de graisses dans les aliments", "le nombre de globules rouges",
 "Sa valeur normale est proche de 1 g/L."),
(2, "L'hormone qui fait baisser la glycémie est :", "l'insuline", "le glucagon", "l'adrénaline", "la thyroxine",
 "L'insuline est hypoglycémiante.", "sv2a-glycemie"),
(2, "Pendant un long jeûne, le pancréas libère surtout :", "du glucagon", "de l'insuline", "de la testostérone", "de la salive",
 "Le glucagon fait libérer du glucose par le foie.", "sv2a-glycemie"),
(2, "Une glande endocrine est une glande qui :", "déverse ses sécrétions dans le sang", "déverse ses sécrétions dans le tube digestif", "produit la sueur", "produit des larmes",
 "Exemples : thyroïde, hypophyse, surrénales."),
(2, "L'hormone qui accélère le cœur en cas de peur est :", "l'adrénaline", "l'insuline", "la progestérone", "le glucagon",
 "Elle est produite par les glandes surrénales."),
(3, "Le pancréas est qualifié de glande mixte car il :", "produit à la fois un suc digestif et des hormones", "est à la fois un muscle et un os", "produit du sang et de la lymphe", "fonctionne le jour et la nuit",
 "Exocrine (suc pancréatique) et endocrine (insuline, glucagon)."),
(3, "Par rapport au message nerveux, le message hormonal est :", "plus lent et plus durable", "plus rapide et plus bref", "transporté par les neurones", "toujours électrique",
 "Il circule dans le sang, ce qui prend plus de temps."),
(3, "Chez un chien dont on a retiré le pancréas, on observe :", "une glycémie très élevée (diabète)", "une glycémie normale", "une glycémie très basse", "un arrêt du cœur immédiat",
 "Sans insuline, le glucose s'accumule dans le sang."),
(4, "Une personne a une glycémie à jeun de 1,40 g/L, confirmée par un second dosage. On peut conclure :", "qu'elle est diabétique", "que sa glycémie est normale", "qu'elle manque de sucre", "qu'elle a trop d'insuline",
 "Le diabète est défini par une glycémie à jeun d'au moins 1,26 g/L."),
(4, "Un organe ne réagit à une hormone que s'il possède :", "des récepteurs spécifiques de cette hormone", "un nerf relié au cerveau", "beaucoup de graisse", "une paroi en cellulose",
 "Seuls les organes cibles ont ces récepteurs."),
]),

dict(
nom="Les grands ensembles environnementaux",
fiche="""## L'environnement et ses grands ensembles
• L'environnement est l'ensemble des éléments naturels et humains qui entourent les êtres vivants.
• On distingue quatre grands ensembles (enveloppes) de la Terre :
   Atmosphère : couche d'air (environ 78 % de diazote, 21 % de dioxygène, un peu de CO₂).
   Hydrosphère : toute l'eau (océans, lagunes, fleuves, nappes, glaces) ; l'eau salée en représente environ 97 %.
   Lithosphère : partie solide superficielle (roches, sols).
   Biosphère : ensemble des êtres vivants et des milieux où ils vivent.
[[schema:sv2a-spheres|Les quatre grands ensembles et leurs échanges]]

## Des ensembles en interaction
• Le cycle de l'eau relie atmosphère, hydrosphère et lithosphère (évaporation, pluie, ruissellement, infiltration).
• Les plantes prennent le CO₂ de l'air et rejettent du dioxygène ; les êtres vivants respirent.
• Le sol se forme par altération des roches et décomposition de la matière organique.

## Les grands milieux de Côte d'Ivoire
• Forêt dense humide au sud et à l'ouest (parc national de Taï), pluies abondantes.
• Savane au centre et au nord (parc national de la Comoé), avec une saison sèche marquée.
• Zone littorale : lagunes (Ébrié, Aby), mangroves et plages.
• Zone montagneuse à l'ouest (région de Man, mont Nimba).

## L'écosystème
• Un écosystème = un milieu de vie (biotope) + les êtres vivants qui y vivent (biocénose).
• Exemples : une forêt, une lagune, une savane, une mare.

## L'Homme et l'environnement
• Activités qui dégradent : déforestation, feux de brousse, orpaillage clandestin, pollution plastique, rejets d'usines dans la lagune.
• Mesures de protection : parcs nationaux et réserves, reboisement, gestion des déchets, lutte contre les feux de brousse.

## Pièges à éviter
• La lithosphère n'est pas l'atmosphère : « litho » signifie pierre, « atmo » vapeur.
• L'Homme fait partie de la biosphère.""",
questions=[
(1, "L'ensemble de l'eau de la Terre (océans, fleuves, nappes) constitue :", "l'hydrosphère", "l'atmosphère", "la lithosphère", "la biosphère",
 "« Hydro » signifie eau.", "sv2a-spheres"),
(1, "L'ensemble des êtres vivants de la Terre et de leurs milieux de vie forme :", "la biosphère", "la lithosphère", "l'hydrosphère", "l'atmosphère",
 "« Bio » signifie vie."),
(1, "La couche d'air qui entoure la Terre est :", "l'atmosphère", "l'hydrosphère", "la lithosphère", "la biosphère",
 "Elle contient surtout du diazote et du dioxygène."),
(2, "Le gaz le plus abondant dans l'air est :", "le diazote", "le dioxygène", "le dioxyde de carbone", "la vapeur d'eau",
 "L'air contient environ 78 % de diazote et 21 % de dioxygène."),
(2, "Les roches et les sols appartiennent à :", "la lithosphère", "l'hydrosphère", "l'atmosphère", "la biocénose",
 "C'est la partie solide superficielle de la Terre."),
(2, "Un écosystème est formé :", "d'un biotope et d'une biocénose", "uniquement d'animaux", "uniquement de roches", "d'un seul être vivant",
 "Milieu de vie + êtres vivants qui l'habitent."),
(2, "En Côte d'Ivoire, la forêt dense humide se trouve surtout :", "au sud et à l'ouest", "à l'extrême nord", "uniquement dans les villes", "au centre-nord en zone sèche",
 "Le sud et l'ouest reçoivent les pluies les plus abondantes."),
(3, "Le cycle de l'eau est un exemple d'interaction entre :", "l'atmosphère, l'hydrosphère et la lithosphère", "la biosphère seule", "la lithosphère seule", "l'atmosphère seule",
 "Évaporation, précipitations, ruissellement et infiltration relient ces ensembles."),
(3, "Parmi ces activités, laquelle dégrade la forêt ivoirienne ?", "les feux de brousse et l'agriculture sur brûlis", "le reboisement", "la création de parcs nationaux", "la gestion des déchets",
 "Le feu détruit la végétation et appauvrit les sols."),
(3, "Le parc national de Taï protège surtout :", "la forêt dense humide", "une mangrove littorale", "une savane arborée du centre", "une savane sèche du nord",
 "Il est situé dans le sud-ouest forestier du pays."),
(4, "L'eau douce représente environ quelle part de l'eau de la Terre ?", "3 %", "50 %", "97 %", "75 %",
 "Environ 97 % de l'eau est salée (océans) : l'eau douce est rare et précieuse."),
]),

dict(
nom="La production de la matière organique",
fiche="""## Matière minérale et matière organique
• Matière minérale : eau, sels minéraux, dioxyde de carbone (CO₂).
• Matière organique : matière fabriquée par les êtres vivants (glucose, amidon, protéines, lipides). Elle contient du carbone et brûle en noircissant.

## La photosynthèse
[[schema:sv2a-photosynthese|La photosynthèse dans une feuille]]
• Les plantes vertes fabriquent leur matière organique à partir de matière minérale, grâce à l'énergie lumineuse captée par la chlorophylle.
• Bilan : dioxyde de carbone + eau → glucose + dioxygène (en présence de lumière et de chlorophylle).
• En formule : 6 CO₂ + 6 H₂O → C₆H₁₂O₆ + 6 O₂.
• Le glucose est ensuite transformé en amidon, mis en réserve (tubercules d'igname, de manioc ; graines de maïs).
• Les plantes vertes sont des producteurs primaires : on dit qu'elles sont autotrophes.

## Mise en évidence expérimentale
• Test à l'eau iodée : l'amidon prend une coloration bleu-noir.
• Une feuille éclairée contient de l'amidon ; une feuille (ou une partie cachée) maintenue à l'obscurité n'en contient pas.
• Les parties blanches d'une feuille panachée (sans chlorophylle) ne fabriquent pas d'amidon.
• Une plante aquatique éclairée dégage des bulles de dioxygène.

## Les conditions de la photosynthèse
Lumière, chlorophylle, CO₂, eau et sels minéraux, température favorable.

## La matière organique dans l'écosystème
• Les animaux sont hétérotrophes : ils consomment la matière organique déjà produite (consommateurs).
• Chaîne alimentaire : herbe → criquet → poulet → Homme. Le premier maillon est toujours un producteur (végétal chlorophyllien).
• Les décomposeurs (bactéries, champignons) transforment les cadavres et déchets en matière minérale, réutilisée par les plantes.

## Pièges à éviter
• La photosynthèse rejette du dioxygène ; la respiration, elle, rejette du CO₂.
• L'eau iodée met en évidence l'amidon, pas le glucose.
• La plante ne « mange » pas le sol : elle y puise seulement de l'eau et des sels minéraux.""",
questions=[
(1, "Les plantes vertes fabriquent leur matière organique grâce à :", "la photosynthèse", "la digestion", "la fermentation", "la mitose",
 "Elle utilise l'énergie lumineuse.", "sv2a-photosynthese"),
(1, "Le pigment vert qui capte la lumière est :", "la chlorophylle", "l'hémoglobine", "l'amidon", "la mélanine",
 "Il se trouve dans les chloroplastes."),
(1, "Au cours de la photosynthèse, la plante rejette :", "du dioxygène", "du dioxyde de carbone", "de l'amidon", "de l'azote",
 "Le dioxygène provient de l'eau utilisée.", "sv2a-photosynthese"),
(2, "L'eau iodée colore l'amidon en :", "bleu-noir", "rouge", "jaune vif", "vert",
 "C'est le test classique de mise en évidence de l'amidon."),
(2, "Une feuille de haricot gardée 48 heures à l'obscurité, puis testée à l'eau iodée :", "ne contient pas d'amidon", "contient beaucoup d'amidon", "devient rouge", "dégage du CO₂ coloré",
 "Sans lumière, pas de photosynthèse, donc pas d'amidon."),
(2, "Une matière organique est une matière :", "fabriquée par les êtres vivants et contenant du carbone", "uniquement d'origine minérale", "qui ne brûle jamais", "comme l'eau et le sel",
 "Exemples : glucose, amidon, protéines."),
(2, "Parmi ces êtres vivants, lequel est un producteur ?", "le manguier", "le criquet", "le poulet", "le champignon",
 "Les végétaux chlorophylliens fabriquent la matière organique."),
(3, "Dans une feuille panachée, les zones blanches testées à l'eau iodée :", "ne se colorent pas en bleu-noir", "se colorent en bleu-noir", "deviennent vertes", "dégagent de la chaleur",
 "Sans chlorophylle, ces zones ne font pas la photosynthèse."),
(3, "L'équation bilan de la photosynthèse est :", "6 CO₂ + 6 H₂O → C₆H₁₂O₆ + 6 O₂", "C₆H₁₂O₆ + 6 O₂ → 6 CO₂ + 6 H₂O", "6 O₂ + 6 H₂O → C₆H₁₂O₆ + 6 CO₂", "CO₂ + O₂ → H₂O",
 "L'équation inverse est celle de la respiration."),
(3, "Dans la chaîne « herbe → criquet → poulet → Homme », le criquet est :", "un consommateur primaire", "un producteur", "un décomposeur", "un consommateur tertiaire",
 "Il mange directement le producteur (l'herbe)."),
(4, "Le rôle des décomposeurs dans un écosystème est :", "transformer la matière organique morte en matière minérale", "fabriquer de la matière organique par photosynthèse", "manger uniquement des animaux vivants", "produire de la lumière",
 "Ils recyclent la matière, utilisée ensuite par les plantes."),
(4, "Une plante aquatique éclairée dégage des bulles. Si on la place à l'obscurité :", "le dégagement de bulles de dioxygène s'arrête", "les bulles augmentent", "elle dégage de l'amidon", "elle fabrique plus de glucose",
 "La photosynthèse a besoin de lumière."),
]),

dict(
nom="Le changement climatique",
fiche="""## Météo, climat et changement climatique
• La météo décrit le temps qu'il fait sur quelques jours ; le climat décrit le temps moyen d'une région sur au moins 30 ans.
• Le changement climatique est la modification durable du climat, notamment le réchauffement global de la Terre observé depuis environ 150 ans.
• La température moyenne de la planète a déjà augmenté de plus de 1 °C depuis l'ère préindustrielle.

## L'effet de serre
[[schema:sv2a-effet-serre|L'effet de serre]]
• La Terre reçoit le rayonnement du Soleil et renvoie de la chaleur (infrarouges).
• Certains gaz de l'atmosphère retiennent une partie de cette chaleur : ce sont les gaz à effet de serre (vapeur d'eau, dioxyde de carbone CO₂, méthane CH₄, protoxyde d'azote).
• L'effet de serre naturel est utile : sans lui, la Terre aurait une température moyenne d'environ −18 °C au lieu de +15 °C.
• Les activités humaines renforcent l'effet de serre : c'est la cause principale du réchauffement actuel.

## Les causes humaines
• Combustion du charbon, du pétrole et du gaz (transports, usines, centrales électriques) → CO₂.
• Déforestation : moins d'arbres pour absorber le CO₂.
• Élevage et rizières, décharges d'ordures → méthane. Engrais azotés → protoxyde d'azote.

## Les conséquences
• Hausse des températures, vagues de chaleur, fonte des glaces, montée du niveau de la mer.
• En Côte d'Ivoire : érosion côtière (Grand-Lahou, Grand-Bassam), pluies irrégulières, inondations, sécheresses, baisse des rendements agricoles (cacao, café).
• Effets sur la santé : maladies liées à la chaleur, extension de certaines maladies (paludisme).

## Les solutions
• Atténuation (réduire les émissions) : énergies renouvelables (solaire, hydroélectricité), reboisement, transports en commun, économies d'énergie, lutte contre la déforestation.
• Adaptation : digues et protection du littoral, cultures résistantes à la sécheresse, gestion de l'eau.
• Accord de Paris (2015) : contenir le réchauffement nettement en dessous de 2 °C, si possible 1,5 °C.

## Pièges à éviter
• L'effet de serre naturel n'est pas un problème ; c'est son renforcement par l'Homme qui l'est.
• Le trou de la couche d'ozone et l'effet de serre sont deux phénomènes différents.""",
questions=[
(1, "Le principal gaz à effet de serre rejeté par les activités humaines est :", "le dioxyde de carbone", "le dioxygène", "le diazote", "l'hélium",
 "Il provient surtout de la combustion du charbon, du pétrole et du gaz."),
(1, "Le climat d'une région se définit sur une période d'au moins :", "30 ans", "1 semaine", "1 an", "1 mois",
 "La météo, elle, concerne quelques jours."),
(2, "Sans l'effet de serre naturel, la température moyenne de la Terre serait d'environ :", "−18 °C", "+15 °C", "+40 °C", "0 °C exactement",
 "Grâce à l'effet de serre naturel, elle est d'environ +15 °C.", "sv2a-effet-serre"),
(2, "Les gaz à effet de serre :", "retiennent une partie de la chaleur renvoyée par la Terre", "bloquent toute la lumière du Soleil", "produisent du dioxygène", "refroidissent la planète",
 "Ils piègent une partie des infrarouges émis par le sol.", "sv2a-effet-serre"),
(2, "La déforestation renforce le réchauffement car :", "il y a moins d'arbres pour absorber le CO₂", "les arbres produisent du méthane", "elle augmente les pluies", "elle refroidit le sol",
 "Les arbres stockent le carbone par la photosynthèse ; brûlés, ils libèrent du CO₂."),
(2, "Une conséquence du changement climatique sur le littoral ivoirien est :", "l'érosion côtière", "l'apparition de glaciers", "la disparition de l'océan", "l'arrêt des marées",
 "La montée de la mer et les houles fortes attaquent les côtes (Grand-Lahou)."),
(3, "Le méthane (CH₄) est notamment rejeté par :", "l'élevage, les rizières et les décharges", "les panneaux solaires", "les arbres en croissance", "les éoliennes",
 "La fermentation de la matière organique sans oxygène produit du méthane."),
(3, "Parmi ces actions, laquelle relève de l'atténuation du changement climatique ?", "remplacer une centrale au charbon par des panneaux solaires", "construire une digue contre la mer", "cultiver des variétés résistantes à la sécheresse", "construire des réservoirs d'eau",
 "Atténuer, c'est réduire les émissions ; les autres actions sont de l'adaptation."),
(3, "L'Accord de Paris de 2015 vise à limiter le réchauffement :", "nettement en dessous de 2 °C, si possible à 1,5 °C", "nettement en dessous de 4 °C", "en dessous de 3 °C", "à 0 °C, sans aucun réchauffement",
 "Par rapport à l'ère préindustrielle."),
(4, "Pourquoi l'effet de serre naturel n'est-il pas un problème en soi ?", "il permet une température favorable à la vie", "il n'existe pas réellement", "il refroidit la Terre", "il détruit la couche d'ozone",
 "C'est son renforcement par l'Homme qui provoque le réchauffement actuel."),
(4, "Le trou de la couche d'ozone et l'effet de serre :", "sont deux phénomènes différents", "sont exactement le même phénomène", "sont tous deux causés par le dioxygène", "n'ont aucun lien avec l'atmosphère",
 "L'ozone filtre les UV ; l'effet de serre concerne la chaleur infrarouge."),
]),

dict(
nom="Révision de l'année",
fiche="""## La cellule et sa reproduction
• Toutes les cellules : membrane plasmique, cytoplasme, noyau. Cellule végétale en plus : paroi, chloroplastes, grande vacuole.
• Grossissement du microscope = oculaire × objectif.
• Mitose : une cellule mère → deux cellules filles identiques, même nombre de chromosomes (46 chez l'Homme).
• Phases : prophase, métaphase (plaque équatoriale), anaphase (séparation des chromatides), télophase.
[[schema:sv2a-cellules|Cellule animale et cellule végétale]]

## Nutrition et santé
• Trois groupes d'aliments : énergétiques, bâtisseurs, protecteurs.
• Énergie : glucides et protides ≈ 17 kJ/g ; lipides ≈ 38 kJ/g.
• Diversité alimentaire : région, culture, religion, âge, activité, revenus.
• Carences : kwashiorkor (protides), goitre (iode), anémie (fer), scorbut (vitamine C), rachitisme (vitamine D).
• Excès : obésité, diabète, hypertension (sel), caries.
• IMC = masse ÷ taille² ; normal de 18,5 à moins de 25 ; surpoids de 25 à moins de 30 ; obésité à partir de 30.

## La communication dans l'organisme
• Message nerveux : électrique dans le neurone, chimique à la synapse ; rapide et localisé.
• Arc réflexe : récepteur → neurone sensitif → moelle épinière → neurone moteur → muscle.
• Message hormonal : hormone libérée dans le sang par une glande endocrine, agit sur des organes cibles ; plus lent, plus durable.
• Glycémie ≈ 1 g/L : l'insuline la fait baisser, le glucagon la fait monter ; diabète si glycémie à jeun ≥ 1,26 g/L.

## L'Homme et l'environnement
• Quatre ensembles : atmosphère, hydrosphère, lithosphère, biosphère, en interaction permanente.
• Photosynthèse : 6 CO₂ + 6 H₂O → C₆H₁₂O₆ + 6 O₂ (lumière + chlorophylle) ; amidon révélé en bleu-noir par l'eau iodée.
• Chaîne alimentaire : producteur → consommateurs ; les décomposeurs recyclent la matière.
• Changement climatique : renforcement de l'effet de serre par les activités humaines (CO₂, méthane) ; conséquences : chaleur, érosion côtière, pluies irrégulières ; réponses : atténuation et adaptation.

## Méthode pour réussir
• Lire attentivement l'énoncé et repérer les mots clés (« ne… pas », « principal »).
• Pour un calcul (grossissement, énergie, IMC, vitesse), écrire la formule, puis remplacer.""",
questions=[
(1, "Le noyau, la membrane plasmique et le cytoplasme se trouvent :", "dans les cellules animales et végétales", "seulement dans les cellules végétales", "seulement dans les cellules animales", "uniquement dans les neurones",
 "Ce sont les éléments communs aux cellules."),
(1, "L'organe qui produit l'insuline et le glucagon est :", "le pancréas", "le foie", "la thyroïde", "l'estomac",
 "Le pancréas est une glande mixte."),
(1, "L'air, l'eau, les roches et les êtres vivants correspondent respectivement à :", "atmosphère, hydrosphère, lithosphère, biosphère", "biosphère, lithosphère, hydrosphère, atmosphère", "hydrosphère, atmosphère, biosphère, lithosphère", "lithosphère, biosphère, atmosphère, hydrosphère",
 "Atmo = air, hydro = eau, litho = pierre, bio = vie."),
(2, "Au cours de la mitose, le nombre de chromosomes des cellules filles :", "reste identique à celui de la cellule mère", "est divisé par deux", "est multiplié par deux", "devient nul",
 "C'est une reproduction conforme."),
(2, "Un repas riche en poisson, œufs et haricot apporte surtout des aliments :", "bâtisseurs", "énergétiques", "protecteurs", "sans nutriments",
 "Ils sont riches en protides."),
(2, "Le manque de vitamine C provoque :", "le scorbut", "le goitre", "le rachitisme", "le kwashiorkor",
 "Il se manifeste par des saignements des gencives."),
(2, "Au niveau d'une synapse, le message nerveux est transmis par :", "un neurotransmetteur chimique", "une hormone du sang", "un courant d'air", "la paroi cellulaire",
 "Exemple de neurotransmetteur : l'acétylcholine."),
(3, "Une personne de 81 kg mesurant 1,80 m a un IMC de :", "25", "45", "30", "20",
 "81 ÷ (1,8 × 1,8) = 81 ÷ 3,24 = 25."),
(3, "Une feuille éclairée puis testée à l'eau iodée devient bleu-noir. Cela prouve la présence :", "d'amidon", "de glucose", "de dioxygène", "de chlorophylle",
 "L'eau iodée est le réactif de l'amidon."),
(3, "Le message hormonal se distingue du message nerveux car il :", "circule dans le sang et agit plus lentement", "circule dans les neurones", "est toujours plus rapide", "n'agit que sur la peau",
 "Le message nerveux, lui, est rapide et localisé."),
(4, "Un repas apporte 60 g de glucides, 25 g de protides et 20 g de lipides. Son énergie est :", "2 205 kJ", "1 785 kJ", "1 445 kJ", "3 960 kJ",
 "60 × 17 + 25 × 17 + 20 × 38 = 1 020 + 425 + 760 = 2 205 kJ."),
(4, "Planter des arbres et utiliser l'énergie solaire contribuent à :", "réduire le renforcement de l'effet de serre", "augmenter la quantité de CO₂ dans l'air", "provoquer l'érosion côtière", "détruire la biosphère",
 "Les arbres absorbent le CO₂ et le solaire n'en rejette pas lors de son fonctionnement."),
]),
]
