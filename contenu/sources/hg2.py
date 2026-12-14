NIVEAU, MATIERE = "2nde A", "Histoire-Géographie"
NIVEAUX = ["2nde A", "2nde C"]

CHAPITRES = [
dict(
nom="L'histoire et la formation du citoyen",
fiche="""## Qu'est-ce que l'histoire ?
• L'histoire est la science qui étudie le passé des sociétés humaines à partir de traces (sources).
• Elle commence avec l'invention de l'écriture, vers −3000 (Mésopotamie, Égypte). Avant, c'est la préhistoire.
• L'historien établit des faits, les date, les explique et les replace dans leur contexte.

## Les repères du temps
• Un siècle = 100 ans ; un millénaire = 1 000 ans. Le Ier siècle va de l'an 1 à l'an 100 ; le XXIe siècle de 2001 à 2100.
• Pour trouver le siècle d'une année : on prend le nombre de centaines et on ajoute 1 (1789 → XVIIIe siècle), sauf pour les années « rondes » (1900 → XIXe siècle).
• Av. J.-C. : on compte à rebours avant l'an 1. Il n'y a pas d'année zéro.

## Les quatre grandes périodes (découpage classique)
[[schema:hg2-periodes-histoire|Les quatre grandes périodes de l'histoire]]
• Antiquité : de l'écriture (vers −3000) à la chute de l'Empire romain d'Occident (476).
• Moyen Âge : de 476 à la fin du XVe siècle (1453 ou 1492).
• Temps modernes : de 1492 (arrivée de Christophe Colomb en Amérique) à 1789 (Révolution française).
• Époque contemporaine : de 1789 à nos jours.
• Ce découpage est européen : l'histoire de l'Afrique a ses propres repères (grands empires, traites, colonisation, indépendances).

## À quoi sert l'histoire pour le citoyen ?
• Comprendre le présent par le passé : les problèmes d'aujourd'hui ont des racines anciennes.
• Construire une identité et une mémoire communes (patrimoine, héros, lieux de mémoire).
• Développer l'esprit critique : vérifier une information, distinguer un fait d'une opinion, se méfier des rumeurs et des fausses nouvelles.
• Apprendre la tolérance et la paix en connaissant l'histoire des autres peuples.

## Exemple
« En quel siècle a eu lieu la Révolution française (1789) ? » → 17 centaines, +1 → XVIIIe siècle.

## Pièges à éviter
• L'an 2000 appartient au XXe siècle, pas au XXIe.
• L'histoire n'est pas une simple liste de dates : elle explique les causes et les conséquences.""",
questions=[
(1, "L'histoire est la science qui étudie :", "le passé des sociétés humaines à partir de sources", "uniquement les guerres et les rois", "la formation des roches et du relief", "l'avenir des sociétés humaines",
 "L'histoire étudie le passé des hommes en s'appuyant sur des traces (sources) qu'elle critique."),
(1, "Quel événement marque, par convention, le passage de la préhistoire à l'histoire ?", "l'invention de l'écriture", "la découverte du feu", "la naissance de l'agriculture", "la chute de Rome",
 "L'histoire commence avec l'écriture, vers −3000 en Mésopotamie et en Égypte."),
(1, "Quelle date marque la fin de l'Antiquité et le début du Moyen Âge ?", "476", "1492", "1789", "−3000",
 "476 : chute de l'Empire romain d'Occident.", "hg2-periodes-histoire"),
(2, "L'époque contemporaine commence en :", "1789", "1492", "1453", "1945",
 "Elle débute avec la Révolution française de 1789 et dure jusqu'à nos jours.", "hg2-periodes-histoire"),
(2, "Quel événement ouvre la période des Temps modernes ?", "l'arrivée de Christophe Colomb en Amérique (1492)", "la Révolution française", "la chute de l'Empire romain d'Occident", "la Première Guerre mondiale",
 "Les Temps modernes vont de 1492 à 1789."),
(2, "En quel siècle se situe l'année 1789 ?", "le XVIIIe siècle", "le XVIIe siècle", "le XIXe siècle", "le XVIe siècle",
 "17 centaines + 1 = XVIIIe siècle."),
(3, "À quel siècle appartient l'année 1900 ?", "le XIXe siècle", "le XXe siècle", "le XVIIIe siècle", "le XXIe siècle",
 "Le XIXe siècle va de 1801 à 1900 : les années « rondes » terminent un siècle."),
(3, "Combien d'années séparent l'an 50 av. J.-C. de l'an 50 apr. J.-C. ?", "99 ans", "100 ans", "101 ans", "50 ans",
 "Il n'y a pas d'année zéro : de −50 à −1 puis de 1 à 50, on compte 50 + 50 − 1 = 99 ans."),
(2, "Pourquoi l'étude de l'histoire aide-t-elle à former le citoyen ?", "elle développe l'esprit critique et aide à comprendre le présent", "elle permet de prévoir l'avenir avec certitude", "elle dispense de vérifier les informations", "elle sert seulement à apprendre des dates par cœur",
 "L'histoire apprend à analyser, à vérifier les sources et à comprendre les racines des problèmes actuels."),
(3, "Face à une information choquante partagée sur les réseaux sociaux, le réflexe « d'historien » consiste à :", "rechercher qui en est l'auteur, sa date et la confronter à d'autres sources", "la partager immédiatement pour prévenir tout le monde", "la croire si beaucoup de gens l'ont partagée", "la rejeter sans la lire",
 "Comme pour un document historique, on vérifie l'origine et on croise les sources avant de conclure."),
(4, "Pourquoi le découpage Antiquité / Moyen Âge / Temps modernes / époque contemporaine est-il discuté pour l'Afrique ?", "il repose sur des événements européens qui ne rythment pas l'histoire africaine", "l'Afrique n'a pas d'histoire avant la colonisation", "l'écriture n'a jamais existé en Afrique", "l'Afrique utilise un calendrier sans siècles",
 "Ce découpage est né en Europe ; l'histoire africaine a ses propres repères (empires, traites, colonisation, indépendances). L'écriture existait en Égypte dès −3000."),
]),
dict(
nom="Les méthodes d'étude de l'histoire",
fiche="""## Les sources de l'histoire
L'historien travaille à partir de sources, c'est-à-dire toutes les traces laissées par les hommes.
• Sources non écrites (dites « muettes ») : vestiges archéologiques, outils, ossements, poteries, monuments.
• Sources orales : récits des griots et des traditionnistes, chants, contes, devises, proverbes. Très importantes en Afrique.
• Sources écrites : manuscrits, inscriptions (épigraphie), archives, journaux, lettres, récits de voyageurs.
• Sources iconographiques et audiovisuelles : peintures, photographies (XIXe s.), films et enregistrements sonores (fin XIXe-XXe s.).

## Les sciences auxiliaires de l'histoire
• Archéologie : fouille et étude des vestiges matériels.
• Paléontologie : étude des fossiles. Épigraphie : étude des inscriptions. Numismatique : étude des monnaies.
• Linguistique, ethnologie, anthropologie : langues, coutumes, sociétés.
• Datation : le carbone 14 permet de dater des restes organiques (os, bois, charbon) jusqu'à environ 50 000 ans.

## La démarche de l'historien
[[schema:hg2-demarche-historique|La démarche de l'historien]]
1. Collecter les sources sur le sujet étudié.
2. Critique externe : vérifier l'authenticité du document (auteur, date, lieu, support, original ou copie).
3. Critique interne : examiner le contenu (cohérence, intentions de l'auteur, comparaison avec d'autres sources).
4. Interpréter et rédiger : établir les faits, les expliquer, les replacer dans leur contexte.

## Les limites de chaque source
• Source orale : peut se déformer avec le temps, embellir un héros ou une lignée ; on la croise avec d'autres témoignages et l'archéologie.
• Source écrite : l'auteur peut être partial (propagande, colonisateur, vainqueur).
• Source archéologique : ne « parle » pas ; il faut l'interpréter, et le climat humide détruit beaucoup de restes.

## Exemple
Le récit d'un griot sur la migration d'un peuple est confronté à des fouilles (poteries, tombes) et à des écrits de voyageurs : si les sources concordent, le fait est mieux établi.

## Pièges à éviter
• Critique externe = authenticité du document ; critique interne = valeur de son contenu.
• Une seule source ne suffit pas : l'historien croise toujours ses sources.""",
questions=[
(1, "Le récit d'un griot sur l'histoire d'un royaume est une source :", "orale", "écrite", "archéologique", "audiovisuelle",
 "Les griots transmettent l'histoire par la parole : c'est une source orale."),
(1, "Une hache en pierre retrouvée lors d'une fouille est une source :", "archéologique (non écrite)", "orale", "écrite", "audiovisuelle",
 "Les outils et vestiges matériels sont des sources archéologiques, dites « muettes »."),
(1, "La science qui étudie les monnaies anciennes s'appelle :", "la numismatique", "l'épigraphie", "la paléontologie", "la linguistique",
 "La numismatique étudie les monnaies ; l'épigraphie, les inscriptions."),
(2, "L'épigraphie est l'étude :", "des inscriptions gravées sur la pierre, le métal ou l'argile", "des fossiles d'animaux", "des langues africaines", "des pièces de monnaie",
 "Épigraphie : étude des inscriptions anciennes."),
(2, "Le carbone 14 permet de dater :", "des restes organiques comme des os ou du charbon de bois", "des roches volcaniques de plusieurs millions d'années", "des documents écrits par leur style", "des récits oraux",
 "Le carbone 14 date la matière organique, jusqu'à environ 50 000 ans."),
(2, "Vérifier l'auteur, la date et l'origine d'un document, c'est faire :", "la critique externe", "la critique interne", "la collecte des sources", "l'interprétation",
 "La critique externe porte sur l'authenticité du document.", "hg2-demarche-historique"),
(3, "Examiner si le contenu d'un document est cohérent et le comparer avec d'autres sources, c'est faire :", "la critique interne", "la critique externe", "la datation", "la collecte",
 "La critique interne juge la valeur du contenu.", "hg2-demarche-historique"),
(2, "Quelle est la première étape de la démarche de l'historien ?", "collecter les sources", "rédiger la conclusion", "faire la critique interne", "publier un livre",
 "On rassemble d'abord les sources, puis on les critique avant d'interpréter.", "hg2-demarche-historique"),
(3, "Quelle est la principale limite d'une source orale ?", "elle peut se déformer ou embellir les faits au fil des générations", "elle est toujours fausse", "elle ne concerne que l'Europe", "elle ne peut jamais être croisée avec d'autres sources",
 "La mémoire orale est précieuse mais évolue ; on la confronte à l'archéologie et aux écrits."),
(3, "Pourquoi les sources orales sont-elles particulièrement importantes pour l'histoire de l'Afrique de l'Ouest ?", "beaucoup de sociétés y ont transmis leur histoire surtout par la parole", "aucune source écrite n'existe sur l'Afrique", "elles sont plus fiables que l'archéologie", "elles n'ont pas besoin d'être critiquées",
 "De nombreuses sociétés africaines confiaient leur mémoire aux griots et traditionnistes ; ces récits doivent quand même être critiqués."),
(4, "Un récit de voyage écrit par un administrateur colonial sur un royaume africain doit être utilisé avec prudence car :", "son auteur peut avoir un regard partial lié à sa position", "un document écrit est toujours un faux", "les administrateurs ne savaient pas écrire", "il est rédigé en langue française",
 "La critique interne tient compte des intentions et préjugés de l'auteur ; on croise avec d'autres sources."),
]),
dict(
nom="Les techniques du devoir en histoire-géographie",
fiche="""## Deux exercices principaux
• La dissertation : on répond à un sujet par un texte argumenté et organisé.
• Le commentaire de document : on présente, analyse et juge un document (texte, carte, graphique, image).

## La dissertation
1. Analyser le sujet : définir les mots clés, repérer les limites dans le temps et l'espace, trouver la problématique (la question centrale).
2. Mobiliser ses connaissances (au brouillon) et choisir un plan :
• chronologique (étapes dans le temps) ;
• thématique ou analytique (causes, manifestations, conséquences) ;
• comparatif (ressemblances, différences).
3. Rédiger :
• Introduction : amener le sujet, poser la problématique, annoncer le plan.
• Développement : 2 ou 3 parties, chacune avec des idées illustrées d'exemples précis (dates, lieux, chiffres).
• Conclusion : bilan qui répond à la problématique, puis ouverture.

## Le commentaire de document
1. Présenter le document : nature (texte, carte…), auteur, date, source, contexte historique, idée générale.
2. Analyser : expliquer les idées du document en s'appuyant sur ses connaissances (sans le recopier).
3. Apprécier : intérêt et limites du document (portée, partialité de l'auteur).

## Méthode : bien lire une consigne
• « Décrire » : dire ce qu'on voit. « Expliquer » : donner les causes. « Montrer » : prouver par des exemples.
• Toujours citer le document avec des guillemets et indiquer les lignes.

## Exemple d'introduction
Sujet : « La démocratie athénienne au Ve siècle av. J.-C. »
→ Amener : Athènes, cité grecque, invente un régime nouveau. → Problème : comment fonctionne cette démocratie et quelles sont ses limites ? → Plan : I. Les institutions ; II. Une démocratie limitée.

## Pièges à éviter
• Le hors-sujet : parler d'une autre période ou d'un autre lieu.
• La paraphrase : répéter le document sans l'expliquer.
• L'anachronisme : attribuer à une époque ce qui appartient à une autre.
• Le plagiat : recopier un texte sans le dire.""",
questions=[
(1, "Les trois grandes parties d'une dissertation sont :", "introduction, développement, conclusion", "titre, légende, échelle", "présentation, résumé, opinion", "question, réponse, signature",
 "Toute dissertation comporte une introduction, un développement et une conclusion."),
(1, "Répéter les phrases du document sans les expliquer s'appelle :", "la paraphrase", "l'analyse", "la problématique", "l'ouverture",
 "La paraphrase est une erreur : il faut expliquer le document avec ses connaissances."),
(2, "Dans l'introduction d'une dissertation, on doit :", "amener le sujet, poser la problématique et annoncer le plan", "donner la réponse finale et une ouverture", "recopier le sujet trois fois", "raconter toute l'histoire en détail",
 "L'introduction présente le sujet, la question centrale et le plan suivi."),
(2, "La problématique d'un sujet est :", "la question centrale à laquelle le devoir doit répondre", "la liste des dates du cours", "le titre de la conclusion", "le nom de l'auteur du document",
 "On la dégage en analysant les mots clés et les limites du sujet."),
(2, "Un plan qui suit les étapes successives d'un événement dans le temps est un plan :", "chronologique", "comparatif", "dialectique", "géographique",
 "Le plan chronologique suit l'ordre du temps."),
(3, "Un plan « causes, manifestations, conséquences » est un plan :", "thématique (analytique)", "chronologique", "comparatif", "alphabétique",
 "Il organise les idées par thèmes logiques et non par dates."),
(2, "Dans la présentation d'un document, on ne cherche PAS :", "l'opinion personnelle de l'élève sur l'auteur", "la nature du document", "l'auteur et la date", "le contexte historique",
 "La présentation est objective : nature, auteur, date, source, contexte, idée générale."),
(3, "Dire que les Athéniens du Ve siècle av. J.-C. votaient par téléphone serait :", "un anachronisme", "une paraphrase", "une problématique", "une critique externe",
 "Attribuer à une époque un objet ou une idée d'une autre époque est un anachronisme."),
(3, "Quel est le rôle de la conclusion ?", "faire le bilan en répondant à la problématique, puis ouvrir sur une autre question", "annoncer le plan du devoir", "présenter la nature du document", "ajouter des idées nouvelles qui n'ont pas été développées",
 "La conclusion répond à la question posée et peut s'ouvrir vers un sujet voisin."),
(3, "Écrire sur la traite atlantique alors que le sujet porte sur la démocratie athénienne, c'est :", "faire un hors-sujet", "faire une ouverture", "faire une critique interne", "faire un plan comparatif",
 "Sortir des limites du sujet est un hors-sujet, sanctionné même si les connaissances sont justes."),
(4, "Dans un commentaire, l'étape « apprécier le document » consiste à :", "montrer son intérêt et ses limites, par exemple la partialité de l'auteur", "le recopier en entier", "donner uniquement son titre", "dire s'il est beau ou laid",
 "On juge la portée historique du document et ses limites."),
]),
dict(
nom="La révolution néolithique en Côte d'Ivoire",
fiche="""## Le néolithique : définition
• Le néolithique (« âge de la pierre nouvelle » ou pierre polie) est la dernière période de la préhistoire.
• Il commence vers −10 000 au Proche-Orient. En Afrique de l'Ouest et en Côte d'Ivoire, il apparaît plus tardivement, sur plusieurs millénaires avant notre ère.
• On parle de « révolution » car le mode de vie change profondément : l'homme devient producteur de sa nourriture.
[[schema:hg2-frise-prehistoire|Les grandes étapes de la préhistoire]]

## Les grands changements
• Agriculture : culture de plantes locales comme l'igname, le palmier à huile, le colatier, le mil, le sorgho, le riz africain.
• Élevage : petit bétail (chèvres, moutons), puis bovins.
• Sédentarisation : naissance des villages, puis des premières chefferies.
• Artisanat : outils en pierre polie (haches, herminettes), meules, poterie pour cuire et conserver les aliments, tissage.

## Les traces en Côte d'Ivoire
• Haches polies, meules et poteries trouvées dans plusieurs régions : nord (région de Korhogo), centre, ouest et sud (région de Bingerville).
• Sur le littoral, les amas coquilliers (accumulations de coquillages près des lagunes) montrent une occupation ancienne des côtes.

## Les difficultés de la recherche
• Sols acides et climat humide : les os et les matières organiques se conservent mal.
• Forêt dense qui rend les fouilles difficiles ; recherches encore peu nombreuses.
• D'où l'importance de croiser archéologie, sources orales et linguistique.

## Exemple
Une meule en pierre trouvée près d'une poterie indique qu'un groupe broyait des graines et stockait des aliments : il était sédentaire et cultivait.

## Pièges à éviter
• Paléolithique = pierre taillée, chasse-cueillette, nomadisme ; néolithique = pierre polie, agriculture, sédentarité.
• Le néolithique ne commence pas en même temps partout dans le monde.""",
questions=[
(1, "Le néolithique est aussi appelé l'âge de la :", "pierre polie", "pierre taillée", "pierre éclatée", "fonte du fer",
 "Néolithique = « pierre nouvelle », polie ; le paléolithique est l'âge de la pierre taillée."),
(1, "La principale nouveauté du néolithique est :", "la production de nourriture par l'agriculture et l'élevage", "la découverte de l'écriture", "l'invention de la machine à vapeur", "la chasse au mammouth",
 "L'homme devient producteur : il cultive et élève au lieu de seulement chasser et cueillir."),
(1, "Au néolithique, les hommes deviennent :", "sédentaires et vivent dans des villages", "tous nomades", "habitants de grandes villes industrielles", "uniquement chasseurs",
 "L'agriculture oblige à rester près des champs : naissent les villages."),
(2, "Quel objet est typique du néolithique ?", "une hache en pierre polie", "une pièce de monnaie en or", "une lance en fer", "un livre manuscrit",
 "Les haches polies sont caractéristiques ; le fer arrive bien plus tard."),
(2, "À quoi servait la poterie au néolithique ?", "à cuire et conserver les aliments", "à fondre le fer", "à écrire des lois", "à fabriquer des armes",
 "La poterie accompagne l'agriculture : cuisson et stockage des récoltes."),
(2, "Quelle plante a été cultivée très tôt dans la zone forestière d'Afrique de l'Ouest ?", "l'igname", "le blé", "le maïs", "la pomme de terre",
 "L'igname et le palmier à huile sont des plantes locales ; maïs et pomme de terre viennent d'Amérique."),
(2, "Les amas coquilliers trouvés près des lagunes ivoiriennes sont :", "des accumulations de coquillages laissées par des populations anciennes", "des récifs coralliens naturels", "des dépôts de sel modernes", "des mines d'or",
 "Ils témoignent de l'occupation ancienne du littoral par des hommes qui consommaient des coquillages."),
(3, "Pourquoi parle-t-on de « révolution » néolithique ?", "parce que le mode de vie change profondément : agriculture, élevage, sédentarité", "parce qu'il y eut une révolte contre un roi", "parce que la Terre a changé d'orbite", "parce que l'écriture fut inventée",
 "Le passage à la production de nourriture transforme toute la société."),
(3, "Pourquoi les restes humains du néolithique sont-ils rares en Côte d'Ivoire ?", "les sols acides et l'humidité détruisent les os", "il n'y avait pas d'hommes à cette époque", "ils ont tous été transportés en Europe", "le néolithique n'a jamais existé en Afrique",
 "Le climat humide et les sols acides conservent mal les ossements."),
(3, "Une meule trouvée avec des tessons de poterie sur un site suggère que ses habitants :", "broyaient des graines et étaient sédentaires", "étaient des nomades sans abri", "fabriquaient des objets en fer", "vivaient à l'époque coloniale",
 "Meule et poterie indiquent le traitement et le stockage des récoltes, donc une vie sédentaire.", "hg2-frise-prehistoire"),
(4, "Quelle conséquence sociale découle de la sédentarisation et des réserves de nourriture ?", "l'apparition de chefferies et d'une organisation sociale plus hiérarchisée", "la disparition de toute forme d'autorité", "la fin immédiate des échanges", "l'abandon de la poterie",
 "Les surplus et les villages favorisent des chefs, des spécialistes et des échanges."),
]),
dict(
nom="Les peuples de Côte d'Ivoire : diversité et unité",
fiche="""## Une population très diverse
• La Côte d'Ivoire compte plus de 60 ethnies, regroupées en quatre grands groupes culturels et linguistiques.
• Certains peuples sont installés depuis très longtemps (populations anciennes de la forêt et du littoral) ; d'autres sont arrivés surtout du XVe au XVIIIe siècle.
[[schema:carte-groupes-ethniques|Les grands groupes ethniques (simplifié)]]

## Les quatre grands groupes
• Les Mandé : au nord-ouest, les Mandé du Nord (Malinké, Dioula), venus de l'empire du Mali ; à l'ouest, les Mandé du Sud (Dan ou Yacouba, Gouro, Toura, Gagou).
• Les Gour ou Voltaïques : au nord et au nord-est (Sénoufo, Koulango, Lobi, Lorhon).
• Les Krou : au sud-ouest (Bété, Wè, Dida, Godié, Néyo, Kroumen).
• Les Akan : à l'est et au centre. Akan du centre et de l'est (Baoulé, Agni, Abron) et Akan lagunaires (Ébrié, Adioukrou, Attié, Abbey, Alladian, Avikam…).

## Les migrations et leurs causes
• Causes politiques : guerres, querelles de succession (ex. : vers le milieu du XVIIIe siècle, la reine Abla Pokou conduit les Baoulé depuis le pays ashanti, dans l'actuel Ghana).
• Causes économiques : recherche de terres fertiles, de gibier, commerce de l'or et de la cola.
• Causes sociales et religieuses : conflits, expansion de l'islam au nord, recherche de sécurité.
• Au nord, le royaume de Kong (début du XVIIIe siècle) est un grand centre commercial et religieux dioula.

## Les facteurs d'unité
• Brassage et mariages entre peuples ; échanges commerciaux.
• Alliances interethniques et parenté à plaisanterie (toukpê), qui désamorcent les conflits par l'humour.
• Langue française commune et dioula comme langue d'échanges ; école ; frontières communes héritées de la colonisation.

## Exemple
Les Baoulé, venus de l'est, se sont installés au centre en se mêlant à des populations déjà présentes : la diversité est le résultat de rencontres.

## Pièges à éviter
• Les Baoulé et les Agni sont des Akan, pas des Krou.
• Les Sénoufo appartiennent au groupe Gour (voltaïque), pas au groupe Mandé.""",
questions=[
(1, "Combien de grands groupes culturels distingue-t-on habituellement parmi les peuples de Côte d'Ivoire ?", "4", "2", "10", "60",
 "Akan, Krou, Mandé et Gour (voltaïques) ; ils regroupent plus de 60 ethnies.", "carte-groupes-ethniques"),
(1, "Les Baoulé appartiennent au groupe :", "Akan", "Krou", "Mandé", "Gour",
 "Les Baoulé, comme les Agni et les Abron, sont des Akan."),
(1, "Les Sénoufo appartiennent au groupe :", "Gour (voltaïque)", "Akan", "Krou", "Mandé du Sud",
 "Les Sénoufo vivent au nord, notamment autour de Korhogo, et sont des Gour."),
(2, "Les Bété et les Dida appartiennent au groupe :", "Krou", "Akan", "Mandé du Nord", "Gour",
 "Le groupe Krou est installé au sud-ouest.", "carte-groupes-ethniques"),
(2, "Dans quelle partie du pays se trouvent surtout les peuples krou ?", "le sud-ouest", "le nord-est", "le centre", "l'extrême nord",
 "Les Krou occupent le sud-ouest forestier.", "carte-groupes-ethniques"),
(2, "Les Dan (Yacouba) et les Gouro appartiennent au groupe :", "Mandé du Sud", "Mandé du Nord", "Akan lagunaire", "Gour",
 "Les Mandé du Sud vivent à l'ouest et au centre-ouest."),
(2, "Les Ébrié et les Adioukrou sont des :", "Akan lagunaires", "Krou", "Gour", "Mandé du Nord",
 "Ils vivent autour des lagunes du sud-est."),
(2, "Selon la tradition, la reine Abla Pokou a conduit la migration des :", "Baoulé", "Sénoufo", "Bété", "Malinké",
 "Vers le milieu du XVIIIe siècle, Abla Pokou mène les Baoulé du pays ashanti vers le centre de l'actuelle Côte d'Ivoire."),
(3, "Laquelle de ces causes est une cause POLITIQUE de migration ?", "une querelle de succession au trône", "la recherche de terres fertiles", "le commerce de la cola", "la recherche de gibier",
 "Les querelles de succession et les guerres sont des causes politiques ; les autres sont économiques."),
(3, "La parenté à plaisanterie (toukpê) contribue à l'unité nationale car :", "elle permet de se moquer gentiment de l'autre et désamorce les conflits", "elle interdit les mariages entre ethnies", "elle oblige chaque peuple à rester sur ses terres", "elle impose une seule langue",
 "Ces alliances créent des liens de solidarité et de non-agression entre peuples."),
(4, "Quelle affirmation est exacte sur le peuplement de la Côte d'Ivoire ?", "il résulte de la rencontre de populations anciennes et de migrations surtout du XVe au XVIIIe siècle", "tous les peuples sont venus ensemble d'une même région en une seule migration", "aucun peuple n'est venu de l'extérieur", "le peuplement date uniquement de la colonisation",
 "Les peuples se sont mêlés au fil des siècles : la diversité actuelle est le fruit de ces rencontres."),
]),
dict(
nom="La préhistoire en Afrique et dans le reste du monde",
fiche="""## Définition et cadre
• La préhistoire est la période qui va de l'apparition des premiers humains à l'invention de l'écriture (vers −3000).
• Elle se situe à l'ère quaternaire, marquée par une alternance de périodes glaciaires et plus chaudes.
• Elle se divise en paléolithique (pierre taillée) et néolithique (pierre polie). En Afrique, vient ensuite l'âge des métaux.
[[schema:hg2-frise-prehistoire|Les grandes étapes de la préhistoire]]

## L'Afrique, berceau de l'humanité
• Les plus anciens fossiles d'hominidés ont été trouvés en Afrique : Toumaï (Tchad, environ 7 millions d'années), Lucy, une australopithèque (Éthiopie, environ 3,2 millions d'années).
• Homo habilis (environ 2,5 millions d'années) fabrique les premiers outils en pierre taillée (gorges d'Olduvai, Tanzanie).
• Homo erectus quitte l'Afrique et peuple l'Asie et l'Europe ; il maîtrise le feu.
• Homo sapiens apparaît en Afrique il y a environ 300 000 ans, puis se répand sur toute la Terre. En Europe, on l'appelle souvent « homme de Cro-Magnon ».
• D'autres humains ont existé ailleurs, comme l'homme de Néandertal en Europe.

## Le paléolithique
• Les hommes sont nomades : chasse, pêche, cueillette.
• Outils en pierre taillée (galets aménagés, bifaces), maîtrise du feu, abris sous roche.
• Premières formes d'art : peintures et gravures rupestres (Sahara, Afrique australe, grottes d'Europe).

## Le néolithique et les échanges
• Agriculture, élevage, villages, poterie (vers −10 000 au Proche-Orient).
• Le Sahara, autrefois humide (lacs, girafes, éléphants peints sur les rochers), s'assèche peu à peu : les populations migrent vers le sud et le Nil.

## Exemple
Les peintures du Tassili (Algérie) montrent des troupeaux de bœufs : le Sahara était jadis vert et habité par des éleveurs.

## Pièges à éviter
• Lucy n'est pas un Homo sapiens, mais une australopithèque.
• Le paléolithique a été le plus long : il couvre plus de 95 % de la préhistoire.""",
questions=[
(1, "La préhistoire se termine avec :", "l'invention de l'écriture", "l'invention de l'agriculture", "la maîtrise du feu", "l'apparition de Lucy",
 "Après l'écriture (vers −3000) commence l'histoire."),
(1, "Pourquoi dit-on que l'Afrique est le berceau de l'humanité ?", "les plus anciens fossiles d'hominidés y ont été découverts", "l'écriture y a été inventée en premier", "elle est le plus grand continent", "les hommes n'ont jamais quitté l'Afrique",
 "Toumaï, Lucy, Homo habilis… les plus anciens restes humains sont africains."),
(1, "Le paléolithique est l'âge de la :", "pierre taillée", "pierre polie", "fonte du bronze", "poterie",
 "Paléolithique = « pierre ancienne », taillée.", "hg2-frise-prehistoire"),
(2, "Lucy, découverte en Éthiopie, est :", "une australopithèque d'environ 3,2 millions d'années", "une Homo sapiens d'environ 30 000 ans", "une femme de Néandertal", "une reine égyptienne",
 "Lucy est une australopithèque découverte en 1974 en Éthiopie."),
(2, "Quel humain fabrique les premiers outils en pierre taillée, notamment à Olduvai (Tanzanie) ?", "Homo habilis", "Homo sapiens", "l'homme de Néandertal", "l'homme de Cro-Magnon",
 "Homo habilis, « l'homme habile », vers 2,5 millions d'années, est traditionnellement associé aux premiers outils taillés."),
(2, "Au paléolithique, les hommes vivent principalement :", "de chasse, de pêche et de cueillette", "d'agriculture et d'élevage", "du commerce maritime", "de l'industrie",
 "Ils sont nomades et suivent le gibier.", "hg2-frise-prehistoire"),
(2, "Où l'espèce Homo sapiens est-elle apparue ?", "en Afrique", "en Europe", "en Amérique", "en Australie",
 "Homo sapiens apparaît en Afrique il y a environ 300 000 ans, puis peuple le monde."),
(3, "Les peintures rupestres du Sahara représentant des girafes et des bœufs prouvent que :", "le Sahara était autrefois plus humide et habité", "le Sahara a toujours été un désert vide", "les girafes vivent dans le désert", "ces peintures datent du XXe siècle",
 "Le Sahara a connu des phases humides avant de s'assécher."),
(3, "Quel humain est le premier à sortir d'Afrique et à maîtriser le feu ?", "Homo erectus", "Homo habilis", "Lucy", "Toumaï",
 "Homo erectus peuple l'Asie et l'Europe et maîtrise le feu."),
(3, "Quelle période est la plus longue de la préhistoire ?", "le paléolithique", "le néolithique", "l'âge des métaux", "l'Antiquité",
 "Le paléolithique dure plus de 2 millions d'années ; le néolithique quelques millénaires.", "hg2-frise-prehistoire"),
(4, "Quelle conséquence l'assèchement du Sahara a-t-il eue sur les populations ?", "des migrations vers le sud et vers la vallée du Nil", "la disparition de toute vie humaine en Afrique", "l'invention immédiate de l'écriture au Sahara", "l'arrêt de l'agriculture dans le monde",
 "Les éleveurs et agriculteurs se sont déplacés vers des zones plus humides."),
]),
dict(
nom="La démocratie athénienne",
fiche="""## Athènes, une cité grecque
• Dans l'Antiquité, la Grèce est divisée en cités (polis) indépendantes : une ville et son territoire. Athènes est la plus célèbre.
• Athènes passe de la monarchie à l'aristocratie (pouvoir des riches familles), puis à la démocratie.
• Étapes : réformes de Solon (début du VIe s. av. J.-C.), puis de Clisthène (508-507 av. J.-C.), qui fonde la démocratie. Périclès la renforce au Ve siècle av. J.-C.

## Qui est citoyen ?
• Un homme libre, de plus de 18 ans, né de père athénien (et, à partir de 451 av. J.-C., de mère athénienne aussi).
• Sont exclus : les femmes, les métèques (étrangers libres installés à Athènes) et les esclaves, très nombreux.
• Les citoyens ne sont donc qu'une minorité des habitants (quelques dizaines de milliers d'hommes adultes).

## Les institutions
[[schema:hg2-institutions-athenes|Les institutions de la démocratie athénienne]]
• Ecclésia : assemblée de tous les citoyens, réunie sur la colline de la Pnyx ; vote les lois, la guerre et la paix, élit les stratèges.
• Boulè : conseil de 500 citoyens tirés au sort (50 par tribu) ; prépare les lois.
• Stratèges : 10 magistrats élus pour un an, rééligibles ; commandent l'armée et la flotte.
• Archontes : magistrats tirés au sort, aux fonctions surtout religieuses et judiciaires.
• Héliée : tribunal populaire de 6 000 jurés tirés au sort chaque année.
• Ostracisme : vote pour exiler 10 ans un citoyen jugé dangereux.
• Misthos : indemnité versée aux citoyens pauvres pour qu'ils puissent participer.

## Une démocratie directe mais limitée
• Directe : les citoyens votent eux-mêmes les lois, sans représentants.
• Limitée : exclusion des femmes, des métèques et des esclaves ; domination d'Athènes sur ses alliés.
• Héritage : le mot « démocratie » (pouvoir du peuple), le vote, le tirage au sort, l'égalité devant la loi.

## Pièges à éviter
• Les stratèges sont ÉLUS ; les membres de la Boulè et de l'Héliée sont TIRÉS AU SORT.
• La démocratie athénienne n'est pas une démocratie représentative comme aujourd'hui.""",
questions=[
(1, "Le mot « démocratie » signifie :", "le pouvoir du peuple", "le pouvoir d'un seul", "le pouvoir des riches", "le pouvoir des prêtres",
 "Du grec dêmos (peuple) et kratos (pouvoir)."),
(1, "L'Ecclésia est :", "l'assemblée de tous les citoyens", "le tribunal populaire", "le conseil de 500 membres", "le groupe des 10 chefs militaires",
 "Elle se réunit sur la Pnyx et vote les lois.", "hg2-institutions-athenes"),
(1, "Lequel de ces habitants d'Athènes pouvait être citoyen ?", "un homme libre de plus de 18 ans, né de parents athéniens", "une femme athénienne", "un métèque", "un esclave",
 "Femmes, métèques et esclaves sont exclus de la citoyenneté."),
(2, "Combien de membres compte la Boulè ?", "500", "10", "6 000", "50",
 "500 citoyens tirés au sort, 50 par tribu.", "hg2-institutions-athenes"),
(2, "Comment sont désignés les stratèges ?", "ils sont élus pour un an par l'Ecclésia", "ils sont tirés au sort", "ils héritent de leur charge", "ils sont nommés par un roi",
 "Les 10 stratèges sont élus et rééligibles car leur fonction militaire demande de la compétence.", "hg2-institutions-athenes"),
(2, "L'Héliée est :", "un tribunal populaire de jurés tirés au sort", "l'assemblée qui vote les lois", "le conseil des stratèges", "le temple d'Athéna",
 "6 000 jurés tirés au sort chaque année jugent les affaires.", "hg2-institutions-athenes"),
(2, "Un métèque est, à Athènes :", "un étranger libre installé dans la cité", "un esclave affranchi devenu citoyen", "un magistrat élu", "un prêtre",
 "Il paie des impôts mais ne vote pas."),
(3, "Quel homme politique est considéré comme le fondateur de la démocratie athénienne en 508-507 av. J.-C. ?", "Clisthène", "Périclès", "Alexandre le Grand", "Jules César",
 "Clisthène réorganise les citoyens en 10 tribus ; Périclès renforce la démocratie au Ve siècle."),
(3, "Le misthos a été créé pour :", "permettre aux citoyens pauvres de participer à la vie politique", "payer les esclaves", "financer les Jeux olympiques", "récompenser les stratèges vainqueurs",
 "Cette indemnité compense la journée de travail perdue."),
(3, "L'ostracisme permettait :", "d'exiler pour 10 ans un citoyen jugé dangereux pour la démocratie", "de condamner à mort les esclaves", "d'élire les membres de la Boulè", "d'accorder la citoyenneté aux métèques",
 "On écrivait le nom sur un tesson de poterie (ostrakon)."),
(4, "Pourquoi dit-on que la démocratie athénienne était « directe » mais « limitée » ?", "les citoyens votaient eux-mêmes les lois, mais la majorité des habitants était exclue", "le peuple élisait des députés, mais seulement les riches", "un roi décidait de tout, mais consultait le peuple", "tous les habitants votaient, y compris les esclaves, mais seulement pour élire les stratèges",
 "Pas de représentants, mais femmes, métèques et esclaves n'avaient aucun droit politique."),
]),
dict(
nom="La traite atlantique",
fiche="""## Des traites plus anciennes
• La traite (commerce d'êtres humains réduits en esclavage) existait avant les Européens : traite interne en Afrique (prisonniers de guerre) et traite arabe ou orientale (à travers le Sahara et l'océan Indien), à partir du VIIe siècle.

## La traite atlantique (XVIe-XIXe siècle)
• Après la découverte de l'Amérique (1492), les Européens créent des plantations (canne à sucre, coton, tabac, café) et des mines. Les populations amérindiennes, décimées, ne suffisent pas : ils achètent des captifs en Afrique.
• Acteurs : Portugais d'abord, puis Espagnols, Hollandais, Anglais, Français. Des chefs et marchands africains fournissent les captifs en échange de marchandises.
• Lieux de départ : comptoirs et forts de la côte (Gorée au Sénégal, Elmina au Ghana, Ouidah au Bénin…).

## Le commerce triangulaire
[[schema:commerce-triangulaire|Le commerce triangulaire]]
1. Europe → Afrique : navires chargés de tissus, armes, alcool, pacotille (ports de Nantes, Bordeaux, Liverpool…).
2. Afrique → Amérique : captifs entassés dans les cales (« passage du milieu »), forte mortalité.
3. Amérique → Europe : sucre, café, coton, tabac vendus en Europe.

## Les conséquences
• Pour l'Afrique : environ 12 à 13 millions de personnes déportées à travers l'Atlantique, sans compter les morts lors des captures et des guerres ; dépeuplement, insécurité, guerres de capture, retard économique.
• Pour l'Amérique : diaspora africaine, cultures métissées, économie de plantation esclavagiste.
• Pour l'Europe : enrichissement des ports et des marchands, accumulation de capitaux.

## Résistances et abolitions
• Révoltes à bord des navires, fuite des esclaves (« marronnage »), révolution de Saint-Domingue (1791) qui aboutit à l'indépendance d'Haïti (1804).
• Abolition de la traite par le Royaume-Uni en 1807 ; de l'esclavage par le Royaume-Uni (1833), la France (1848), les États-Unis (1865), le Brésil (1888).

## Pièges à éviter
• La traite atlantique n'est pas la première traite, mais la plus massive en peu de temps.
• Abolir la traite (le commerce) n'est pas abolir l'esclavage (le statut) : ce sont deux étapes différentes.""",
questions=[
(1, "Le commerce triangulaire relie :", "l'Europe, l'Afrique et l'Amérique", "l'Asie, l'Afrique et l'Océanie", "l'Europe, l'Asie et l'Amérique", "l'Afrique, l'Asie et l'Europe uniquement",
 "Les navires font le tour Europe → Afrique → Amérique → Europe.", "commerce-triangulaire"),
(1, "Que transportaient les navires d'Afrique vers l'Amérique ?", "des captifs africains réduits en esclavage", "du sucre et du café", "des armes et de l'alcool", "de l'or européen",
 "C'est la deuxième étape, le « passage du milieu ».", "commerce-triangulaire"),
(2, "Quels produits revenaient d'Amérique vers l'Europe ?", "sucre, café, coton, tabac", "tissus, armes, alcool", "captifs africains", "ivoire et sel",
 "Les produits des plantations étaient vendus en Europe.", "commerce-triangulaire"),
(2, "Pourquoi les Européens ont-ils déporté des Africains en Amérique ?", "pour fournir une main-d'œuvre aux plantations et aux mines", "pour peupler l'Europe", "pour les former dans des écoles", "pour fonder des royaumes africains en Amérique",
 "Les populations amérindiennes avaient été décimées ; les plantations exigeaient beaucoup de bras."),
(2, "L'île de Gorée, lieu de mémoire de la traite, se trouve au :", "Sénégal", "Ghana", "Bénin", "Côte d'Ivoire",
 "Gorée, face à Dakar, est inscrite au patrimoine mondial de l'UNESCO."),
(2, "Combien d'Africains ont été déportés à travers l'Atlantique selon les estimations des historiens ?", "environ 12 à 13 millions", "environ 100 000", "environ 1 milliard", "environ 1 million",
 "Ce chiffre ne compte pas les nombreux morts lors des captures et des guerres en Afrique."),
(3, "En quelle année la France abolit-elle définitivement l'esclavage dans ses colonies ?", "1848", "1789", "1807", "1960",
 "Une première abolition en 1794 fut annulée en 1802 ; l'abolition définitive date de 1848."),
(3, "Quel pays interdit la traite négrière en 1807, puis abolit l'esclavage dans ses colonies en 1833 ?", "le Royaume-Uni", "la France", "le Portugal", "le Brésil",
 "Le Royaume-Uni interdit la traite en 1807, puis l'esclavage en 1833."),
(3, "Quelle révolte d'esclaves aboutit à la création d'un État indépendant en 1804 ?", "la révolution de Saint-Domingue, qui donne naissance à Haïti", "la révolte de Spartacus", "la révolte des Cipayes", "la révolution russe",
 "Commencée en 1791, elle mène à l'indépendance d'Haïti."),
(3, "Quelle conséquence la traite atlantique a-t-elle eue pour l'Afrique ?", "dépeuplement, insécurité et guerres de capture", "un fort enrichissement de toute la population", "l'arrêt de toutes les guerres", "une hausse rapide de la population",
 "Les jeunes adultes, les plus actifs, étaient enlevés ; la chasse aux captifs multipliait les conflits."),
(4, "Quelle différence y a-t-il entre l'abolition de la traite et l'abolition de l'esclavage ?", "la première interdit le commerce des captifs, la seconde libère les personnes déjà esclaves", "ce sont exactement la même chose", "la première libère les esclaves, la seconde interdit les navires", "la seconde concerne seulement l'Afrique",
 "Exemple : le Royaume-Uni interdit la traite en 1807 mais n'abolit l'esclavage qu'en 1833."),
]),
dict(
nom="La géographie : objet et intérêt",
fiche="""## Définition
• La géographie est la science qui étudie l'espace terrestre et les relations entre les hommes et leur milieu.
• Elle cherche à répondre à trois questions : Où ? (localiser) Comment ? (décrire) Pourquoi ? (expliquer).
• Elle étudie surtout l'espace humanisé, c'est-à-dire aménagé et transformé par les sociétés (champs, villes, routes, barrages).

## Les branches de la géographie
• Géographie physique : relief (géomorphologie), climats (climatologie), eaux (hydrologie), végétation et sols (biogéographie).
• Géographie humaine : population, villes (géographie urbaine), campagnes (géographie rurale), activités (géographie économique), territoires et frontières (géographie politique).

## La démarche du géographe
1. Localiser le phénomène (coordonnées, carte).
2. Décrire ce qu'on observe (paysage, chiffres).
3. Expliquer par les facteurs naturels et humains.
4. Comparer avec d'autres espaces et proposer des solutions.

## Les outils du géographe
• Cartes, plans, croquis ; photographies aériennes et images satellites (télédétection).
• GPS et SIG (systèmes d'information géographique, cartes numériques par couches).
• Statistiques, enquêtes de terrain, graphiques.

## L'intérêt de la géographie
• Aménager le territoire : choisir l'emplacement d'une route, d'une école, d'un barrage.
• Prévenir les risques : inondations, glissements de terrain, érosion côtière.
• Protéger l'environnement et comprendre la mondialisation.
• Former le citoyen : se repérer, comprendre son pays et le monde.

## Exemple
Pour construire un nouveau marché à Bouaké, on localise les quartiers peuplés, on décrit les routes et les flux, on explique les besoins : c'est un raisonnement géographique.

## Pièges à éviter
• La géographie ne se limite pas à apprendre les capitales : elle explique l'organisation des espaces.
• La géologie (étude des roches) n'est pas la géographie.""",
questions=[
(1, "La géographie étudie :", "l'espace terrestre et les relations entre les hommes et leur milieu", "uniquement les événements du passé", "les êtres vivants microscopiques", "les étoiles et les galaxies",
 "Elle s'intéresse à l'organisation des espaces par les sociétés."),
(1, "Les trois questions de base du géographe sont :", "Où ? Comment ? Pourquoi ?", "Qui ? Quand ? Combien ?", "Quoi ? Qui ? Quand ?", "Avant ? Pendant ? Après ?",
 "Localiser, décrire, expliquer."),
(1, "L'étude des climats s'appelle :", "la climatologie", "l'hydrologie", "la démographie", "la géomorphologie",
 "La climatologie est une branche de la géographie physique."),
(2, "L'étude des formes du relief s'appelle :", "la géomorphologie", "la climatologie", "la biogéographie", "la cartographie",
 "La géomorphologie étudie montagnes, plateaux, plaines, vallées."),
(2, "Laquelle de ces branches appartient à la géographie HUMAINE ?", "la géographie urbaine", "l'hydrologie", "la climatologie", "la géomorphologie",
 "La géographie urbaine étudie les villes, œuvres humaines."),
(2, "Un « espace humanisé » est un espace :", "aménagé et transformé par les sociétés", "jamais touché par l'homme", "situé uniquement en ville", "recouvert par l'océan",
 "Champs, routes, villes, barrages sont des marques de l'action humaine."),
(2, "Quel outil permet de superposer sur ordinateur plusieurs couches d'informations géographiques ?", "le SIG (système d'information géographique)", "le thermomètre", "la boussole", "le pluviomètre",
 "Le SIG combine relief, routes, population, etc., sur des cartes numériques."),
(3, "Observer la Terre grâce aux images prises par des satellites s'appelle :", "la télédétection", "la paléontologie", "la démographie", "l'épigraphie",
 "La télédétection sert à suivre la déforestation, l'urbanisation, les inondations."),
(3, "Dans la démarche géographique, quelle étape vient après « décrire » ?", "expliquer", "localiser", "collecter les sources orales", "conclure sans preuves",
 "Localiser, décrire, puis expliquer, et enfin comparer."),
(3, "Choisir l'emplacement d'une nouvelle école selon la répartition de la population relève :", "de l'aménagement du territoire", "de la géologie", "de l'histoire ancienne", "de la météorologie",
 "La géographie aide à organiser l'espace au service des habitants."),
(4, "Pourquoi un géographe s'intéresse-t-il à l'érosion côtière à Grand-Lahou ?", "elle menace des habitations et oblige à aménager ou à déplacer des populations", "elle ne concerne que les roches sans impact humain", "elle permet de dater les fossiles", "elle concerne uniquement l'histoire coloniale",
 "La géographie étudie les risques pour les sociétés et les solutions d'aménagement."),
]),
dict(
nom="La planète Terre",
fiche="""## La Terre dans le système solaire
• La Terre est l'une des 8 planètes qui tournent autour du Soleil (depuis 2006, Pluton est classée planète naine). C'est la 3e à partir du Soleil.
• Âge : environ 4,6 milliards d'années. Rayon moyen : environ 6 371 km. Circonférence à l'équateur : environ 40 000 km.
• Superficie : environ 510 millions de km², dont 71 % d'océans et 29 % de terres émergées (« planète bleue »).
• Continents par taille : Asie, Amérique, Afrique (environ 30 millions de km²), Antarctique, Europe, Océanie.

## La structure interne
[[schema:hg2-structure-terre|La structure interne de la Terre]]
• Croûte (5 à 70 km), manteau (supérieur et inférieur), noyau externe liquide et noyau interne solide.

## L'atmosphère
• Composée d'environ 78 % d'azote et 21 % d'oxygène, plus de l'argon, du gaz carbonique et de la vapeur d'eau.
• Couches : troposphère (où se forment les nuages et la pluie), stratosphère (avec la couche d'ozone qui filtre les UV), mésosphère, thermosphère.

## La rotation (sur elle-même)
• D'ouest en est, en environ 24 heures (23 h 56 min par rapport aux étoiles).
• Conséquences : succession des jours et des nuits ; le Soleil « se lève » à l'est ; 24 fuseaux horaires de 15° (360° ÷ 24 h) ; déviation des vents (vers la droite dans l'hémisphère Nord, vers la gauche dans l'hémisphère Sud).
• La Côte d'Ivoire est à l'heure GMT (UTC+0).

## La révolution (autour du Soleil)
[[schema:hg2-saisons-orbite|La révolution de la Terre et les saisons]]
• En 365 jours 6 heures environ, d'où une année bissextile de 366 jours tous les 4 ans.
• L'axe de la Terre est incliné d'environ 23°26' : d'où les saisons et l'inégale durée des jours.
• Solstices (vers le 21 juin et le 21 décembre) ; équinoxes (vers le 21 mars et le 23 septembre), où le jour et la nuit sont égaux partout.

## Exemple résolu
Il est 12 h à Abidjan (0°). Quelle heure est-il à 45° E ? 45 ÷ 15 = 3 fuseaux vers l'est → 12 h + 3 h = 15 h.

## Pièges à éviter
• Rotation = sur elle-même (jour/nuit) ; révolution = autour du Soleil (année, saisons).
• Vers l'est on ajoute des heures, vers l'ouest on en retire.""",
questions=[
(1, "Combien de planètes compte le système solaire ?", "8", "9", "7", "12",
 "Depuis 2006, Pluton est classée planète naine : il reste 8 planètes."),
(1, "Quelle part de la surface terrestre est couverte par les océans ?", "environ 71 %", "environ 29 %", "environ 50 %", "environ 90 %",
 "D'où le surnom de « planète bleue »."),
(1, "La rotation de la Terre sur elle-même provoque :", "la succession des jours et des nuits", "les saisons", "les marées uniquement", "les tremblements de terre",
 "Une rotation dure environ 24 heures."),
(2, "Quel est le gaz le plus abondant de l'atmosphère ?", "l'azote", "l'oxygène", "le gaz carbonique", "l'hydrogène",
 "Environ 78 % d'azote contre 21 % d'oxygène."),
(2, "Quelle couche de l'atmosphère contient la couche d'ozone ?", "la stratosphère", "la troposphère", "la mésosphère", "la croûte",
 "L'ozone de la stratosphère filtre une partie des rayons ultraviolets."),
(2, "Quelle couche interne de la Terre est liquide ?", "le noyau externe", "le noyau interne", "la croûte continentale", "le manteau inférieur",
 "Le noyau externe est liquide ; le noyau interne est solide.", "hg2-structure-terre"),
(2, "Combien de temps dure la révolution de la Terre autour du Soleil ?", "environ 365 jours et 6 heures", "environ 24 heures", "environ 30 jours", "environ 100 ans",
 "Les 6 heures s'additionnent : un jour de plus tous les 4 ans (année bissextile).", "hg2-saisons-orbite"),
(2, "À combien de degrés de longitude correspond un fuseau horaire ?", "15°", "24°", "30°", "1°",
 "360° ÷ 24 heures = 15° par heure."),
(3, "Il est 10 h à Abidjan (longitude 0°). Quelle heure est-il dans une ville située à 60° E ?", "14 h", "6 h", "16 h", "10 h",
 "60 ÷ 15 = 4 fuseaux vers l'est : on ajoute 4 heures."),
(3, "Il est 10 h à Abidjan (0°). Quelle heure est-il à 75° O ?", "5 h", "15 h", "7 h 30", "11 h 15",
 "75 ÷ 15 = 5 fuseaux vers l'ouest : on retire 5 heures."),
(3, "Pourquoi y a-t-il des saisons sur Terre ?", "parce que l'axe de la Terre est incliné pendant sa révolution", "parce que la Terre s'éloigne du Soleil en hiver dans les deux hémisphères", "parce que la Terre tourne sur elle-même", "parce que la Lune cache le Soleil",
 "L'inclinaison d'environ 23°26' fait varier la hauteur du Soleil et la durée du jour.", "hg2-saisons-orbite"),
(4, "Vers le 21 juin, quelle saison commence dans l'hémisphère Sud ?", "l'hiver", "l'été", "le printemps", "aucune, les saisons sont les mêmes partout",
 "Le solstice de juin marque l'été au nord et l'hiver au sud : les saisons sont inversées.", "hg2-saisons-orbite"),
]),
dict(
nom="Les techniques de représentation de la Terre",
fiche="""## Représenter une sphère sur un plan
• Le globe terrestre est la seule représentation fidèle de la Terre, mais il est peu pratique.
• Pour faire une carte plane, on utilise une projection : une méthode mathématique qui « aplatit » la sphère. Toute projection déforme soit les surfaces, soit les formes, soit les distances.
[[schema:hg2-projections|Trois familles de projections]]
• Projection cylindrique (ex. : Mercator) : conserve les angles, utile pour la navigation, mais agrandit fortement les régions proches des pôles (le Groenland paraît aussi grand que l'Afrique, qui est en réalité environ 14 fois plus vaste).
• Projection conique (ex. : Lambert) : bonne pour les latitudes moyennes.
• Projection azimutale (plan tangent) : bonne pour les régions polaires.
• Projections dites équivalentes (ex. : Peters) : conservent les surfaces.

## Les coordonnées géographiques
[[schema:hg2-coordonnees|Latitude et longitude]]
• La latitude : distance angulaire à l'équateur, de 0° à 90° Nord ou Sud, mesurée sur les méridiens ; les parallèles relient les points de même latitude.
• La longitude : distance angulaire au méridien de Greenwich (0°), de 0° à 180° Est ou Ouest.
• Exemple : Abidjan se trouve vers 5°20' N et 4°01' O.

## Les éléments d'une carte
[[schema:hg2-elements-carte|Les éléments indispensables d'une carte]]
• Titre, légende, échelle, orientation (le nord), source et date : c'est l'habillage de la carte.
• Carte topographique (relief, routes, villages) et carte thématique (un sujet : population, climat…).

## L'échelle
• Échelle numérique 1/50 000 : 1 cm sur la carte = 50 000 cm = 500 m sur le terrain.
• Échelle graphique : un segment gradué (elle reste juste si on agrandit la carte).
• Distance réelle = distance sur la carte × dénominateur de l'échelle.
• Une carte à grande échelle (1/10 000) montre un petit espace en détail ; une carte à petite échelle (1/1 000 000) montre un grand espace avec peu de détails.

## Exemple résolu
Sur une carte au 1/200 000, deux villes sont à 6 cm. Distance réelle : 6 × 200 000 = 1 200 000 cm = 12 km.

## Pièges à éviter
• Convertir : 1 km = 100 000 cm.
• « Grande échelle » ne veut pas dire « grand territoire », c'est l'inverse.""",
questions=[
(1, "Quelle est la seule représentation de la Terre qui ne la déforme pas ?", "le globe terrestre", "le planisphère", "la carte de Mercator", "le plan de ville",
 "Seul le globe garde la forme sphérique ; toute carte plane déforme quelque chose."),
(1, "Le méridien d'origine (0° de longitude) est celui de :", "Greenwich", "l'équateur", "Abidjan", "Paris",
 "Le méridien de Greenwich passe près de Londres.", "hg2-coordonnees"),
(1, "La latitude d'un point se mesure par rapport à :", "l'équateur", "le méridien de Greenwich", "le pôle Sud uniquement", "le tropique du Cancer",
 "Elle va de 0° (équateur) à 90° Nord ou Sud.", "hg2-coordonnees"),
(2, "Quel ensemble d'éléments constitue l'habillage d'une carte ?", "titre, légende, échelle, orientation", "fleuves, villes, routes, forêts", "latitude, longitude, altitude, climat", "couleurs, photos, dessins, slogans",
 "Sans habillage, une carte est illisible.", "hg2-elements-carte"),
(2, "La projection de Mercator est :", "une projection cylindrique qui agrandit les régions proches des pôles", "une projection conique qui conserve les surfaces", "une projection azimutale centrée sur un pôle", "un globe terrestre",
 "Elle conserve les angles (navigation) mais exagère les hautes latitudes.", "hg2-projections"),
(2, "Quelle projection convient le mieux pour représenter les régions polaires ?", "la projection azimutale", "la projection de Mercator", "la projection cylindrique", "aucune projection",
 "Un plan tangent au pôle représente bien les régions polaires.", "hg2-projections"),
(2, "Sur une carte au 1/50 000, 1 cm représente :", "500 m", "50 m", "5 km", "50 km",
 "50 000 cm = 500 m."),
(3, "Sur une carte au 1/200 000, deux villes sont séparées de 6 cm. Quelle est la distance réelle ?", "12 km", "1,2 km", "120 km", "200 km",
 "6 × 200 000 = 1 200 000 cm = 12 km."),
(3, "Deux villes distantes de 25 km sont représentées à 5 cm l'une de l'autre. Quelle est l'échelle ?", "1/500 000", "1/50 000", "1/5 000 000", "1/125 000",
 "25 km = 2 500 000 cm ; 2 500 000 ÷ 5 = 500 000."),
(3, "Laquelle de ces cartes est à la plus GRANDE échelle ?", "une carte au 1/10 000", "une carte au 1/100 000", "une carte au 1/1 000 000", "une carte au 1/10 000 000",
 "Plus le dénominateur est petit, plus l'échelle est grande et détaillée."),
(4, "Sur un planisphère de Mercator, le Groenland paraît presque aussi grand que l'Afrique. En réalité :", "l'Afrique est environ 14 fois plus vaste", "le Groenland est plus vaste que l'Afrique", "ils ont exactement la même superficie", "l'Afrique est deux fois plus petite",
 "Environ 30 millions de km² pour l'Afrique contre 2,2 millions pour le Groenland : Mercator agrandit les hautes latitudes.", "hg2-projections"),
]),
dict(
nom="Le milieu subéquatorial ivoirien",
fiche="""## Localisation
• La Côte d'Ivoire est un pays d'Afrique de l'Ouest d'environ 322 462 km², situé entre 4° et 11° de latitude Nord environ, ouvert sur le golfe de Guinée.
• Le milieu subéquatorial occupe la moitié sud du pays, jusque vers le 8e parallèle environ (avec une zone de transition au centre).
[[schema:hg2-carte-milieux-ci|Les deux grands milieux de la Côte d'Ivoire]]

## Les caractères naturels
• Relief : surtout des plaines et bas plateaux (souvent moins de 200 m) ; littoral bordé de lagunes (Ébrié, Aby, Grand-Lahou) et d'un cordon sableux à l'est, côte rocheuse à l'ouest.
• Climat chaud et humide (climat attiéen) à quatre saisons : grande saison des pluies (avril à mi-juillet), petite saison sèche (mi-juillet à septembre), petite saison des pluies (octobre-novembre), grande saison sèche (décembre à mars).
• Pluies abondantes : environ 1 500 à plus de 2 000 mm par an.
• Végétation : forêt dense humide, mangroves près des lagunes. Parc national de Taï (patrimoine mondial).
• Sols ferrallitiques, épais mais vite lessivés ; réseau hydrographique dense.
[[schema:hg2-carte-fleuves-ci|Les quatre grands fleuves]]

## Les hommes et les activités
• La zone la plus peuplée et la plus urbanisée : Abidjan, capitale économique, compte plus de 6 millions d'habitants (district, recensement de 2021) ; le pays en compte environ 29,4 millions.
• Cultures d'exportation : cacao (la Côte d'Ivoire est le premier producteur mondial), café, hévéa (premier producteur africain de caoutchouc naturel), palmier à huile, banane, ananas.
• Pêche, industries agroalimentaires et de transformation, hydrocarbures en mer (gisement Baleine en production depuis 2023).
• Deux grands ports : Abidjan (premier port thonier d'Afrique de l'Ouest) et San-Pédro (grand port d'exportation du cacao).

## Les contraintes
• Pluies violentes : inondations et glissements de terrain en ville.
• Sols lessivés et fragiles après défrichement ; érosion côtière ; maladies liées à l'humidité (paludisme).

## Pièges à éviter
• Yamoussoukro est la capitale politique ; Abidjan est la capitale économique.
• Le climat attiéen a quatre saisons, pas deux.""",
questions=[
(1, "Quelle est la capitale économique de la Côte d'Ivoire ?", "Abidjan", "Yamoussoukro", "Bouaké", "San-Pédro",
 "Yamoussoukro est la capitale politique ; Abidjan concentre l'activité économique."),
(1, "Quelle végétation caractérise le milieu subéquatorial ivoirien ?", "la forêt dense humide", "la savane sèche", "le désert", "la steppe",
 "Les fortes pluies permettent une forêt dense.", "hg2-carte-milieux-ci"),
(1, "Combien de saisons compte le climat du sud de la Côte d'Ivoire ?", "4", "2", "1", "3",
 "Deux saisons des pluies et deux saisons sèches."),
(2, "La grande saison des pluies dans le sud ivoirien se situe environ :", "d'avril à mi-juillet", "de décembre à mars", "d'octobre à novembre", "de mi-juillet à septembre",
 "Décembre-mars est la grande saison sèche ; octobre-novembre, la petite saison des pluies."),
(2, "Quelle culture fait de la Côte d'Ivoire le premier producteur mondial ?", "le cacao", "le blé", "le thé", "la betterave",
 "Le cacao est cultivé surtout dans la zone forestière."),
(2, "Quels sont les quatre grands fleuves de la Côte d'Ivoire ?", "Cavally, Sassandra, Bandama, Comoé", "Niger, Sénégal, Volta, Nil", "Bandama, Niger, Congo, Comoé", "Cavally, Volta, Sassandra, Gambie",
 "Ils coulent du nord vers le sud jusqu'au golfe de Guinée, souvent par l'intermédiaire des lagunes.", "hg2-carte-fleuves-ci"),
(2, "Quel fleuve forme une grande partie de la frontière avec le Liberia ?", "le Cavally", "la Comoé", "le Bandama", "le Niger",
 "Le Cavally coule à l'extrême ouest.", "hg2-carte-fleuves-ci"),
(2, "Quels sols dominent dans le milieu subéquatorial ?", "les sols ferrallitiques", "les sols désertiques", "les sols gelés", "les sols volcaniques",
 "Épais mais lessivés par les pluies, ils s'appauvrissent vite après défrichement."),
(3, "Quelle est la population de la Côte d'Ivoire selon le recensement de 2021 ?", "environ 29,4 millions d'habitants", "environ 2,9 millions d'habitants", "environ 100 millions d'habitants", "environ 15 millions d'habitants",
 "Le recensement de 2021 a compté 29 389 150 habitants."),
(3, "Quel port ivoirien est l'un des premiers ports d'exportation de cacao au monde ?", "San-Pédro", "Korhogo", "Bouaké", "Odienné",
 "San-Pédro, dans le sud-ouest, est proche des grandes zones de production ; Korhogo, Bouaké et Odienné sont à l'intérieur."),
(4, "Pourquoi les sols de la zone forestière s'appauvrissent-ils vite après le défrichement ?", "les fortes pluies lessivent les éléments nutritifs une fois la forêt coupée", "le froid empêche les plantes de pousser", "le sol devient du sable désertique en un an", "les sols ferrallitiques sont naturellement salés",
 "Sans couvert forestier, la pluie entraîne les éléments fertiles et provoque l'érosion."),
]),
dict(
nom="Le milieu tropical ivoirien",
fiche="""## Localisation
• Le milieu tropical occupe le centre et le nord de la Côte d'Ivoire, au-delà du 8e parallèle environ, avec une zone de transition (le « V baoulé », savane qui s'avance vers le sud autour de Bouaké).
[[schema:hg2-carte-milieux-ci|Les deux grands milieux de la Côte d'Ivoire]]

## Les caractères naturels
• Relief : plateaux (200 à 500 m) parsemés de collines et de dômes granitiques (inselbergs). À l'ouest, la région montagneuse de Man ; le point culminant est le mont Nimba (1 752 m) à la frontière avec la Guinée et le Liberia.
• Climat : au centre, climat baouléen (transition, quatre saisons peu marquées) ; au nord, climat soudanien à deux saisons : une saison des pluies (environ mai à octobre) et une saison sèche (novembre à avril) marquée par l'harmattan, vent sec et poussiéreux venu du Sahara.
• Pluies moins abondantes qu'au sud : environ 1 000 à 1 500 mm par an, irrégulières.
• Végétation : savanes arborées et arbustives, forêts-galeries le long des cours d'eau.
• Sols ferrugineux, souvent pauvres, parfois durcis en cuirasses latéritiques.
• Le Bandama y prend sa source ; la Comoé vient du Burkina Faso, le Sassandra et le Cavally de Guinée. Le lac de Kossou (barrage sur le Bandama, 1972) est le plus grand lac artificiel du pays.

## Les hommes et les activités
• Densités plus faibles qu'au sud ; villes principales : Bouaké (deuxième ville du pays), Korhogo, Odienné, Ferkessédougou.
• Cultures vivrières : igname, mil, sorgho, riz, maïs, souvent sur brûlis.
• Cultures commerciales : coton, anacarde (la Côte d'Ivoire est le premier producteur mondial de noix de cajou, environ 1,5 million de tonnes en 2025), mangue, karité, canne à sucre (Ferkessédougou).
• Élevage de bovins, moutons et chèvres ; parc national de la Comoé (le plus vaste du pays).

## Les contraintes
• Saison sèche longue, pluies irrégulières, harmattan, feux de brousse.
• Sols pauvres et érosion ; conflits possibles entre agriculteurs et éleveurs transhumants ; exode rural des jeunes vers le sud.

## Pièges à éviter
• Le climat soudanien a deux saisons, le climat attiéen quatre.
• L'anacarde (cajou) est une culture du nord ; le cacao est surtout une culture de la forêt.""",
questions=[
(1, "Quelle végétation domine dans le milieu tropical ivoirien ?", "la savane", "la forêt dense humide", "la mangrove", "le désert de sable",
 "Moins de pluie et une longue saison sèche : la savane domine.", "hg2-carte-milieux-ci"),
(1, "L'harmattan est :", "un vent sec et poussiéreux venu du Sahara", "un vent humide venu de l'océan", "une saison des pluies", "un fleuve du nord",
 "Il souffle pendant la saison sèche, surtout de décembre à février."),
(1, "Combien de saisons compte le climat soudanien du nord ivoirien ?", "2", "4", "1", "6",
 "Une saison des pluies et une saison sèche."),
(2, "Quelle est la deuxième ville de Côte d'Ivoire, située au centre du pays ?", "Bouaké", "Korhogo", "San-Pédro", "Man",
 "Bouaké est un grand carrefour commercial et industriel du centre."),
(2, "Quel est le point culminant de la Côte d'Ivoire ?", "le mont Nimba (1 752 m)", "le mont Kilimandjaro", "le mont Cameroun", "la colline de Kossou",
 "Le mont Nimba est à la frontière avec la Guinée et le Liberia."),
(2, "De quelle culture la Côte d'Ivoire est-elle le premier producteur mondial grâce surtout au nord du pays ?", "l'anacarde (noix de cajou)", "le cacao", "l'hévéa", "la banane",
 "Environ 1,5 million de tonnes de noix de cajou en 2025."),
(2, "Le lac de Kossou est :", "un lac artificiel créé par un barrage sur le Bandama", "un lac naturel volcanique", "une lagune du littoral", "un lac situé sur la Comoé",
 "Le barrage de Kossou (1972) produit de l'électricité.", "hg2-carte-fleuves-ci"),
(2, "Quels sols dominent dans le milieu tropical ivoirien ?", "les sols ferrugineux, souvent pauvres", "les sols ferrallitiques épais de la forêt", "les sols gelés", "les sols de mangrove",
 "On y trouve aussi des cuirasses latéritiques très dures."),
(3, "Le « V baoulé » désigne :", "une avancée de la savane vers le sud autour de Bouaké", "un fleuve en forme de V", "une montagne de l'ouest", "une route reliant Abidjan à Bouaké",
 "Cette savane forme un V entre les zones forestières de l'est et de l'ouest."),
(3, "Quel parc national, le plus vaste du pays, se trouve dans le nord-est ?", "le parc national de la Comoé", "le parc national de Taï", "le parc du Banco", "le parc des îles Éhotilé",
 "Taï est dans la forêt du sud-ouest, le Banco à Abidjan, les îles Éhotilé dans la lagune Aby."),
(4, "Laquelle de ces contraintes est propre au milieu tropical plutôt qu'au milieu subéquatorial ?", "une longue saison sèche avec feux de brousse et harmattan", "des pluies de plus de 2 000 mm par an", "l'érosion côtière des plages", "la forêt dense difficile à défricher",
 "Le nord est plus sec ; les trois autres contraintes concernent le sud forestier et littoral."),
]),
dict(
nom="L'espace ivoirien, un environnement menacé",
fiche="""## Définitions
• L'environnement est l'ensemble des éléments naturels (air, eau, sols, forêts, faune) et humains (villes, villages, infrastructures) qui entourent l'homme et avec lesquels il interagit.
• En Côte d'Ivoire, le Code de l'environnement date de 1996 ; un nouveau Code forestier a été adopté en 2019.

## La déforestation
[[schema:hg2-deforestation-ci|Évolution du couvert forestier]]
• Le couvert forestier est passé d'environ 16 millions d'hectares au début du XXe siècle à environ 2,97 millions d'hectares en 2021, soit environ 9 % du territoire.
• Causes : extension des plantations (cacao, café, hévéa), exploitation forestière parfois illégale, bois de chauffe et charbon de bois, feux de brousse, croissance de la population et des villes, orpaillage clandestin.
• Conséquences : disparition d'espèces animales et végétales, érosion et appauvrissement des sols, baisse et irrégularité des pluies, rejet de gaz carbonique qui contribue au réchauffement climatique.

## Les autres atteintes à l'environnement
• Pollution des lagunes (eaux usées, déchets industriels), notamment la lagune Ébrié.
• Déchets urbains et plastiques ; quartiers précaires sans assainissement.
• Érosion côtière (Grand-Lahou, Port-Bouët) ; orpaillage clandestin qui pollue les rivières au mercure.
• Conséquences sanitaires : paludisme, fièvre typhoïde, choléra.

## Les solutions
• Institutions : SODEFOR (gestion des forêts classées), OIPR (parcs nationaux et réserves).
• Objectif national : reconstituer un couvert forestier d'environ 20 % du territoire d'ici 2030 (reboisement, agroforesterie).
• Interdiction des sachets plastiques (2013), centres d'enfouissement des déchets, assainissement.
• Sensibilisation, éducation, ONG, journées de reboisement ; gestes citoyens (ne pas brûler, ne pas jeter les déchets dans les caniveaux, planter des arbres).

## Exemple
Un champ de cacao planté à la place d'une forêt rapporte vite, mais sans arbres d'ombrage le sol s'épuise : l'agroforesterie (cacao + arbres) concilie revenus et environnement.

## Pièges à éviter
• Le reboisement ne remplace pas immédiatement une forêt naturelle : la biodiversité met des décennies à revenir.
• L'environnement n'est pas seulement la nature : il inclut le cadre de vie des hommes.""",
questions=[
(1, "La déforestation est :", "la disparition des forêts sous l'action de l'homme", "la plantation de nouveaux arbres", "la montée du niveau de la mer", "la pollution de l'air par les voitures",
 "Elle résulte du défrichement, de l'exploitation du bois, des feux…"),
(1, "Quel organisme gère les forêts classées en Côte d'Ivoire ?", "la SODEFOR", "l'OMS", "la CEDEAO", "l'UNICEF",
 "La Société de développement des forêts gère les forêts classées ; l'OIPR gère les parcs."),
(1, "Laquelle de ces activités est une cause de la déforestation en Côte d'Ivoire ?", "l'extension des plantations de cacao", "le reboisement", "l'agroforesterie", "la création de parcs nationaux",
 "Les plantations ont remplacé une grande partie de la forêt."),
(2, "Environ quelle part du territoire ivoirien était encore couverte de forêt en 2021 ?", "environ 9 %", "environ 50 %", "environ 90 %", "environ 30 %",
 "Environ 2,97 millions d'hectares sur 32 millions.", "hg2-deforestation-ci"),
(2, "Quelle conséquence de la déforestation concerne directement le climat ?", "la libération de gaz carbonique et la baisse des pluies", "l'augmentation de la biodiversité", "l'enrichissement des sols", "la baisse des températures mondiales",
 "Les arbres stockent du carbone et entretiennent l'humidité."),
(2, "Quel organisme gère les parcs nationaux et réserves de Côte d'Ivoire ?", "l'OIPR (Office ivoirien des parcs et réserves)", "la SODECI", "la CIE", "le BNETD",
 "La SODECI gère l'eau potable et la CIE l'électricité."),
(2, "Quel est l'objectif national de couvert forestier fixé pour 2030 ?", "environ 20 % du territoire", "100 % du territoire", "environ 1 % du territoire", "environ 60 % du territoire",
 "La politique forestière vise à reconstituer 20 % de couvert d'ici 2030."),
(3, "L'orpaillage clandestin menace l'environnement surtout parce qu'il :", "détruit les sols et pollue les rivières au mercure", "plante trop d'arbres", "assèche l'océan", "refroidit le climat",
 "Le mercure utilisé pour l'or contamine l'eau et les poissons."),
(3, "L'agroforesterie consiste à :", "associer cultures et arbres sur une même parcelle", "brûler la forêt pour cultiver", "importer du bois étranger", "remplacer la forêt par du béton",
 "Elle protège les sols et préserve une partie de la biodiversité."),
(3, "Pourquoi les quartiers précaires sans assainissement favorisent-ils des maladies comme la fièvre typhoïde ?", "les eaux usées et les déchets contaminent l'eau consommée", "il y fait trop froid", "l'air y est trop sec", "la forêt y est trop dense",
 "La typhoïde et le choléra se transmettent par l'eau et les aliments souillés."),
(4, "Pourquoi le reboisement ne suffit-il pas à compenser immédiatement la destruction d'une forêt naturelle ?", "une plantation d'arbres met des décennies à retrouver la biodiversité d'une forêt naturelle", "les arbres plantés ne poussent jamais en Afrique", "le reboisement augmente la pollution", "il est interdit par la loi",
 "Il faut donc d'abord protéger les forêts restantes, puis reboiser."),
]),
dict(
nom="Révision de l'année",
fiche="""## Histoire : les repères essentiels
• Histoire = étude du passé à partir de sources ; préhistoire avant l'écriture (vers −3000).
• Périodes : Antiquité (−3000 à 476), Moyen Âge (476 à 1492), Temps modernes (1492 à 1789), époque contemporaine (depuis 1789).
• Sources : orales, écrites, archéologiques, audiovisuelles. Critique externe (authenticité) puis critique interne (contenu).
• Devoirs : dissertation (introduction, développement, conclusion) et commentaire (présenter, analyser, apprécier). Éviter hors-sujet, paraphrase, anachronisme.
[[schema:hg2-periodes-histoire|Les grandes périodes]]

## Histoire : les civilisations
• Préhistoire : Afrique berceau de l'humanité (Toumaï, Lucy, Homo habilis, Homo sapiens né en Afrique). Paléolithique = pierre taillée, nomades ; néolithique = pierre polie, agriculture, villages.
• Néolithique en Côte d'Ivoire : haches polies, poteries, amas coquilliers ; igname, palmier à huile.
• Peuples de Côte d'Ivoire : plus de 60 ethnies en 4 groupes (Akan, Krou, Mandé, Gour) ; migrations du XVe au XVIIIe s. ; unité par les brassages et la parenté à plaisanterie.
• Athènes : démocratie directe (Clisthène, 508-507 av. J.-C. ; Périclès) ; Ecclésia, Boulè (500), 10 stratèges élus, Héliée ; exclus : femmes, métèques, esclaves.
• Traite atlantique (XVIe-XIXe s.) : commerce triangulaire ; 12 à 13 millions de déportés ; abolition de la traite britannique en 1807, de l'esclavage en France en 1848.

## Géographie : la Terre et sa représentation
• 8 planètes ; Terre : 510 millions de km², 71 % d'océans ; rotation 24 h (jour/nuit, fuseaux de 15°) ; révolution 365 j 6 h (saisons, axe incliné de 23°26').
• Projections cylindrique, conique, azimutale ; latitude (équateur) et longitude (Greenwich) ; échelle : distance réelle = distance carte × dénominateur.

## Géographie : la Côte d'Ivoire
• Sud subéquatorial : forêt dense, climat à 4 saisons, 1 500 à 2 000 mm et plus ; cacao, hévéa ; Abidjan et San-Pédro.
• Centre-nord tropical : savane, climat soudanien à 2 saisons, harmattan ; coton, anacarde ; Bouaké, Korhogo.
• Environnement menacé : forêt réduite à environ 9 % du territoire (2021) ; pollution, érosion côtière ; SODEFOR, OIPR, reboisement, objectif 20 % de forêt en 2030.
[[schema:hg2-carte-milieux-ci|Les deux grands milieux]]

## Méthode de révision
• Fais une frise chronologique et une carte de la Côte d'Ivoire de mémoire.
• Entraîne-toi aux calculs d'échelle et d'heure (15° = 1 heure).""",
questions=[
(1, "Quelle période historique va de 476 à la fin du XVe siècle ?", "le Moyen Âge", "l'Antiquité", "les Temps modernes", "l'époque contemporaine",
 "Le Moyen Âge suit la chute de Rome (476).", "hg2-periodes-histoire"),
(1, "Les Agni appartiennent au grand groupe :", "Akan", "Krou", "Gour", "Mandé du Nord",
 "Agni, Baoulé et Abron sont des Akan."),
(1, "Le climat du nord de la Côte d'Ivoire est :", "soudanien, à deux saisons", "attiéen, à quatre saisons", "méditerranéen", "polaire",
 "Le nord connaît une saison des pluies et une saison sèche avec l'harmattan."),
(2, "Vérifier qu'un document est authentique relève de :", "la critique externe", "la critique interne", "la paraphrase", "l'anachronisme",
 "La critique externe porte sur l'auteur, la date, l'origine."),
(2, "Dans la démocratie athénienne, les jurés de l'Héliée sont :", "tirés au sort", "élus pour un an", "nommés par le roi", "choisis parmi les esclaves",
 "6 000 jurés tirés au sort chaque année.", "hg2-institutions-athenes"),
(2, "Quels produits les navires européens apportaient-ils en Afrique lors de la traite ?", "tissus, armes, alcool, pacotille", "sucre, café, tabac", "captifs", "or et ivoire d'Amérique",
 "Ces marchandises étaient échangées contre des captifs.", "commerce-triangulaire"),
(2, "Le néolithique se caractérise par :", "l'agriculture, l'élevage et la sédentarisation", "l'invention de l'écriture et de la monnaie", "la chasse et le nomadisme uniquement", "l'industrie et les machines",
 "L'homme devient producteur de sa nourriture."),
(3, "Il est 9 h à Abidjan (0°). Quelle heure est-il à 30° E ?", "11 h", "7 h", "10 h", "12 h",
 "30 ÷ 15 = 2 fuseaux vers l'est : 9 h + 2 h."),
(3, "Sur une carte au 1/100 000, une route mesure 7 cm. Quelle est sa longueur réelle ?", "7 km", "70 km", "700 m", "0,7 km",
 "7 × 100 000 = 700 000 cm = 7 km."),
(3, "Quelle culture est typique du nord de la Côte d'Ivoire ?", "l'anacarde (noix de cajou)", "l'hévéa", "le palmier à huile en forêt dense", "la banane d'exportation",
 "L'anacarde et le coton sont des cultures de savane ; les autres sont des cultures du sud forestier."),
(4, "Quel couple associe correctement un mouvement de la Terre et sa conséquence ?", "révolution — saisons", "rotation — saisons", "révolution — jour et nuit", "rotation — années bissextiles",
 "La rotation donne le jour et la nuit ; la révolution, avec l'inclinaison de l'axe, donne les saisons et l'année.", "hg2-saisons-orbite"),
(4, "Quel point commun relie la traite atlantique et la déforestation ivoirienne dans leurs causes ?", "toutes deux sont liées à la demande de produits agricoles d'exportation", "toutes deux ont été provoquées par l'harmattan", "toutes deux ont commencé au néolithique", "toutes deux s'expliquent d'abord par la croissance des villes africaines",
 "Plantations de sucre ou café en Amérique hier, cacao et hévéa aujourd'hui : la demande mondiale de produits agricoles pèse sur les hommes et les milieux."),
]),
]
