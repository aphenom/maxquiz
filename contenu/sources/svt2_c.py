NIVEAU, MATIERE = "2nde C", "SVT"

CHAPITRES = [
dict(
nom="La structure géologique de la Côte d'Ivoire",
fiche="""## Deux grands ensembles
• Le socle cristallin : environ 97,5 % du territoire. Il est formé de roches magmatiques et métamorphiques très anciennes, mises en place au Précambrien (plus de 540 millions d'années, Ma).
• La couverture sédimentaire : environ 2,5 % du territoire. C'est le bassin sédimentaire côtier, une bande étroite le long du littoral, de Fresco à la frontière du Ghana (Grand-Lahou, Abidjan, Grand-Bassam, Assinie). Ses dépôts datent de l'ère secondaire à aujourd'hui.
[[schema:sv2c-carte-geologique-ci|Les grands domaines géologiques de la Côte d'Ivoire]]

## Deux domaines dans le socle
• Le domaine archéen, à l'ouest de la faille de Sassandra : roches les plus anciennes (plus de 2 500 Ma) : gneiss, migmatites, charnockites (région de Man).
• Le domaine protérozoïque ou birimien, à l'est de la faille : roches d'environ 2 100 Ma : schistes, roches volcaniques, granites. Les sillons birimiens portent l'essentiel des gisements d'or du pays.
• La faille de Sassandra, orientée à peu près nord-sud, sépare ces deux domaines.

## Trois familles de roches
• Roches magmatiques : issues du refroidissement d'un magma (granite, dolérite, basalte).
• Roches métamorphiques : roches transformées à l'état solide par la pression et la température (gneiss, schistes, micaschistes, quartzites, migmatites).
• Roches sédimentaires : issues de dépôts (sables, argiles, grès) ; surtout dans le bassin côtier.

## Les accidents géologiques
[[schema:sv2c-accidents|Faille, pli et discordance]]
• Faille : cassure des roches avec déplacement des deux blocs (compartiments). Exemples : failles de Sassandra, de Soubré, de Dimbokro.
• Pli : déformation souple qui courbe les couches. Anticlinal : pli bombé vers le haut ; synclinal : pli en creux.
• Discordance : des couches récentes reposent sur des couches plus anciennes déjà déformées et érodées.

## Chronologie relative
• Principe de superposition : une couche est plus récente que celle qu'elle recouvre.
• Principe de recoupement : un accident (faille, filon) est plus récent que les roches qu'il coupe.

## Exemple résolu
Une faille coupe des couches A (en bas) et B (au-dessus) ; une couche C, horizontale, recouvre la faille sans être cassée.
→ Ordre : A, puis B (superposition), puis la faille (elle coupe A et B), puis C (elle n'est pas coupée).

## Pièges à éviter
• Le socle n'est pas « sédimentaire » : il est cristallin (magmatique et métamorphique).
• L'archéen est à l'OUEST de la faille de Sassandra, le birimien à l'EST.
• Une couche non cassée par une faille est plus récente que la faille.""",
questions=[
(1, "Le socle cristallin occupe environ quelle part du territoire ivoirien ?", "97,5 %", "2,5 %", "50 %", "75 %",
 "Le bassin sédimentaire côtier ne représente qu'environ 2,5 % du pays."),
(1, "Quelle faille sépare le domaine archéen du domaine birimien ?", "la faille de Sassandra", "la faille du Bandama", "la faille de la Comoé", "la faille d'Assinie",
 "La faille de Sassandra, orientée nord-sud, limite l'archéen (ouest) et le birimien (est).", "sv2c-carte-geologique-ci"),
(1, "Le bassin sédimentaire de Côte d'Ivoire est situé :", "le long du littoral", "dans l'extrême nord", "dans la région montagneuse de Man", "au centre, autour de Bouaké",
 "C'est une bande côtière étroite de Fresco à la frontière du Ghana."),
(2, "Le domaine archéen se trouve :", "à l'ouest de la faille de Sassandra", "à l'est de la faille de Sassandra", "dans le bassin côtier", "uniquement autour d'Abidjan",
 "Il porte les roches les plus anciennes du pays, comme dans la région de Man.", "sv2c-carte-geologique-ci"),
(1, "Le granite est une roche :", "magmatique", "sédimentaire", "métamorphique", "organique",
 "Il se forme par refroidissement lent d'un magma en profondeur."),
(2, "Une faille est :", "une cassure avec déplacement des blocs rocheux", "une courbure souple des couches", "un dépôt de sable en couches", "une roche fondue en profondeur",
 "La courbure souple des couches est un pli."),
(2, "Un pli bombé vers le haut, en forme de voûte, est :", "un anticlinal", "un synclinal", "une faille", "une discordance",
 "Le synclinal est le pli en creux."),
(3, "Des couches horizontales récentes reposent sur des couches anciennes inclinées et érodées. Il s'agit :", "d'une discordance", "d'une faille", "d'un anticlinal", "d'un granoclassement",
 "La surface d'érosion entre les deux ensembles marque une discordance.", "sv2c-accidents"),
(3, "Une faille qui coupe plusieurs couches est :", "plus récente que ces couches", "plus ancienne que ces couches", "du même âge que la plus vieille couche", "impossible à situer dans le temps",
 "Principe de recoupement : ce qui coupe est plus récent que ce qui est coupé."),
(2, "Les gisements d'or de Côte d'Ivoire se trouvent surtout dans :", "les formations birimiennes", "les sables du bassin côtier", "les argiles des lagunes", "les dépôts de l'ère quaternaire",
 "Les sillons birimiens, dans le socle protérozoïque, sont riches en or."),
(4, "On découvre un gneiss âgé de 2,8 milliards d'années. Il provient très probablement :", "de l'ouest de la faille de Sassandra", "du bassin sédimentaire d'Abidjan", "des sables de plage d'Assinie", "d'une couche de l'ère secondaire",
 "2,8 milliards d'années (2 800 Ma) dépasse 2 500 Ma : c'est l'archéen, à l'ouest de la faille."),
(3, "Les roches du bassin sédimentaire côtier se sont déposées :", "de l'ère secondaire à aujourd'hui", "uniquement à l'archéen", "il y a 4 milliards d'années", "avant la formation du socle",
 "La couverture sédimentaire est bien plus jeune que le socle précambrien qu'elle recouvre."),
]),
dict(
nom="L'altération chimique des roches magmatiques",
fiche="""## Le granite, roche magmatique type
• Structure grenue : tous les minéraux sont des cristaux visibles à l'œil nu.
• Quartz : grains gris, translucides, très durs (silice SiO₂).
• Feldspaths : cristaux blancs ou roses (orthose KAlSi₃O₈, plagioclases).
• Micas : paillettes brillantes ; biotite noire (riche en fer), muscovite blanche.

## L'agent de l'altération : l'eau acide
• L'eau de pluie dissout le dioxyde de carbone de l'air et du sol : CO₂ + H₂O → H₂CO₃ (acide carbonique).
• L'acide carbonique libère des ions H⁺ qui attaquent les minéraux.
• Un climat chaud et humide (tropical) accélère fortement cette altération.

## Les mécanismes
• Fissuration : l'eau s'infiltre par les diaclases (fissures) du granite ; les blocs s'arrondissent en boules (débit en boules, chaos de granite).
• Hydratation : les minéraux fixent de l'eau et gonflent.
• Hydrolyse : les ions H⁺ remplacent les ions K⁺ de l'orthose. Le feldspath se transforme en argile (kaolinite) ; K⁺ et silice partent en solution.
2 KAlSi₃O₈ + 2 H⁺ + 9 H₂O → Al₂Si₂O₅(OH)₄ + 2 K⁺ + 4 H₄SiO₄
• Oxydation : le fer de la biotite s'oxyde et donne des oxydes de fer (couleur rouille, sols rouges).
• Le quartz résiste : il reste sous forme de grains de sable.

## Les produits de l'altération
• L'arène granitique (« granite pourri ») : mélange meuble de sable quartzeux, d'argile et de minéraux peu altérés.
• Argile blanche (kaolinite) ; argile rouge colorée par les oxydes de fer.
• Ions dissous (K⁺, silice) emportés par les eaux.

## Exemple résolu
Un granite altéré donne un dépôt de sable gris, d'argile blanche et de taches rouges. Expliquer.
→ Sable = quartz résistant ; argile blanche = hydrolyse des feldspaths ; rouge = oxydation du fer de la biotite.

## Pièges à éviter
• L'altération chimique transforme les minéraux ; la simple fragmentation est une altération mécanique.
• Le quartz n'est pas hydrolysé : c'est lui qui donne le sable.
• L'eau pure agit peu : c'est l'eau chargée de CO₂ qui est efficace.""",
questions=[
(1, "L'agent principal de l'altération chimique du granite est :", "l'eau chargée de dioxyde de carbone", "le vent sec", "la chaleur du magma", "la lumière du soleil",
 "L'eau et le CO₂ forment l'acide carbonique, source d'ions H⁺."),
(1, "Quel minéral du granite résiste à l'altération chimique ?", "le quartz", "l'orthose", "la biotite", "le plagioclase",
 "Le quartz reste intact et donne le sable."),
(2, "L'hydrolyse de l'orthose donne une argile appelée :", "kaolinite", "calcite", "gneiss", "quartzite",
 "La kaolinite est une argile blanche."),
(2, "La couleur rouille des produits d'altération du granite est due :", "à l'oxydation du fer de la biotite", "à la décomposition du quartz", "à la présence de calcaire", "aux restes de chlorophylle",
 "La biotite est riche en fer ; oxydé, il donne des oxydes rouges."),
(2, "Au cours de l'hydrolyse de l'orthose, les ions K⁺ sont remplacés par :", "des ions H⁺", "des ions Na⁺", "des ions Cl⁻", "des ions Fe²⁺",
 "Les ions H⁺ de l'eau acide prennent la place des ions potassium."),
(1, "L'arène granitique est :", "le produit meuble de l'altération du granite", "une roche métamorphique", "un magma refroidi rapidement", "une roche calcaire",
 "Elle mélange sable de quartz, argile et minéraux peu altérés."),
(2, "Les diaclases favorisent l'altération du granite car :", "elles laissent pénétrer l'eau dans la roche", "elles bloquent le passage de l'eau", "elles réchauffent la roche", "elles fabriquent du quartz",
 "L'eau circule dans ces fissures et attaque les blocs, d'où le débit en boules."),
(2, "L'altération chimique des roches est la plus rapide sous un climat :", "chaud et humide", "froid et sec", "désertique", "polaire",
 "Chaleur et eau abondante accélèrent les réactions chimiques."),
(1, "Le granite a une structure :", "grenue, à cristaux visibles à l'œil nu", "vitreuse, sans cristaux", "feuilletée en lits", "en couches sédimentaires",
 "Le refroidissement lent en profondeur laisse aux cristaux le temps de grossir."),
(3, "Les ions K⁺ libérés par l'hydrolyse :", "sont emportés en solution par les eaux", "restent piégés dans le quartz", "se changent en grains de sable", "se transforment en oxydes de fer",
 "Ils peuvent ensuite être absorbés par les plantes ou gagner les cours d'eau."),
(4, "Dans l'équation 2 KAlSi₃O₈ + 2 H⁺ + 9 H₂O → Al₂Si₂O₅(OH)₄ + 2 K⁺ + x H₄SiO₄, x vaut :", "4", "2", "3", "6",
 "Silicium : 6 à gauche ; à droite 2 dans la kaolinite + x, donc x = 4."),
(3, "La teinte rose de certains granites est due surtout :", "aux feldspaths (orthose)", "au quartz", "à la biotite", "à l'argile",
 "L'orthose est souvent rose ; le quartz est gris et la biotite noire."),
]),
dict(
nom="La formation des roches sédimentaires",
fiche="""## Les étapes de la sédimentation
• Altération et érosion des roches → particules (sédiments) et ions dissous.
• Transport par l'eau (fleuves Bandama, Comoé, Sassandra), le vent ou la glace. Pendant le transport, les éléments s'usent et s'arrondissent.
• Dépôt (sédimentation) dans un bassin : lagune, lac, mer. Les dépôts forment des couches superposées appelées strates.

## Le granoclassement
• Expérience : on agite de l'arène granitique dans l'eau puis on laisse reposer.
• Résultat : les éléments les plus gros (graviers) se déposent d'abord, au fond ; puis le sable ; les fines (argile) en dernier, au-dessus.
[[schema:sv2c-granoclassement|Granoclassement d'une arène granitique]]
• Conclusion : la vitesse de dépôt dépend de la taille et de la masse des particules.

## La diagenèse : du sédiment meuble à la roche
• Compaction : sous le poids des couches, les sédiments se tassent et perdent leur eau.
• Cimentation : un ciment (calcaire, siliceux ou ferrugineux) précipite et soude les grains.
• Recristallisation de certains minéraux.
• Elle se fait avec l'enfouissement, où la température augmente (gradient géothermique ≈ 3 °C par 100 m).

## Roches meubles → roches consolidées
• Sable → grès.
• Galets arrondis (long transport) → poudingue.
• Éléments anguleux (transport court) → brèche. Poudingues et brèches sont des conglomérats.
• Argile, boue → argilite.
• Autres roches sédimentaires : calcaires (coquilles), charbon et pétrole (origine organique), sel gemme (évaporation).
• En Côte d'Ivoire : sables et argiles du bassin côtier, pétrole et gaz en mer.

## Exemple résolu
Une roche contient des galets bien arrondis soudés par un ciment. Nom et histoire ?
→ C'est un poudingue : les galets ont été longuement transportés (arrondis), déposés, puis cimentés par diagenèse.

## Pièges à éviter
• Au fond du dépôt se trouvent les éléments les plus GROS, pas les plus fins.
• Brèche = éléments anguleux ; poudingue = éléments arrondis.
• La diagenèse se fait sans fusion : on reste dans le domaine sédimentaire.""",
questions=[
(1, "Quel est l'ordre correct de formation d'une roche sédimentaire ?", "altération, transport, dépôt, diagenèse", "dépôt, altération, diagenèse, transport", "diagenèse, transport, dépôt, altération", "transport, diagenèse, altération, dépôt",
 "Les débris sont produits, transportés, déposés, puis transformés en roche."),
(2, "Après agitation d'arène granitique dans l'eau puis repos, au fond du récipient on trouve :", "les graviers", "l'argile", "un mélange homogène", "rien, tout flotte",
 "Les particules les plus grosses et lourdes se déposent les premières.", "sv2c-granoclassement"),
(1, "La diagenèse est :", "la transformation d'un sédiment meuble en roche consolidée", "la fusion d'une roche en profondeur", "le transport des sédiments par un fleuve", "l'altération du granite par l'eau",
 "Compaction et cimentation transforment les dépôts en roche dure."),
(1, "Un sable dont les grains sont cimentés devient :", "un grès", "un marbre", "un gneiss", "un granite",
 "Le grès est un sable consolidé."),
(2, "Des galets arrondis soudés par un ciment forment :", "un poudingue", "une brèche", "une argilite", "un quartzite",
 "La brèche est faite d'éléments anguleux."),
(2, "Une brèche contient des éléments anguleux. Cela indique :", "un transport court", "un très long transport", "une fusion des éléments", "un dépôt en haute mer lointaine",
 "Les éléments n'ont pas eu le temps de s'user."),
(2, "Pendant la compaction, les sédiments :", "se tassent et perdent leur eau", "fondent et forment un magma", "gagnent de l'eau et gonflent", "se transforment en gneiss",
 "Le poids des couches supérieures expulse l'eau."),
(2, "Dans une série de couches non retournées, la couche la plus ancienne est :", "celle du bas", "celle du haut", "celle du milieu", "la plus épaisse",
 "Principe de superposition : chaque couche recouvre une couche plus ancienne."),
(3, "Le charbon et le pétrole sont des roches sédimentaires d'origine :", "organique", "volcanique", "métamorphique", "magmatique profonde",
 "Ils proviennent de la transformation de restes d'êtres vivants enfouis."),
(4, "Avec un gradient géothermique de 3 °C par 100 m et 28 °C en surface, la température à 1 500 m de profondeur est :", "73 °C", "45 °C", "78 °C", "118 °C",
 "1 500 m = 15 × 100 m → 15 × 3 = 45 °C de plus : 28 + 45 = 73 °C."),
(3, "Le rôle du ciment au cours de la diagenèse est :", "de souder les grains entre eux", "de dissoudre les grains", "de séparer les couches", "de faire fondre le sable",
 "Calcaire, silice ou oxydes de fer précipitent entre les grains et les collent."),
]),
dict(
nom="La formation des roches métamorphiques",
fiche="""## Définition
• Le métamorphisme est la transformation d'une roche à l'ÉTAT SOLIDE, sous l'effet d'une augmentation de la température et/ou de la pression, sans fusion.
• Il modifie les minéraux (nouveaux minéraux) et la structure de la roche.

## Mise en évidence expérimentale
• On chauffe de l'argile humide sous forte pression (environ 2 000 atm).
• Vers 500 °C, de nouveaux minéraux apparaissent (micas…) : la roche se transforme sans fondre.
• Au-delà d'environ 670 °C, une phase liquide apparaît : c'est le début de la fusion (on sort du métamorphisme).
• Conclusion : température et pression sont les facteurs du métamorphisme.

## Les types de métamorphisme
• Métamorphisme de contact (thermique) : autour d'une intrusion de magma chaud ; il forme une auréole de roches cuites.
• Métamorphisme régional (général) : sur de grandes surfaces, par enfouissement et lors de la formation des chaînes de montagnes (pression et température).

## Les structures métamorphiques
• Schistosité : la roche se débite en feuillets fins et parallèles (schiste, ardoise).
• Foliation : alternance de lits clairs (quartz, feldspaths) et de lits sombres (micas) (gneiss).

## Séries métamorphiques
• Argile → schiste → micaschiste → gneiss : le métamorphisme est de plus en plus intense.
• Grès → quartzite ; calcaire → marbre.
• Minéraux caractéristiques : grenat, staurotide, andalousite, disthène, sillimanite. Ces trois derniers ont la même formule Al₂SiO₅ ; chacun indique des conditions de pression et de température particulières.
• En Côte d'Ivoire, gneiss et migmatites abondent dans le domaine archéen (ouest).

## Exemple résolu
Une roche montre des lits clairs et sombres alternés et contient du grenat. Identifier.
→ Lits alternés = foliation ; grenat = minéral de métamorphisme : c'est un gneiss.

## Pièges à éviter
• Métamorphisme ≠ fusion : la roche reste solide.
• Schistosité (feuillets) et foliation (lits clairs et sombres) ne sont pas synonymes.
• Le marbre vient du calcaire, le quartzite du grès.""",
questions=[
(1, "Le métamorphisme transforme une roche :", "à l'état solide", "après sa fusion complète", "par dépôt de sédiments", "uniquement en surface",
 "Il n'y a pas de fusion : c'est ce qui le distingue du magmatisme."),
(1, "Les deux facteurs du métamorphisme sont :", "la température et la pression", "le vent et la pluie", "la lumière et l'eau", "le sel et le gaz carbonique",
 "Ils augmentent avec l'enfouissement ou près d'un magma."),
(1, "Le calcaire métamorphisé donne :", "le marbre", "le quartzite", "le gneiss", "le granite",
 "Le grès, lui, donne le quartzite."),
(2, "Le grès métamorphisé donne :", "le quartzite", "le marbre", "l'ardoise", "la migmatite",
 "Les grains de quartz du grès recristallisent en une roche très dure."),
(2, "Une roche formée de lits clairs et de lits sombres alternés présente :", "une foliation", "une schistosité", "un granoclassement", "une structure grenue isotrope",
 "C'est la structure typique du gneiss."),
(2, "La schistosité correspond :", "au débit de la roche en feuillets fins et parallèles", "à l'alternance de lits clairs et sombres", "à l'arrondi des galets", "au refroidissement d'un magma",
 "Les schistes et ardoises se débitent en plaquettes."),
(2, "Le métamorphisme de contact se produit :", "autour d'une intrusion de magma chaud", "au fond des lagunes", "à la surface du sol", "dans les dunes de sable",
 "La chaleur du magma cuit les roches voisines."),
(3, "Quel minéral est caractéristique des roches métamorphiques ?", "le grenat", "la kaolinite", "le sel gemme", "le gypse",
 "Kaolinite, sel gemme et gypse se forment en surface (altération, évaporation)."),
(3, "Dans l'expérience de chauffage d'argile sous pression, au-delà d'environ 670 °C :", "une phase liquide apparaît", "l'argile reste intacte", "l'argile devient du sable", "les minéraux disparaissent sans liquide",
 "C'est le début de la fusion : on quitte le domaine du métamorphisme."),
(3, "Quelle série classe les roches par métamorphisme croissant ?", "argile, schiste, micaschiste, gneiss", "gneiss, micaschiste, schiste, argile", "schiste, argile, gneiss, micaschiste", "micaschiste, argile, gneiss, schiste",
 "Plus la température et la pression augmentent, plus la roche est transformée."),
(4, "Andalousite, disthène et sillimanite ont la même formule Al₂SiO₅. Leur intérêt pour le géologue est :", "d'indiquer les conditions de pression et de température", "de donner l'âge exact de la roche", "d'indiquer la présence d'eau de mer", "de colorer le granite en rose",
 "Chacun est stable dans un domaine de pression et de température différent."),
(2, "En Côte d'Ivoire, les gneiss et migmatites abondent surtout :", "dans le domaine archéen, à l'ouest", "dans le bassin côtier", "dans les lagunes", "dans les sables de plage",
 "Le socle archéen est très métamorphisé."),
]),
dict(
nom="Le devenir des roches métamorphiques",
fiche="""## En surface : l'altération
• Après soulèvement et érosion des roches qui les recouvrent, les roches métamorphiques affleurent.
• Altération mécanique (désagrégation) : la roche se fragmente sans changer de composition (variations de température jour/nuit, racines des arbres, chocs).
• Altération chimique : l'eau acide hydrolyse les minéraux (feldspaths, micas) comme pour le granite.
• Produits : altérites (sables, argiles, ions), qui forment les sols ou sont transportés.
• Après dépôt et diagenèse, ils donnent de nouvelles roches sédimentaires.

## En profondeur : la fusion (anatexie)
• Si l'enfouissement continue, la température augmente.
• Vers 700 °C environ, en présence d'eau, un gneiss commence à fondre : c'est l'anatexie (fusion partielle).
• Les minéraux clairs (quartz, feldspaths) fondent en premier ; les minéraux sombres résistent plus longtemps.
• Migmatite : roche mixte, avec des parties fondues puis recristallisées (claires) et des parties restées métamorphiques (sombres).
• Si la fusion est importante, le magma formé remonte un peu puis refroidit lentement : il donne un granite d'anatexie.
• L'eau abaisse la température de fusion des roches.

## Le cycle des roches
[[schema:sv2c-cycle-roches|Le cycle des roches]]
• Les roches se transforment les unes en les autres : magmatiques → sédimentaires → métamorphiques → magma → magmatiques…
• Les moteurs : l'énergie solaire (altération, érosion) et la chaleur interne de la Terre (métamorphisme, fusion).

## Exemple résolu
Un gneiss enfoui atteint 750 °C en présence d'eau ; le liquide refroidit lentement en profondeur. Que devient-il ?
→ Fusion partielle (anatexie) puis cristallisation lente : granite d'anatexie (en passant par le stade migmatite).

## Pièges à éviter
• Anatexie = fusion PARTIELLE de roches de la croûte, pas simple métamorphisme.
• Refroidissement lent en profondeur → granite ; refroidissement rapide en surface → basalte.
• L'altération mécanique ne change pas les minéraux ; l'altération chimique les transforme.""",
questions=[
(1, "L'anatexie est :", "la fusion partielle de roches en profondeur", "le dépôt des sédiments", "la cimentation des grains", "l'altération des roches en surface",
 "Elle se produit quand la température devient très élevée, surtout en présence d'eau."),
(2, "Une migmatite est une roche :", "mixte, en partie fondue et en partie métamorphique", "entièrement sédimentaire", "formée par refroidissement rapide de lave", "formée de sable cimenté",
 "Elle marque le début de l'anatexie."),
(2, "Le granite d'anatexie provient :", "de la cristallisation lente d'un magma issu de la fusion de roches métamorphiques", "de la cimentation de sables", "du refroidissement rapide d'une lave en surface", "de la compaction d'argiles",
 "La fusion des gneiss donne un magma granitique."),
(2, "Quel exemple correspond à une altération mécanique ?", "l'éclatement d'une roche par les variations de température", "l'hydrolyse des feldspaths", "l'oxydation du fer de la biotite", "la formation de kaolinite",
 "Les trois autres sont des transformations chimiques."),
(1, "Les produits d'altération des roches en surface sont appelés :", "altérites", "migmatites", "gneiss", "magmas",
 "Sables, argiles et ions issus de l'altération."),
(2, "Sur le cycle des roches, la flèche des roches magmatiques vers les roches sédimentaires représente :", "l'altération, le transport, le dépôt et la diagenèse", "la fusion", "le métamorphisme", "le refroidissement d'un magma",
 "Les roches de surface sont détruites puis leurs débris deviennent des roches sédimentaires.", "sv2c-cycle-roches"),
(3, "Des roches métamorphiques formées en profondeur apparaissent à la surface grâce :", "au soulèvement et à l'érosion des roches qui les recouvraient", "à la sédimentation", "à la diagenèse", "à la fusion partielle",
 "L'érosion enlève peu à peu les couches supérieures."),
(3, "La présence d'eau dans une roche profonde :", "abaisse sa température de fusion", "empêche toute fusion", "transforme la roche en grès", "augmente fortement sa température de fusion",
 "C'est pourquoi l'anatexie commence vers 700 °C en présence d'eau."),
(3, "Une roche métamorphique altérée en surface peut, après transport et diagenèse, devenir :", "une roche sédimentaire", "directement un magma", "un granite sans autre étape", "une roche métamorphique identique",
 "Ses débris suivent la voie sédimentaire."),
(4, "Un gneiss enfoui atteint 750 °C en présence d'eau, puis le liquide formé refroidit lentement en profondeur. On obtient :", "un granite", "un basalte", "un grès", "un marbre",
 "Refroidissement lent en profondeur → roche grenue (granite) ; le basalte refroidit vite en surface."),
(2, "Dans l'altération mécanique, la roche :", "se fragmente sans changer de composition chimique", "change complètement de minéraux", "fond et devient un magma", "se cimente en grès",
 "Seule la taille des morceaux change."),
]),
dict(
nom="Le sol : formation, constituants et protection",
fiche="""## Le profil du sol
• Le sol est la couche superficielle et meuble de la croûte terrestre, issue de l'altération de la roche-mère et de l'apport de matière organique.
• Une coupe verticale (profil pédologique) montre des couches appelées horizons :
• litière (feuilles mortes) ; horizon A, sombre et riche en humus ; horizon B, d'accumulation (argiles, oxydes de fer) ; horizon C, roche-mère altérée ; puis la roche-mère saine.
[[schema:profil-sol|Profil d'un sol et ses horizons]]

## Les constituants du sol
• Fraction minérale (issue de l'altération) : graviers (> 2 mm), sables (2 mm à 50 µm), limons (50 à 2 µm), argiles (< 2 µm).
• Fraction organique : litière, puis humus formé par la décomposition de la matière organique par les décomposeurs.
• Eau et air dans les pores ; êtres vivants (vers de terre, termites, champignons, bactéries).
• Texture : proportions de sable, limon et argile, mesurées par l'analyse granulométrique et lues sur le triangle des textures.
[[schema:sv2c-triangle-textures|Triangle des textures simplifié]]

## Les propriétés du sol
• Porosité : part du volume du sol occupée par les vides (eau + air).
• Perméabilité : facilité avec laquelle l'eau traverse le sol. Sol sableux : très perméable, retient peu l'eau. Sol argileux : peu perméable, retient beaucoup d'eau.
• Complexe argilo-humique (CAH) : argiles et humus, chargés négativement, liés par des ions Ca²⁺. Il retient les cations (Ca²⁺, K⁺, Mg²⁺, NH₄⁺) et les échange contre des ions H⁺ libérés par les racines.
• Les nitrates (NO₃⁻), anions, ne sont pratiquement pas retenus : la pluie les entraîne en profondeur (lessivage).
[[schema:sv2c-complexe-argilo-humique|Le complexe argilo-humique retient les cations]]
• pH : acide (< 6,5), neutre (6,5 à 7,5), basique (> 7,5). Le chaulage (apport de calcaire) corrige l'acidité.

## Formation et sols de Côte d'Ivoire
• Formation : altération de la roche-mère + humification de la matière organique + migration des éléments vers le bas.
• Sous climat chaud et humide, l'altération est intense : la silice et les bases partent, le fer et l'aluminium restent. Ce sont les sols ferrallitiques, rouges ou ocre et acides, les plus répandus en Côte d'Ivoire.
• On trouve aussi des sols ferrugineux tropicaux dans l'extrême nord, plus sec, des sols hydromorphes dans les bas-fonds et des sols sableux sur le littoral. Le fer durci forme parfois des cuirasses latéritiques.

## Dégradation et protection
• Dégradation : érosion par la pluie sur sol nu, feux de brousse, culture sur brûlis répétée, déforestation, surpâturage, orpaillage clandestin.
• Protection : jachère, reboisement et agroforesterie, cultures en courbes de niveau, paillage, plantes de couverture, rotation des cultures, engrais organiques (fumier, compost).

## Pièges à éviter
• L'humus vient de la matière organique, pas de la roche-mère.
• Argile (< 2 µm) : la plus fine ; elle retient l'eau mais laisse mal passer l'eau et l'air.""",
questions=[
(1, "Sur un profil de sol, l'horizon le plus riche en humus est :", "l'horizon A", "l'horizon B", "l'horizon C", "la roche-mère",
 "L'horizon A, sous la litière, est sombre grâce à l'humus.", "profil-sol"),
(1, "L'humus provient :", "de la décomposition de la matière organique par les êtres vivants du sol", "de l'altération du quartz", "de la fusion des roches", "de l'accumulation des sables",
 "Feuilles mortes, cadavres et déjections sont transformés par les décomposeurs."),
(1, "Parmi les particules minérales du sol, la plus fine est :", "l'argile", "le limon", "le sable", "le gravier",
 "Argile < 2 µm ; limon de 2 à 50 µm ; sable de 50 µm à 2 mm."),
(2, "L'horizon C d'un profil correspond :", "à la roche-mère altérée", "à la litière", "à la couche riche en humus", "à la roche-mère saine",
 "Sous l'horizon B se trouve la roche-mère en voie d'altération (arène sur granite).", "profil-sol"),
(2, "Une particule minérale de 0,5 mm de diamètre est :", "un sable", "une argile", "un limon", "un gravier",
 "0,5 mm est compris entre 50 µm (0,05 mm) et 2 mm."),
(2, "Un sol sableux est :", "très perméable et retient peu l'eau", "peu perméable et retient beaucoup l'eau", "imperméable et toujours engorgé", "riche en humus par nature",
 "Les gros pores entre les grains de sable laissent l'eau s'écouler rapidement."),
(2, "D'après le triangle simplifié, le sol X (8 % d'argile, 12 % de limon, 80 % de sable) est :", "sableux", "argileux", "limoneux", "équilibré",
 "Le sable dépasse largement 50 % et l'argile est faible.", "sv2c-triangle-textures"),
(2, "Les sols les plus répandus en Côte d'Ivoire sont :", "les sols ferrallitiques", "les sols volcaniques", "les sols calcaires", "les sols salés",
 "Le climat chaud et humide favorise une altération poussée : la ferrallitisation."),
(3, "Le complexe argilo-humique retient surtout :", "les cations comme Ca²⁺, K⁺ et Mg²⁺", "les nitrates NO₃⁻", "les grains de sable", "le dioxygène de l'air",
 "Argiles et humus portent des charges négatives qui attirent les ions positifs.", "sv2c-complexe-argilo-humique"),
(3, "Après de fortes pluies, un champ perd surtout ses nitrates parce que :", "ces anions ne sont pas retenus par le complexe argilo-humique", "ils sont fixés par le sable", "ils se transforment en humus", "ils sont retenus par les ions Ca²⁺ du complexe",
 "Le complexe chargé négativement ne retient pratiquement pas les nitrates (anions) : ils sont lessivés."),
(3, "La couleur rouge des sols ferrallitiques est due surtout :", "aux oxydes de fer accumulés", "à l'humus", "au quartz", "au calcaire",
 "L'altération intense entraîne la silice et les bases ; le fer oxydé reste et colore le sol."),
(3, "Un sol de pH 5 est :", "acide", "neutre", "basique", "salé",
 "pH < 6,5 : sol acide. On peut le corriger par chaulage."),
(3, "Laquelle de ces pratiques dégrade le sol ?", "les feux de brousse répétés", "la jachère", "le paillage", "l'apport de compost",
 "Le feu détruit la matière organique et les êtres vivants du sol, et laisse le sol nu face à l'érosion."),
(4, "Sur une parcelle en pente à Man, les pluies emportent la terre. La mesure la plus adaptée est :", "cultiver selon les courbes de niveau et couvrir le sol", "brûler les résidus de récolte", "labourer dans le sens de la pente", "supprimer les arbres de la parcelle",
 "Billons et haies en courbes de niveau freinent le ruissellement ; une couverture végétale protège le sol."),
(4, "Un planteur apporte du calcaire broyé sur un sol ferrallitique. Le but principal est :", "de réduire l'acidité du sol", "d'augmenter la teneur en sable", "de rendre le sol imperméable", "d'éliminer l'humus",
 "Le chaulage remonte le pH et apporte des ions Ca²⁺ au complexe argilo-humique."),
]),
dict(
nom="Les relations entre les êtres vivants dans un écosystème",
fiche="""## L'écosystème
• Écosystème = biotope (milieu physique : sol, eau, climat) + biocénose (ensemble des êtres vivants).
• Exemples : forêt du parc national de Taï, savane de la Comoé, lagune Ébrié.

## Relations entre individus de la même espèce (intraspécifiques)
• Sociétés animales hiérarchisées : division du travail.
• Abeilles : une reine (seule femelle fertile, elle pond), des ouvrières (femelles stériles : nourrices, bâtisseuses, gardiennes, butineuses), des faux-bourdons (mâles qui fécondent la reine).
• Termites : roi, reine, soldats, ouvriers dans la termitière.
• Babouins : groupe dirigé par des mâles dominants.
• Compétition intraspécifique : pour la nourriture, le territoire, les partenaires.
• Communication : danses des abeilles (danse en rond : nourriture proche ; danse frétillante en huit : nourriture éloignée, elle indique la direction et la distance), phéromones (signaux chimiques : piste des fourmis, phéromone de la reine), cris, gestes et postures.

## Relations entre espèces différentes (interspécifiques)
• Prédation : le prédateur tue et mange sa proie (rapace et rat).
• Parasitisme : le parasite vit aux dépens de son hôte (tique sur le bœuf, ténia).
• Symbiose : association à bénéfice réciproque et obligatoire (lichen = algue + champignon).
• Compétition interspécifique : deux espèces pour la même ressource.

## Relations alimentaires (trophiques)
• Producteurs : plantes chlorophylliennes (autotrophes), qui fabriquent la matière organique.
• Consommateurs I (herbivores), II et III (carnivores).
• Décomposeurs (bactéries, champignons) : ils minéralisent la matière organique morte ; les sels minéraux retournent aux plantes : c'est le cycle de la matière.
• Chaîne alimentaire : herbe → criquet → poule → rapace. La flèche signifie « est mangé par ».
• Réseau trophique : ensemble des chaînes reliées.
[[schema:sv2c-reseau-trophique|Un réseau trophique simple]]

## Pyramides écologiques
• Pyramides des nombres, des biomasses, des énergies.
• Environ 10 % de l'énergie passe d'un niveau au suivant ; le reste est perdu (respiration, chaleur, déchets).
[[schema:sv2c-pyramide-energie|Pyramide des énergies]]

## Pièges à éviter
• Les décomposeurs ne sont pas des producteurs.
• Le sens des flèches d'une chaîne : de l'aliment vers le mangeur.""",
questions=[
(1, "Un écosystème est formé :", "d'un biotope et d'une biocénose", "uniquement des animaux d'un milieu", "uniquement du sol et du climat", "d'une seule espèce et de son nid",
 "Biotope = milieu physique ; biocénose = êtres vivants."),
(1, "Dans une ruche, la seule femelle fertile est :", "la reine", "l'ouvrière butineuse", "le faux-bourdon", "l'ouvrière nourrice",
 "Les ouvrières sont des femelles stériles ; les faux-bourdons sont des mâles."),
(1, "Les faux-bourdons sont :", "les mâles qui fécondent la reine", "des ouvrières stériles", "des soldats de la ruche", "les larves de la reine",
 "Ils assurent la reproduction avec la reine."),
(2, "Les phéromones sont :", "des substances chimiques qui modifient le comportement des congénères", "des cris d'alarme", "des danses des abeilles", "des hormones de croissance des plantes",
 "Exemple : la piste chimique laissée par les fourmis."),
(2, "Le lichen, association d'une algue et d'un champignon, est un exemple de :", "symbiose", "parasitisme", "prédation", "compétition",
 "Chacun des deux partenaires profite de l'association."),
(1, "Dans un écosystème, les producteurs sont :", "les plantes chlorophylliennes", "les herbivores", "les décomposeurs", "les carnivores",
 "Elles fabriquent la matière organique par photosynthèse."),
(3, "Sur ce réseau trophique, le rat est :", "un consommateur primaire", "un producteur", "un décomposeur", "un consommateur tertiaire",
 "Il ne mange que des végétaux (herbe et maïs).", "sv2c-reseau-trophique"),
(2, "Le rôle des décomposeurs est :", "de transformer la matière organique morte en matière minérale", "de fabriquer de la matière organique par photosynthèse", "de chasser les herbivores", "de polliniser les fleurs",
 "Ils rendent les sels minéraux aux plantes."),
(4, "Si les herbes d'un champ contiennent 50 000 kcal, l'énergie disponible pour les consommateurs secondaires est d'environ :", "500 kcal", "5 000 kcal", "50 kcal", "45 000 kcal",
 "Environ 10 % passent à chaque niveau : 50 000 → 5 000 (consommateurs I) → 500 (consommateurs II).", "sv2c-pyramide-energie"),
(2, "La tique qui se nourrit du sang d'un bœuf illustre :", "le parasitisme", "la symbiose", "la prédation", "le mutualisme",
 "La tique vit aux dépens de son hôte sans le tuer immédiatement."),
(3, "La danse frétillante (en huit) d'une abeille butineuse renseigne les autres sur :", "la direction et la distance d'une source de nourriture éloignée", "la mort de la reine", "la température de la ruche", "la présence d'une nourriture collée à la ruche",
 "Pour une nourriture proche, l'abeille fait une danse en rond."),
(3, "D'un niveau trophique au suivant, l'énergie diminue car :", "une grande partie est perdue par la respiration et les déchets", "les consommateurs fabriquent de l'énergie", "les producteurs ne respirent pas", "l'énergie s'accumule chez les décomposeurs seulement",
 "Seulement 10 % environ sont transmis au niveau suivant."),
]),
dict(
nom="Le changement climatique",
fiche="""## Définitions
• Le temps (météo) : état de l'atmosphère à un moment donné.
• Le climat : moyenne des conditions météo d'une région sur au moins 30 ans.
• Le changement climatique : modification durable du climat (réchauffement global), due en grande partie aux activités humaines.

## L'effet de serre
• La Terre reçoit la lumière du Soleil et émet de la chaleur (infrarouges).
• Les gaz à effet de serre (GES) retiennent une partie de cette chaleur et la renvoient vers le sol.
• Effet de serre naturel : indispensable ; sans lui, la température moyenne serait d'environ –18 °C au lieu de +15 °C.
[[schema:sv2c-effet-serre|Le principe de l'effet de serre]]
• Principaux GES : vapeur d'eau, dioxyde de carbone (CO₂), méthane (CH₄), protoxyde d'azote (N₂O), gaz fluorés (CFC, HFC).

## Les causes humaines
• Combustion des énergies fossiles (pétrole, gaz, charbon) : transports, industries, centrales thermiques → CO₂.
• Déforestation : les arbres abattus ne captent plus le CO₂ et leur combustion en libère.
• Agriculture : élevage des ruminants et rizières (méthane), engrais azotés (N₂O).
• Décharges d'ordures (méthane).

## Les manifestations et conséquences
• Hausse de la température moyenne (plus de 1 °C depuis l'ère industrielle).
• Élévation du niveau de la mer et érosion côtière (Grand-Lahou, Port-Bouët…).
• Perturbation des saisons des pluies, sécheresses, inondations.
• Baisse des rendements agricoles, malnutrition, pauvreté, maladies, migrations.

## Les moyens de lutte
• Atténuation (réduire les émissions) : énergies renouvelables (solaire, hydroélectricité), économies d'énergie, transports en commun et covoiturage, foyers améliorés, reboisement.
• Adaptation (vivre avec les changements) : digues, variétés résistantes à la sécheresse, irrigation, alerte précoce.
• Engagements : Accord de Paris (2015) pour limiter le réchauffement bien en dessous de 2 °C ; en Côte d'Ivoire, le Code de l'environnement (loi du 3 octobre 1996).
• Sensibilisation : clubs environnement, campagnes de reboisement, affiches, médias.

## Pièges à éviter
• L'effet de serre naturel n'est pas nuisible : c'est son renforcement qui pose problème.
• Le trou de la couche d'ozone est un autre problème que l'effet de serre.
• Une mesure d'atténuation réduit les émissions ; une mesure d'adaptation réduit les dégâts.""",
questions=[
(1, "Sans effet de serre naturel, la température moyenne de la Terre serait d'environ :", "–18 °C", "+15 °C", "+35 °C", "0 °C",
 "Les gaz à effet de serre la maintiennent autour de +15 °C."),
(1, "Le principal gaz à effet de serre rejeté par la combustion du pétrole est :", "le dioxyde de carbone", "le dioxygène", "le diazote", "l'hélium",
 "Brûler des combustibles fossiles libère du CO₂."),
(2, "Le méthane d'origine humaine provient surtout :", "de l'élevage des ruminants et des rizières", "des panneaux solaires", "de la photosynthèse", "du reboisement",
 "La digestion des ruminants et les rizières inondées dégagent du méthane."),
(2, "La déforestation renforce l'effet de serre car :", "les arbres coupés ne captent plus le CO₂ et leur combustion en libère", "les arbres produisent du méthane", "la forêt refroidit trop la Terre", "les arbres consomment du dioxygène seulement",
 "Les forêts stockent du carbone ; les détruire en relâche."),
(2, "Une conséquence du réchauffement sur le littoral ivoirien est :", "l'érosion côtière due à la montée de la mer", "l'apparition de glaciers", "la baisse du niveau de la mer", "la disparition des lagunes par le froid",
 "La mer gagne sur la côte, par exemple à Grand-Lahou."),
(2, "Quelle mesure réduit les émissions de gaz à effet de serre ?", "remplacer une centrale thermique par une centrale solaire", "brûler les ordures à l'air libre", "défricher la forêt pour l'agriculture", "multiplier les trajets en voiture individuelle",
 "C'est une mesure d'atténuation."),
(1, "L'Accord de Paris sur le climat a été adopté en :", "2015", "1996", "2005", "1972",
 "Il vise à limiter le réchauffement bien en dessous de 2 °C."),
(2, "Le climat d'une région est défini par :", "la moyenne des conditions météo sur au moins 30 ans", "le temps qu'il fait aujourd'hui", "la température d'une seule journée", "la quantité de pluie d'un mois",
 "Le temps (météo) est l'état ponctuel de l'atmosphère."),
(3, "Sur ce schéma, les gaz à effet de serre :", "renvoient vers le sol une partie de la chaleur émise par la Terre", "bloquent toute la lumière du Soleil", "produisent de la lumière", "refroidissent la surface de la Terre",
 "La lumière traverse l'atmosphère ; une partie de la chaleur émise est retenue.", "sv2c-effet-serre"),
(3, "Parmi ces actions, laquelle est une mesure d'ADAPTATION ?", "construire des digues contre la montée des eaux", "remplacer le charbon par l'énergie solaire", "réduire l'usage de la voiture", "utiliser des foyers améliorés",
 "Les trois autres réduisent les émissions : ce sont des mesures d'atténuation."),
(4, "Une voiture émet 120 g de CO₂ par kilomètre. Pour 15 000 km par an, elle émet :", "1,8 tonne", "18 tonnes", "180 kg", "0,18 tonne",
 "120 × 15 000 = 1 800 000 g = 1 800 kg = 1,8 t."),
(3, "L'effet de serre naturel est :", "indispensable à la vie car il maintient une température moyenne d'environ 15 °C", "toujours nuisible", "causé uniquement par l'homme", "la cause du trou de la couche d'ozone",
 "C'est son renforcement par l'homme qui provoque le réchauffement."),
]),
dict(
nom="L'organisation de la cellule",
fiche="""## La cellule, unité du vivant
• Tout être vivant est formé d'une ou de plusieurs cellules.
• Le microscope optique montre noyau, cytoplasme et membrane ; le microscope électronique révèle l'ultrastructure (organites).

## Les constituants communs (cellules animales et végétales)
• Membrane plasmique : bicouche de phospholipides avec des protéines ; elle limite la cellule et contrôle les échanges.
• Noyau : enveloppe nucléaire percée de pores, nucléole, chromatine (ADN) ; il contient l'information génétique.
• Ribosomes : synthèse des protéines.
• Réticulum endoplasmique : rugueux (avec ribosomes, protéines) et lisse (lipides).
• Appareil de Golgi : maturation et sécrétion des protéines.
• Mitochondries : respiration cellulaire, production d'énergie (ATP).
• Lysosomes : digestion intracellulaire. Peroxysomes : détoxification.
[[schema:sv2c-cellules|Cellule animale et cellule végétale]]

## Les différences
• Cellule animale : centrioles (centrosome) ; pas de paroi, pas de chloroplastes, petites vacuoles.
• Cellule végétale : paroi pectocellulosique rigide, chloroplastes (photosynthèse), grande vacuole ; pas de centrioles.

## Le caryotype
• Caryotype : photographie des chromosomes d'une cellule en métaphase, classés par paires selon la taille, la position du centromère et les bandes.
• Chez l'Homme : 46 chromosomes = 23 paires : 22 paires d'autosomes + 1 paire de chromosomes sexuels (hétérosomes).
• Femme : 44 + XX ; homme : 44 + XY.
• Cellule diploïde (2n) : chromosomes par paires (cellules du corps, 2n = 46).
• Cellule haploïde (n) : un seul exemplaire de chaque chromosome (gamètes, n = 23).
• Autres espèces : maïs 2n = 20 ; drosophile 2n = 8.

## Exemple résolu
Une espèce a 2n = 8. Nombre de paires ? Chromosomes d'un gamète ?
→ 8 ÷ 2 = 4 paires ; un gamète est haploïde : n = 4 chromosomes.

## Pièges à éviter
• Membrane plasmique (toutes les cellules) ≠ paroi (cellule végétale).
• 46 chromosomes = 23 PAIRES, pas 46 paires.
• Les chromosomes sexuels font partie des 46.""",
questions=[
(1, "Les centrioles sont présents dans :", "la cellule animale", "la cellule végétale seulement", "les chloroplastes", "la paroi pectocellulosique",
 "La cellule végétale n'a pas de centrioles."),
(1, "L'organite où se déroule la respiration cellulaire est :", "la mitochondrie", "le chloroplaste", "le lysosome", "le nucléole",
 "Elle produit l'énergie (ATP) à partir des nutriments et du dioxygène."),
(2, "Les protéines sont fabriquées par :", "les ribosomes", "les lysosomes", "les vacuoles", "les centrioles",
 "Les ribosomes, libres ou fixés au réticulum rugueux, assemblent les protéines."),
(2, "Quel élément distingue la cellule végétale de la cellule animale ?", "la paroi pectocellulosique", "le noyau", "les mitochondries", "la membrane plasmique",
 "Noyau, mitochondries et membrane existent dans les deux cellules.", "sv2c-cellules"),
(1, "Une cellule somatique (du corps) humaine contient :", "46 chromosomes", "23 chromosomes", "44 chromosomes", "48 chromosomes",
 "Soit 23 paires."),
(2, "La formule chromosomique d'un homme s'écrit :", "44 autosomes + XY", "46 autosomes + XY", "44 autosomes + XX", "22 autosomes + XY",
 "22 paires d'autosomes = 44, plus la paire sexuelle XY."),
(2, "Un spermatozoïde humain, cellule haploïde, contient :", "23 chromosomes", "46 chromosomes", "22 chromosomes", "92 chromosomes",
 "Les gamètes ont n = 23 chromosomes."),
(2, "Le rôle des lysosomes est :", "la digestion intracellulaire", "la photosynthèse", "la synthèse de l'ADN", "la division du noyau",
 "Ils contiennent des enzymes digestives."),
(3, "L'appareil de Golgi intervient dans :", "la maturation et la sécrétion des protéines", "la respiration cellulaire", "la photosynthèse", "la fabrication des chromosomes",
 "Il emballe les protéines dans des vésicules de sécrétion."),
(4, "Chez le maïs, 2n = 20. Le nombre de paires de chromosomes et le nombre de chromosomes d'un gamète sont :", "10 paires ; 10 chromosomes", "20 paires ; 10 chromosomes", "10 paires ; 20 chromosomes", "20 paires ; 20 chromosomes",
 "20 ÷ 2 = 10 paires ; le gamète est haploïde : n = 10."),
(3, "Pour établir un caryotype, on classe les chromosomes selon :", "leur taille, la position du centromère et leurs bandes", "leur couleur naturelle", "leur ordre d'apparition", "leur poids en grammes",
 "Les chromosomes sont photographiés en métaphase, quand ils sont bien visibles."),
(3, "La membrane plasmique est formée :", "d'une bicouche de phospholipides associée à des protéines", "de cellulose et de pectine", "d'ADN et d'histones", "d'amidon",
 "Cellulose et pectine forment la paroi des cellules végétales."),
]),
dict(
nom="La division cellulaire : la mitose",
fiche="""## Observation
• On observe des mitoses dans les tissus en croissance : méristème de la pointe de racine d'oignon, coloré au carmin acétique ou à l'orcéine.
• On voit des cellules en interphase (noyau normal) et des cellules en division (chromosomes visibles).

## Les phases de la mitose
[[schema:sv2c-mitose|Les quatre phases de la mitose]]
• Prophase : les chromosomes, déjà doubles (2 chromatides), se condensent et deviennent visibles ; l'enveloppe nucléaire disparaît ; le fuseau achromatique se forme.
• Métaphase : les chromosomes s'alignent au centre de la cellule et forment la plaque équatoriale.
• Anaphase : les centromères se séparent ; les chromatides sœurs migrent vers les pôles opposés (ascension polaire).
• Télophase : un lot de chromosomes à chaque pôle ; ils se décondensent ; deux enveloppes nucléaires se reforment.
• Cytodiérèse : partage du cytoplasme. Cellule animale : étranglement ; cellule végétale : formation d'une nouvelle cloison (paroi) au milieu.

## Différences animal / végétal
• Cellule animale : centrioles et asters aux pôles ; division par étranglement.
• Cellule végétale : pas de centrioles ; division par cloisonnement.

## Résultat et importance
• Une cellule mère (2n) donne deux cellules filles (2n), identiques entre elles et à la mère : même nombre de chromosomes, même information génétique. C'est une reproduction conforme.
• Rôles : croissance de l'organisme, renouvellement des cellules (peau, sang), cicatrisation, multiplication végétative.

## Exemple résolu
Une cellule se divise toutes les 30 min. Combien de cellules après 2 h à partir d'une seule ?
→ 2 h = 4 divisions → 2⁴ = 16 cellules.

## Pièges à éviter
• Chromosomes alignés = MÉTAPHASE ; chromatides qui se séparent = ANAPHASE.
• La mitose conserve le nombre de chromosomes : 2n → 2n (ce n'est pas la méiose).
• Le fuseau achromatique déplace les chromosomes ; il ne les fabrique pas.""",
questions=[
(1, "L'ordre des phases de la mitose est :", "prophase, métaphase, anaphase, télophase", "métaphase, prophase, télophase, anaphase", "anaphase, métaphase, prophase, télophase", "prophase, anaphase, métaphase, télophase",
 "Moyen mnémotechnique : P-M-A-T."),
(1, "Les chromosomes s'alignent sur la plaque équatoriale pendant :", "la métaphase", "la prophase", "l'anaphase", "la télophase",
 "C'est le meilleur moment pour les compter."),
(2, "La séparation des chromatides sœurs vers les pôles se produit en :", "anaphase", "métaphase", "prophase", "interphase",
 "Chaque pôle reçoit une chromatide de chaque chromosome.", "sv2c-mitose"),
(2, "Au cours de la prophase :", "les chromosomes se condensent et l'enveloppe nucléaire disparaît", "les chromatides se séparent", "deux noyaux se reforment", "le cytoplasme se partage",
 "Le fuseau achromatique commence aussi à se former."),
(2, "Une cellule humaine à 46 chromosomes se divise par mitose. Chaque cellule fille contient :", "46 chromosomes", "23 chromosomes", "92 chromosomes", "44 chromosomes",
 "La mitose conserve le nombre de chromosomes."),
(1, "Pour observer des mitoses chez un végétal, on utilise :", "l'extrémité d'une racine d'oignon", "une feuille âgée", "l'écorce d'un tronc", "le pétale d'une fleur fanée",
 "Le méristème de la pointe de la racine se divise activement."),
(3, "Chez une cellule végétale, la cytodiérèse se fait :", "par formation d'une nouvelle cloison au milieu", "par étranglement du cytoplasme", "grâce aux centrioles", "par fusion de deux cellules",
 "La paroi rigide empêche l'étranglement."),
(2, "Le rôle principal de la mitose est d'assurer :", "la croissance et le renouvellement des cellules", "la formation des gamètes", "la digestion des aliments", "la photosynthèse",
 "Les gamètes sont formés par méiose."),
(2, "La télophase se caractérise par :", "la décondensation des chromosomes et la reformation de deux noyaux", "l'alignement des chromosomes à l'équateur", "la duplication de l'ADN", "la disparition de l'enveloppe nucléaire",
 "La disparition de l'enveloppe nucléaire a lieu en prophase."),
(4, "Une cellule se divise par mitose toutes les 20 minutes. À partir d'une cellule, on en obtient après 2 heures :", "64", "12", "32", "128",
 "2 h = 120 min = 6 divisions : 2⁶ = 64."),
(3, "Le fuseau achromatique sert :", "à déplacer les chromosomes vers les pôles", "à fabriquer l'ADN", "à former la paroi", "à digérer les déchets",
 "Ses fibres attachées aux centromères tirent les chromatides."),
]),
dict(
nom="L'évolution de l'équipement chromosomique au cours de la mitose",
fiche="""## Structure du chromosome
• Chromatine = ADN + protéines (histones) autour desquelles l'ADN s'enroule.
• En interphase (G1), chaque chromosome n'a qu'une chromatide.
• Après la réplication, il a deux chromatides sœurs identiques reliées par le centromère.
[[schema:sv2c-chromosome|Chromosome à deux chromatides]]

## L'ADN
• Molécule en double hélice formée de deux brins (bicaténaire).
• Chaque brin est une suite de nucléotides : acide phosphorique + désoxyribose (sucre) + base azotée (A, T, G ou C).
• Complémentarité des bases : A face à T, G face à C. Donc A = T et G = C (règle de Chargaff).
[[schema:sv2c-adn|Complémentarité des deux brins d'ADN]]

## Évolution de la quantité d'ADN
• Cycle cellulaire = interphase (G1, S, G2) + mitose.
• G1 : quantité Q. Phase S : réplication, Q → 2Q. G2 : 2Q.
• Mitose : les chromatides se séparent en anaphase et sont réparties dans deux cellules : chaque cellule fille retrouve Q.
[[schema:sv2c-courbe-adn|Quantité d'ADN au cours du cycle cellulaire]]

## La réplication semi-conservative
• Les deux brins se séparent ; chacun sert de modèle pour fabriquer un brin complémentaire.
• Chaque molécule fille = un brin ancien + un brin nouveau.
• Preuve (Meselson et Stahl) : des bactéries cultivées sur azote lourd (¹⁵N) sont transférées sur azote léger (¹⁴N).
  - 1re génération : 100 % d'ADN hybride.
  - 2e génération : 50 % hybride, 50 % léger.
  - 3e génération : 25 % hybride, 75 % léger.

## Exemple résolu
Un brin d'ADN porte la séquence ATGCCA. Brin complémentaire ?
→ TACGGT (A↔T, G↔C).

## Pièges à éviter
• La réplication a lieu en phase S de l'interphase, PAS pendant la mitose.
• Un chromosome à 2 chromatides reste UN chromosome.
• Si A = 30 %, alors T = 30 % et G = C = 20 % (le total fait 100 %).""",
questions=[
(1, "La réplication de l'ADN a lieu pendant :", "la phase S de l'interphase", "la métaphase", "l'anaphase", "la télophase",
 "S signifie synthèse : la quantité d'ADN double."),
(1, "Un nucléotide est formé :", "d'un acide phosphorique, d'un désoxyribose et d'une base azotée", "de deux bases azotées seulement", "d'acides aminés", "d'un glucose et d'une protéine",
 "Les acides aminés constituent les protéines, pas l'ADN."),
(2, "Le brin complémentaire de la séquence ATGC est :", "TACG", "ATGC", "TAGC", "UACG",
 "A s'associe à T et G à C ; U n'existe pas dans l'ADN."),
(4, "Un ADN contient 30 % d'adénine. Sa teneur en guanine est :", "20 %", "30 %", "40 %", "70 %",
 "A = T = 30 %, soit 60 % ; il reste 40 % pour G + C, donc G = 20 %."),
(2, "Après la phase S, la quantité d'ADN d'une cellule de départ Q devient :", "2Q", "Q/2", "Q", "4Q",
 "La réplication double la quantité d'ADN.", "sv2c-courbe-adn"),
(3, "Le retour de la quantité d'ADN de 2Q à Q correspond :", "à la séparation des chromatides puis au partage en deux cellules", "à la réplication de l'ADN", "à la condensation des chromosomes", "à la phase G1",
 "Chaque cellule fille reçoit une chromatide de chaque chromosome."),
(2, "En métaphase, chaque chromosome est formé de :", "deux chromatides sœurs reliées par le centromère", "une seule chromatide", "quatre chromatides", "deux chromosomes de pères différents",
 "L'ADN a été répliqué pendant l'interphase.", "sv2c-chromosome"),
(2, "Dans l'expérience de Meselson et Stahl, après une génération sur azote léger, l'ADN est :", "100 % hybride", "100 % lourd", "100 % léger", "50 % lourd et 50 % léger",
 "Chaque molécule garde un brin lourd ancien et un brin léger nouveau."),
(3, "Après deux générations sur azote léger, l'ADN est :", "50 % hybride et 50 % léger", "100 % hybride", "25 % hybride et 75 % léger", "100 % léger",
 "Les deux brins lourds se retrouvent dans 2 molécules hybrides sur 4."),
(2, "La réplication est dite semi-conservative car :", "chaque molécule fille contient un brin ancien et un brin nouveau", "la moitié de l'ADN est détruite", "seule une cellule fille reçoit de l'ADN", "un brin sur deux n'est pas copié",
 "Les brins parentaux servent de modèles."),
(1, "Les histones sont :", "des protéines autour desquelles s'enroule l'ADN", "des bases azotées", "des sucres de l'ADN", "des organites du cytoplasme",
 "ADN + histones forment la chromatine."),
(3, "Sur cette courbe, la phase où la quantité d'ADN passe de Q à 2Q est :", "S", "G1", "G2", "la mitose",
 "La réplication se fait en phase S.", "sv2c-courbe-adn"),
]),
dict(
nom="L'absorption de l'eau par la plante verte",
fiche="""## Où la plante absorbe-t-elle l'eau ?
• Expérience : une plante dont les racines plongent dans un tube d'eau recouvert d'huile ; le niveau baisse. L'huile empêche l'évaporation : l'eau a été absorbée par la racine.
• L'absorption se fait au niveau de la zone pilifère, grâce aux poils absorbants.
• Poil absorbant : cellule très allongée de la racine, à paroi mince (membrane squelettique), membrane cytoplasmique, cytoplasme, noyau et grande vacuole concentrée.
• Les poils augmentent énormément la surface de contact avec le sol.
[[schema:sv2c-poil-absorbant|Le poil absorbant]]

## L'osmose
• Osmose : passage de l'eau à travers une membrane semi-perméable, du milieu le moins concentré (hypotonique) vers le milieu le plus concentré (hypertonique).
• Osmomètre : une solution de saccharose fermée par une membrane semi-perméable plongée dans l'eau ; le niveau monte dans le tube.
[[schema:sv2c-osmometre|L'osmomètre]]
• Milieux isotoniques : même concentration, pas de mouvement net d'eau.

## Turgescence et plasmolyse
• Épiderme d'oignon dans de l'eau salée de concentration croissante (5 ‰, 9 ‰, 12 ‰…).
• Milieu hypotonique : l'eau entre, la vacuole gonfle : turgescence.
• Milieu hypertonique : l'eau sort, la vacuole se rétracte, le cytoplasme se décolle de la paroi : plasmolyse.
[[schema:sv2c-plasmolyse|Turgescence et plasmolyse]]

## La pression osmotique
• P = i × C × R × T. C en mol/L ; R = 0,082 L·atm·mol⁻¹·K⁻¹ ; T en kelvins (T = θ + 273) ; i = nombre de particules libérées par molécule (1 pour le glucose ou le saccharose, 2 pour NaCl).
• L'eau va vers le milieu de plus forte pression osmotique.
• Exemple : saccharose 0,2 mol/L à 27 °C : P = 1 × 0,2 × 0,082 × 300 = 4,92 atm.

## Conséquence pour la plante
• La plante absorbe l'eau si la solution du sol est hypotonique par rapport au poil absorbant.
• Un sol trop salé (ou trop d'engrais) devient hypertonique : la plante perd de l'eau et se flétrit.

## Pièges à éviter
• L'eau va vers le milieu le PLUS concentré.
• Toujours convertir θ en kelvins : 27 °C → 300 K.
• NaCl libère 2 ions : i = 2.""",
questions=[
(1, "Chez la plante verte, l'eau est absorbée surtout par :", "les poils absorbants de la racine", "les fleurs", "l'écorce du tronc", "les fruits",
 "Ils se trouvent dans la zone pilifère de la racine.", "sv2c-poil-absorbant"),
(1, "L'osmose est le passage de l'eau :", "du milieu hypotonique vers le milieu hypertonique", "du milieu hypertonique vers le milieu hypotonique", "entre deux milieux isotoniques uniquement", "sans membrane, par simple chute",
 "L'eau va vers le milieu le plus concentré."),
(2, "Une cellule d'oignon placée dans une eau très salée :", "se plasmolyse", "devient turgescente", "éclate", "reste inchangée",
 "Le milieu est hypertonique : l'eau sort de la vacuole.", "sv2c-plasmolyse"),
(2, "Une cellule végétale placée dans l'eau distillée :", "devient turgescente", "se plasmolyse", "perd sa paroi", "se divise aussitôt",
 "L'eau entre ; la paroi empêche l'éclatement."),
(2, "Dans l'osmomètre, le niveau du liquide monte dans le tube car :", "l'eau pure entre dans la solution concentrée", "le sucre sort de l'osmomètre", "l'eau s'évapore", "la membrane se dilate",
 "La solution intérieure est hypertonique.", "sv2c-osmometre"),
(1, "Deux solutions de même concentration sont dites :", "isotoniques", "hypotoniques", "hypertoniques", "plasmolysées",
 "Il n'y a pas de mouvement net d'eau entre elles."),
(3, "Pression osmotique d'une solution de glucose à 0,1 mol/L à 27 °C (R = 0,082) :", "2,46 atm", "0,22 atm", "24,6 atm", "4,92 atm",
 "P = 1 × 0,1 × 0,082 × 300 = 2,46 atm (T = 27 + 273 = 300 K)."),
(4, "Pression osmotique d'une solution de NaCl à 0,1 mol/L à 27 °C (R = 0,082) :", "4,92 atm", "2,46 atm", "9,84 atm", "0,44 atm",
 "NaCl donne 2 ions : P = 2 × 0,1 × 0,082 × 300 = 4,92 atm."),
(3, "Une plante arrosée avec de l'eau trop salée se flétrit car :", "le sol devient hypertonique et la plante perd son eau", "le sel bouche les stomates", "le sel est trop nourrissant", "le sol devient hypotonique",
 "L'eau quitte les poils absorbants vers le sol plus concentré."),
(2, "Dans l'expérience de la racine plongée dans un tube d'eau, la couche d'huile sert à :", "empêcher l'évaporation de l'eau", "nourrir la racine", "colorer l'eau", "accélérer l'absorption",
 "Ainsi, la baisse du niveau est due seulement à l'absorption."),
(3, "Le poil absorbant est efficace pour absorber l'eau car :", "il offre une grande surface de contact et sa vacuole est concentrée", "sa paroi est très épaisse", "il contient beaucoup de chloroplastes", "il est mort et vide",
 "Sa vacuole hypertonique attire l'eau du sol par osmose."),
]),
dict(
nom="L'influence des sels minéraux sur la croissance des plantes vertes",
fiche="""## Mise en évidence
• Cultures de maïs sur sable lavé (ou en hydroponie) arrosées avec différentes solutions.
• Solution nutritive complète (liquide de Knop : nitrate de calcium, nitrate de potassium, sulfate de magnésium, phosphate monopotassique, traces de fer) → croissance normale.
• Eau distillée → croissance très faible.
• Solution privée d'un élément (azote, phosphore, potassium, fer…) → croissance réduite et symptômes de carence.
• Conclusion : la plante a besoin de sels minéraux pour croître.

## Les éléments nécessaires
• Macroéléments (besoins importants) : azote N, phosphore P, potassium K, calcium Ca, magnésium Mg, soufre S.
• Oligoéléments (besoins en traces) : fer Fe, manganèse Mn, zinc Zn, cuivre Cu, bore B, molybdène Mo.
• Carences : azote → plante chétive, feuilles jaunes (chlorose) ; magnésium et fer → chlorose (Mg entre dans la chlorophylle) ; potassium → bords des feuilles jaunis puis desséchés ; phosphore → croissance et racines faibles.

## Influence de la concentration : exemple du potassium
[[schema:sv2c-courbe-potassium|Matière sèche produite selon la concentration en potassium]]
• Carence : en dessous de 1,5 g/L, la croissance augmente avec la concentration.
• Point critique (1,5 g/L) : concentration minimale donnant la croissance maximale.
• Consommation de luxe (1,5 à 2 g/L) : la plante absorbe plus, sans croître davantage.
• Seuil de toxicité (2 g/L) : au-delà, la croissance diminue.
• Zone de tolérance : concentrations supportées sans dommage.

## Interactions entre éléments
• Facteur limitant : l'élément le plus déficitaire limite la croissance, même si les autres sont abondants.
• Antagonisme : un ion diminue l'absorption ou l'action d'un autre.
• Synergie : deux ions ensemble ont un effet plus grand que la somme de leurs effets séparés.

## Application : les engrais
• Engrais NPK, par exemple 15-15-15 : 15 % d'azote, 15 % de P₂O₅, 15 % de K₂O.
• Bien dosés, ils augmentent les rendements (cacao, maïs, riz) ; en excès, ils sont toxiques et polluent les eaux.

## Pièges à éviter
• Oligoélément ne veut pas dire inutile : en petite quantité mais indispensable.
• Ajouter plus d'engrais n'augmente pas toujours le rendement (consommation de luxe, toxicité).""",
questions=[
(1, "Le liquide de Knop est :", "une solution nutritive minérale complète", "un insecticide", "une solution de sucre", "un colorant pour microscope",
 "Il apporte tous les éléments minéraux nécessaires à la plante."),
(1, "Une plante cultivée sur sable lavé avec de l'eau distillée :", "pousse très peu", "pousse mieux qu'avec le Knop", "pousse normalement", "fleurit plus vite",
 "Elle manque de sels minéraux."),
(2, "Lequel de ces éléments est un oligoélément ?", "le fer", "l'azote", "le potassium", "le phosphore",
 "Le fer est nécessaire en très faible quantité."),
(2, "Sur la courbe du potassium, le point critique correspond à :", "1,5 g/L", "0,5 g/L", "2,5 g/L", "1 g/L",
 "C'est la plus faible concentration donnant la croissance maximale.", "sv2c-courbe-potassium"),
(2, "Au-delà de 2 g/L de potassium, la masse de matière sèche diminue. C'est :", "la toxicité", "la carence", "la consommation de luxe", "la synergie",
 "L'excès d'ion devient nuisible.", "sv2c-courbe-potassium"),
(3, "La consommation de luxe désigne :", "une absorption accrue sans augmentation de la croissance", "une forte croissance malgré une carence", "la mort de la plante par excès", "l'absorption d'éléments organiques",
 "Entre 1,5 et 2 g/L, la plante absorbe plus mais ne grandit pas plus."),
(3, "Un sol contient beaucoup d'azote et de potassium mais très peu de phosphore. La croissance est limitée par :", "le phosphore", "l'azote", "le potassium", "aucun élément",
 "L'élément le plus déficitaire est le facteur limitant."),
(2, "On parle d'antagonisme entre deux ions quand :", "l'un diminue l'absorption ou l'action de l'autre", "ils renforcent mutuellement leur effet", "ils sont tous deux absents", "ils forment de l'eau",
 "Le renforcement mutuel s'appelle la synergie."),
(2, "Une carence en magnésium provoque le jaunissement des feuilles car le magnésium :", "entre dans la composition de la chlorophylle", "forme la paroi des cellules", "est un sucre", "est un gaz respiratoire",
 "Sans magnésium, la plante fabrique peu de chlorophylle."),
(4, "Un sac de 50 kg d'engrais NPK 15-15-15 contient en azote (N) :", "7,5 kg", "15 kg", "45 kg", "2,5 kg",
 "15 % de 50 kg = 0,15 × 50 = 7,5 kg."),
(1, "Une carence en azote se manifeste par :", "une croissance réduite et des feuilles jaunes", "des feuilles plus vertes", "une floraison abondante", "une tige très épaisse",
 "L'azote est nécessaire aux protéines et à la chlorophylle."),
]),
dict(
nom="L'absorption des sels minéraux par la plante verte",
fiche="""## Les sels minéraux absorbés
• La plante absorbe des ions dissous dans l'eau du sol : nitrates NO₃⁻, phosphates, K⁺, Ca²⁺, Mg²⁺, sulfates…
• Ils pénètrent par les poils absorbants.

## La membrane plasmique
• Structure en mosaïque fluide : bicouche de phospholipides dans laquelle sont insérées des protéines (canaux, perméases, pompes).
• Elle est semi-perméable et sélective.

## Mise en évidence de la diffusion
• Dialyse : un sac de cellophane rempli de sulfate de cuivre (bleu) est plongé dans l'eau ; l'eau extérieure devient bleue. Les ions diffusent du milieu le plus concentré vers le moins concentré, jusqu'à l'équilibre.
• La cellophane laisse passer l'eau, les ions et les petites molécules, pas les grosses (amidon, protéines).
• Racines d'ail dans du sulfate de cuivre : les cellules se colorent en bleu, les ions y pénètrent.

## Les modes de transport
[[schema:sv2c-transports-membranaires|Les transports à travers la membrane]]
• Transport passif (sans énergie), dans le sens du gradient de concentration :
  - diffusion simple à travers la bicouche ou par des canaux ioniques ;
  - diffusion facilitée par des protéines porteuses spécifiques (perméases).
• Transport actif : contre le gradient de concentration, avec consommation d'énergie (ATP).
  - Exemple : la pompe Na⁺/K⁺-ATPase fait sortir 3 Na⁺ et entrer 2 K⁺ pour 1 ATP.

## Preuves du transport actif
• La cellule accumule certains ions (K⁺) à une concentration très supérieure à celle du milieu.
• L'absorption diminue si l'on bloque la respiration (cyanure, absence de dioxygène, froid) : elle dépend de l'énergie.
• Absorption sélective : la plante prend certains ions plus que d'autres, indépendamment de leur concentration.

## Exemple résolu
Une cellule contient 50 fois plus de K⁺ que le milieu et en absorbe encore ; l'absorption cesse avec du cyanure.
→ Entrée contre le gradient et dépendante de l'énergie : transport actif.

## Pièges à éviter
• Osmose = mouvement de l'EAU ; diffusion = mouvement des SOLUTÉS (ions).
• Diffusion facilitée = avec protéine mais SANS énergie.""",
questions=[
(1, "Par diffusion, les ions se déplacent :", "du milieu le plus concentré vers le moins concentré", "du milieu le moins concentré vers le plus concentré", "toujours vers la racine", "uniquement avec de l'ATP",
 "La diffusion suit le gradient de concentration."),
(1, "Le transport actif se fait :", "contre le gradient de concentration avec consommation d'ATP", "dans le sens du gradient sans énergie", "uniquement pour l'eau", "sans protéine membranaire",
 "Il nécessite de l'énergie fournie par la respiration."),
(2, "La pompe Na⁺/K⁺-ATPase, pour un ATP utilisé :", "fait sortir 3 Na⁺ et entrer 2 K⁺", "fait entrer 3 Na⁺ et sortir 2 K⁺", "fait entrer de l'eau", "fait sortir 2 Na⁺ et entrer 3 K⁺",
 "Elle fonctionne contre les gradients des deux ions."),
(2, "La diffusion facilitée se fait :", "grâce à une protéine porteuse, sans énergie", "avec consommation d'ATP", "contre le gradient", "uniquement pour les grosses protéines",
 "C'est un transport passif."),
(2, "Dans la dialyse, la membrane de cellophane laisse passer :", "l'eau et les ions mais pas les grosses molécules", "uniquement les protéines", "rien du tout", "l'amidon mais pas l'eau",
 "Elle se comporte comme un filtre à molécules."),
(3, "L'absorption d'ions par une racine diminue quand on ajoute du cyanure, poison de la respiration. On en déduit que :", "cette absorption utilise de l'énergie (transport actif)", "les ions entrent par simple diffusion", "le cyanure bouche les poils absorbants", "la racine absorbe le cyanure à la place",
 "Sans respiration, pas d'ATP pour le transport actif."),
(1, "La membrane plasmique est constituée :", "d'une bicouche de phospholipides et de protéines", "de cellulose uniquement", "de chlorophylle", "d'amidon",
 "On parle de modèle en mosaïque fluide."),
(2, "Sur ce schéma, le transport qui consomme de l'ATP est assuré par :", "la pompe", "le canal", "la protéine porteuse", "la diffusion à travers la bicouche",
 "Les autres transports sont passifs.", "sv2c-transports-membranaires"),
(4, "Une cellule de racine contient 50 fois plus de K⁺ que le milieu et continue d'en absorber. Cette entrée se fait :", "par transport actif", "par diffusion simple", "par osmose", "par dialyse",
 "L'ion entre contre son gradient de concentration : cela exige de l'énergie."),
(3, "L'absorption sélective signifie que la plante :", "absorbe certains ions plus que d'autres, indépendamment de leur concentration", "absorbe tous les ions au même rythme", "n'absorbe que l'eau", "rejette tous les ions",
 "Elle choisit ce qu'elle absorbe grâce à ses protéines membranaires."),
(2, "Des racines d'ail plongées dans du sulfate de cuivre se colorent en bleu. Cela montre que :", "les ions cuivre pénètrent dans les cellules", "les cellules fabriquent du bleu", "les racines sont mortes", "l'eau sort des cellules",
 "Les ions colorés entrent dans les cellules de la racine."),
(3, "Les perméases sont :", "des protéines membranaires qui transportent des substances spécifiques", "des sucres de la paroi", "des bases de l'ADN", "des organites de la photosynthèse",
 "Elles assurent la diffusion facilitée."),
]),
dict(
nom="Le devenir des substances absorbées par la plante verte",
fiche="""## La sève brute
• L'eau et les sels minéraux absorbés forment la sève brute.
• Elle circule dans les vaisseaux du xylème (bois), des racines jusqu'aux feuilles.
• La sève élaborée (riche en sucres fabriqués dans les feuilles) circule dans le phloème (liber).

## Le trajet de la sève brute
• Trajet horizontal (dans la racine) : poil absorbant → écorce (parenchyme cortical) → endoderme → cylindre central → vaisseaux du xylème.
• Trajet vertical : vaisseaux de la racine → tige → nervures des feuilles.
[[schema:sv2c-seve-brute|Les deux moteurs de la montée de la sève brute]]

## Les forces qui font monter la sève
• Poussée racinaire : la racine « pousse » la sève vers le haut. Preuves : une tige coupée laisse s'écouler de la sève (exsudation) ; gouttelettes au bord des feuilles le matin (guttation).
• Aspiration foliaire : la transpiration des feuilles « tire » la colonne d'eau. C'est la force principale, surtout chez les grands arbres.
• Le potomètre mesure la vitesse d'absorption de l'eau par un rameau : une bulle d'air avance dans un tube gradué.

## La transpiration et les stomates
• La plante rejette sous forme de vapeur la plus grande partie de l'eau absorbée (environ 90 %).
• Elle se fait surtout par les stomates, plus nombreux sur la face inférieure des feuilles.
• Stomate : deux cellules de garde (stomatiques) en forme de rein, qui délimitent un orifice, l'ostiole.
[[schema:sv2c-stomate|Un stomate ouvert]]
• Cellules de garde turgescentes → ostiole ouvert ; cellules flasques (perte d'eau) → ostiole fermé.
• Facteurs : la lumière favorise l'ouverture ; le manque d'eau provoque la fermeture.
• Température : chez le cotonnier, ouverture de 20 % à 5 °C, 97 % à 25 °C, 100 % à 30 °C, 90 % à 35 °C.

## L'utilisation des substances absorbées
• L'eau : photosynthèse, turgescence des cellules, transport, refroidissement de la feuille.
• Les sels minéraux : fabrication de la matière organique (azote → protéines ; magnésium → chlorophylle ; phosphore → ADN, ATP).

## Pièges à éviter
• Sève brute = xylème ; sève élaborée = phloème.
• La transpiration n'est pas la respiration : c'est une perte d'eau sous forme de vapeur.
• Stomates fermés en cas de sécheresse : la plante économise son eau.""",
questions=[
(1, "La sève brute est composée :", "d'eau et de sels minéraux", "de sucres et d'acides aminés", "de chlorophylle", "d'air et de vapeur d'eau",
 "La sève élaborée, elle, transporte les sucres."),
(1, "La sève brute circule dans :", "les vaisseaux du xylème (bois)", "le phloème (liber)", "les stomates", "les chloroplastes",
 "Le phloème transporte la sève élaborée."),
(2, "Chez un grand arbre, la principale force qui fait monter la sève brute est :", "l'aspiration foliaire due à la transpiration", "la poussée racinaire", "la pesanteur", "la photosynthèse des racines",
 "La transpiration tire la colonne d'eau depuis les feuilles.", "sv2c-seve-brute"),
(2, "L'écoulement de sève au niveau d'une tige coupée près du sol met en évidence :", "la poussée racinaire", "l'aspiration foliaire", "la photosynthèse", "la respiration",
 "Sans feuilles, c'est la racine qui pousse la sève."),
(2, "L'ostiole d'un stomate est ouvert lorsque les cellules de garde sont :", "turgescentes", "plasmolysées", "mortes", "dépourvues de vacuole",
 "Gonflées d'eau, elles se courbent et écartent l'ostiole.", "sv2c-stomate"),
(1, "Chez la plupart des plantes, les stomates sont plus nombreux :", "sur la face inférieure des feuilles", "sur la face supérieure des feuilles", "sur les racines", "sur les fruits",
 "Ils y sont protégés du soleil direct."),
(3, "Chez le cotonnier, les stomates sont ouverts à 20 % à 5 °C, 97 % à 25 °C, 100 % à 30 °C et 90 % à 35 °C. L'ouverture est maximale à :", "30 °C", "35 °C", "25 °C", "5 °C",
 "Au-delà de 30 °C, l'ouverture diminue."),
(2, "En cas de manque d'eau dans le sol, les stomates :", "se ferment pour limiter les pertes d'eau", "s'ouvrent davantage", "disparaissent", "se transforment en poils",
 "Les cellules de garde perdent leur turgescence."),
(3, "Le trajet horizontal de l'eau dans la racine suit l'ordre :", "poil absorbant, écorce, endoderme, xylème", "xylème, endoderme, écorce, poil absorbant", "endoderme, poil absorbant, xylème, écorce", "écorce, xylème, poil absorbant, endoderme",
 "L'eau va de l'extérieur vers le cylindre central."),
(4, "Dans un potomètre dont le tube a une section de 1 mm², la bulle avance de 12 cm en 4 min. Le débit d'eau absorbée est :", "30 mm³/min", "3 mm³/min", "48 mm³/min", "120 mm³/min",
 "12 cm = 120 mm ; volume = 120 × 1 = 120 mm³ en 4 min, soit 30 mm³/min."),
(2, "La guttation correspond :", "à l'émission de gouttelettes d'eau au bord des feuilles", "à la chute des feuilles", "à la fermeture des stomates", "à la formation des fleurs",
 "Elle traduit la poussée racinaire, souvent le matin."),
(3, "Dans la plante, le magnésium absorbé sert surtout à fabriquer :", "la chlorophylle", "la cellulose", "l'amidon", "le glucose",
 "Le magnésium est au centre de la molécule de chlorophylle."),
]),
dict(
nom="Révision de l'année",
fiche="""## Géologie
• Côte d'Ivoire : socle cristallin (≈ 97,5 %) et bassin sédimentaire côtier (≈ 2,5 %). Faille de Sassandra : archéen à l'ouest, birimien à l'est.
• Accidents : faille (cassure + déplacement), pli (anticlinal, synclinal), discordance.
• Altération du granite par l'eau chargée de CO₂ : hydrolyse des feldspaths → kaolinite ; oxydation du fer de la biotite ; le quartz donne le sable.
• Roches sédimentaires : transport, dépôt (granoclassement), diagenèse (compaction, cimentation). Sable → grès ; galets arrondis → poudingue ; éléments anguleux → brèche.
• Métamorphisme : transformation à l'état solide (température, pression). Schistosité (schiste), foliation (gneiss). Calcaire → marbre ; grès → quartzite.
• Devenir : altération en surface ; anatexie en profondeur → migmatite → granite d'anatexie. Cycle des roches.
• Sol : horizons A (humus), B (accumulation), C (roche altérée) ; sable, limon, argile ; complexe argilo-humique ; sols ferrallitiques dominants ; protection contre l'érosion et les feux.

## Écologie et climat
• Écosystème = biotope + biocénose. Relations intraspécifiques (sociétés, communication) et interspécifiques (prédation, parasitisme, symbiose, compétition).
• Producteurs → consommateurs → décomposeurs ; environ 10 % de l'énergie passe d'un niveau au suivant.
• Effet de serre naturel (+15 °C au lieu de –18 °C), renforcé par les émissions humaines (CO₂, CH₄, N₂O). Atténuation et adaptation.

## La cellule
• Organites : noyau, mitochondries, ribosomes, réticulum, Golgi, lysosomes. Végétale : paroi, chloroplastes, vacuole ; animale : centrioles.
• Homme : 2n = 46 (44 + XX ou 44 + XY) ; gamètes n = 23.
• Mitose : prophase, métaphase, anaphase, télophase → deux cellules filles identiques.
• ADN : double hélice, A–T, G–C ; réplication semi-conservative en phase S (Q → 2Q).

## Nutrition minérale de la plante
• Eau absorbée par les poils absorbants, par osmose (vers le milieu hypertonique). P = i × C × R × T.
• Turgescence (milieu hypotonique), plasmolyse (milieu hypertonique).
• Sels minéraux : macroéléments (N, P, K…), oligoéléments (Fe…) ; carence, point critique, consommation de luxe, toxicité ; facteur limitant.
• Absorption des ions : passive (diffusion, sens du gradient) ou active (contre le gradient, ATP).
• Sève brute dans le xylème : poussée racinaire et aspiration foliaire ; transpiration par les stomates.

## Méthode pour réussir
• Lire attentivement les données d'une expérience, identifier ce qui varie, puis conclure.
• Toujours vérifier les unités (°C → K, g/L, mm³).""",
questions=[
(1, "La faille de Sassandra sépare :", "le domaine archéen du domaine birimien", "le socle du bassin sédimentaire", "deux bassins sédimentaires", "la lagune de la mer",
 "Archéen à l'ouest, birimien (protérozoïque) à l'est."),
(2, "L'argile blanche formée par l'altération du granite est :", "la kaolinite", "le quartz", "la biotite", "le marbre",
 "Elle provient de l'hydrolyse des feldspaths."),
(2, "Des éléments anguleux cimentés forment :", "une brèche", "un poudingue", "un grès", "un gneiss",
 "Les éléments arrondis donneraient un poudingue."),
(3, "La transformation d'une argile en schiste puis en gneiss se fait :", "à l'état solide sous l'effet de la température et de la pression", "par fusion complète", "par altération en surface", "par sédimentation",
 "C'est le métamorphisme."),
(2, "Le complexe argilo-humique du sol est formé :", "d'argiles et d'humus liés par des ions Ca²⁺", "de sables et de graviers", "de quartz et de feldspaths", "de nitrates et de phosphates",
 "Chargé négativement, il retient les cations utiles aux plantes."),
(3, "Pour limiter l'érosion d'un champ en pente, on recommande :", "les cultures en courbes de niveau", "les feux de brousse", "le labour dans le sens de la pente", "le maintien du sol nu",
 "Les cultures en travers de la pente freinent le ruissellement."),
(2, "Dans un écosystème, les champignons et bactéries du sol qui recyclent la matière morte sont :", "des décomposeurs", "des producteurs", "des consommateurs primaires", "des prédateurs",
 "Ils libèrent les sels minéraux utilisés par les plantes."),
(2, "Quel gaz à effet de serre est surtout produit par les rizières et l'élevage ?", "le méthane", "le dioxygène", "le diazote", "l'argon",
 "CH₄ est produit par la fermentation en milieu sans oxygène."),
(1, "Une cellule végétale se distingue d'une cellule animale par :", "sa paroi pectocellulosique", "son noyau", "sa membrane plasmique", "ses mitochondries",
 "Elle possède aussi des chloroplastes et une grande vacuole."),
(3, "Une cellule à 2n = 8 chromosomes subit une mitose. Chaque cellule fille possède :", "8 chromosomes", "4 chromosomes", "16 chromosomes", "2 chromosomes",
 "La mitose conserve le nombre de chromosomes."),
(3, "Un ADN contient 22 % de cytosine. Sa teneur en thymine est :", "28 %", "22 %", "44 %", "56 %",
 "C = G = 22 %, soit 44 % ; il reste 56 % pour A + T, donc T = 28 %."),
(3, "Pression osmotique d'une solution de saccharose à 0,3 mol/L à 27 °C (R = 0,082) :", "7,38 atm", "0,66 atm", "14,76 atm", "2,46 atm",
 "P = 1 × 0,3 × 0,082 × 300 = 7,38 atm."),
(4, "La cellule de racine accumule des nitrates bien au-delà de leur concentration dans le sol, et cette accumulation cesse sans dioxygène. Il s'agit :", "d'un transport actif", "d'une diffusion simple", "d'une osmose", "d'une diffusion facilitée",
 "Contre le gradient et dépendant de la respiration (énergie) : transport actif."),
(2, "Les stomates d'une feuille se ferment surtout :", "quand la plante manque d'eau", "quand il y a beaucoup de lumière et d'eau", "quand la sève brute est abondante", "pendant la photosynthèse intense",
 "La fermeture limite la transpiration."),
]),
]
