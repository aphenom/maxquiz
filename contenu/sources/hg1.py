NIVEAU, MATIERE = "1ère A", "Histoire-Géographie"
NIVEAUX = ["1ère A", "1ère C", "1ère D"]

CHAPITRES = [
dict(
nom="L'essor du capitalisme et ses conséquences",
fiche="""## Définition
• Le capitalisme est un système économique et social fondé sur la propriété privée des moyens de production, la libre entreprise, la libre concurrence et la recherche du profit.
• Le capital est l'ensemble des biens (argent, machines, usines) investis pour produire et rapporter un profit.

## Les étapes de son développement
• Capitalisme commercial (ou marchand) : né au Moyen Âge dans les villes marchandes (Venise, Gênes), il se renforce avec les grandes découvertes et le commerce atlantique (XVIe-XVIIIe siècles).
• Capitalisme industriel : à partir du XVIIIe siècle en Angleterre, avec la révolution industrielle.
• Capitalisme financier : au XIXe siècle, les banques et les grandes entreprises dominent l'économie.
• L'économie évolue par cycles : phases d'expansion (vers 1850-1873) et phases de crise ou de dépression (grande dépression de 1873 à 1896).

## Les moyens et les principes
• Les sociétés anonymes réunissent le capital de nombreux actionnaires ; l'action est une part du capital (elle donne un dividende), l'obligation est un prêt rémunéré par un intérêt.
• Les banques collectent l'épargne et prêtent ; la Bourse des valeurs est le marché où s'échangent actions et obligations (risque de spéculation).
• Le libéralisme économique (Adam Smith, 1776) : l'État n'intervient pas dans l'économie, il se limite à un rôle d'arbitre (« laisser faire, laisser passer »).

## Les conséquences
• Sociales : la société se divise entre une bourgeoisie riche (propriétaire du capital), des classes moyennes et un prolétariat ouvrier pauvre (bas salaires, longues journées, travail des enfants, logements insalubres).
• Les ouvriers s'organisent : légalisation des syndicats (Royaume-Uni 1824-1825, France 1884) et du droit de grève (France 1864). Peu à peu : réduction de la durée du travail, repos hebdomadaire, limitation du travail des enfants.
• Politiques : naissance du socialisme. Karl Marx (Manifeste du parti communiste, 1848 ; Le Capital, 1867) dénonce « l'exploitation de l'homme par l'homme » et prône la lutte des classes.
• Création de partis ouvriers : Allemagne (1875), Russie (1898), France (SFIO, 1905), Royaume-Uni (Labour Party, 1906).

## Méthode : expliquer un document
• Identifier la nature, l'auteur, la date ; dégager l'idée générale ; relever les informations ; les expliquer avec ses connaissances.

## Pièges à éviter
• Ne confonds pas action (part du capital) et obligation (prêt).
• Le libéralisme n'est pas le socialisme : le premier refuse l'intervention de l'État, le second veut une société plus égalitaire.""",
questions=[
(1, "Le capitalisme repose principalement sur :", "la propriété privée des moyens de production et la recherche du profit", "la propriété collective des usines et des terres", "le troc entre producteurs sans monnaie", "la planification de toute l'économie par l'État",
 "Propriété privée, libre entreprise, libre concurrence et profit sont les bases du capitalisme."),
(1, "Dans quelles villes est né le capitalisme commercial au Moyen Âge ?", "Venise et Gênes", "Londres et Manchester", "Berlin et Vienne", "Tombouctou et Djenné",
 "Les cités marchandes italiennes comme Venise et Gênes pratiquaient déjà le grand commerce et la banque."),
(2, "Une action est :", "une part du capital d'une société, qui donne droit à un dividende", "un prêt accordé à une société contre un intérêt fixe", "un impôt payé par les entreprises à l'État", "le salaire versé à un ouvrier qualifié",
 "L'actionnaire est copropriétaire de l'entreprise ; l'obligation, elle, est un prêt."),
(2, "Le lieu où s'échangent les actions et les obligations s'appelle :", "la Bourse des valeurs", "la Chambre de commerce", "le comptoir colonial", "la manufacture royale",
 "La Bourse est le marché des valeurs mobilières ; on y pratique parfois la spéculation."),
(2, "Selon le libéralisme économique, le rôle de l'État est :", "de ne pas intervenir dans l'économie et de servir d'arbitre", "de fixer tous les prix et tous les salaires", "de posséder toutes les grandes entreprises", "d'interdire la concurrence entre les entreprises",
 "Le libéralisme (Adam Smith) repose sur le « laisser faire » : l'État se limite à faire respecter les règles."),
(1, "Quelle classe sociale est propriétaire du capital au XIXe siècle ?", "la bourgeoisie", "le prolétariat", "la paysannerie", "le clergé",
 "La bourgeoisie possède les usines, les banques et les capitaux ; le prolétariat ne possède que sa force de travail."),
(2, "Quel penseur a dénoncé « l'exploitation de l'homme par l'homme » et prôné la lutte des classes ?", "Karl Marx", "Adam Smith", "Otto von Bismarck", "James Watt",
 "Marx (Manifeste du parti communiste, 1848 ; Le Capital, 1867) critique le capitalisme."),
(3, "En France, les syndicats ont été légalisés en :", "1884", "1789", "1848", "1936",
 "La loi Waldeck-Rousseau de 1884 autorise les syndicats en France ; le droit de grève date de 1864."),
(3, "Quelle période correspond à la « grande dépression » du XIXe siècle ?", "1873-1896", "1850-1873", "1929-1939", "1789-1815",
 "Après la phase d'expansion des années 1850-1873, une longue crise frappe l'économie de 1873 à 1896."),
(3, "Le Labour Party, parti travailliste, est un parti ouvrier fondé :", "au Royaume-Uni", "en Allemagne", "en France", "en Russie",
 "Le Labour Party britannique prend ce nom en 1906 ; la SFIO est française (1905)."),
(4, "Parmi ces mesures, laquelle est une conquête sociale obtenue par les ouvriers au XIXe siècle ?", "la limitation du travail des enfants", "la suppression de la propriété privée", "la nationalisation de toutes les usines", "l'interdiction des syndicats",
 "Sous la pression des ouvriers, les États limitent le travail des enfants et la durée de la journée de travail."),
(4, "Pourquoi le capitalisme industriel a-t-il fait naître le socialisme ?", "parce que la misère ouvrière a suscité une critique des inégalités", "parce que les bourgeois voulaient partager leurs profits", "parce que les États interdisaient les banques", "parce que l'industrie avait disparu en Europe",
 "Les dures conditions de vie du prolétariat ont poussé des penseurs à réclamer une société plus juste."),
]),

dict(
nom="Les révolutions industrielles en Europe",
fiche="""## Définition
• Une révolution industrielle est un bouleversement des techniques et de l'organisation de la production qui fait passer d'une économie agricole et artisanale à une économie industrielle.
• Elle naît en Angleterre au XVIIIe siècle, puis gagne l'Europe occidentale et les États-Unis au XIXe siècle.

## Les conditions favorables
• Croissance démographique : main-d'œuvre abondante et consommateurs plus nombreux.
• Révolution agricole : rendements plus élevés, libération de bras pour l'industrie.
• Capitaux accumulés grâce au commerce colonial et à la traite atlantique.
• Ressources en charbon et en fer ; inventions et progrès scientifiques ; marchés élargis.
[[schema:hg1-rev-industrielles|Les deux révolutions industrielles]]
## La première révolution industrielle (fin XVIIIe – milieu XIXe siècle)
• Pays moteur : l'Angleterre. Énergie : le charbon et la machine à vapeur (Denis Papin, vers 1690 ; perfectionnée par James Watt, à partir de 1769).
• Industries motrices : le textile (coton) et la sidérurgie ; essor du chemin de fer et des bateaux à vapeur.

## La deuxième révolution industrielle (fin XIXe – début XXe siècle)
• Pays moteurs : l'Allemagne et les États-Unis.
• Nouvelles énergies : l'électricité et le pétrole ; moteur à explosion (Daimler, années 1880).
• Nouvelles industries : acier (convertisseur Bessemer, 1856), chimie, automobile, téléphone (Bell, 1876), lampe électrique (Edison, 1879).
• Nouvelle organisation : travail à la chaîne et taylorisme (organisation scientifique du travail), production en série, publicité.
• Concentration des entreprises : horizontale (entreprises d'une même activité) ou verticale (entreprises des étapes successives d'un même produit) ; cartels et trusts.

## Les conséquences
• Positives : production abondante, progrès des transports, urbanisation, domination économique de l'Europe sur le monde.
• Négatives : déclin de l'artisanat, exode rural, misère ouvrière, crises de surproduction, chômage, pollution.

## Pièges à éviter
• Watt n'a pas « inventé » la vapeur : il a perfectionné la machine à vapeur.
• L'électricité et le pétrole appartiennent à la 2e révolution, pas à la 1re.""",
questions=[
(1, "Dans quel pays est née la première révolution industrielle ?", "l'Angleterre", "l'Allemagne", "les États-Unis", "la France",
 "L'Angleterre réunissait charbon, capitaux, main-d'œuvre et marchés dès le XVIIIe siècle."),
(1, "Quelle est la principale source d'énergie de la première révolution industrielle ?", "le charbon", "le pétrole", "l'électricité", "le gaz naturel",
 "Le charbon alimente la machine à vapeur, symbole de la 1re révolution industrielle.", "hg1-rev-industrielles"),
(2, "Qui a perfectionné la machine à vapeur à partir de 1769 ?", "James Watt", "Thomas Edison", "Gottlieb Daimler", "Louis Pasteur",
 "James Watt a rendu la machine à vapeur efficace pour l'industrie."),
(2, "Quelles industries sont motrices lors de la première révolution industrielle ?", "le textile et la sidérurgie", "l'automobile et la chimie", "l'aéronautique et l'électronique", "l'informatique et les télécommunications",
 "Le coton et le fer sont au cœur de la 1re révolution industrielle."),
(2, "Quels pays deviennent les moteurs de la deuxième révolution industrielle ?", "l'Allemagne et les États-Unis", "l'Espagne et le Portugal", "l'Italie et la Grèce", "la Russie et l'Autriche-Hongrie",
 "À la fin du XIXe siècle, l'Allemagne et les États-Unis dépassent l'Angleterre dans les nouvelles industries.", "hg1-rev-industrielles"),
(2, "Quelles énergies nouvelles caractérisent la deuxième révolution industrielle ?", "l'électricité et le pétrole", "le charbon et le bois", "l'énergie solaire et éolienne", "la force humaine et animale",
 "L'électricité et le pétrole (moteur à explosion) transforment l'industrie à la fin du XIXe siècle."),
(3, "Le taylorisme est :", "une organisation scientifique du travail qui découpe la production en tâches simples", "une machine à tisser le coton inventée en Angleterre", "un impôt sur les bénéfices industriels", "une théorie favorable au travail artisanal",
 "Taylor décompose le travail en gestes simples et chronométrés pour augmenter la productivité."),
(3, "Le regroupement de plusieurs entreprises exerçant la même activité est une concentration :", "horizontale", "verticale", "coloniale", "artisanale",
 "Concentration horizontale : même activité ; verticale : étapes successives de fabrication d'un produit."),
(3, "Lequel de ces facteurs a favorisé la révolution industrielle en Europe ?", "les capitaux accumulés grâce au commerce colonial", "la baisse de la population européenne", "la disparition des ressources en charbon", "la fermeture des marchés extérieurs",
 "Les profits du commerce colonial et de la traite ont fourni des capitaux à investir dans l'industrie."),
(3, "Quelle invention est associée à Graham Bell en 1876 ?", "le téléphone", "la lampe électrique", "le moteur à explosion", "le convertisseur à acier",
 "Bell met au point le téléphone en 1876 ; Edison, la lampe électrique en 1879."),
(4, "Laquelle de ces conséquences de l'industrialisation est négative ?", "le déclin de l'artisanat et la misère ouvrière", "l'abondance de la production", "le progrès des moyens de transport", "le développement des villes",
 "L'industrie ruine de nombreux artisans et impose des conditions de vie difficiles aux ouvriers."),
(4, "Pourquoi l'exode rural accompagne-t-il la révolution industrielle ?", "parce que les usines attirent en ville une main-d'œuvre venue des campagnes", "parce que l'industrie s'installe d'abord dans les villages", "parce que les villes interdisent l'agriculture", "parce que les paysans deviennent tous propriétaires d'usines",
 "Les paysans libérés par les progrès agricoles partent travailler dans les usines urbaines."),
]),

dict(
nom="L'impérialisme européen et la conférence de Berlin",
fiche="""## Définition
• L'impérialisme est la politique d'un État qui cherche à étendre sa domination (politique, économique, culturelle) sur d'autres territoires. Au XIXe siècle, il prend surtout la forme de la colonisation.

## Les causes avouées (officielles)
• La « mission civilisatrice » : prétendre apporter la civilisation, l'instruction et la médecine.
• La mission religieuse : évangélisation par les missionnaires.
• La curiosité scientifique et l'esprit d'aventure (explorateurs).
• La pression démographique : installer le surplus de population européenne.

## Les causes profondes (réelles)
• Économiques : trouver des matières premières, des débouchés pour les produits industriels et placer des capitaux (conséquence de la révolution industrielle).
• Politiques et stratégiques : prestige national, bases navales, rivalités entre puissances (France humiliée après la défaite de 1871).

## La conférence de Berlin (15 novembre 1884 – 26 février 1885)
• Convoquée par le chancelier allemand Bismarck, elle réunit 14 États (puissances européennes, États-Unis, Empire ottoman). Aucun Africain n'y est invité.
• Origine : les rivalités autour du bassin du Congo entre Léopold II, roi des Belges (explorateur Stanley), la France (Savorgnan de Brazza) et le Portugal.
• Principales décisions de l'Acte général :
  – liberté de commerce dans le bassin du Congo et liberté de navigation sur le Congo et le Niger ;
  – lutte contre la traite des esclaves ;
  – toute nouvelle occupation des côtes doit être effective et notifiée aux autres puissances.
• L'État indépendant du Congo est reconnu comme propriété personnelle de Léopold II (il devient colonie belge en 1908).

## Les conséquences
• La règle de l'occupation effective déclenche une « course au clocher » : les Européens se hâtent d'occuper l'intérieur.
• Vers 1914, presque toute l'Afrique est partagée ; seuls l'Éthiopie et le Liberia restent indépendants.
• Les frontières sont tracées sans tenir compte des peuples africains.

## Pièges à éviter
• La conférence de Berlin n'a pas « partagé l'Afrique carte en main » : elle a fixé les règles du partage.
• Distingue causes avouées (prétextes) et causes profondes (intérêts réels).""",
questions=[
(1, "Qui a convoqué la conférence de Berlin ?", "le chancelier allemand Bismarck", "le roi des Belges Léopold II", "l'explorateur Stanley", "le gouverneur Binger",
 "Bismarck réunit les puissances à Berlin pour régler pacifiquement les rivalités coloniales."),
(1, "La conférence de Berlin s'est tenue de :", "novembre 1884 à février 1885", "janvier 1914 à juin 1919", "mars 1893 à mars 1895", "septembre 1939 à mai 1945",
 "Elle s'ouvre le 15 novembre 1884 et l'Acte général est signé le 26 février 1885."),
(2, "Quel territoire était au cœur des rivalités à l'origine de la conférence de Berlin ?", "le bassin du Congo", "le delta du Nil", "la région des Grands Lacs américains", "la péninsule des Balkans",
 "Léopold II, la France et le Portugal se disputaient le bassin du Congo."),
(2, "Laquelle de ces causes de l'impérialisme est une cause profonde ?", "la recherche de matières premières et de débouchés", "la mission civilisatrice", "l'évangélisation des peuples", "la curiosité scientifique",
 "Les besoins de l'industrie européenne (matières premières, marchés, capitaux) sont les vraies motivations."),
(2, "La « mission civilisatrice » invoquée par les Européens est :", "une cause avouée servant à justifier la colonisation", "une cause économique de la colonisation", "une décision de la conférence de Berlin", "une forme de résistance africaine",
 "C'est un prétexte officiel ; les motivations réelles étaient surtout économiques et politiques."),
(3, "Selon l'Acte général de Berlin, pour qu'une occupation des côtes soit reconnue, elle doit être :", "effective et notifiée aux autres puissances", "approuvée par les rois africains", "achetée aux puissances voisines", "décidée par vote des populations",
 "Le principe d'occupation effective pousse les Européens à occuper réellement les territoires."),
(3, "Combien d'États africains ont participé à la conférence de Berlin ?", "aucun", "deux", "cinq", "quatorze",
 "Les Africains n'ont pas été invités : leur continent a été réglementé sans eux."),
(2, "Sur quels fleuves la conférence de Berlin a-t-elle proclamé la liberté de navigation ?", "le Congo et le Niger", "le Nil et le Zambèze", "le Sénégal et la Gambie", "la Comoé et le Bandama",
 "L'Acte général garantit la liberté de navigation sur le Congo et le Niger."),
(3, "Quels pays africains restent indépendants vers 1914 ?", "l'Éthiopie et le Liberia", "le Sénégal et le Mali", "l'Égypte et le Maroc", "le Ghana et le Nigeria",
 "L'Éthiopie (victoire d'Adoua, 1896) et le Liberia échappent à la colonisation."),
(3, "L'État indépendant du Congo est reconnu en 1885 comme :", "la propriété personnelle du roi Léopold II", "une colonie de la France", "une colonie du Portugal", "un État gouverné par des Africains",
 "Le Congo appartient à Léopold II à titre personnel jusqu'en 1908, date où il devient colonie belge."),
(4, "Quelle est la principale conséquence de la conférence de Berlin ?", "elle accélère la course à l'occupation et au partage de l'Afrique", "elle met fin à toute colonisation en Afrique", "elle rend leur indépendance aux royaumes africains", "elle provoque immédiatement la Première Guerre mondiale",
 "La règle de l'occupation effective pousse chaque puissance à s'emparer au plus vite de l'intérieur du continent."),
(4, "Quel lien existe entre la révolution industrielle et l'impérialisme ?", "l'industrie européenne avait besoin de matières premières et de marchés extérieurs", "la révolution industrielle a commencé en Afrique", "l'impérialisme a provoqué la révolution industrielle anglaise", "l'industrie européenne refusait les produits tropicaux",
 "L'industrialisation a créé des besoins en matières premières, en débouchés et en placements de capitaux."),
]),

dict(
nom="Administrations coloniales et résistances africaines",
fiche="""## Deux systèmes d'administration coloniale
• Britannique : l'administration indirecte (« indirect rule »), théorisée par Lord Lugard au Nigeria. Les chefs traditionnels sont maintenus : ils rendent la justice et perçoivent l'impôt sous le contrôle des Britanniques. Raison : économie de personnel et d'argent.
• Française : l'administration directe, très centralisée, avec une volonté d'assimilation. Les chefs africains deviennent de simples auxiliaires.
[[schema:hg1-admin-coloniale|La hiérarchie de l'administration coloniale française]]
• Hiérarchie française : ministre des Colonies (Paris) → gouverneur général de l'AOF (créée en 1895 ; capitale Dakar à partir de 1902) → lieutenant-gouverneur de chaque colonie → commandant de cercle → chef de subdivision → chef de canton → chef de village.
• Le code de l'indigénat permet aux administrateurs de punir les « indigènes » sans jugement.

## Les causes des résistances
• Politiques : perte de l'indépendance et du pouvoir des chefs, confiscation des armes.
• Économiques : impôt de capitation, travail forcé, réquisitions, confiscation des terres.
• Sociales et culturelles : refus de la domination étrangère et de la remise en cause des croyances.

## Les formes de résistance
• Résistances organisées : menées par des États structurés avec une armée (Samory Touré). Souvent brèves face à la puissance de feu européenne.
• Résistances spontanées : peuples sans État centralisé (Baoulé, Gouro, Dan, Bété, Lobi…) ; guérilla, embuscades, « terre brûlée ». Plus longues (les Lobi résistent jusque vers 1920).
• Résistances passives : fuite en brousse, émigration vers les colonies voisines (Gold Coast), refus de payer l'impôt ou de cultiver les cultures imposées.

## Les causes des échecs
• Supériorité de l'armement européen (fusils à répétition, canons) et recours aux tirailleurs africains.
• Divisions et rivalités entre peuples et chefs africains ; manque d'armes modernes.

## Le bilan
• Perte de l'indépendance, désarmement, lourdes amendes de guerre, chefs tués ou déportés, villages détruits, nombreuses pertes humaines.
• Mais ces résistances restent un symbole de dignité et inspireront plus tard les nationalistes.

## Pièges à éviter
• « Indirect rule » = britannique ; administration directe = française.
• L'émigration pour fuir l'impôt est une résistance passive, pas organisée.""",
questions=[
(1, "L'administration indirecte (« indirect rule ») était pratiquée par :", "les Britanniques", "les Français", "les Belges", "les Allemands",
 "Les Britanniques gouvernaient par l'intermédiaire des chefs traditionnels."),
(2, "Qui a théorisé l'« indirect rule » au Nigeria ?", "Lord Lugard", "Louis-Gustave Binger", "Gabriel Angoulvant", "Pierre Savorgnan de Brazza",
 "Frederick Lugard en a fait le principe de l'administration britannique."),
(2, "Dans l'administration française de l'AOF, qui se trouve directement sous l'autorité du gouverneur général ?", "le lieutenant-gouverneur d'une colonie", "le chef de canton", "le commandant de cercle", "le chef de village",
 "Gouverneur général → lieutenant-gouverneur → commandant de cercle → chef de subdivision → chef de canton → chef de village.", "hg1-admin-coloniale"),
(2, "Quelle ville devient la capitale de l'AOF à partir de 1902 ?", "Dakar", "Abidjan", "Bamako", "Conakry",
 "L'AOF, créée en 1895, a pour capitale Dakar à partir de 1902."),
(1, "Dans le système français, les chefs africains sont :", "de simples auxiliaires de l'administration coloniale", "les vrais dirigeants des colonies", "élus par l'Assemblée nationale française", "totalement exclus de l'administration",
 "Les chefs de canton et de village exécutent les ordres des administrateurs européens.", "hg1-admin-coloniale"),
(2, "Fuir vers la Gold Coast pour échapper à l'impôt est une résistance :", "passive", "organisée", "armée", "diplomatique",
 "L'émigration et le refus discret d'obéir sont des formes de résistance passive."),
(2, "La résistance de Samory Touré est un exemple de résistance :", "organisée", "passive", "spontanée", "religieuse sans combat",
 "Samory disposait d'un État et d'une armée structurée : c'est une résistance organisée."),
(3, "Pourquoi les résistances spontanées ont-elles souvent duré plus longtemps que les résistances organisées ?", "parce que la guérilla de peuples sans État centralisé était difficile à briser d'un coup", "parce qu'elles disposaient de canons modernes", "parce qu'elles étaient soutenues par les Britanniques", "parce que les Français refusaient de les combattre",
 "Sans capitale ni armée à vaincre, ces peuples menaient une guérilla dispersée et tenace."),
(2, "Laquelle de ces causes de résistance est économique ?", "l'impôt de capitation et le travail forcé", "la perte du pouvoir des chefs", "la confiscation des armes", "la remise en cause des croyances",
 "Impôts, travail forcé et confiscation des terres sont des causes économiques."),
(3, "Quelle est la principale raison militaire de l'échec des résistances africaines ?", "la supériorité de l'armement européen", "l'absence totale de courage des combattants", "le refus des Africains de se battre", "le manque de chefs militaires africains",
 "Fusils à répétition et canons donnaient un avantage décisif aux troupes coloniales."),
(3, "Le code de l'indigénat permettait :", "de punir les colonisés sans jugement", "d'élire les chefs de village", "de supprimer l'impôt de capitation", "d'accorder la citoyenneté à tous les Africains",
 "Ce régime d'exception donnait aux administrateurs le pouvoir de sanctionner sans procès."),
(4, "Pourquoi les Britanniques ont-ils préféré l'« indirect rule » ?", "pour administrer à moindre coût en s'appuyant sur les chefs locaux", "pour préparer rapidement l'indépendance des colonies", "parce que la loi anglaise interdisait les colonies", "pour assimiler les Africains à la culture anglaise",
 "Utiliser les structures existantes permettait d'économiser du personnel et de l'argent."),
]),

dict(
nom="La conquête et l'exploitation coloniale de la Côte d'Ivoire",
fiche="""## Repères
• Explorations : Marcel Treich-Laplène (à partir de 1887) et Louis-Gustave Binger signent des traités de protectorat avec des chefs.
• 10 mars 1893 : la Côte d'Ivoire devient une colonie française ; Binger en est le premier gouverneur ; capitale Grand-Bassam (puis Bingerville en 1900, Abidjan en 1934).
[[schema:hg1-conquete-ci|Les étapes de la conquête]]
## Les étapes de la conquête
• Pénétration pacifique (1893-1908) : traités, postes et comptoirs, négociations avec les chefs. Mais de nombreux peuples refusent l'autorité française ; cette politique est jugée trop lente.
• « Manière forte » (1908-1920) : le gouverneur Gabriel Angoulvant impose la « pacification » par les armes : colonnes militaires, destruction des villages rebelles, désarmement, exécution ou déportation des chefs, regroupement des villages, lourdes amendes de guerre.

## Les résistances ivoiriennes
• Samory Touré combat les Français dans le nord et l'est ; il détruit Kong (1897) puis est capturé en 1898 et déporté au Gabon.
• Résistances des Baoulé, des Gouro, des Dan, des Bété, des Abbey (révolte de 1910 contre le chemin de fer), des Lobi (jusque vers 1920)…
• Résistance passive : fuite vers la forêt ou émigration vers la Gold Coast.

## Les mécanismes de l'exploitation
• L'impôt de capitation (par tête), payé en argent : il oblige les paysans à produire pour l'exportation ou à travailler pour les colons.
• Le travail forcé (routes, chemin de fer, plantations) et les corvées ; les cultures obligatoires.
• L'expropriation des terres au profit des colons et des compagnies.
• Les infrastructures servent à évacuer les produits : wharfs, chemin de fer Abidjan-Niger (commencé en 1904), routes, puis port d'Abidjan (1951).

## L'économie de traite
• La colonie produit des matières premières agricoles pour la métropole (café introduit à Elima en 1881, cacao, bois, huile de palme, caoutchouc) et achète des produits manufacturés.
• Le commerce est contrôlé par de grandes maisons européennes (CFAO, SCOA…). L'industrie locale est quasi inexistante.
• Le travail forcé n'est aboli qu'en 1946 (loi Houphouët-Boigny).

## Pièges à éviter
• La pénétration pacifique précède la manière forte, pas l'inverse.
• L'économie de traite ne désigne pas la traite des esclaves : c'est l'échange de produits bruts contre des produits manufacturés.""",
questions=[
(1, "À quelle date la Côte d'Ivoire devient-elle une colonie française ?", "le 10 mars 1893", "le 7 août 1960", "le 26 février 1885", "le 11 avril 1946",
 "Le décret du 10 mars 1893 fait de la Côte d'Ivoire une colonie autonome.", "hg1-conquete-ci"),
(1, "Qui est le premier gouverneur de la colonie de Côte d'Ivoire ?", "Louis-Gustave Binger", "Gabriel Angoulvant", "Félix Houphouët-Boigny", "Lord Lugard",
 "L'explorateur Binger devient gouverneur en 1893 ; Bingerville porte son nom."),
(2, "Quel gouverneur est associé à la politique de la « manière forte » à partir de 1908 ?", "Gabriel Angoulvant", "Louis-Gustave Binger", "Marcel Treich-Laplène", "François-Joseph Clozel",
 "Angoulvant mène une « pacification » militaire brutale de 1908 aux années 1910.", "hg1-conquete-ci"),
(2, "Quelle période correspond à la « pénétration pacifique » en Côte d'Ivoire ?", "1893-1908", "1908-1920", "1946-1960", "1884-1885",
 "De 1893 à 1908, la France privilégie les traités et les négociations, avant la manière forte.", "hg1-conquete-ci"),
(2, "Lequel de ces moyens appartient à la « manière forte » ?", "la destruction des villages rebelles et les amendes de guerre", "la signature de traités d'amitié", "l'élection des chefs par les villageois", "la suppression de l'impôt de capitation",
 "Angoulvant combine opérations militaires, désarmement, regroupement des villages et amendes."),
(2, "Où Samory Touré a-t-il été déporté après sa capture en 1898 ?", "au Gabon", "en Martinique", "à Madagascar", "en Algérie",
 "Capturé en 1898, Samory est déporté au Gabon, où il meurt en 1900."),
(2, "L'impôt de capitation est :", "un impôt payé par tête d'habitant", "une taxe sur les importations de tissus", "un impôt sur les bénéfices des sociétés", "une amende infligée aux seuls chefs",
 "Payé en argent par chaque adulte, il oblige les paysans à vendre leurs récoltes ou leur travail."),
(3, "Quel est le principal but des voies de communication construites à l'époque coloniale ?", "évacuer les produits de la colonie vers la métropole", "relier les villages entre eux pour les échanges locaux", "faciliter le tourisme européen", "permettre aux Ivoiriens d'émigrer",
 "Routes, wharfs, chemin de fer et port servent à exporter matières premières et produits agricoles."),
(3, "Dans quelle localité le café a-t-il été introduit en Côte d'Ivoire en 1881 ?", "Elima", "Korhogo", "Odienné", "Man",
 "Arthur Verdier crée une plantation de café à Elima, près d'Aboisso, en 1881."),
(3, "L'économie de traite consiste à :", "exporter des produits bruts et importer des produits manufacturés", "vendre des esclaves aux Amériques", "industrialiser la colonie pour la rendre autonome", "interdire tout commerce avec la métropole",
 "La colonie fournit café, cacao, bois… et achète des produits industriels européens."),
(3, "En quelle année le travail forcé est-il aboli dans les colonies françaises ?", "1946", "1893", "1920", "1960",
 "La loi du 11 avril 1946, dite loi Houphouët-Boigny, abolit le travail forcé."),
(4, "Pourquoi la France abandonne-t-elle la « pénétration pacifique » en 1908 ?", "parce que de nombreux peuples refusaient l'autorité coloniale", "parce que tous les traités avaient été respectés", "parce que la Côte d'Ivoire était devenue indépendante", "parce que la conférence de Berlin l'interdisait",
 "Face aux refus et aux révoltes, l'administration juge les négociations trop lentes et choisit la force."),
]),

dict(
nom="La Première Guerre mondiale : causes et conséquences",
fiche="""## Les causes profondes
• Les rivalités politiques : la France veut récupérer l'Alsace-Lorraine perdue en 1871 (esprit de revanche) ; tensions dans les Balkans entre l'Autriche-Hongrie et la Russie (alliée de la Serbie).
• Les rivalités coloniales : crises marocaines entre la France et l'Allemagne (1905, 1911).
• Les rivalités économiques : concurrence entre l'industrie allemande et l'industrie britannique.
• La course aux armements et le service militaire obligatoire.
• Les nationalismes exacerbés.
• Deux systèmes d'alliances qui transforment un conflit local en guerre générale.
[[schema:hg1-alliances-1914|Les blocs d'alliances]]
## Le déclenchement
• 28 juin 1914 : l'archiduc François-Ferdinand, héritier d'Autriche-Hongrie, est assassiné à Sarajevo par Gavrilo Princip, nationaliste serbe de Bosnie.
• Engrenage des alliances : l'Autriche-Hongrie déclare la guerre à la Serbie (28 juillet) ; la Russie mobilise ; l'Allemagne déclare la guerre à la Russie (1er août) puis à la France (3 août) ; elle envahit la Belgique neutre, ce qui entraîne l'entrée en guerre du Royaume-Uni (4 août).
• Les États-Unis entrent en guerre en avril 1917 aux côtés de l'Entente.
• Les colonies participent : plus de 150 000 Africains de l'AOF, dont des Ivoiriens, combattent comme tirailleurs.

## La fin de la guerre
• Armistice signé à Rethondes le 11 novembre 1918.
• Traité de Versailles (28 juin 1919) imposé à l'Allemagne :
  – armée limitée à 100 000 hommes, Rhénanie démilitarisée ;
  – l'Alsace-Lorraine revient à la France ; l'Allemagne perd ses colonies (Togo et Cameroun sont partagés entre France et Royaume-Uni) ;
  – l'Allemagne est déclarée responsable de la guerre et doit payer des réparations (fixées à 132 milliards de marks-or en 1921).
• Création de la Société des Nations (SDN), siège à Genève, pour garantir la paix. Les États-Unis n'y adhèrent pas.

## Les conséquences
• Humaines : environ 9 millions de soldats tués, plus de 20 millions de blessés, « gueules cassées », déficit des naissances.
• Économiques : destructions, endettement de l'Europe, essor des États-Unis et du Japon.
• Politiques : disparition des empires (austro-hongrois, ottoman, russe, allemand), création de nouveaux États ; humiliation de l'Allemagne.

## Pièges à éviter
• L'assassinat de Sarajevo est le prétexte (cause immédiate), pas la cause profonde.
• L'armistice (1918) n'est pas le traité de paix (Versailles, 1919).""",
questions=[
(1, "Quel événement déclenche la Première Guerre mondiale ?", "l'assassinat de l'archiduc François-Ferdinand à Sarajevo", "l'invasion de la Pologne par l'Allemagne", "le krach boursier de Wall Street", "la signature du traité de Versailles",
 "Le 28 juin 1914, l'assassinat de l'héritier austro-hongrois met en marche l'engrenage des alliances."),
(1, "En quelle année commence la Première Guerre mondiale ?", "1914", "1918", "1905", "1939",
 "La guerre éclate à l'été 1914 et s'achève par l'armistice de 1918."),
(2, "Quels pays forment la Triple Entente ?", "la France, le Royaume-Uni et la Russie", "l'Allemagne, l'Autriche-Hongrie et l'Italie", "la France, l'Allemagne et la Russie", "le Royaume-Uni, les États-Unis et le Japon",
 "La Triple Entente regroupe la France, la Russie et le Royaume-Uni.", "hg1-alliances-1914"),
(2, "Quelle région la France veut-elle récupérer depuis 1871 ?", "l'Alsace-Lorraine", "la Rhénanie", "la Bosnie", "le Maroc",
 "Perdue après la défaite de 1871, l'Alsace-Lorraine nourrit l'esprit de revanche français."),
(2, "Quelle violation pousse le Royaume-Uni à entrer en guerre le 4 août 1914 ?", "l'invasion de la Belgique neutre par l'Allemagne", "l'attaque de Pearl Harbor", "l'annexion de l'Autriche", "l'invasion de la Serbie par la Russie",
 "Le Royaume-Uni garantissait la neutralité belge, violée par l'armée allemande."),
(2, "Où et quand l'armistice qui met fin aux combats est-il signé ?", "à Rethondes, le 11 novembre 1918", "à Versailles, le 28 juin 1919", "à Sarajevo, le 28 juin 1914", "à Genève, le 10 janvier 1920",
 "L'armistice est signé dans la clairière de Rethondes le 11 novembre 1918."),
(3, "Laquelle de ces clauses figure dans le traité de Versailles ?", "l'armée allemande est limitée à 100 000 hommes", "l'Allemagne reçoit l'Alsace-Lorraine", "la France doit payer des réparations à l'Allemagne", "l'Allemagne garde toutes ses colonies",
 "Le traité désarme l'Allemagne, lui retire ses colonies et l'Alsace-Lorraine, et lui impose des réparations."),
(3, "En quelle année les États-Unis entrent-ils en guerre ?", "1917", "1914", "1916", "1918",
 "Les États-Unis rejoignent l'Entente en avril 1917, renforçant les Alliés."),
(3, "Où siège la Société des Nations créée après la guerre ?", "à Genève", "à New York", "à Paris", "à Berlin",
 "La SDN siège à Genève ; elle sera remplacée par l'ONU en 1945."),
(3, "Que deviennent les colonies allemandes du Togo et du Cameroun après la guerre ?", "elles sont partagées entre la France et le Royaume-Uni", "elles deviennent indépendantes", "elles sont rendues à l'Allemagne", "elles sont confiées aux États-Unis",
 "Le Togo et le Cameroun passent sous l'administration de la France et du Royaume-Uni."),
(4, "Pourquoi un conflit entre l'Autriche-Hongrie et la Serbie devient-il une guerre mondiale ?", "à cause du jeu des alliances qui entraîne les grandes puissances", "parce que la Serbie était la première puissance industrielle", "parce que la SDN a ordonné la guerre", "parce que les colonies africaines ont déclaré la guerre",
 "Chaque puissance soutient son allié : le conflit local s'étend à toute l'Europe puis au monde.", "hg1-alliances-1914"),
(4, "Quelle conséquence politique de la guerre prépare un nouveau conflit ?", "l'humiliation de l'Allemagne par le traité de Versailles", "la création de l'ONU", "la puissance militaire de la SDN", "la réconciliation franco-allemande immédiate",
 "Les Allemands rejettent ce « diktat », que Hitler exploitera pour justifier sa politique."),
]),

dict(
nom="La Seconde Guerre mondiale : causes et conséquences",
fiche="""## Les causes
• Les faiblesses du traité de Versailles et de la SDN : l'Allemagne rejette ce « diktat » ; la SDN n'a pas d'armée et ne peut faire respecter ses décisions.
• La crise de 1929 : elle commence par le krach de Wall Street (24 octobre 1929), entraîne chômage et misère et favorise la montée des régimes totalitaires.
• Les régimes totalitaires et militaristes : fascisme en Italie (Mussolini), nazisme en Allemagne (Hitler, chancelier le 30 janvier 1933), militarisme au Japon.
• Les violations des traités par l'Allemagne : rétablissement du service militaire (1935), remilitarisation de la Rhénanie (mars 1936).
• Le rapprochement des dictatures : axe Rome-Berlin (1936), pacte anti-Komintern avec le Japon, pacte germano-soviétique (23 août 1939).
• Les agressions : Mandchourie (1931) puis Chine (1937) par le Japon ; Éthiopie (1935-1936) par l'Italie ; Anschluss (annexion de l'Autriche, mars 1938) ; accords de Munich (septembre 1938) et annexion des Sudètes ; dépeçage de la Tchécoslovaquie (mars 1939).
• La faiblesse des démocraties (France, Royaume-Uni) qui pratiquent l'« apaisement ».
[[schema:hg1-frise-2gm|Les grandes étapes]]
## Le déroulement
• 1er septembre 1939 : l'Allemagne envahit la Pologne ; le 3 septembre, la France et le Royaume-Uni lui déclarent la guerre.
• 1940 : défaite de la France ; le Royaume-Uni résiste seul.
• 22 juin 1941 : l'Allemagne attaque l'URSS, rompant le pacte germano-soviétique.
• 7 décembre 1941 : le Japon attaque Pearl Harbor ; les États-Unis entrent en guerre.
• Tournants : Stalingrad (1942-1943), débarquement en Normandie (6 juin 1944).
• Fin : capitulation de l'Allemagne le 8 mai 1945 ; bombes atomiques sur Hiroshima et Nagasaki (août 1945) ; capitulation du Japon le 2 septembre 1945.
• L'Afrique participe : tirailleurs africains, ressources des colonies, conférence de Brazzaville (1944).

## Les conséquences
• Humaines : environ 50 à 60 millions de morts, en majorité des civils ; génocide des Juifs (environ 6 millions de victimes) et des Tsiganes dans les camps d'extermination.
• Économiques : destructions massives en Europe et en Asie ; les États-Unis deviennent la première puissance mondiale.
• Politiques : conférence de Yalta (février 1945) ; création de l'ONU (charte signée à San Francisco le 26 juin 1945) ; procès de Nuremberg ; le monde se divise bientôt entre les États-Unis et l'URSS (guerre froide) ; affaiblissement des puissances coloniales.

## Pièges à éviter
• L'invasion de la Pologne (1939) déclenche la guerre en Europe ; Pearl Harbor (1941) la rend mondiale.
• La guerre se termine en mai 1945 en Europe, mais en septembre 1945 en Asie.""",
questions=[
(1, "Quel événement déclenche la Seconde Guerre mondiale en Europe ?", "l'invasion de la Pologne par l'Allemagne", "l'attaque japonaise de Pearl Harbor", "l'assassinat de l'archiduc à Sarajevo", "le débarquement en Normandie",
 "Le 1er septembre 1939, l'Allemagne envahit la Pologne ; la France et le Royaume-Uni déclarent la guerre le 3.", "hg1-frise-2gm"),
(1, "Quand Hitler devient-il chancelier d'Allemagne ?", "le 30 janvier 1933", "le 24 octobre 1929", "le 1er septembre 1939", "le 28 juin 1919",
 "Hitler est nommé chancelier le 30 janvier 1933 et instaure rapidement une dictature."),
(2, "Où commence la crise économique de 1929 ?", "aux États-Unis", "en Allemagne", "au Japon", "en France",
 "La crise débute par le krach de la Bourse de New York (Wall Street) en octobre 1929."),
(2, "L'Anschluss de mars 1938 désigne :", "l'annexion de l'Autriche par l'Allemagne", "l'invasion de l'Éthiopie par l'Italie", "le pacte entre l'Allemagne et l'URSS", "la remilitarisation de la Rhénanie",
 "En mars 1938, Hitler annexe l'Autriche, en violation du traité de Versailles."),
(3, "Pourquoi la SDN n'a-t-elle pas pu empêcher les agressions des années 1930 ?", "parce qu'elle n'avait pas d'armée pour faire respecter ses décisions", "parce qu'elle soutenait officiellement les dictatures", "parce qu'elle avait été dissoute en 1919", "parce que tous les pays du monde en étaient membres",
 "Sans force armée et sans les États-Unis, la SDN ne disposait que de sanctions peu efficaces."),
(2, "Quel événement fait entrer les États-Unis dans la guerre ?", "l'attaque japonaise de Pearl Harbor", "l'invasion de la Belgique", "la bataille de Stalingrad", "l'Anschluss",
 "Le 7 décembre 1941, le Japon attaque la base américaine de Pearl Harbor.", "hg1-frise-2gm"),
(3, "Le pacte germano-soviétique d'août 1939 est :", "un pacte de non-agression entre l'Allemagne et l'URSS", "une alliance entre la France et l'URSS", "un traité de paix entre l'Allemagne et la Pologne", "un accord entre le Japon et les États-Unis",
 "Signé le 23 août 1939, il permet à Hitler d'attaquer la Pologne sans craindre l'URSS."),
(2, "Quand l'Allemagne capitule-t-elle ?", "le 8 mai 1945", "le 11 novembre 1918", "le 6 juin 1944", "le 2 septembre 1945",
 "L'Allemagne capitule le 8 mai 1945 ; le Japon le 2 septembre 1945."),
(3, "Quelle politique les démocraties ont-elles menée face à Hitler, par exemple à Munich en 1938 ?", "une politique de concessions, dite d'apaisement", "une guerre préventive immédiate", "une alliance militaire avec l'Italie fasciste", "un blocus total de l'Allemagne dès 1933",
 "La France et le Royaume-Uni cèdent les Sudètes à Hitler à Munich, espérant préserver la paix."),
(3, "Quel est le bilan humain approximatif de la Seconde Guerre mondiale ?", "50 à 60 millions de morts", "environ 1 million de morts", "environ 9 millions de morts", "plus de 500 millions de morts",
 "C'est le conflit le plus meurtrier de l'histoire, avec une majorité de victimes civiles."),
(3, "Quelle organisation est créée en 1945 pour maintenir la paix ?", "l'Organisation des Nations unies (ONU)", "la Société des Nations (SDN)", "l'Organisation de l'unité africaine (OUA)", "la Communauté économique des États de l'Afrique de l'Ouest (CEDEAO)",
 "La charte de l'ONU est signée à San Francisco le 26 juin 1945."),
(4, "Pourquoi la crise de 1929 a-t-elle favorisé la marche à la guerre ?", "la misère et le chômage ont aidé des dictateurs agressifs à prendre le pouvoir", "elle a enrichi toutes les démocraties européennes", "elle a renforcé l'autorité de la SDN", "elle a mis fin à toutes les tensions entre pays",
 "La crise a discrédité les démocraties et favorisé l'arrivée au pouvoir de Hitler, notamment."),
]),

dict(
nom="Les violences de masse et les génocides",
fiche="""## Définitions
• Les violences de masse sont des violences collectives et organisées dirigées contre de nombreux civils (massacres, déportations, famines provoquées), souvent pendant des guerres ou sous des régimes autoritaires.
• Un génocide est la destruction, en tout ou en partie, d'un groupe national, ethnique, racial ou religieux, parce qu'il appartient à ce groupe. Le mot a été créé par le juriste Raphaël Lemkin en 1944.
• La Convention des Nations unies pour la prévention et la répression du crime de génocide est adoptée le 9 décembre 1948.
• Formes : meurtres, atteintes graves à l'intégrité physique ou mentale, conditions de vie destinées à détruire le groupe, entraves aux naissances, transferts forcés d'enfants.

## Quelques génocides reconnus
• Les Herero et les Nama (actuelle Namibie), massacrés par les troupes coloniales allemandes (1904-1908).
• Les Arméniens dans l'Empire ottoman (1915-1916) : plus d'un million de victimes.
• Les Juifs d'Europe (la Shoah) par les nazis pendant la Seconde Guerre mondiale : environ 6 millions de victimes, dans les ghettos et les camps d'extermination (Auschwitz). Les Tsiganes sont aussi exterminés.
• Les Tutsi du Rwanda (avril-juillet 1994) : environ 800 000 victimes en une centaine de jours, sans intervention efficace de la communauté internationale.

## D'autres violences de masse
• Cambodge des Khmers rouges (Pol Pot, 1975-1979) : environ 1,7 million de morts.
• Répressions et famines sous Staline en URSS (années 1930) ; massacres de civils au Darfour (Soudan, depuis 2003).

## Les mécanismes
• Une idéologie qui désigne un groupe comme ennemi et le déshumanise (propagande, médias de la haine).
• Un État ou un pouvoir organisé qui planifie, avec des exécutants : armée, police, milices, parfois une partie de la population.
• Un contexte de guerre ou de crise qui masque les crimes.

## La réponse de la communauté internationale
• Juger les coupables : procès de Nuremberg (1945-1946), Tribunal pénal international pour le Rwanda (Arusha, 1994), Cour pénale internationale (2002).
• Prévenir : éducation, devoir de mémoire, lutte contre les discours de haine.

## Pièges à éviter
• Tout massacre n'est pas juridiquement un génocide : il faut l'intention de détruire un groupe en tant que tel.
• Le génocide des Tutsi date de 1994, pas du début du XXe siècle.""",
questions=[
(1, "Un génocide est :", "la destruction intentionnelle de tout ou partie d'un groupe national, ethnique, racial ou religieux", "une guerre entre deux armées régulières", "une catastrophe naturelle qui fait de nombreuses victimes", "une épidémie qui touche toute une population",
 "Le génocide se définit par l'intention de détruire un groupe en tant que tel."),
(2, "Qui a créé le mot « génocide » en 1944 ?", "le juriste Raphaël Lemkin", "le chancelier Bismarck", "le philosophe Karl Marx", "le président Wilson",
 "Raphaël Lemkin forge ce mot pour nommer les crimes nazis et le massacre des Arméniens."),
(2, "En quelle année l'ONU adopte-t-elle la convention sur le crime de génocide ?", "1948", "1919", "1994", "2002",
 "La convention pour la prévention et la répression du crime de génocide est adoptée le 9 décembre 1948."),
(1, "Le génocide des Tutsi au Rwanda a eu lieu en :", "1994", "1915", "1975", "1945",
 "D'avril à juillet 1994, environ 800 000 personnes sont tuées en une centaine de jours."),
(2, "La Shoah désigne :", "le génocide des Juifs d'Europe par les nazis", "le génocide des Arméniens", "les massacres des Khmers rouges", "le génocide des Tutsi",
 "Environ 6 millions de Juifs ont été assassinés par le régime nazi et ses complices."),
(2, "Le génocide des Arméniens a été commis :", "dans l'Empire ottoman en 1915-1916", "en Allemagne nazie en 1942", "au Cambodge en 1975", "au Rwanda en 1994",
 "Plus d'un million d'Arméniens périssent lors de massacres et de déportations."),
(3, "Quel peuple d'Afrique australe a subi un génocide commis par les troupes coloniales allemandes de 1904 à 1908 ?", "les Herero", "les Zoulous", "les Baoulé", "les Ashanti",
 "Les Herero et les Nama de l'actuelle Namibie ont été massacrés par l'armée allemande."),
(3, "Quel régime a provoqué la mort d'environ 1,7 million de Cambodgiens de 1975 à 1979 ?", "les Khmers rouges de Pol Pot", "le régime nazi d'Hitler", "le régime fasciste de Mussolini", "l'Empire ottoman",
 "Les Khmers rouges ont vidé les villes et soumis la population au travail forcé, aux famines et aux exécutions."),
(3, "Quelle juridiction a jugé les principaux responsables du génocide des Tutsi ?", "le Tribunal pénal international pour le Rwanda à Arusha", "le tribunal de Nuremberg", "la Société des Nations", "le Conseil de l'Entente",
 "Le TPIR, créé par l'ONU en 1994, siégeait à Arusha (Tanzanie)."),
(3, "Lequel de ces éléments prépare souvent un génocide ?", "une propagande qui déshumanise un groupe désigné comme ennemi", "une forte croissance économique partagée", "l'organisation d'élections libres", "le développement de l'école pour tous",
 "La propagande et les discours de haine préparent les exécutants et la population aux massacres."),
(4, "Pourquoi tout massacre de civils n'est-il pas forcément qualifié de génocide en droit ?", "parce qu'il faut prouver l'intention de détruire un groupe en tant que tel", "parce qu'un génocide doit durer au moins dix ans", "parce qu'un génocide ne concerne que les guerres mondiales", "parce que seuls les États européens peuvent commettre un génocide",
 "C'est l'intention spécifique de détruire le groupe qui distingue le génocide des autres crimes de masse."),
(4, "Quel est le rôle de la Cour pénale internationale, créée en 2002 ?", "juger des individus accusés de génocide, de crimes contre l'humanité ou de crimes de guerre", "régler les litiges commerciaux entre États", "fixer les frontières des pays africains", "organiser les élections dans les pays en crise",
 "La CPI, siégeant à La Haye, juge les personnes responsables des crimes les plus graves."),
]),

dict(
nom="Dynamisme démographique et qualité de vie en Côte d'Ivoire",
fiche="""## Les chiffres clés (recensement général de 2021)
• Population : 29 389 150 habitants (environ 29,4 millions) ; superficie : 322 462 km².
• Densité moyenne : environ 91 hab./km² (contre 48 en 1998).
• Taux d'accroissement annuel moyen : 2,9 % entre 1998 et 2021.
• Population très jeune : 75,6 % des habitants ont moins de 35 ans.
• Étrangers : 22 % de la population (28 % en 1988) ; population urbaine : 52,5 %.

## Une croissance rapide
• Avant 1960 : croissance lente, car la mortalité (surtout infantile) restait forte.
• Après 1960 : forte croissance (« explosion démographique ») due à une natalité élevée, à la baisse de la mortalité (progrès de la médecine, vaccination) et à une forte immigration liée au « miracle économique » (café, cacao).
• Taux de natalité − taux de mortalité = taux d'accroissement naturel.
[[schema:hg1-pyramides|Pyramide jeune et pyramide vieillissante]]
## Structure et répartition
• Pyramide des âges à base large, flancs rentrants et sommet étroit : population à dominante jeune.
• Répartition inégale : fortes densités à Abidjan (environ 1/5 de la population), dans les grandes villes et dans le Sud forestier ; densités plus faibles dans le Nord et le Nord-Est.
• Migrations : externes (immigration venue surtout du Burkina Faso, du Mali, de la Guinée ; émigration vers l'Europe et l'Amérique du Nord) et internes (exode rural, migrations du Nord et du Centre vers les zones de plantation du Sud-Ouest).

## Croissance et qualité de vie
• Problèmes : pression sur la terre et sur la forêt (déforestation), conflits fonciers, insuffisance des écoles, des centres de santé et des logements, chômage des jeunes, pauvreté, insalubrité urbaine.
• Solutions : planification familiale et sensibilisation (maîtrise de la fécondité), scolarisation des filles, création d'emplois, décentralisation, amélioration de l'accès à l'eau, à la santé et à l'éducation, reboisement.

## Méthode
• Densité = population ÷ superficie (en hab./km²).
• Taux d'accroissement naturel (‰) = taux de natalité (‰) − taux de mortalité (‰).
• Exemple : natalité 35 ‰, mortalité 10 ‰ → accroissement naturel 25 ‰, soit 2,5 %.

## Pièges à éviter
• L'accroissement naturel ne tient pas compte des migrations ; l'accroissement total, si.
• Une pyramide à base large signale une population jeune, pas vieillissante.""",
questions=[
(1, "Selon le recensement de 2021, la Côte d'Ivoire compte environ :", "29,4 millions d'habitants", "15 millions d'habitants", "45 millions d'habitants", "8 millions d'habitants",
 "Le RGPH 2021 a dénombré 29 389 150 habitants."),
(2, "Quelle part de la population ivoirienne a moins de 35 ans (RGPH 2021) ?", "environ trois quarts (75,6 %)", "environ un quart (25 %)", "environ la moitié (50 %)", "presque tous (98 %)",
 "75,6 % des habitants ont moins de 35 ans : la population est très jeune."),
(2, "Une pyramide des âges à base large et sommet étroit indique une population :", "jeune", "vieillissante", "en voie de disparition", "composée surtout de retraités",
 "La base large traduit une forte natalité et beaucoup de jeunes.", "hg1-pyramides"),
(2, "Le taux d'accroissement naturel se calcule ainsi :", "taux de natalité − taux de mortalité", "taux de natalité + taux de mortalité", "population ÷ superficie", "nombre d'immigrés − nombre d'émigrés",
 "Il mesure l'excédent des naissances sur les décès, sans tenir compte des migrations."),
(3, "Avec une natalité de 35 ‰ et une mortalité de 10 ‰, le taux d'accroissement naturel est de :", "2,5 %", "4,5 %", "3,5 %", "0,25 %",
 "35 − 10 = 25 ‰, soit 2,5 %."),
(3, "La Côte d'Ivoire compte environ 29,4 millions d'habitants pour 322 462 km². Sa densité est d'environ :", "91 hab./km²", "9 hab./km²", "910 hab./km²", "29 hab./km²",
 "29 400 000 ÷ 322 462 ≈ 91 habitants par km²."),
(2, "Pourquoi la croissance démographique est-elle restée lente avant 1960 ?", "parce que la mortalité, surtout infantile, était forte", "parce que la natalité était très faible", "parce que les Ivoiriens émigraient massivement en Europe", "parce que la population était surtout âgée",
 "La natalité était forte, mais la mortalité l'était aussi : l'accroissement restait faible."),
(3, "Laquelle de ces causes explique la forte immigration en Côte d'Ivoire après 1960 ?", "le besoin de main-d'œuvre dans les plantations de café et de cacao", "la fermeture des frontières avec les pays voisins", "l'industrialisation lourde du Nord du pays", "la baisse de la production agricole",
 "Le développement agricole a attiré de nombreux travailleurs des pays voisins."),
(2, "Quelle entité administrative concentre environ un cinquième de la population ivoirienne ?", "le district autonome d'Abidjan", "la région du Poro", "la région du Tchologo", "la région du Bounkani",
 "Le district d'Abidjan regroupe environ 21,5 % de la population (RGPH 2021)."),
(3, "Le départ massif des habitants des campagnes vers les villes s'appelle :", "l'exode rural", "l'immigration", "la transhumance", "l'émigration internationale",
 "L'exode rural est une migration interne des zones rurales vers les villes."),
(3, "Laquelle de ces conséquences est liée à la forte croissance démographique en Côte d'Ivoire ?", "la pression sur la forêt et sur les terres agricoles", "la fermeture de nombreuses écoles faute d'élèves", "la baisse du nombre de jeunes chômeurs", "le vieillissement rapide de la population",
 "Plus d'habitants, c'est plus de besoins en terres, en bois, en logements et en emplois."),
(4, "Quelle mesure vise à maîtriser la croissance démographique ?", "la planification familiale et la scolarisation des filles", "la suppression des centres de santé", "l'encouragement des mariages précoces", "l'interdiction de la contraception",
 "Informer sur la contraception et scolariser les filles réduit progressivement la fécondité."),
]),

dict(
nom="La croissance démographique mondiale et ses problèmes",
fiche="""## Les grandes étapes
• Croissance lente jusque vers 1800 : forte natalité, mais forte mortalité (famines, épidémies, guerres). La Terre atteint 1 milliard d'habitants vers 1800.
• Croissance régulière de 1800 à 1950 : baisse de la mortalité en Europe grâce aux progrès agricoles, médicaux et de l'hygiène. Environ 2,5 milliards en 1950.
• Croissance accélérée (« explosion démographique ») après 1950, surtout dans les pays en développement : environ 6 milliards en 2000, 8 milliards en novembre 2022, environ 8,2 milliards en 2025.
[[schema:hg1-croissance-mondiale|Évolution de la population mondiale]]
## La transition démographique
• C'est le passage d'un régime à forte natalité et forte mortalité à un régime à faible natalité et faible mortalité.
• Phase 1 : la mortalité baisse, la natalité reste forte → forte croissance.
• Phase 2 : la natalité baisse à son tour → la croissance ralentit.
• Les pays riches ont achevé leur transition ; beaucoup de pays d'Afrique subsaharienne sont encore au milieu.

## Des inégalités
• Pays développés : croissance faible ou nulle, population vieillissante (pyramide en ogive ou rétrécie à la base, comme au Japon ou en Europe).
• Pays en développement : croissance forte, population jeune (pyramide à base large). L'Afrique a la croissance la plus rapide.
• Répartition : l'Asie regroupe près de 60 % de l'humanité ; l'Inde est devenue en 2023 le pays le plus peuplé du monde, devant la Chine.

## Les problèmes
• Dans les pays pauvres : sous-alimentation, manque d'écoles, de soins et d'emplois, urbanisation anarchique, pression sur l'environnement.
• Dans les pays riches : vieillissement, financement des retraites, besoin de main-d'œuvre étrangère.

## Les politiques démographiques
• Antinatalistes : limiter les naissances (planification familiale ; ancienne politique de l'enfant unique en Chine). Inspirées de Malthus, pour qui la population croît plus vite que les ressources.
• Natalistes : encourager les naissances (allocations familiales, congés parentaux), par exemple en Europe.
• Conférences mondiales sur la population : Bucarest (1974), Mexico (1984), Le Caire (1994).

## Pièges à éviter
• L'explosion démographique date de la seconde moitié du XXe siècle, pas du XVIIIe.
• Une politique nataliste encourage les naissances ; une politique antinataliste les limite.""",
questions=[
(1, "Vers quelle date la population mondiale atteint-elle 1 milliard d'habitants ?", "vers 1800", "vers 1500", "vers 1950", "vers 2000",
 "La Terre franchit le cap du milliard vers 1800, au début de la révolution industrielle.", "hg1-croissance-mondiale"),
(1, "En quelle année la population mondiale a-t-elle atteint 8 milliards d'habitants ?", "2022", "2000", "1987", "2030",
 "Selon l'ONU, le cap des 8 milliards a été franchi en novembre 2022."),
(2, "La période de croissance démographique la plus rapide de l'histoire commence :", "après 1950", "vers 1600", "vers 1800", "après 2020",
 "Après 1950, la mortalité baisse fortement dans les pays du Sud alors que la natalité reste élevée.", "hg1-croissance-mondiale"),
(2, "La transition démographique est le passage :", "d'une forte natalité et forte mortalité à une faible natalité et faible mortalité", "d'une population urbaine à une population rurale", "d'une faible natalité à une forte natalité", "d'une population jeune à une population sans enfants",
 "Pendant la transition, la mortalité baisse d'abord, puis la natalité."),
(2, "Quel continent concentre près de 60 % de la population mondiale ?", "l'Asie", "l'Afrique", "l'Europe", "l'Amérique",
 "L'Asie, avec notamment l'Inde et la Chine, regroupe la majorité de l'humanité."),
(3, "Quel pays est devenu le plus peuplé du monde en 2023 ?", "l'Inde", "la Chine", "les États-Unis", "le Nigeria",
 "D'après l'ONU, l'Inde a dépassé la Chine en 2023."),
(2, "Quel penseur estimait que la population croît plus vite que les ressources ?", "Thomas Malthus", "Adam Smith", "Karl Marx", "Raphaël Lemkin",
 "Malthus (fin du XVIIIe siècle) prônait la limitation des naissances."),
(3, "Une politique qui encourage les naissances par des allocations familiales est dite :", "nataliste", "antinataliste", "malthusienne", "migratoire",
 "Les pays au vieillissement marqué mènent souvent des politiques natalistes."),
(3, "Quel problème touche surtout les pays développés ?", "le vieillissement de la population", "la sous-alimentation massive", "le manque d'écoles primaires", "l'explosion démographique",
 "Faible natalité et longue espérance de vie font vieillir la population des pays riches."),
(3, "Pendant la première phase de la transition démographique, la population augmente vite parce que :", "la mortalité baisse alors que la natalité reste forte", "la natalité baisse alors que la mortalité augmente", "la natalité et la mortalité sont toutes deux faibles", "les migrations vident les campagnes",
 "L'écart entre natalité forte et mortalité en baisse provoque une croissance rapide."),
(3, "Quelle conférence mondiale sur la population s'est tenue au Caire ?", "celle de 1994", "celle de 1974", "celle de 1984", "celle de 1885",
 "Bucarest (1974), Mexico (1984) et Le Caire (1994) sont les grandes conférences sur la population."),
(4, "Pourquoi l'Afrique subsaharienne connaît-elle aujourd'hui la croissance démographique la plus forte ?", "parce que sa mortalité a baissé alors que sa fécondité reste élevée", "parce que sa population est la plus âgée du monde", "parce qu'elle accueille la majorité des migrants européens", "parce que sa natalité est la plus faible du monde",
 "Elle se trouve encore au milieu de sa transition démographique."),
]),

dict(
nom="L'urbanisation dans les pays en développement : la Côte d'Ivoire",
fiche="""## Définitions
• L'urbanisation est l'augmentation de la part de la population vivant en ville. Le taux d'urbanisation = population urbaine ÷ population totale × 100.
• Une ville macrocéphale est une ville qui écrase les autres par sa taille et ses fonctions.

## Les caractères de l'urbanisation dans les pays en développement
• Une urbanisation récente mais très rapide, alimentée par l'exode rural et la forte natalité.
• Des contrastes : un centre des affaires moderne, des quartiers résidentiels, et de vastes quartiers précaires (bidonvilles).
• Une croissance plus rapide que les emplois et les équipements.

## L'exemple de la Côte d'Ivoire
• Trois générations de villes : précoloniales (Kong, Bondoukou), coloniales (Grand-Bassam, Bingerville, Abidjan) et postcoloniales (Yamoussoukro, San-Pédro…).
• Taux d'urbanisation : 52,5 % en 2021 : la majorité des Ivoiriens vit désormais en ville. Plusieurs villes de l'intérieur (Bouaké, Daloa, Korhogo, San-Pédro…) dépassent 100 000 habitants.
• Abidjan : choisie comme capitale en 1934 (succède à Bingerville), port ouvert en 1951 grâce au canal de Vridi (1950). Le district autonome regroupe 13 communes et environ 21,5 % de la population totale, soit plus du tiers des citadins : c'est une ville macrocéphale. Bouaké est la deuxième ville.
• Hiérarchie : métropole économique (Abidjan), villes régionales (Bouaké, Daloa, Korhogo, San-Pédro, Yamoussoukro…), petites villes.

## Les problèmes
• Logement insuffisant, quartiers précaires, spéculation foncière.
• Approvisionnement difficile en eau potable et en électricité ; insuffisance des transports (embouteillages).
• Insalubrité (ordures, inondations), chômage et secteur informel, insécurité.

## Les solutions
• Freiner l'exode rural en développant les campagnes et les villes de l'intérieur.
• Plans d'urbanisme, logements sociaux, assainissement et drainage, transports collectifs (ponts, échangeurs, projet de métro d'Abidjan).
• Aménagement du territoire et décentralisation pour mieux répartir les activités.

## Pièges à éviter
• Yamoussoukro est la capitale politique, Abidjan la capitale économique.
• Une ville macrocéphale n'est pas simplement « grande » : elle domine tout le réseau urbain.""",
questions=[
(1, "Le taux d'urbanisation mesure :", "la part de la population qui vit en ville", "le nombre de villes d'un pays", "la superficie occupée par les villes", "la vitesse de construction des routes",
 "Taux d'urbanisation = population urbaine ÷ population totale × 100."),
(2, "Selon le recensement de 2021, quel est le taux d'urbanisation de la Côte d'Ivoire ?", "52,5 %", "22 %", "85 %", "35 %",
 "Pour la première fois, plus de la moitié des Ivoiriens vit en ville."),
(2, "En quelle année Abidjan devient-elle la capitale de la colonie, à la place de Bingerville ?", "1934", "1893", "1960", "1983",
 "Le transfert de la capitale à Abidjan date de 1934."),
(2, "Une ville macrocéphale est une ville :", "qui domine largement toutes les autres par sa taille et ses fonctions", "qui a été fondée avant la colonisation", "qui n'a qu'une seule fonction économique", "dont la population diminue",
 "Abidjan, qui concentre plus du tiers des citadins ivoiriens, est macrocéphale."),
(3, "Quel ouvrage a permis l'ouverture du port d'Abidjan en 1951 ?", "le canal de Vridi", "le barrage de Kossou", "le pont de Gaulle", "le wharf de Grand-Bassam",
 "Le canal de Vridi, percé dans le cordon littoral, relie la lagune Ébrié à l'océan."),
(2, "Quelle est la principale cause de la croissance rapide des villes ivoiriennes ?", "l'exode rural et la forte natalité", "le vieillissement de la population", "le départ des citadins vers les campagnes", "la baisse de la natalité urbaine",
 "L'arrivée de ruraux et l'accroissement naturel font grossir les villes."),
(2, "Quelle ville est une ville d'origine précoloniale ?", "Kong", "Bingerville", "San-Pédro", "Grand-Bassam",
 "Kong était un grand centre commercial et religieux bien avant la colonisation."),
(3, "Combien de communes compte le district autonome d'Abidjan ?", "13", "10", "31", "201",
 "Aux 10 communes de la ville s'ajoutent Anyama, Bingerville et Songon."),
(3, "Lequel de ces problèmes est typique des villes ivoiriennes ?", "le développement de quartiers précaires", "le manque de jeunes dans la population", "l'absence de commerce informel", "la baisse rapide de la population",
 "La croissance urbaine dépasse l'offre de logements et d'équipements."),
(3, "Quelle est la deuxième ville de Côte d'Ivoire par sa population ?", "Bouaké", "Grand-Bassam", "Odienné", "Bondoukou",
 "Bouaké arrive loin derrière Abidjan, ce qui illustre la macrocéphalie."),
(4, "Quelle solution aide à freiner la macrocéphalie d'Abidjan ?", "développer les villes de l'intérieur et les campagnes", "concentrer toutes les usines à Abidjan", "supprimer les routes vers l'intérieur", "fermer les universités régionales",
 "Mieux répartir emplois et équipements réduit l'attraction exclusive d'Abidjan."),
(4, "Si une ville passe de 2 millions à 4 millions d'habitants en 15 ans, cela signifie que :", "sa population a doublé en 15 ans", "sa population a triplé en 15 ans", "sa population a augmenté de 50 % en 15 ans", "sa population a été divisée par deux",
 "4 = 2 × 2 : la population a doublé, ce qui est courant dans les villes des pays en développement."),
]),

dict(
nom="L'urbanisation dans les pays développés : la France",
fiche="""## Une urbanisation ancienne
• Antiquité : premières villes en Europe (cités grecques, villes romaines comme Lutèce, future Paris).
• Moyen Âge : renaissance urbaine du XIe au XIIIe siècle (villes marchandes, foires) ; croissance lente.
• Révolution industrielle (XIXe siècle) : explosion urbaine ; les usines attirent les ruraux.
• Depuis 1950 : périurbanisation ; plus de 80 % des Français vivent aujourd'hui dans des espaces urbains.

## Les paysages urbains
• Le centre-ville : ancien, souvent historique ; le quartier des affaires (Central Business District, comme La Défense à Paris) avec des tours de bureaux.
• Les banlieues : grands ensembles construits après 1950, zones industrielles et commerciales, quartiers pavillonnaires.
• Le périurbain : communes rurales gagnées par les maisons individuelles, d'où partent de nombreux navetteurs.
• L'agglomération parisienne compte plus de 10 millions d'habitants ; Paris domine le réseau urbain français (macrocéphalie). Autres grandes villes : Lyon, Marseille, Lille, Toulouse, Bordeaux.
• Conurbation : ensemble de villes voisines qui se rejoignent ; mégalopole : chaîne de grandes villes reliées (mégalopole européenne de Londres à Milan).

## Les problèmes
• Crise du logement et prix élevés, quartiers en difficulté (chômage, exclusion, insécurité).
• Embouteillages, longs trajets domicile-travail, pollution de l'air et bruit.
• Étalement urbain qui consomme les terres agricoles.

## Les solutions
• Politique de la ville et rénovation des quartiers ; logements sociaux.
• Villes nouvelles (autour de Paris, par exemple Cergy-Pontoise).
• Transports en commun (métro, tramway, RER), zones piétonnes, pistes cyclables.
• Lois antipollution, espaces verts, urbanisme durable (écoquartiers).

## Comparaison avec les pays en développement
• En France, l'urbanisation est ancienne, déjà très élevée et progresse lentement ; en Côte d'Ivoire, elle est récente et très rapide.

## Pièges à éviter
• La périurbanisation est l'extension des villes vers les campagnes environnantes, pas l'exode rural.
• Une mégalopole n'est pas une seule ville géante, mais un chapelet de grandes villes.""",
questions=[
(1, "Quelle période provoque l'explosion urbaine en Europe ?", "la révolution industrielle du XIXe siècle", "l'Antiquité romaine", "le haut Moyen Âge", "la Préhistoire",
 "Les usines attirent massivement les populations rurales vers les villes."),
(2, "Quelle part environ de la population française vit dans des espaces urbains ?", "plus de 80 %", "environ 30 %", "environ 50 %", "moins de 10 %",
 "La France est un pays très urbanisé depuis longtemps."),
(2, "La Défense, à Paris, est un exemple de :", "quartier des affaires", "ville nouvelle rurale", "bidonville", "zone agricole périurbaine",
 "Ce quartier de tours de bureaux est le principal centre d'affaires de la région parisienne."),
(2, "Les communes rurales gagnées par les maisons de citadins forment :", "l'espace périurbain", "le centre historique", "le quartier des affaires", "la mégalopole",
 "La périurbanisation étend la ville vers les campagnes voisines."),
(2, "Une conurbation est :", "un ensemble de villes voisines qui se sont rejointes en s'étendant", "un quartier précaire en périphérie", "une ville fondée au Moyen Âge", "une zone réservée aux usines",
 "Les villes voisines finissent par former une seule agglomération continue."),
(3, "La mégalopole européenne s'étend approximativement :", "de Londres à Milan", "de Lisbonne à Madrid", "de Paris à Marseille uniquement", "d'Oslo à Helsinki",
 "Cette « dorsale » concentre de grandes villes, des activités et des flux."),
(3, "Lequel de ces problèmes est typique des grandes villes françaises ?", "les embouteillages et la pollution de l'air", "le manque total d'eau potable", "l'absence d'électricité dans la majorité des logements", "une croissance démographique explosive",
 "La circulation automobile et les longs trajets domicile-travail posent problème."),
(3, "Pourquoi a-t-on créé des villes nouvelles autour de Paris ?", "pour désengorger l'agglomération parisienne", "pour remplacer Paris comme capitale", "pour loger uniquement des agriculteurs", "pour accueillir les sièges des institutions européennes",
 "Les villes nouvelles (Cergy-Pontoise, Évry…) devaient mieux organiser la croissance."),
(3, "Laquelle de ces mesures réduit la pollution urbaine ?", "le développement du tramway et du métro", "la construction de nouvelles autoroutes urbaines", "la suppression des espaces verts", "l'augmentation des places de parking en centre-ville",
 "Les transports collectifs réduisent l'usage de la voiture."),
(2, "Quelle est la plus grande agglomération de France ?", "Paris", "Lyon", "Marseille", "Lille",
 "L'agglomération parisienne dépasse 10 millions d'habitants."),
(4, "Quelle différence principale oppose l'urbanisation de la France à celle de la Côte d'Ivoire ?", "en France elle est ancienne et lente, en Côte d'Ivoire récente et rapide", "en France elle est récente, en Côte d'Ivoire très ancienne", "la France compte moins de citadins que la Côte d'Ivoire", "la Côte d'Ivoire n'a aucune ville macrocéphale",
 "La France s'est urbanisée dès le XIXe siècle ; la Côte d'Ivoire surtout après 1960."),
]),

dict(
nom="L'organisation administrative de la Côte d'Ivoire",
fiche="""## Deux principes
• La déconcentration : l'État confie une partie de ses pouvoirs à ses représentants nommés sur le territoire (préfets, sous-préfets). Ils restent soumis à l'autorité du pouvoir central.
• La décentralisation : l'État transfère des compétences à des collectivités territoriales dotées de la personnalité morale et de l'autonomie financière, dirigées par des élus.
• Texte de référence : loi du 5 août 2014 portant orientation de l'organisation générale de l'administration territoriale.
[[schema:hg1-admin-ci|Déconcentration et décentralisation]]
## Les circonscriptions administratives (déconcentration)
• Régions (préfet de région), départements (préfet), sous-préfectures (sous-préfet), villages (chef de village). Abidjan et Yamoussoukro forment en plus deux districts autonomes, dirigés par un ministre-gouverneur.
• On compte 31 régions, plus de 100 départements et plus de 500 sous-préfectures.
• En mars 2026, le décret de 2021 créant douze districts autonomes a été abrogé : seuls subsistent les districts autonomes d'Abidjan et de Yamoussoukro.

## Les collectivités territoriales (décentralisation)
• Deux niveaux : la région (conseil régional, présidé par un président élu) et la commune (conseil municipal, dirigé par un maire élu).
• On compte 31 régions et 201 communes, dont les conseils ont été élus lors des élections locales de septembre 2023.
• Les deux districts autonomes (Abidjan et Yamoussoukro) ont un statut particulier (à la fois circonscription et collectivité).
• Compétences transférées : état civil, écoles primaires, centres de santé, voirie, marchés, assainissement, environnement…

## Le financement
• Ressources propres (impôts et taxes locaux), dotations de l'État, emprunts, aide des partenaires.
• Les collectivités dépendent beaucoup de l'État, ce qui limite leurs réalisations.

## Intérêt et limites
• Rapprocher l'administration des citoyens, faire participer les populations au développement local, réduire les inégalités régionales.
• Limites : moyens financiers et humains insuffisants, chevauchement des compétences.

## Pièges à éviter
• Un préfet est nommé (déconcentration) ; un maire est élu (décentralisation).
• La région est à la fois circonscription administrative et collectivité territoriale.""",
questions=[
(1, "Dans la décentralisation, les responsables des collectivités sont :", "élus par les populations", "nommés par le président de la République", "désignés par les chefs de canton", "choisis par tirage au sort",
 "Maires et présidents de conseil régional sont élus.", "hg1-admin-ci"),
(1, "Le préfet est un agent de :", "la déconcentration", "la décentralisation", "la commune", "la chefferie traditionnelle",
 "Nommé par l'État, il le représente dans le département.", "hg1-admin-ci"),
(2, "Combien de régions compte la Côte d'Ivoire ?", "31", "14", "108", "201",
 "La Côte d'Ivoire compte 31 régions."),
(2, "Combien de communes ont élu leurs conseils municipaux lors des élections locales de 2023 ?", "201", "31", "108", "510",
 "Les élections locales du 2 septembre 2023 concernaient 31 régions et 201 communes."),
(2, "Quel est le plus petit niveau des circonscriptions administratives ivoiriennes ?", "le village", "la sous-préfecture", "le département", "la région",
 "Ordre : région, département, sous-préfecture, village.", "hg1-admin-ci"),
(2, "Qui dirige une commune ?", "un maire élu, avec le conseil municipal", "un sous-préfet nommé", "un ministre-gouverneur", "un préfet de région",
 "La commune est une collectivité décentralisée dirigée par des élus."),
(3, "La décentralisation consiste à :", "transférer des compétences de l'État à des collectivités dirigées par des élus", "confier des pouvoirs à des agents nommés de l'État", "supprimer toutes les administrations locales", "regrouper toutes les décisions à Abidjan",
 "Les collectivités ont une personnalité morale et une autonomie financière."),
(3, "Quelle est la principale source de financement des collectivités territoriales ivoiriennes ?", "les dotations de l'État, complétées par les impôts locaux", "les droits de douane perçus au port", "les dons des seuls partenaires étrangers", "les cotisations des chefs de village",
 "Leur forte dépendance vis-à-vis de l'État limite leurs projets."),
(3, "Quels sont aujourd'hui les deux seuls districts autonomes de Côte d'Ivoire ?", "Abidjan et Yamoussoukro", "Bouaké et Korhogo", "Daloa et Man", "San-Pédro et Gagnoa",
 "En mars 2026, le décret de 2021 créant douze districts autonomes a été abrogé ; seuls subsistent ceux d'Abidjan et de Yamoussoukro."),
(3, "Laquelle de ces compétences relève des collectivités territoriales ?", "l'état civil et les marchés", "la défense nationale", "la politique étrangère", "la frappe de la monnaie",
 "Défense, diplomatie et monnaie restent des compétences de l'État (et de la BCEAO pour la monnaie)."),
(4, "Quel est le but principal de la décentralisation ?", "rapprocher l'administration des citoyens et favoriser le développement local", "renforcer le pouvoir exclusif de la capitale", "supprimer les élections locales", "réduire le nombre d'écoles",
 "Les élus locaux connaissent mieux les besoins de leurs populations."),
(4, "Pourquoi dit-on que la région est à la fois circonscription et collectivité ?", "elle a un préfet de région nommé et un conseil régional élu", "elle est dirigée uniquement par un chef traditionnel", "elle n'a aucun représentant de l'État", "elle ne dépend que d'un maire",
 "Le préfet de région représente l'État ; le conseil régional est élu.", "hg1-admin-ci"),
]),

dict(
nom="L'aménagement du territoire ivoirien",
fiche="""## Définition et objectifs
• L'aménagement du territoire est l'action de l'État (et des collectivités) pour organiser l'espace : répartir les infrastructures, les équipements et les activités afin de satisfaire les besoins des populations.
• Objectif principal : réduire les disparités (inégalités) entre les régions, notamment entre le Sud riche et le Nord, entre les villes et les campagnes.
• Autres objectifs : valoriser les ressources, désenclaver les régions, freiner l'exode rural et la croissance d'Abidjan.

## Les grandes réalisations
[[schema:hg1-carte-amenagement-ci|Quelques grandes réalisations d'aménagement]]
• L'AVB (Autorité pour l'aménagement de la vallée du Bandama, 1969) : barrage de Kossou (hydroélectricité), relogement des populations, développement agricole du Centre.
• L'ARSO (Autorité pour l'aménagement de la région du Sud-Ouest, 1969) : construction de la ville et du port de San-Pédro (mis en service au début des années 1970), routes, mise en valeur de la forêt et des plantations.
• Les sociétés de développement agricole : SODEPALM (palmier à huile), SODESUCRE (complexes sucriers du Nord : Ferkessédougou, Borotou), CIDT (coton), SATMACI (café, cacao).
• Yamoussoukro devient capitale politique en 1983.
• Les « fêtes tournantes de l'indépendance » ont permis d'équiper des villes de l'intérieur (routes, bâtiments).
• Plus récemment : barrages (Soubré, 2017), routes et ponts, électrification rurale, universités et lycées régionaux, programmes sociaux.

## Les phases
• De 1960 aux années 1980 : planification par l'État (plans de développement) et sociétés d'État.
• Après la crise économique des années 1980 : désengagement de l'État, privatisations, puis décentralisation (communes, régions).
• Aujourd'hui : plans nationaux de développement (PND) associant l'État, le privé et les collectivités.

## Le financement
• Budget de l'État (impôts), emprunts, investissements privés, partenaires (Banque mondiale, BAD, Union européenne, Banque ouest-africaine de développement…).

## Bilan
• Progrès réels, mais les disparités régionales persistent ; dépendance vis-à-vis des financements extérieurs.

## Pièges à éviter
• AVB = vallée du Bandama (Kossou) ; ARSO = Sud-Ouest (San-Pédro).
• Yamoussoukro est capitale politique depuis 1983, mais Abidjan reste la capitale économique.""",
questions=[
(1, "Quel est l'objectif principal de l'aménagement du territoire ?", "réduire les disparités entre les régions", "concentrer toutes les activités à Abidjan", "supprimer l'agriculture d'exportation", "augmenter l'exode rural",
 "Il s'agit de mieux répartir infrastructures, équipements et activités."),
(2, "Quel organisme a été chargé de l'aménagement de la vallée du Bandama ?", "l'AVB", "l'ARSO", "la SODEPALM", "la CIDT",
 "L'Autorité pour l'aménagement de la vallée du Bandama (1969) a réalisé le barrage de Kossou.", "hg1-carte-amenagement-ci"),
(2, "Quelle grande réalisation est liée à l'ARSO ?", "le port de San-Pédro", "le barrage de Kossou", "le canal de Vridi", "le port d'Abidjan",
 "L'ARSO a créé la ville et le port de San-Pédro pour mettre en valeur le Sud-Ouest.", "hg1-carte-amenagement-ci"),
(2, "Depuis quelle année Yamoussoukro est-elle la capitale politique de la Côte d'Ivoire ?", "1983", "1934", "1960", "1969",
 "La loi de mars 1983 fait de Yamoussoukro la capitale politique.", "hg1-carte-amenagement-ci"),
(2, "Quelle société de développement s'occupait du coton ?", "la CIDT", "la SODEPALM", "la SODESUCRE", "l'AVB",
 "La CIDT (Compagnie ivoirienne pour le développement des textiles) encadrait la culture du coton."),
(3, "La SODESUCRE a implanté des complexes sucriers surtout :", "dans le Nord du pays", "sur le littoral à Abidjan", "dans le Sud-Ouest forestier", "à l'étranger",
 "Les complexes de Ferkessédougou ou de Borotou visaient à développer le Nord."),
(3, "Quelle est la principale fonction du barrage de Kossou ?", "produire de l'hydroélectricité", "permettre la navigation maritime", "protéger Abidjan de la mer", "approvisionner le port de San-Pédro en pétrole",
 "Le barrage de Kossou, sur le Bandama, produit de l'électricité."),
(3, "Pourquoi l'État a-t-il voulu développer le Sud-Ouest à partir de 1969 ?", "pour mettre en valeur une région forestière peu peuplée et enclavée", "parce que c'était déjà la région la plus industrialisée", "pour y transférer la capitale politique", "pour y installer les complexes sucriers",
 "Le Sud-Ouest était peu exploité ; le port de San-Pédro devait l'ouvrir sur le monde."),
(3, "Que s'est-il passé après la crise économique des années 1980 ?", "l'État s'est désengagé et a misé sur la décentralisation", "l'État a créé encore plus de sociétés d'État", "l'aménagement du territoire a été interdit", "toutes les régions sont devenues égales",
 "Faute de moyens, l'État privatise et transfère des compétences aux collectivités."),
(4, "Laquelle de ces sources finance l'aménagement du territoire ivoirien ?", "le budget de l'État et les partenaires comme la BAD", "uniquement les cotisations des villageois", "seulement les dons des ONG", "les amendes de guerre coloniales",
 "Impôts, emprunts, investissements privés et partenaires financent les projets."),
(4, "Quel constat peut-on faire sur le bilan de l'aménagement du territoire ?", "des progrès réels, mais des disparités régionales qui persistent", "toutes les inégalités régionales ont disparu", "aucune infrastructure n'a été construite", "le Nord est devenu plus riche que le Sud",
 "Malgré de grands projets, le Sud et Abidjan concentrent toujours l'essentiel des activités."),
]),

dict(
nom="Les facteurs et les acteurs de la mondialisation",
fiche="""## Définition
• La mondialisation (ou globalisation) est l'intégration progressive des économies et des sociétés dans un marché et un espace mondiaux, grâce à la multiplication des échanges (marchandises, capitaux, personnes, informations).

## Les facteurs historiques
• Les grandes découvertes et la traite atlantique (XVe-XIXe siècles) relient l'Europe, l'Afrique et l'Amérique.
• Les révolutions industrielles et la colonisation (XIXe siècle) intègrent les colonies comme fournisseurs de matières premières.

## Les facteurs techniques
• La révolution des transports : porte-conteneurs, pétroliers géants, avion ; baisse des coûts de transport.
• La révolution des technologies de l'information et de la communication (TIC) : satellites, téléphone mobile, Internet. Les échanges deviennent instantanés : on parle de « village planétaire ».

## Les facteurs institutionnels et politiques
• La libéralisation des échanges : le GATT (1947) puis l'Organisation mondiale du commerce (OMC, 1995) réduisent les droits de douane.
• Le FMI et la Banque mondiale (créés en 1944 à Bretton Woods) financent et encadrent les économies.
• L'ouverture de la Chine (après 1978) et la fin de l'URSS (1991) élargissent le marché mondial.
• Les organisations régionales suppriment les barrières entre leurs membres : Union européenne, UEMOA, CEDEAO (créée en 1975), Zone de libre-échange continentale africaine (ZLECAf).
[[schema:hg1-triade|La Triade]]
## Les acteurs
• Les firmes multinationales (ou transnationales) : entreprises qui ont des filiales dans plusieurs pays ; elles organisent la production à l'échelle mondiale.
• Les États : ils négocient les accords commerciaux, attirent les investissements, protègent ou ouvrent leurs marchés.
• Les organisations internationales (OMC, FMI, Banque mondiale) et régionales (UE, CEDEAO, UEMOA).
• Les places financières (New York, Londres, Tokyo…) et les acteurs de la société civile (ONG, altermondialistes).
• Les pôles majeurs : la Triade (Amérique du Nord, Europe, Asie orientale) et les pays émergents (Chine, Inde, Brésil…).

## Pièges à éviter
• L'OMC a remplacé le GATT en 1995 ; le FMI et la Banque mondiale datent de 1944.
• Une multinationale n'est pas une organisation internationale : c'est une entreprise privée.""",
questions=[
(1, "La mondialisation est :", "l'intégration progressive des économies dans un espace mondial d'échanges", "la fermeture des frontières commerciales", "le retour à l'autosuffisance de chaque village", "la création d'un gouvernement mondial unique",
 "Elle repose sur la multiplication des flux de marchandises, de capitaux, de personnes et d'informations."),
(1, "Une firme multinationale est :", "une entreprise qui possède des filiales dans plusieurs pays", "une organisation créée par plusieurs États", "un syndicat de travailleurs de différents pays", "une banque centrale régionale",
 "C'est un acteur privé majeur de la mondialisation."),
(2, "Quelle organisation a remplacé le GATT en 1995 ?", "l'Organisation mondiale du commerce (OMC)", "le Fonds monétaire international (FMI)", "l'Organisation des Nations unies (ONU)", "l'Union africaine (UA)",
 "L'OMC, créée en 1995, veille à la libéralisation des échanges commerciaux."),
(2, "Le FMI et la Banque mondiale ont été créés en 1944 à :", "Bretton Woods", "Berlin", "Genève", "Lomé",
 "Ces institutions sont nées de la conférence de Bretton Woods (États-Unis)."),
(2, "Quel facteur technique a rendu les échanges d'informations instantanés ?", "Internet et les satellites", "la machine à vapeur", "les caravanes transsahariennes", "le télégraphe optique",
 "Les TIC ont fait du monde un « village planétaire »."),
(2, "Quels ensembles forment la Triade ?", "l'Amérique du Nord, l'Europe et l'Asie orientale", "l'Afrique, l'Amérique du Sud et l'Océanie", "la CEDEAO, l'UEMOA et l'UA", "la Chine, l'Inde et le Brésil",
 "Ces trois pôles concentrent l'essentiel des richesses et des échanges.", "hg1-triade"),
(3, "Quel moyen de transport a fortement réduit le coût du transport maritime des marchandises ?", "le porte-conteneurs", "la pirogue", "la caravelle", "le dirigeable",
 "Les conteneurs standardisés facilitent et accélèrent les chargements."),
(3, "Lequel de ces faits historiques est un facteur ancien de la mondialisation ?", "la traite atlantique", "la création d'Internet", "la fondation de l'OMC", "le lancement des téléphones mobiles",
 "Dès le XVIe siècle, la traite relie l'Europe, l'Afrique et les Amériques."),
(3, "En quelle année a été créée la CEDEAO ?", "1975", "1944", "1995", "2002",
 "La CEDEAO a été fondée à Lagos en 1975."),
(3, "Quel est le rôle des États dans la mondialisation ?", "négocier des accords commerciaux et attirer les investissements", "aucun rôle, seules les entreprises agissent", "interdire toute importation", "fixer les prix de toutes les entreprises du monde",
 "Les États restent des acteurs essentiels par leurs choix politiques et économiques."),
(4, "Pourquoi l'ouverture de la Chine après 1978 a-t-elle accéléré la mondialisation ?", "elle a intégré au marché mondial un immense réservoir de main-d'œuvre et de consommateurs", "elle a fermé le commerce asiatique", "elle a provoqué la disparition des multinationales", "elle a mis fin au commerce maritime",
 "La Chine est devenue « l'atelier du monde » et un grand marché."),
(4, "Laquelle de ces organisations est un regroupement régional favorisant la libre circulation en Afrique de l'Ouest ?", "la CEDEAO", "l'OMC", "le FMI", "la Banque mondiale",
 "La CEDEAO vise la libre circulation des personnes et des biens entre ses membres."),
]),

dict(
nom="Les conséquences de la mondialisation",
fiche="""## Les manifestations
• Flux de marchandises : le commerce mondial augmente beaucoup plus vite que la production.
• Flux de capitaux : investissements directs à l'étranger (IDE), échanges boursiers.
• Flux de personnes : migrations de travail, tourisme international, étudiants.
• Flux d'informations : Internet, réseaux sociaux, médias mondiaux.
• Diffusion culturelle : modes de consommation communs (marques, musique, cinéma, sport), place dominante de l'anglais.

## Les effets positifs
• Croissance du commerce et de la production mondiale ; accès à des produits plus nombreux et moins chers.
• Émergence de nouveaux pôles : les nouveaux pays industrialisés (Corée du Sud, Taïwan) puis les pays émergents (Chine, Inde, Brésil).
• Délocalisations : création d'emplois dans certains pays du Sud ; transferts de technologies.
• Diffusion rapide des connaissances ; coopération internationale face aux crises (santé, climat).

## Les effets négatifs
• Une mondialisation inégale : la Triade concentre l'essentiel des échanges et des investissements ; l'Afrique ne représente qu'une faible part du commerce mondial (environ 3 %).
• Dépendance des pays du Sud qui exportent surtout des matières premières (comme le cacao ivoirien) dont les prix varient : détérioration des termes de l'échange.
• Chômage dans les régions industrielles des pays riches, à cause des délocalisations.
• Propagation rapide des crises (crise financière de 2008, pandémie de Covid-19).
• Uniformisation culturelle, menace sur les cultures locales ; atteintes à l'environnement (transports, surexploitation des ressources).

## Les réponses
• Regroupements régionaux pour peser davantage : UEMOA, CEDEAO, Union africaine, ZLECAf.
• Transformation locale des matières premières (par exemple, transformer davantage le cacao en Côte d'Ivoire).
• Commerce équitable, mouvements altermondialistes, régulation par les États et les organisations internationales.

## Pièges à éviter
• La mondialisation n'a pas que des effets positifs ou que des effets négatifs : il faut nuancer.
• Délocaliser = transférer une activité vers un pays où les coûts sont plus bas.""",
questions=[
(1, "Une délocalisation est :", "le transfert d'une activité vers un pays où les coûts sont plus faibles", "la création d'une entreprise dans son village natal", "la fermeture définitive d'une frontière", "l'importation de produits agricoles",
 "Les entreprises délocalisent pour réduire leurs coûts de production, notamment salariaux."),
(1, "Lequel de ces éléments est un flux de la mondialisation ?", "les investissements directs à l'étranger", "l'agriculture d'autosubsistance", "l'artisanat destiné au village", "la chasse traditionnelle",
 "Les flux de capitaux, comme les IDE, relient les économies du monde."),
(2, "Quels ensembles concentrent l'essentiel des échanges mondiaux ?", "les pôles de la Triade", "les pays les moins avancés", "les États insulaires du Pacifique", "les pays du Sahel",
 "Amérique du Nord, Europe et Asie orientale dominent les échanges et les investissements.", "hg1-triade"),
(2, "Quelle part approximative du commerce mondial revient à l'Afrique ?", "environ 3 %", "environ 30 %", "environ 50 %", "environ 75 %",
 "L'Afrique reste marginalisée dans les échanges mondiaux."),
(2, "Lequel de ces effets de la mondialisation est positif ?", "l'émergence de nouveaux pays industrialisés", "la propagation rapide des crises", "le chômage lié aux délocalisations", "l'uniformisation des cultures",
 "Des pays comme la Corée du Sud ou la Chine ont profité de l'ouverture des échanges."),
(3, "Pourquoi les pays exportateurs de matières premières sont-ils fragiles dans la mondialisation ?", "parce que les prix des matières premières varient fortement sur les marchés mondiaux", "parce qu'ils n'ont aucun client à l'étranger", "parce qu'ils produisent trop de biens industriels", "parce que les matières premières sont interdites à l'exportation",
 "Une baisse des cours du cacao ou du café réduit brutalement leurs recettes."),
(3, "La détérioration des termes de l'échange signifie que :", "les prix des produits exportés baissent par rapport à ceux des produits importés", "les exportations deviennent plus chères que les importations", "les échanges commerciaux disparaissent", "les droits de douane sont supprimés",
 "Le pays doit exporter davantage pour acheter la même quantité de produits importés."),
(3, "Quelle crise illustre la propagation rapide des crises dans un monde mondialisé ?", "la crise financière de 2008", "la crise marocaine de 1905", "la grande famine médiévale", "la crise des Sudètes de 1938",
 "Partie des États-Unis, la crise de 2008 a touché très vite le monde entier."),
(3, "Laquelle de ces conséquences touche les régions industrielles des pays riches ?", "le chômage dû aux délocalisations", "la découverte de nouvelles matières premières", "l'explosion démographique", "l'arrivée massive d'usines venues d'Asie",
 "Des usines ferment et partent vers des pays où la main-d'œuvre coûte moins cher."),
(2, "L'uniformisation culturelle désigne :", "la diffusion de modes de vie et de consommation identiques dans le monde", "la protection des langues locales", "le retour aux traditions de chaque peuple", "l'interdiction de la musique étrangère",
 "Marques, films et musiques mondiales peuvent menacer les cultures locales."),
(4, "Quelle stratégie permet à la Côte d'Ivoire de mieux profiter de la mondialisation ?", "transformer davantage ses matières premières sur place", "exporter uniquement du cacao brut", "fermer totalement ses frontières", "abandonner l'agriculture",
 "La transformation locale crée des emplois et augmente la valeur des exportations."),
(4, "Quel jugement nuancé peut-on porter sur la mondialisation ?", "elle crée des richesses mais les répartit de façon inégale", "elle ne profite qu'à l'Afrique", "elle n'a aucun effet sur les pays pauvres", "elle a supprimé toutes les inégalités",
 "Elle stimule la croissance mondiale tout en accentuant certaines inégalités."),
]),

dict(
nom="Révision de l'année",
fiche="""## Histoire : repères essentiels
• Capitalisme : propriété privée, libre entreprise, profit ; libéralisme (Adam Smith) contre socialisme (Marx).
• 1re révolution industrielle (Angleterre, charbon, vapeur, textile) ; 2e (Allemagne, États-Unis, électricité, pétrole, chimie).
• Conférence de Berlin (1884-1885, Bismarck) : règles du partage de l'Afrique (occupation effective).
• Indirect rule (britannique) / administration directe (française, AOF, capitale Dakar à partir de 1902).
• Côte d'Ivoire : colonie le 10 mars 1893 (Binger) ; pénétration pacifique (1893-1908) puis manière forte (Angoulvant, 1908-1920) ; résistances (Samory, Baoulé, Gouro, Abbey, Lobi…) ; économie de traite ; travail forcé aboli en 1946.
• 1914-1918 : Sarajevo (28 juin 1914), alliances, armistice (11 novembre 1918), traité de Versailles (1919), SDN.
• 1939-1945 : crise de 1929, Hitler (1933), Pologne (1er septembre 1939), Pearl Harbor (1941), capitulations (mai et septembre 1945), ONU.
• Génocides : Herero (1904-1908), Arméniens (1915-1916), Shoah, Tutsi (1994) ; convention de l'ONU (1948).

## Géographie : notions essentielles
• Côte d'Ivoire (RGPH 2021) : 29,4 millions d'habitants, 91 hab./km², 2,9 % de croissance par an, 75,6 % de moins de 35 ans, 52,5 % de citadins.
• Monde : 1 milliard vers 1800, 8 milliards en 2022 ; transition démographique ; politiques natalistes / antinatalistes.
• Urbanisation : rapide au Sud (Abidjan macrocéphale) ; ancienne en France (périurbanisation, mégalopole).
• Administration : déconcentration (préfet nommé) / décentralisation (maire élu) ; 31 régions, 201 communes.
• Aménagement : AVB (Kossou), ARSO (San-Pédro), Yamoussoukro capitale politique (1983).
• Mondialisation : facteurs (TIC, transports, OMC), acteurs (multinationales, États), Triade ; effets positifs et négatifs.

## Méthode
• Commentaire de document : présenter (nature, auteur, date), dégager l'idée générale, expliquer, conclure.
• Calculs : densité = population ÷ superficie ; accroissement naturel = natalité − mortalité.

## Pièges fréquents
• Armistice (1918) ≠ traité de Versailles (1919).
• Cause profonde ≠ cause immédiate (prétexte).
• Déconcentration ≠ décentralisation.""",
questions=[
(1, "Quel système économique repose sur la propriété privée et la recherche du profit ?", "le capitalisme", "le socialisme", "le féodalisme", "l'économie de subsistance",
 "Le capitalisme s'appuie sur la libre entreprise et la libre concurrence."),
(2, "La conférence de Berlin (1884-1885) a principalement :", "fixé les règles du partage de l'Afrique entre Européens", "accordé l'indépendance aux colonies africaines", "mis fin à la Première Guerre mondiale", "créé l'Organisation des Nations unies",
 "Elle impose notamment le principe de l'occupation effective."),
(2, "Quelle politique coloniale a été menée en Côte d'Ivoire par le gouverneur Angoulvant ?", "la « manière forte »", "la pénétration pacifique", "l'indirect rule", "la décolonisation",
 "À partir de 1908, Angoulvant impose la conquête par les armes.", "hg1-conquete-ci"),
(2, "Quel traité met fin officiellement à la Première Guerre mondiale avec l'Allemagne ?", "le traité de Versailles (1919)", "l'armistice de Rethondes (1918)", "les accords de Munich (1938)", "l'Acte général de Berlin (1885)",
 "L'armistice arrête les combats ; le traité de Versailles fixe la paix."),
(3, "Quelle série de dates est dans l'ordre chronologique ?", "Berlin (1885) – Sarajevo (1914) – crise de 1929 – Pearl Harbor (1941)", "Sarajevo (1914) – Berlin (1885) – Pearl Harbor (1941) – crise de 1929", "crise de 1929 – Berlin (1885) – Sarajevo (1914) – Pearl Harbor (1941)", "Pearl Harbor (1941) – crise de 1929 – Sarajevo (1914) – Berlin (1885)",
 "1885 < 1914 < 1929 < 1941."),
(2, "Le génocide des Tutsi du Rwanda a été perpétré en :", "1994", "1915", "1944", "1975",
 "Environ 800 000 personnes ont été tuées d'avril à juillet 1994."),
(2, "Selon le recensement de 2021, quelle part des Ivoiriens vit en ville ?", "un peu plus de la moitié (52,5 %)", "moins d'un quart (20 %)", "presque tous (90 %)", "environ un tiers (33 %)",
 "52,5 % de la population ivoirienne est urbaine."),
(3, "Une population de 600 000 habitants sur 12 000 km² a une densité de :", "50 hab./km²", "20 hab./km²", "500 hab./km²", "5 hab./km²",
 "600 000 ÷ 12 000 = 50 habitants par km²."),
(3, "Un maire est un responsable :", "élu, dans le cadre de la décentralisation", "nommé, dans le cadre de la déconcentration", "désigné par le gouverneur de la BCEAO", "nommé par le chef de canton",
 "La commune est une collectivité décentralisée dirigée par des élus.", "hg1-admin-ci"),
(3, "Quelle réalisation est associée à l'ARSO ?", "le port de San-Pédro", "le barrage de Kossou", "le canal de Vridi", "le chemin de fer Abidjan-Niger",
 "L'ARSO devait mettre en valeur le Sud-Ouest grâce au port de San-Pédro.", "hg1-carte-amenagement-ci"),
(4, "Quel lien peut-on établir entre la révolution industrielle et la mondialisation ?", "l'industrie a multiplié les échanges et intégré les colonies dans un marché mondial", "la révolution industrielle a supprimé le commerce international", "la mondialisation a précédé l'invention de l'écriture", "l'industrie a mis fin à la colonisation dès 1850",
 "Besoins en matières premières et en débouchés ont développé les échanges à l'échelle mondiale."),
(4, "Quelle affirmation sur la croissance démographique est juste ?", "les pays en développement ont une population plus jeune que les pays développés", "l'Europe a la croissance démographique la plus forte du monde", "la population mondiale diminue depuis 1950", "l'Afrique a terminé sa transition démographique",
 "Forte natalité et base large de la pyramide caractérisent les pays en développement.", "hg1-pyramides"),
]),
]
