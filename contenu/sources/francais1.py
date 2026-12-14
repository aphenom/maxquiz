NIVEAU, MATIERE = "1ère A", "Français"
NIVEAUX = ["1ère A", "1ère C", "1ère D"]

CHAPITRES = [
dict(
nom="La lecture méthodique : définition et démarche",
fiche="""## Qu'est-ce que la lecture méthodique ?
La lecture méthodique est une lecture organisée d'un extrait (poème, scène, page de roman) qui cherche à construire le sens du texte en s'appuyant sur des indices précis. Elle part d'une première impression, la transforme en hypothèse, puis la vérifie.
C'est l'épreuve de l'oral du BAC : l'élève présente le texte, le lit, formule une hypothèse et la démontre.

## Les étapes de la démarche
[[schema:fr1-demarche-lecture|Les cinq étapes d'une lecture méthodique]]
1. Situation du texte : l'auteur, l'œuvre, la date, la place de l'extrait (début, milieu, fin de l'œuvre ; ce qui précède).
2. Lecture expressive : lire à haute voix avec le ton qui convient (colère, tristesse, ironie…), en respectant la ponctuation et, en poésie, le compte des syllabes.
3. Hypothèse générale de lecture : une phrase qui dit ce qu'est le texte : son thème, son genre ou type, sa tonalité.
4. Vérification par axes : chaque axe (en général deux) développe une partie de l'hypothèse. On choisit des entrées (outils d'analyse), on relève des indices (repérages), on nomme les procédés (analyses), on dégage le sens (interprétations). Chaque axe se termine par un bilan partiel.
5. Bilan final : on confirme (ou nuance) l'hypothèse et on donne un jugement personnel argumenté.

## Lecture méthodique et explication linéaire
• L'explication linéaire suit le texte ligne après ligne.
• La lecture méthodique est transversale : elle regroupe des indices pris dans tout le texte autour d'axes.

## Exemple résolu
Extrait : la scène où un héros de tragédie apprend la mort de son fils.
• Hypothèse : « Ce texte est une scène tragique qui montre la douleur d'un père écrasé par le destin. »
• Axe 1 : l'expression de la douleur (exclamations, champ lexical de la souffrance).
• Axe 2 : la fatalité (vocabulaire du destin, impuissance du personnage).
• Bilan : hypothèse confirmée ; le texte émeut et fait réfléchir sur la condition humaine.

## Pièges à éviter
• Raconter le texte (paraphrase) au lieu de l'analyser.
• Relever un procédé sans dire son effet.
• Formuler une hypothèse trop vague (« le texte parle de la vie »).
• Oublier le bilan partiel à la fin de chaque axe.""",
questions=[
(1, "La lecture méthodique a pour but principal de :", "construire le sens d'un texte à partir d'indices précis", "résumer l'histoire de l'œuvre entière", "corriger les fautes de l'auteur", "apprendre le texte par cœur",
 "Elle part d'indices relevés dans le texte pour démontrer une hypothèse de sens."),
(1, "À quel examen la lecture méthodique est-elle surtout préparée en Première ?", "l'oral du BAC de français", "la dictée du BEPC", "l'épreuve de mathématiques", "le concours d'entrée en sixième",
 "C'est l'épreuve orale de français du BAC."),
(1, "Quelle est la première étape d'une lecture méthodique ?", "la situation du texte", "le bilan final", "la formulation des axes", "le jugement personnel",
 "On commence par situer l'extrait : auteur, œuvre, date, place dans l'œuvre."),
(2, "La lecture expressive consiste à :", "lire le texte à haute voix avec le ton qui convient", "lire le texte en silence le plus vite possible", "réciter la biographie de l'auteur", "lire seulement le titre et la dernière ligne",
 "Le ton doit traduire déjà une compréhension du texte."),
(2, "Que contient une hypothèse générale de lecture ?", "le thème, le genre ou type et la tonalité du texte", "la liste de toutes les figures de style", "le nombre de lignes du texte", "un résumé de toute l'œuvre",
 "Ex. : « Ce poème lyrique exprime la nostalgie du pays natal. »"),
(2, "Combien d'axes de lecture développe-t-on en général à l'oral ?", "deux", "un seul, toujours", "six au minimum", "autant que de lignes dans le texte",
 "Deux axes suffisent pour vérifier les deux aspects principaux de l'hypothèse."),
(2, "Qu'est-ce qui termine chaque axe de lecture ?", "un bilan partiel", "une nouvelle hypothèse", "une lecture expressive", "la biographie de l'auteur",
 "Le bilan partiel dit ce que l'axe a démontré."),
(3, "Quelle différence y a-t-il entre lecture méthodique et explication linéaire ?", "la lecture méthodique regroupe des indices de tout le texte autour d'axes", "la lecture méthodique suit obligatoirement le texte ligne à ligne", "l'explication linéaire n'étudie que le titre", "il n'y a aucune différence",
 "La lecture méthodique est transversale ; l'explication linéaire suit l'ordre du texte."),
(3, "Laquelle de ces hypothèses est la mieux formulée ?", "Ce texte est un récit pathétique qui dénonce la misère d'un enfant des rues.", "Ce texte parle de beaucoup de choses.", "Ce texte est intéressant et bien écrit.", "Ce texte contient des mots difficiles.",
 "Elle donne le type (récit), la tonalité (pathétique) et le thème précis."),
(3, "Dans la vérification d'un axe, l'ordre logique du travail est :", "repérages, analyses, interprétations", "interprétations, repérages, analyses", "analyses, bilan, repérages", "jugement, lecture, situation",
 "On relève les indices, on nomme les procédés, puis on dégage le sens."),
(4, "Un élève relève dix figures de style sans jamais dire ce qu'elles produisent. Son principal défaut est :", "il n'interprète pas les procédés relevés", "il a trop peu d'indices", "il a oublié la lecture expressive", "il a trop interprété",
 "Un procédé n'a de valeur que par l'effet de sens qu'on en tire."),
(4, "Au bilan final, si l'analyse a montré une nuance que l'hypothèse ne prévoyait pas, il faut :", "nuancer l'hypothèse en le disant clairement", "cacher la nuance pour ne pas se contredire", "recommencer toute la lecture depuis le début", "changer de texte",
 "Le bilan confirme ou nuance honnêtement l'hypothèse de départ."),
]),

dict(
nom="Hypothèse générale, axes et entrées de lecture",
fiche="""## Formuler l'hypothèse générale
L'hypothèse naît des premières impressions de lecture. On se pose trois questions :
• De quoi parle le texte ? → le thème (la guerre, l'amour, l'exil…).
• Quelle sorte de texte est-ce ? → le genre (poème, scène, extrait de roman) ou le type (narratif, descriptif, argumentatif…).
• Quelle impression domine ? → la tonalité (lyrique, tragique, comique, polémique…).
Modèle : « Ce texte est un [genre/type] [tonalité] qui [verbe : exprime, dénonce, célèbre…] [thème précis]. »

## Les axes de lecture
Un axe est une idée directrice qui découpe l'hypothèse en parties à démontrer.
Hypothèse : « Ce poème est une célébration lyrique de l'Afrique. »
• Axe 1 : la célébration de la terre africaine.
• Axe 2 : l'expression des sentiments du poète.
Un axe se formule comme une phrase nominale claire, jamais comme un simple procédé (« les métaphores » n'est pas un axe).

## Les entrées
Les entrées sont les outils d'analyse choisis pour vérifier un axe : champ lexical, énonciation, temps verbaux, types de phrases, figures de style, versification, ponctuation, rythme, sonorités.
Pour chaque axe, on retient deux ou trois entrées pertinentes, pas toutes.

## Le tableau d'analyse
[[schema:fr1-tableau-lecture|Pour chaque axe : repérer, analyser, interpréter]]
• Repérages : les mots ou passages relevés (cités entre guillemets).
• Analyses : le nom du procédé.
• Interprétations : l'effet produit, le sens.

## Exemple résolu
Repérage : « Terre ! Terre ! Terre ! » → analyse : répétition et phrases exclamatives → interprétation : l'émotion intense du poète qui retrouve son pays.

## Pièges à éviter
• Confondre l'axe (idée) et l'entrée (outil).
• Choisir des axes qui se répètent.
• Une hypothèse sans tonalité ou sans thème précis.""",
questions=[
(1, "Dans une hypothèse générale, le thème répond à la question :", "De quoi parle le texte ?", "Qui a édité le livre ?", "Combien coûte l'œuvre ?", "Quand l'auteur est-il né ?",
 "Le thème est le sujet dont traite le texte."),
(1, "La tonalité d'un texte correspond à :", "l'impression ou l'émotion dominante qu'il produit", "le nombre de paragraphes", "le nom de l'éditeur", "la longueur des phrases seulement",
 "Lyrique, tragique, comique… : c'est l'effet dominant sur le lecteur."),
(2, "Un axe de lecture est :", "une idée directrice qui développe une partie de l'hypothèse", "un procédé grammatical isolé", "un mot difficile expliqué", "la biographie de l'auteur",
 "L'axe est une idée à démontrer, pas un outil."),
(2, "Les entrées d'un axe sont :", "les outils d'analyse choisis pour le vérifier", "les premières lignes du texte", "les titres des chapitres de l'œuvre", "les questions posées par l'examinateur",
 "Champ lexical, énonciation, figures, temps verbaux… sont des entrées."),
(2, "Parmi ces propositions, laquelle est un axe de lecture correct ?", "la dénonciation de l'injustice coloniale", "les métaphores", "le passé simple", "les phrases exclamatives",
 "Les trois autres sont des entrées (outils), pas des idées directrices."),
(2, "Dans le tableau d'analyse, la colonne « Analyses » contient :", "le nom des procédés repérés", "les citations recopiées", "le résumé du texte", "la conclusion générale",
 "Repérage = citation ; analyse = procédé ; interprétation = effet."),
(3, "Repérage : « Terre ! Terre ! Terre ! ». Quelle interprétation convient le mieux ?", "l'émotion intense du poète face à sa terre", "une description objective du sol", "un simple manque de vocabulaire", "une explication scientifique de la géographie",
 "La répétition exclamative traduit l'intensité du sentiment."),
(3, "Hypothèse : « Ce récit pathétique montre la souffrance d'une mère qui a perdu son enfant. » Quel couple d'axes convient ?", "la souffrance de la mère / l'émotion suscitée chez le lecteur", "les métaphores / les comparaisons", "le passé simple / l'imparfait", "la vie de l'auteur / la date d'édition",
 "Les axes développent les deux parties de l'hypothèse (thème et tonalité)."),
(3, "Pour un axe, combien d'entrées vaut-il mieux retenir ?", "deux ou trois entrées pertinentes", "toutes les entrées possibles", "aucune entrée", "une entrée par mot du texte",
 "Mieux vaut peu d'outils bien exploités que beaucoup de relevés superficiels."),
(4, "Pourquoi « les figures de style » ne peut-il pas servir d'axe ?", "c'est un outil d'analyse et non une idée à démontrer", "parce que les figures n'existent qu'en poésie", "parce qu'un axe doit être un verbe", "parce que les figures sont interdites à l'oral",
 "Un axe exprime un sens ; les figures sont des moyens de le démontrer."),
(4, "Deux axes « l'amour du poète pour sa mère » et « l'affection du poète envers sa mère » présentent le défaut suivant :", "ils se répètent et ne couvrent qu'un aspect", "ils sont trop différents", "ils oublient la lecture expressive", "ils contiennent trop d'entrées",
 "Les axes doivent être complémentaires, chacun apportant un aspect distinct."),
]),

dict(
nom="Les outils d'analyse d'un texte en lecture méthodique",
fiche="""## Le lexique
• Champ lexical : ensemble de mots qui se rapportent à une même idée (mort : tombe, deuil, funèbre, cadavre).
• Connotation : sens second, affectif, que suggère un mot (« le soleil » peut connoter la joie, la vie).
• Registre de langue : familier, courant, soutenu.

## L'énonciation
• Qui parle ? À qui ? Pronoms « je/nous » (implication), « tu/vous » (interpellation), « il » (distance).
• Modalisateurs : mots qui montrent l'attitude du locuteur (peut-être, sans doute, hélas, malheureusement, adjectifs évaluatifs).

## La phrase
• Types : déclarative, interrogative, exclamative, impérative.
• Phrase nominale (sans verbe conjugué) : rapidité, intensité.
• Ponctuation : points de suspension (hésitation, émotion), points d'exclamation (vive émotion).

## Les temps verbaux
Passé simple (actions de premier plan), imparfait (arrière-plan, description, habitude), présent (actualité, vérité générale, narration vive), futur (projet, prophétie).

## Les figures de style
Image (comparaison, métaphore, personnification), opposition (antithèse), insistance (anaphore, gradation, hyperbole), atténuation (litote, euphémisme).

## Les outils de la poésie
Mètre, rimes, enjambement, rejet, allitérations et assonances, rythme.

## Méthode : de l'indice au sens
Exemple : « Pour qui sont ces serpents qui sifflent sur vos têtes ? »
→ repérage : répétition du son [s] → analyse : allitération en [s] → interprétation : on entend le sifflement des serpents, l'atmosphère devient terrifiante.

## Pièges à éviter
• Un champ lexical exige plusieurs mots (au moins trois) : un mot isolé n'en fait pas un.
• Ne pas confondre champ lexical (mots d'un même thème) et famille de mots (mots d'un même radical : terre, terrain, enterrer).
• Toujours relier l'outil à un axe.""",
questions=[
(1, "Un champ lexical est :", "un ensemble de mots qui se rapportent à une même idée", "un ensemble de mots formés sur le même radical", "la liste des verbes au passé simple", "le titre d'un poème",
 "Ex. : deuil, tombe, funèbre, cercueil → champ lexical de la mort."),
(1, "Les mots « terre, terrain, enterrer, terrestre » forment :", "une famille de mots", "un champ lexical de l'agriculture", "une gradation", "une anaphore",
 "Ils sont construits sur le même radical : c'est une famille de mots."),
(2, "Quel mot est un modalisateur ?", "malheureusement", "table", "courir", "trois",
 "Il exprime le jugement ou le sentiment du locuteur."),
(2, "Une phrase sans verbe conjugué, comme « Silence. Nuit noire. », s'appelle :", "une phrase nominale", "une phrase impérative", "une proposition subordonnée", "une question rhétorique",
 "La phrase nominale crée un effet de rapidité ou d'intensité."),
(2, "Dans un récit, l'imparfait sert surtout à :", "décrire le décor et les actions d'arrière-plan", "présenter les actions brèves de premier plan", "exprimer un ordre", "annoncer l'avenir",
 "Le passé simple porte les actions de premier plan, l'imparfait l'arrière-plan."),
(2, "Le sens connotatif d'un mot désigne :", "le sens second, affectif ou symbolique qu'il suggère", "son sens premier donné par le dictionnaire", "son nombre de syllabes", "son étymologie latine",
 "Le sens premier est la dénotation ; la connotation est un sens suggéré."),
(3, "« Pour qui sont ces serpents qui sifflent sur vos têtes ? » : la répétition du son [s] est :", "une allitération qui imite le sifflement", "une assonance en [i]", "une rime embrassée", "une anaphore",
 "La répétition d'une consonne est une allitération ; elle fait entendre les serpents."),
(3, "L'emploi massif du « nous » dans un texte engagé produit surtout :", "un effet de solidarité et d'implication collective", "une impression de distance froide", "une description objective", "un effet comique",
 "Le « nous » associe le locuteur et ses destinataires dans une même cause."),
(3, "Des points de suspension répétés dans les paroles d'un personnage traduisent souvent :", "l'hésitation ou une émotion qui coupe la parole", "une affirmation certaine et calme", "une énumération complète", "une question précise",
 "Les phrases inachevées marquent le trouble ou l'émotion."),
(3, "« larmes, chagrin, sanglots » : pour montrer un champ lexical de la tristesse, combien de mots faut-il réunir, selon l'usage ?", "au moins trois mots", "un seul mot", "au moins vingt mots", "aucun, le titre suffit",
 "Un mot isolé ne suffit pas : on regroupe plusieurs termes (au moins trois)."),
(4, "Un élève écrit : « Il y a une allitération en [r]. » Que manque-t-il pour que l'analyse soit complète ?", "la citation du passage et l'effet produit", "le nombre exact de lettres", "la date de naissance de l'auteur", "une autre allitération",
 "Repérage cité + procédé + interprétation : c'est la démarche complète."),
(4, "Quel registre de langue relève de la langue soutenue ?", "« Il s'en est allé sans mot dire. »", "« Il s'est tiré sans rien dire. »", "« Il est parti sans parler. »", "« Il a filé en douce. »",
 "« Sans mot dire » (et la tournure littéraire « s'en est allé ») relèvent du registre soutenu ; « parti sans parler » est courant ; « s'est tiré » et « filé en douce » sont familiers."),
]),

dict(
nom="L'œuvre poétique : genres poétiques et étude d'un recueil",
fiche="""## Les genres de la poésie
• Poésie lyrique : expression des sentiments personnels (amour, nostalgie, deuil). « Ô temps ! suspends ton vol » (Lamartine, 1820).
• Poésie épique : récit d'exploits héroïques, grandissement, hyperboles. « Ô soldats de l'an deux ! ô guerres ! épopées ! » (Hugo, 1853).
• Poésie didactique : enseigner une leçon ou un savoir. Les fables de La Fontaine : « La raison du plus fort est toujours la meilleure. »
• Poésie satirique : se moquer des vices et des travers pour les critiquer.
• Poésie parnassienne : le Parnasse (seconde moitié du XIXe siècle) défend « l'art pour l'art » : une poésie impersonnelle, à la forme parfaite, qui refuse l'épanchement lyrique (Leconte de Lisle, Gautier, Heredia).
• Poésie engagée : le poète prend position pour une cause (liberté, justice, dignité d'un peuple).

## La Négritude, une poésie engagée
Mouvement né dans les années 1930 à Paris autour de Léopold Sédar Senghor, Aimé Césaire et Léon-Gontran Damas. Il revendique la valeur des cultures noires et dénonce la colonisation.
En Côte d'Ivoire, Bernard Binlin Dadié (né en 1916 à Assinie) en est un grand représentant ; son recueil La Ronde des jours (1956) mêle engagement, célébration de l'Afrique, fraternité humaine et amour.

## Étudier un recueil
1. Présenter l'auteur et le recueil (date, contexte, structure, thèmes).
2. Définir un axe d'étude pour l'ensemble de l'œuvre.
3. Faire la lecture méthodique de plusieurs poèmes.
4. Présenter des exposés sur des thèmes du recueil.
5. Conclure par un jugement critique sur l'œuvre.

## Repères de versification
Vers régulier (alexandrin, décasyllabe, octosyllabe) ; vers libre (sans mètre fixe) ; verset (long vers rythmé, fréquent dans la poésie de la Négritude).

## Pièges à éviter
• Lyrique ne veut pas dire « joyeux » : un poème de deuil est lyrique.
• Ne pas confondre poésie épique (exploits) et poésie lyrique (sentiments).
• Le Parnasse refuse justement l'expression directe des émotions.""",
questions=[
(1, "Un poème dans lequel le poète exprime sa tristesse après un deuil relève de la poésie :", "lyrique", "épique", "didactique", "parnassienne",
 "L'expression des sentiments personnels définit le lyrisme."),
(1, "La poésie épique raconte surtout :", "des exploits héroïques", "des recettes de cuisine", "les sentiments intimes du poète", "des règles de grammaire",
 "Elle grandit les héros et leurs combats."),
(2, "« La raison du plus fort est toujours la meilleure » est la morale d'une fable : c'est de la poésie :", "didactique", "épique", "parnassienne", "lyrique",
 "La fable enseigne une leçon : elle est didactique."),
(2, "La formule « l'art pour l'art » est associée :", "au Parnasse", "à la Négritude", "à la poésie engagée", "à la poésie satirique",
 "Les Parnassiens veulent une poésie belle, sans utilité ni engagement."),
(2, "La Négritude est née dans les années :", "1930", "1830", "1990", "1660",
 "Elle naît dans les années 1930 à Paris parmi des étudiants noirs."),
(2, "Lequel de ces poètes n'est PAS un fondateur de la Négritude ?", "Leconte de Lisle", "Léopold Sédar Senghor", "Aimé Césaire", "Léon-Gontran Damas",
 "Leconte de Lisle est un poète parnassien du XIXe siècle."),
(2, "Bernard Binlin Dadié est né à :", "Assinie", "Korhogo", "Dakar", "Bamako",
 "Il est né en 1916 à Assinie, au sud-est de la Côte d'Ivoire."),
(3, "Un poème qui se moque des travers des puissants pour les critiquer relève de la poésie :", "satirique", "lyrique", "parnassienne", "didactique",
 "La satire critique en ridiculisant."),
(3, "Le long vers rythmé, proche de la prose, fréquent chez les poètes de la Négritude, s'appelle :", "le verset", "l'alexandrin", "le quatrain", "le sonnet",
 "Le verset dépasse la mesure du vers régulier."),
(3, "Quelle est la dernière étape de l'étude d'un recueil poétique en classe ?", "le jugement critique sur l'œuvre", "la situation de l'auteur", "le choix de l'axe d'étude", "la première lecture",
 "On termine par une conclusion qui évalue l'œuvre."),
(4, "Pourquoi la poésie parnassienne s'oppose-t-elle au lyrisme romantique ?", "elle refuse l'épanchement des sentiments personnels au profit de la forme", "elle refuse toute règle de versification", "elle n'écrit qu'en prose", "elle veut enseigner la morale",
 "Le Parnasse privilégie l'impersonnalité et la perfection formelle."),
(4, "Un poème qui célèbre l'Afrique et dénonce la colonisation appartient surtout à la poésie :", "engagée", "parnassienne", "didactique", "épique",
 "Le poète prend position pour une cause : c'est une poésie engagée."),
]),

dict(
nom="L'œuvre théâtrale : drames, absurde et action dramatique",
fiche="""## Les grandes formes du théâtre étudiées en Première
• Tragédie : un héros noble écrasé par un destin inévitable ; registre tragique. La tragédie grecque (Sophocle, Antigone) inspire encore les auteurs modernes : Jean Anouilh réécrit Antigone (créée en 1944).
• Drame bourgeois (XVIIIe siècle, Diderot) : des personnages de la bourgeoisie, des situations sérieuses de la vie quotidienne.
• Drame romantique (XIXe siècle, Hugo, Hernani en 1830) : mélange des genres (comique et tragique), refus des règles classiques.
• Théâtre de l'absurde (années 1950, Ionesco, Beckett) : personnages sans repères, langage qui tourne à vide, action presque inexistante ; il exprime l'absurdité de la condition humaine.
• Drame moderne : formes du XXe siècle qui renouvellent les thèmes et la mise en scène.

## L'action dramatique
• Exposition : présente les personnages et la situation.
• Nœud : le conflit se met en place et s'aggrave (péripéties).
• Dénouement : le conflit se résout (mort, mariage, réconciliation…).
• Le schéma actantiel décrit les forces en jeu :
[[schema:fr1-schema-actantiel|Le schéma actantiel : six actants]]

## Le texte de théâtre
• Répliques (paroles d'un personnage), tirade (longue réplique), monologue (personnage seul), aparté (paroles que les autres personnages ne sont pas censés entendre), stichomythie (échange de répliques très courtes).
• Didascalies : indications de mise en scène (gestes, ton, décor).
• Double énonciation : un personnage parle à un autre personnage, mais l'auteur s'adresse en même temps au public.

## Exemple d'analyse
Dans une scène de conflit, des répliques longues d'un roi face aux réponses brèves de l'héroïne montrent que la parole du pouvoir se heurte à un refus obstiné.

## Pièges à éviter
• Les didascalies ne sont pas prononcées par les acteurs.
• Ne pas confondre monologue (seul en scène) et tirade (longue réplique devant d'autres).
• L'actant n'est pas forcément une personne : un idéal ou une loi peut être destinateur.""",
questions=[
(1, "Les indications de gestes, de ton et de décor dans une pièce s'appellent :", "les didascalies", "les tirades", "les stichomythies", "les apartés",
 "Elles guident la mise en scène et ne sont pas dites par les acteurs."),
(1, "La partie de la pièce qui présente les personnages et la situation est :", "l'exposition", "le dénouement", "le nœud", "l'épilogue",
 "L'exposition informe le spectateur au début de la pièce."),
(2, "La double énonciation au théâtre signifie que :", "le personnage parle à un autre personnage et l'auteur s'adresse aussi au public", "deux acteurs parlent en même temps", "la pièce est écrite en deux langues", "chaque scène est jouée deux fois",
 "Le public reçoit toujours les répliques destinées aux personnages."),
(2, "Le drame romantique se caractérise par :", "le mélange du comique et du tragique et le refus des règles classiques", "le respect strict de la règle des trois unités", "l'absence totale de dialogue", "des personnages uniquement bourgeois et des situations quotidiennes",
 "Hugo défend le mélange des genres (Hernani, 1830)."),
(2, "Le théâtre de l'absurde s'est développé surtout dans les années :", "1950", "1650", "1830", "1750",
 "Ionesco et Beckett en sont les grandes figures."),
(2, "Dans le schéma actantiel, la force qui aide le sujet dans sa quête est :", "l'adjuvant", "l'opposant", "le destinataire", "l'objet",
 "L'opposant fait obstacle, l'adjuvant aide.", "fr1-schema-actantiel"),
(3, "Combien d'actants compte le schéma actantiel ?", "six", "quatre", "trois", "huit",
 "Destinateur, destinataire, sujet, objet, adjuvant, opposant.", "fr1-schema-actantiel"),
(3, "Un échange de répliques très courtes, vif et rapide, s'appelle :", "une stichomythie", "une tirade", "un monologue", "une didascalie",
 "La stichomythie traduit souvent un affrontement."),
(3, "Le drame bourgeois, né au XVIIIe siècle, met en scène :", "des bourgeois dans des situations sérieuses de la vie quotidienne", "des dieux et des héros mythologiques", "des rois uniquement", "des animaux qui parlent",
 "Diderot en est le principal théoricien."),
(3, "Paroles qu'un personnage prononce pour lui-même, sans que les autres personnages présents soient censés les entendre :", "un aparté", "une tirade", "une stichomythie", "une exposition",
 "Le public les entend, pas les autres personnages."),
(4, "Dans une tragédie, une loi divine qui pousse l'héroïne à agir occupe la place :", "du destinateur", "de l'adjuvant", "de l'objet", "de l'opposant",
 "Le destinateur est la force qui pousse le sujet à entreprendre sa quête.", "fr1-schema-actantiel"),
(4, "Un roi parle en longues répliques ; l'héroïne répond par des « non » brefs. Cette disproportion suggère :", "un refus obstiné face à la parole du pouvoir", "une complicité parfaite entre eux", "une scène comique de quiproquo", "un monologue intérieur",
 "Le contraste de longueur met en scène le conflit et l'obstination."),
]),

dict(
nom="Le roman : narration, personnage, espace et temps",
fiche="""## Les composantes du roman
• Le personnage : identité, portrait physique et moral, rôle dans l'histoire, évolution.
• L'espace : lieux de l'action (ville, village, forêt) ; il peut être réaliste ou symbolique.
• Le temps : époque de l'histoire et rythme du récit.
• La narration : qui raconte et comment.

## Le narrateur
• Narrateur personnage : il raconte à la 1re personne une histoire qu'il a vécue.
• Narrateur extérieur : il raconte à la 3e personne une histoire à laquelle il ne participe pas.
• Attention : le narrateur n'est pas l'auteur (sauf dans l'autobiographie).

## Le rythme du récit
• Scène : le temps du récit égale à peu près celui de l'histoire (dialogue).
• Sommaire : des années résumées en quelques lignes.
• Ellipse : une période passée sous silence (« Dix ans plus tard… »).
• Pause : l'histoire s'arrête pour une description ou un commentaire.
• Analepse : retour en arrière ; prolepse : anticipation.

## Les sous-genres romanesques
• Roman historique : fiction située dans un passé réel (Hugo, Notre-Dame de Paris, 1831).
• Roman autobiographique et autobiographie : l'auteur raconte sa propre vie ; dans l'autobiographie, auteur = narrateur = personnage principal (Rousseau, Les Confessions).
• Roman d'analyse : étude fine des sentiments et des passions (Madame de La Fayette, La Princesse de Clèves, 1678).
• Nouveau roman (années 1950) : remet en cause le personnage traditionnel, l'intrigue et la chronologie.

## Le groupement de textes
On étudie plusieurs extraits autour d'un axe commun, on fait la lecture méthodique de chacun, puis on dresse un tableau comparatif.

## Exemple
« Dix ans passèrent. Kouamé revint à Daloa, les cheveux blanchis. » → ellipse puis reprise du récit.

## Pièges à éviter
• Ne pas confondre l'auteur, le narrateur et le personnage.
• L'analepse n'est pas un résumé : c'est un retour à des événements antérieurs.""",
questions=[
(1, "Dans un roman, celui qui raconte l'histoire s'appelle :", "le narrateur", "l'éditeur", "le lecteur", "le personnage secondaire",
 "Le narrateur est l'instance qui raconte, différente de l'auteur réel."),
(1, "« Dix ans plus tard, il revint au village. » Le passage des dix années sous silence est :", "une ellipse", "une pause", "une scène", "une analepse",
 "Une période de l'histoire n'est pas racontée."),
(2, "Un retour en arrière dans le récit s'appelle :", "une analepse", "une prolepse", "une ellipse", "un sommaire",
 "La prolepse est au contraire une anticipation."),
(2, "Lorsque le récit s'interrompt pour une longue description du paysage, on parle de :", "pause", "ellipse", "sommaire", "prolepse",
 "L'histoire n'avance plus pendant la description."),
(2, "Dans l'autobiographie, on a :", "auteur = narrateur = personnage principal", "un narrateur extérieur à l'histoire", "un héros totalement imaginaire", "un récit écrit uniquement au futur",
 "C'est le récit qu'une personne réelle fait de sa propre vie."),
(2, "Un roman qui étudie finement les sentiments et les passions des personnages est un roman :", "d'analyse", "historique", "d'aventures", "de science-fiction",
 "La Princesse de Clèves (1678) en est un modèle."),
(3, "Le nouveau roman, apparu dans les années 1950, se caractérise par :", "la remise en cause du personnage, de l'intrigue et de la chronologie", "le retour aux romans de chevalerie", "l'obligation d'un narrateur omniscient", "le récit d'exploits épiques",
 "Il bouscule les conventions du roman traditionnel."),
(3, "Un roman qui place une intrigue inventée dans un passé réel est un roman :", "historique", "autobiographique", "d'analyse", "épistolaire",
 "Ex. : Notre-Dame de Paris (1831) se déroule au XVe siècle."),
(3, "Des années résumées en quelques lignes : c'est :", "un sommaire", "une scène", "une pause", "une prolepse",
 "Le sommaire accélère le récit."),
(3, "Un narrateur qui dit « je » et raconte des événements qu'il a vécus est :", "un narrateur personnage", "un narrateur extérieur", "toujours l'auteur lui-même", "un destinataire",
 "Il participe à l'histoire ; ce n'est pas forcément l'auteur réel."),
(4, "Dans un groupement de textes romanesques, l'étape finale qui permet de rapprocher les extraits est :", "le tableau comparatif et la conclusion", "la lecture expressive du premier texte", "le choix d'un seul extrait", "la biographie de chaque auteur",
 "On compare les textes autour de l'axe commun."),
(4, "« Plus tard, elle regretterait amèrement ce choix. » Ce passage annonce un événement futur : c'est :", "une prolepse", "une analepse", "une ellipse", "une pause",
 "Le récit anticipe sur la suite de l'histoire."),
]),

dict(
nom="La focalisation ou point de vue narratif",
fiche="""## Définition
La focalisation (ou point de vue) indique à travers quel regard le lecteur perçoit l'histoire et ce que le narrateur sait des personnages.
[[schema:fr1-focalisations|Les trois focalisations]]

## Focalisation zéro (narrateur omniscient)
Le narrateur sait tout : les pensées de tous les personnages, leur passé, leur avenir, ce qui se passe en différents lieux.
« Awa souriait, mais au fond d'elle grandissait une peur qu'elle ne s'avouait pas ; à Bouaké, au même moment, son frère préparait son départ. »

## Focalisation interne
Le récit est vu à travers les yeux et les pensées d'un seul personnage. Le lecteur ne sait que ce que ce personnage voit, entend, ressent.
« Konan aperçut une silhouette au bout de la ruelle. Était-ce son père ? Son cœur se mit à battre. »
Indices : verbes de perception (voir, entendre, sentir), questions intérieures, impressions subjectives.

## Focalisation externe
Le narrateur se comporte comme une caméra : il décrit gestes et paroles de l'extérieur, sans entrer dans les pensées.
« Un homme entra, posa son sac, regarda la salle sans un mot, puis ressortit. »
Effet : mystère, suspense, objectivité.

## Méthode pour identifier
1. Le narrateur entre-t-il dans les pensées de plusieurs personnages ? → zéro.
2. Tout est-il perçu par un seul personnage ? → interne.
3. Ne voit-on que l'extérieur, sans pensées ni explications ? → externe.

## Effets à interpréter
• Zéro : vue d'ensemble, le lecteur comprend tout, parfois avant les personnages.
• Interne : identification au personnage, émotion, subjectivité.
• Externe : distance, énigme, suspense.

## Pièges à éviter
• Un récit à la 1re personne n'est pas automatiquement en focalisation interne… mais il l'est très souvent.
• Un même roman peut changer de focalisation d'un passage à l'autre.
• Ne pas confondre la focalisation (qui voit ?) et la personne grammaticale (qui raconte ?).""",
questions=[
(1, "Quand le narrateur connaît les pensées de tous les personnages, la focalisation est :", "zéro", "interne", "externe", "neutre et interne",
 "Le narrateur omniscient sait tout.", "fr1-focalisations"),
(1, "Un narrateur qui décrit seulement les gestes et paroles, comme une caméra, adopte la focalisation :", "externe", "interne", "zéro", "omnisciente",
 "Il ne pénètre pas dans les pensées des personnages."),
(2, "« Konan aperçut une silhouette. Était-ce son père ? Son cœur battait. » La focalisation est :", "interne", "externe", "zéro", "impossible à déterminer",
 "Tout est perçu et ressenti par Konan."),
(2, "« Un homme entra, posa son sac, regarda la salle sans un mot, puis ressortit. » La focalisation est :", "externe", "interne", "zéro", "omnisciente",
 "On ne connaît ni son identité ni ses pensées."),
(2, "Quel indice signale le plus souvent une focalisation interne ?", "des verbes de perception et des pensées d'un seul personnage", "des informations sur l'avenir de tous les personnages", "l'absence totale de verbes", "des dates historiques précises",
 "On suit les perceptions d'un personnage unique."),
(2, "Dans la focalisation zéro, par rapport aux personnages, le narrateur :", "en sait plus qu'eux", "en sait moins qu'eux", "en sait exactement autant qu'un seul d'entre eux", "ne sait rien",
 "Il domine toute l'histoire.", "fr1-focalisations"),
(3, "Quel effet produit surtout la focalisation externe ?", "le mystère et le suspense", "l'identification totale au héros", "la connaissance complète des pensées", "le retour en arrière",
 "Le lecteur ignore ce que pensent les personnages."),
(3, "« Awa souriait, mais une peur grandissait en elle ; à Bouaké, son frère préparait déjà son départ. » La focalisation est :", "zéro", "interne", "externe", "dialoguée",
 "Le narrateur connaît les sentiments cachés d'Awa et ce qui se passe ailleurs."),
(3, "La question « qui voit ? » sert à déterminer :", "la focalisation", "la personne grammaticale du narrateur", "le genre de l'œuvre", "la date du récit",
 "La focalisation concerne le point de vue, non la personne qui raconte."),
(3, "Quel effet produit surtout la focalisation interne sur le lecteur ?", "il s'identifie au personnage et partage ses émotions", "il garde une distance totale", "il connaît l'avenir de tous", "il ne comprend rien à l'histoire",
 "On vit la scène de l'intérieur."),
(4, "Pourquoi un auteur de roman policier choisit-il souvent la focalisation externe pour présenter le coupable ?", "pour cacher ses pensées et entretenir l'énigme", "pour révéler tout de suite son crime", "pour raconter sa vie entière", "pour supprimer les dialogues",
 "Ne montrer que l'extérieur garde le mystère."),
(4, "Un même roman passe d'un chapitre en focalisation interne à un chapitre en focalisation zéro. C'est :", "possible et fréquent", "une faute de construction", "interdit par les règles du roman", "le signe qu'il y a deux auteurs",
 "Les romanciers varient souvent les points de vue."),
]),

dict(
nom="Les tonalités littéraires dans les textes",
fiche="""## Définition
La tonalité (ou registre) est l'effet dominant qu'un texte cherche à produire sur le lecteur : émotion, rire, admiration, indignation… Un même genre peut avoir des tonalités différentes.

## Les principales tonalités et leurs indices
• Lyrique : expression des sentiments du « je » ; exclamations, apostrophes, vocabulaire affectif. « Ô temps ! suspends ton vol » (Lamartine).
• Comique : faire rire (comique de mots, de gestes, de situation, de caractère) ; il peut avoir une portée critique (parodique, satirique).
• Tragique : un héros écrasé par la fatalité ; vocabulaire du destin, de la mort, impuissance.
• Épique : héros hors du commun, exploits, hyperboles, combats, pluriels grandissants.
• Dramatique : enchaînement d'actions violentes, suspense ; il suscite l'angoisse et l'attente de l'issue.
• Pathétique : émouvoir jusqu'aux larmes devant la souffrance ; lexique de la douleur, plaintes.
• Ironique : dire le contraire de ce qu'on pense pour critiquer (antiphrase).
• Fantastique : irruption de l'étrange dans le réel ; hésitation entre explication naturelle et surnaturelle.
• Réaliste : représenter le réel avec précision (détails concrets, lieux, objets).
• Oratoire : convaincre ou persuader un auditoire (apostrophes, questions rhétoriques, rythme ample).
• Polémique : attaquer avec vigueur une idée ou un adversaire ; indignation.
• Didactique : instruire, transmettre un savoir.

## Tragique, dramatique ou pathétique ?
• Tragique : on sait que le héros est condamné ; la fatalité domine.
• Dramatique : l'issue est incertaine ; le suspense domine.
• Pathétique : la souffrance émeut ; la pitié domine.

## Méthode
1. Noter l'émotion ressentie à la lecture.
2. Chercher les indices qui la produisent.
3. Nommer la tonalité et justifier.

## Pièges à éviter
• Un texte peut mêler plusieurs tonalités : on cherche la dominante.
• Lyrique ne signifie pas « heureux ».
• Ironique n'est pas synonyme de comique : l'ironie vise à critiquer.""",
questions=[
(1, "La tonalité qui cherche à faire rire est :", "comique", "tragique", "pathétique", "didactique",
 "Le comique peut porter sur les mots, les gestes, les situations ou les caractères."),
(1, "La tonalité qui vise à instruire, à transmettre un savoir, est :", "didactique", "épique", "lyrique", "fantastique",
 "Le texte didactique enseigne."),
(2, "Un récit plein d'actions violentes dont l'issue reste incertaine relève surtout de la tonalité :", "dramatique", "didactique", "lyrique", "réaliste",
 "Le suspense domine ; la fatalité n'est pas encore jouée."),
(2, "Un discours qui multiplie apostrophes et questions rhétoriques pour convaincre une foule relève de la tonalité :", "oratoire", "fantastique", "réaliste", "comique",
 "La tonalité oratoire s'adresse à un auditoire pour le persuader."),
(2, "Dans la tonalité fantastique, le lecteur :", "hésite entre une explication naturelle et une explication surnaturelle", "rit des défauts d'un personnage", "admire les exploits d'un héros", "apprend une leçon de sciences",
 "Le doute est au cœur du fantastique."),
(2, "Un texte qui attaque violemment un adversaire et exprime l'indignation est :", "polémique", "lyrique", "didactique", "fantastique",
 "La polémique est un combat par les mots."),
(3, "Quel trait distingue le tragique du pathétique ?", "le tragique met en avant la fatalité, le pathétique la souffrance qui émeut", "le tragique fait rire, le pathétique fait peur", "le pathétique n'existe qu'en poésie", "il n'y a aucune différence",
 "Le tragique repose sur le destin ; le pathétique sur la pitié."),
(3, "« Quel courage admirable ! » dit un personnage devant un soldat qui s'enfuit. La tonalité est :", "ironique", "épique", "lyrique", "réaliste",
 "On dit le contraire de ce qu'on pense : c'est une antiphrase ironique."),
(3, "Une description précise d'un marché d'Adjamé, avec prix, odeurs et objets concrets, relève surtout de la tonalité :", "réaliste", "fantastique", "épique", "tragique",
 "Les détails concrets visent à reproduire le réel."),
(3, "Hyperboles, héros invincible, combats grandioses : ces indices signalent la tonalité :", "épique", "pathétique", "didactique", "ironique",
 "L'épique grandit les héros et leurs exploits."),
(4, "Pourquoi dit-on que l'ironie n'est pas un simple effet comique ?", "parce qu'elle vise d'abord à critiquer ou dénoncer", "parce qu'elle n'utilise jamais l'antiphrase", "parce qu'elle n'existe qu'au théâtre", "parce qu'elle fait toujours pleurer",
 "Le sourire qu'elle provoque sert une critique."),
(4, "Un texte présente à la fois des passages drôles et une critique sévère des mœurs. Pour définir sa tonalité, il faut :", "chercher la tonalité dominante et signaler le mélange", "choisir au hasard une des tonalités", "dire qu'il n'a pas de tonalité", "ne retenir que la première phrase",
 "Plusieurs tonalités peuvent coexister ; on dégage la dominante (ici, satirique)."),
]),

dict(
nom="Le rythme en poésie et en prose",
fiche="""## Le rythme en poésie
Le rythme naît du retour régulier des accents et des pauses.
• Accent tonique : en français, il tombe sur la dernière syllabe prononcée d'un mot ou d'un groupe de mots.
• Césure : pause principale à l'intérieur du vers ; dans l'alexandrin classique, elle sépare deux hémistiches de 6 syllabes (6//6).
« Pour qui sont ces serpents // qui sifflent sur vos têtes ? » (Racine, 1667)
• Coupes : pauses secondaires à l'intérieur de chaque hémistiche.

## Les types de rythme
• Binaire : deux mesures (ou quatre). Alexandrin 6//6 (mesures égales), décasyllabe 4//6 (mesures inégales).
• Ternaire : trois mesures. L'alexandrin romantique peut se découper 4/4/4.
• Accumulatif : succession de nombreux éléments.
• Croissant : mesures de plus en plus longues ; décroissant : de plus en plus courtes.
• Régulier ou irrégulier selon que les mesures sont égales ou non.

## Enjambement, rejet, contre-rejet
• Enjambement : la phrase continue sur le vers suivant sans pause en fin de vers.
• Rejet : un élément court, rejeté au début du vers suivant, est mis en valeur.
« Serait-ce déjà lui ? C'est bien à l'escalier / Dérobé. » (Hugo, Hernani, 1830) → « Dérobé » est en rejet.
• Contre-rejet : un élément court placé à la fin d'un vers annonce une phrase qui se poursuit au vers suivant.

## Le rythme en prose
Il repose sur la longueur et la construction des phrases.
• Rythme ternaire : « Il travaille, il épargne, il réussit. »
• Rythme croissant : « Il marcha, il courut à perdre haleine, il traversa tout le quartier de Treichville sans s'arrêter. »
• Phrases brèves : rapidité, tension ; phrases longues : ampleur, lenteur, solennité.

## Interpréter le rythme
• Binaire : équilibre, opposition ou parallélisme.
• Ternaire : élan, plénitude.
• Rejet : mise en relief d'un mot clé.

## Pièges à éviter
• L'enjambement (phrase qui continue) n'est pas le rejet (mot court mis en relief).
• Compter les syllabes en tenant compte du « e » muet.""",
questions=[
(1, "Dans l'alexandrin classique, la césure sépare deux hémistiches de :", "6 syllabes chacun", "4 et 8 syllabes", "3 syllabes chacun", "5 et 7 syllabes",
 "Alexandrin classique : 6//6."),
(1, "« Il travaille, il épargne, il réussit. » Ce rythme est :", "ternaire", "binaire", "décroissant", "irrégulier à deux temps",
 "Trois groupes successifs : rythme ternaire."),
(2, "En français, l'accent tonique tombe sur :", "la dernière syllabe prononcée du mot ou du groupe", "la première syllabe de chaque mot", "toutes les voyelles", "le « e » muet final",
 "Ex. : « une maiSON », « au marCHÉ »."),
(2, "Quand la phrase se poursuit sur le vers suivant sans pause, on parle :", "d'enjambement", "de césure", "de rime riche", "d'hémistiche",
 "Le sens déborde du vers."),
(2, "« C'est bien à l'escalier / Dérobé. » Le mot « Dérobé » est :", "en rejet", "en contre-rejet", "à la césure", "une rime embrassée",
 "Mot court rejeté au début du vers suivant et mis en relief."),
(2, "Un rythme dont les mesures sont de plus en plus longues est :", "croissant", "décroissant", "binaire", "régulier",
 "Les groupes s'allongent progressivement."),
(3, "Combien de syllabes compte « Pour qui sont ces serpents qui sifflent sur vos têtes ? »", "12", "10", "11", "13",
 "Pour-qui-sont-ces-ser-pents / qui-sif-flent-sur-vos-têtes : 12 (le « e » final de « têtes » ne compte pas)."),
(3, "Un élément court placé en fin de vers et qui annonce une phrase continuant au vers suivant est :", "un contre-rejet", "un rejet", "une césure", "une coupe lyrique",
 "Le contre-rejet est le symétrique du rejet."),
(3, "Une suite de phrases très brèves dans un récit produit surtout un effet de :", "rapidité et de tension", "lenteur solennelle", "calme et de repos", "description détaillée",
 "Le rythme haché accélère l'action."),
(3, "Quel effet produit le plus souvent un rythme binaire ?", "un effet d'équilibre, de parallélisme ou d'opposition", "un effet d'accumulation désordonnée", "un effet de suspense absolu", "aucun effet possible",
 "Les deux mesures égales se répondent."),
(4, "« Il marcha, il courut à perdre haleine, il traversa tout le quartier sans s'arrêter. » Ce rythme est :", "croissant", "décroissant", "binaire", "régulier",
 "Les trois groupes sont de plus en plus longs, ce qui traduit l'élan."),
(4, "Pourquoi un poète place-t-il un mot clé en rejet ?", "pour le mettre en relief par la surprise de sa position", "pour respecter la rime", "pour allonger le vers", "pour supprimer la césure",
 "Isolé au début du vers suivant, le mot attire l'attention."),
]),

dict(
nom="Les temps verbaux : système du récit et système du discours",
fiche="""## Deux systèmes de temps
• Système du récit (énoncé coupé de la situation d'énonciation) : le passé simple, l'imparfait, le plus-que-parfait, le passé antérieur, le conditionnel (futur dans le passé). Souvent à la 3e personne ; indices de temps comme « ce jour-là, la veille, le lendemain ».
« Ce jour-là, Yao quitta Man ; il pleuvait depuis la veille. »
• Système du discours (énoncé ancré dans la situation d'énonciation) : le présent, le passé composé, l'imparfait, le futur. Présence de « je/tu », indices comme « aujourd'hui, hier, demain, ici ».
« Hier, j'ai quitté Man ; demain, je serai à Abidjan. »

## Valeurs des temps du récit
• Passé simple : actions de premier plan, brèves, qui font avancer l'histoire.
• Imparfait : arrière-plan, description, habitude, action en cours.
• Plus-que-parfait : action antérieure à une autre action passée.
• Conditionnel : futur vu depuis le passé (« Il savait qu'il reviendrait. »).

## Valeurs du présent
• Présent d'énonciation : ce qui se passe au moment où l'on parle.
• Présent de vérité générale : « L'eau bout à 100 °C. »
• Présent de narration : présent employé dans un récit au passé pour rendre la scène vivante.
• Présent d'habitude : « Chaque matin, il prend le gbaka. »

## Ruptures et glissements
• Rupture : passage brusque d'un système à l'autre (ex. : le narrateur interrompt son récit pour commenter au présent).
• Passage du passé simple au présent de narration : dramatisation, accélération.

## Exemple
« Le soleil se couchait. Soudain, un cri retentit. » → imparfait (décor) / passé simple (événement soudain).

## Pièges à éviter
• L'imparfait appartient aux deux systèmes.
• Le présent dans un récit au passé n'est pas une faute : c'est souvent un présent de narration.
• « Hier » appartient au discours ; « la veille » au récit.""",
questions=[
(1, "Quel temps est caractéristique du système du récit ?", "le passé simple", "le passé composé", "le futur simple", "le présent d'énonciation",
 "Le passé simple est le temps de base du récit."),
(1, "« L'eau bout à 100 °C. » Ce présent est un présent de :", "vérité générale", "narration", "énonciation", "futur proche",
 "Il exprime une vérité valable en tout temps."),
(2, "« Le soleil se couchait. Soudain, un cri retentit. » Le passé simple « retentit » exprime :", "une action soudaine de premier plan", "une description de décor", "une habitude", "une vérité générale",
 "L'imparfait installe le décor, le passé simple marque l'événement."),
(2, "Quel indice de temps appartient au système du récit ?", "la veille", "hier", "demain", "aujourd'hui",
 "« La veille » ne dépend pas du moment où l'on parle."),
(2, "« Hier, j'ai quitté Man. » Cette phrase relève du système :", "du discours", "du récit", "de la description pure", "de l'argumentation exclusivement",
 "Présence du « je », de « hier » et du passé composé."),
(2, "« Il avait plu toute la nuit quand il sortit. » Le plus-que-parfait exprime :", "une action antérieure à une autre action passée", "une action future", "une habitude présente", "un ordre",
 "La pluie précède la sortie."),
(3, "« Il savait qu'il reviendrait un jour à Odienné. » Le conditionnel « reviendrait » a ici une valeur de :", "futur dans le passé", "hypothèse irréelle", "politesse", "vérité générale",
 "Il exprime un avenir vu depuis un moment passé."),
(3, "Dans un récit au passé, le narrateur écrit soudain : « Il ouvre la porte, un homme surgit. » Ce présent est un présent :", "de narration", "de vérité générale", "d'habitude", "d'énonciation",
 "Il rend la scène plus vivante et dramatique."),
(3, "Quel temps appartient à la fois au système du récit et au système du discours ?", "l'imparfait", "le passé simple", "le passé antérieur", "le passé composé",
 "L'imparfait s'emploie dans les deux systèmes ; le passé composé, lui, relève du discours."),
(3, "« Chaque matin, il prend le gbaka pour aller au travail. » Ce présent exprime :", "une habitude", "une vérité scientifique", "une action passée", "un ordre",
 "« Chaque matin » signale la répétition."),
(4, "Un narrateur interrompt son récit au passé simple pour écrire : « Je pense aujourd'hui que j'avais tort. » Il y a :", "une rupture vers le système du discours", "une faute de concordance", "un présent de narration", "un passé antérieur",
 "Le narrateur commente depuis son présent : passage au discours."),
(4, "Pourquoi un romancier passe-t-il du passé simple au présent au moment le plus intense d'une scène ?", "pour dramatiser et rendre l'action plus vivante", "pour indiquer une vérité générale", "pour marquer une habitude", "pour passer au futur",
 "Le présent de narration rapproche l'action du lecteur."),
]),

dict(
nom="Les types de raisonnement",
fiche="""## Définition
Un raisonnement est l'enchaînement logique d'idées qui conduit à une conclusion. Identifier le raisonnement d'un texte aide à comprendre sa démarche argumentative.

## Le raisonnement déductif
Il va du général au particulier : on part d'une loi ou d'une vérité générale et on l'applique à un cas.
« Tous les êtres vivants ont besoin d'eau. Le cacaoyer est un être vivant. Donc le cacaoyer a besoin d'eau. »
Ce modèle à trois propositions s'appelle un syllogisme.

## Le raisonnement inductif
Il va du particulier au général : à partir de plusieurs exemples, on tire une règle.
« Les élèves de Bouaké, de Gagnoa et de San-Pédro qui lisent beaucoup écrivent mieux. Donc la lecture améliore l'écriture. »
Limite : quelques cas ne prouvent pas toujours une loi générale.

## Le raisonnement par analogie
Il rapproche deux réalités qui se ressemblent pour éclairer l'une par l'autre.
« Une nation est comme un corps : si un membre souffre, tout le corps souffre. »

## Le raisonnement par opposition (ou dialectique)
Il confronte une thèse et une thèse contraire pour aboutir à une position nuancée.

## Le raisonnement par l'absurde
On suppose vraie la thèse adverse et on montre qu'elle conduit à une conséquence absurde ou inacceptable : elle est donc fausse.
« Si l'école était inutile, aucun pays instruit ne se développerait mieux qu'un autre : c'est démenti par les faits. »

## Le raisonnement concessif
On accorde une part de vérité à l'adversaire avant de la dépasser (certes… mais).

## Méthode
1. Repérer la conclusion du texte.
2. Observer d'où elle vient : d'une loi générale (déduction), d'exemples (induction), d'une comparaison (analogie), d'une hypothèse adverse réfutée (absurde).

## Pièges à éviter
• Déductif = du général au particulier ; inductif = du particulier au général (ne pas les inverser).
• Une comparaison isolée n'est pas forcément un raisonnement par analogie : il faut qu'elle serve à démontrer.""",
questions=[
(1, "Le raisonnement déductif va :", "du général au particulier", "du particulier au général", "d'une comparaison à une autre", "du présent au futur",
 "On applique une vérité générale à un cas précis."),
(1, "Le raisonnement inductif va :", "du particulier au général", "du général au particulier", "de la conclusion à l'introduction", "d'une thèse à son contraire",
 "On tire une règle de plusieurs cas observés."),
(2, "Un raisonnement en trois propositions (majeure, mineure, conclusion) s'appelle :", "un syllogisme", "une analogie", "une concession", "une antithèse",
 "Ex. : « Tous les hommes sont mortels ; Socrate est un homme ; donc Socrate est mortel. »"),
(2, "« Une nation est comme un corps : si un membre souffre, tout le corps souffre. » C'est un raisonnement :", "par analogie", "par l'absurde", "inductif", "déductif",
 "On éclaire la nation en la rapprochant du corps."),
(2, "« Plusieurs villes qui ont planté des arbres ont vu baisser la chaleur. Donc planter des arbres rafraîchit les villes. » C'est un raisonnement :", "inductif", "déductif", "par l'absurde", "concessif",
 "On généralise à partir d'exemples."),
(2, "« Certes, le téléphone distrait les élèves, mais il peut aussi les aider à apprendre. » C'est un raisonnement :", "concessif", "par analogie", "par l'absurde", "inductif",
 "On accorde un point avant de le dépasser."),
(3, "Le raisonnement par l'absurde consiste à :", "supposer vraie la thèse adverse pour montrer qu'elle mène à une conséquence inacceptable", "comparer deux réalités semblables", "multiplier les exemples concrets", "répéter la même idée",
 "La thèse adverse se détruit par ses propres conséquences."),
(3, "« Tous les métaux conduisent l'électricité. Le cuivre est un métal. Donc le cuivre conduit l'électricité. » C'est un raisonnement :", "déductif", "inductif", "par analogie", "par opposition",
 "Une loi générale est appliquée au cas du cuivre."),
(3, "Un texte qui expose une thèse, puis la thèse contraire, avant de proposer une position nuancée suit un raisonnement :", "par opposition (dialectique)", "par analogie", "inductif simple", "par l'absurde",
 "Il confronte deux points de vue."),
(3, "Quelle est la principale limite du raisonnement inductif ?", "quelques exemples ne suffisent pas toujours à prouver une loi générale", "il ne contient aucun exemple", "il va toujours du général au particulier", "il est interdit dans un texte argumentatif",
 "Une généralisation hâtive peut être fausse."),
(4, "« Si tout le monde refusait de payer l'impôt, il n'y aurait plus ni écoles ni hôpitaux : refuser l'impôt est donc intenable. » C'est un raisonnement :", "par l'absurde", "par analogie", "inductif", "concessif",
 "On pousse l'attitude adverse jusqu'à une conséquence inacceptable."),
(4, "Pour identifier un raisonnement, la première chose à repérer dans le texte est :", "la conclusion à laquelle il aboutit", "le nom de l'auteur", "le nombre de paragraphes", "la ponctuation finale",
 "On remonte ensuite d'où vient cette conclusion."),
]),

dict(
nom="L'implicite : présupposé et sous-entendu",
fiche="""## Définition
L'implicite est ce qui est communiqué sans être dit directement. On distingue le présupposé et le sous-entendu.

## Le présupposé
Information contenue dans l'énoncé lui-même, qu'on ne peut pas contester même si on nie la phrase.
• « Koffi a arrêté de fumer. » → présupposé : Koffi fumait avant.
• « Koffi n'a pas arrêté de fumer. » → le présupposé reste : il fumait.
Marques fréquentes : verbes de changement (arrêter, cesser, commencer, continuer), adverbes (encore, déjà, ne… plus, de nouveau), certaines subordonnées (« Je regrette que tu sois parti » → tu es parti), articles définis (« Le directeur du lycée est malade » → il existe un directeur).

## Le sous-entendu
Information que le destinataire déduit de la situation et du contexte ; l'émetteur peut toujours la nier.
• « Il fait chaud ici… » → sous-entendu possible : ouvre la fenêtre, ou mets le ventilateur.
• « Tu as vu l'heure ? » → sous-entendu : tu es en retard.
Le sous-entendu dépend du contexte : la même phrase peut avoir d'autres sens dans une autre situation.

## Tableau de différence
• Présupposé : inscrit dans la langue, non discutable, résiste à la négation.
• Sous-entendu : dépend du contexte, discutable, peut être démenti (« Je n'ai jamais dit ça ! »).

## Usages
• Dans l'argumentation, l'implicite permet de faire passer une idée sans l'affirmer.
• Dans la publicité, la satire et le discours politique, il est très fréquent.
• En lecture méthodique, repérer l'implicite permet de dégager les intentions cachées de l'auteur.

## Exemple résolu
« Cette fois, le maire tiendra-t-il ses promesses ? »
→ Présupposé : le maire a fait des promesses (et il y a eu d'autres fois).
→ Sous-entendu : il ne les a pas tenues jusqu'ici.

## Pièges à éviter
• Le présupposé n'est pas une supposition : c'est une information tenue pour acquise.
• Pour vérifier un présupposé, mettre la phrase à la forme négative : le présupposé demeure.""",
questions=[
(1, "L'implicite désigne :", "ce qui est communiqué sans être dit directement", "ce qui est écrit en gras", "le titre d'un texte", "les mots étrangers d'un texte",
 "Il comprend le présupposé et le sous-entendu."),
(1, "« Koffi a arrêté de fumer. » Quel est le présupposé ?", "Koffi fumait avant.", "Koffi est malade.", "Koffi n'a jamais fumé.", "Koffi va fumer demain.",
 "Le verbe « arrêter » présuppose une situation antérieure."),
(2, "Quelle est la propriété du présupposé ?", "il reste vrai même si l'on met la phrase à la forme négative", "il dépend entièrement du contexte", "l'émetteur peut toujours le nier", "il n'existe qu'à l'oral",
 "« Koffi n'a pas arrêté de fumer » présuppose toujours qu'il fumait."),
(2, "« Il fait chaud ici… », dit un invité. Ce qu'il veut sans doute faire comprendre (« ouvre la fenêtre ») est :", "un sous-entendu", "un présupposé", "une dénotation", "une métaphore",
 "Il se déduit de la situation et peut être nié."),
(2, "Quel mot crée souvent un présupposé ?", "encore", "table", "rouge", "manger",
 "« Il pleut encore » présuppose qu'il pleuvait déjà."),
(2, "« Tu as vu l'heure ? » dit un père à son fils qui rentre tard. Le sous-entendu est :", "tu rentres trop tard", "il existe une horloge", "le fils sait lire l'heure", "le père a une montre neuve",
 "Ce reproche se déduit de la situation."),
(3, "« Je regrette que tu sois parti. » Quel est le présupposé ?", "Tu es parti.", "Tu vas revenir.", "Je suis parti aussi.", "Tu n'es jamais parti.",
 "Le verbe « regretter que » présuppose la réalité du fait."),
(3, "Lequel de ces traits caractérise le sous-entendu ?", "il dépend du contexte et peut être démenti", "il est inscrit dans le sens des mots et résiste à la négation", "il est toujours écrit entre parenthèses", "il ne peut pas exister dans un dialogue",
 "L'émetteur peut répondre : « Je n'ai jamais dit ça ! »"),
(3, "« Cette fois, le maire tiendra-t-il ses promesses ? » Quel sous-entendu se dégage ?", "le maire n'a pas tenu ses promesses jusqu'ici", "le maire n'a jamais fait de promesses", "le maire est très apprécié de tous", "il n'y a pas de maire",
 "L'expression « cette fois » laisse entendre des échecs précédents."),
(3, "« Le directeur du lycée est absent. » Quel est le présupposé lié à l'article défini ?", "il existe un directeur du lycée", "le directeur est malade", "le directeur va démissionner", "le lycée est fermé",
 "L'article défini présuppose l'existence de ce qu'il désigne."),
(4, "Pourquoi l'implicite est-il très utilisé dans la satire et la publicité ?", "il fait passer une idée sans l'affirmer ouvertement", "il rend le texte plus long", "il évite d'employer des verbes", "il oblige à écrire en vers",
 "L'auteur suggère sans pouvoir être accusé d'avoir affirmé."),
(4, "Pour vérifier qu'une information est un présupposé, quel test peut-on faire ?", "mettre la phrase à la forme négative et voir si l'information demeure", "lire la phrase à voix haute", "compter les syllabes", "remplacer tous les verbes par des noms",
 "Le présupposé résiste à la négation, contrairement à ce qui est posé."),
]),

dict(
nom="Lire les consignes et élaborer un plan",
fiche="""## Information et consigne
Un sujet (production écrite, dissertation) comporte souvent deux parties :
• L'information : la citation ou l'affirmation à étudier (thème, thèse, mots clés).
• La consigne : ce qu'on demande de faire, introduite par un verbe à l'impératif ou une question.
Ex. : « Un écrivain affirme : "Lire, c'est voyager sans bagages." [information] Vous expliquerez cette affirmation en vous appuyant sur des exemples précis. [consigne] »

## Analyser les mots clés
On souligne les mots importants de l'information et on précise leur sens (définitions, synonymes). Ici : « lire », « voyager », « sans bagages » (sans frais, sans se déplacer).

## Le verbe de la consigne détermine le plan
• Expliquez, justifiez, montrez, commentez, illustrez, étayez → plan explicatif (analytique) : on développe et prouve la thèse.
• Discutez, appréciez, partagez-vous ce point de vue ?, qu'en pensez-vous ? → plan dialectique : thèse puis antithèse (et éventuellement synthèse).
• Réfutez → plan qui s'oppose à la thèse.
• Comparez → plan comparatif (ressemblances, différences).
[[schema:fr1-plans-dissertation|Le verbe de la consigne indique le type de plan]]

## Les trois types de plan
• Explicatif : 2 ou 3 parties qui développent chacune un aspect de la même thèse.
• Dialectique : 1) arguments pour ; 2) arguments contre ; (3) dépassement.
• Comparatif : points communs puis différences.

## Méthode en quatre étapes
1. Séparer information et consigne.
2. Relever et définir les mots clés.
3. Reformuler la thèse avec ses propres mots.
4. Choisir le plan selon le verbe de la consigne.

## Pièges à éviter
• Faire un plan dialectique quand la consigne demande « justifiez » : c'est un hors-sujet partiel.
• Oublier une partie de la consigne (« en vous appuyant sur des exemples précis »).
• Recopier la citation au lieu de la reformuler.""",
questions=[
(1, "Dans un sujet, la partie qui dit ce qu'il faut faire s'appelle :", "la consigne", "l'information", "la problématique", "la conclusion",
 "Elle est introduite par un verbe d'action ou une question."),
(1, "La citation ou l'affirmation à étudier dans un sujet constitue :", "l'information", "la consigne", "le plan", "la transition",
 "Elle contient le thème, la thèse et les mots clés."),
(2, "La consigne « Justifiez cette affirmation » appelle un plan :", "explicatif", "dialectique", "comparatif", "chronologique",
 "On développe et prouve la thèse donnée.", "fr1-plans-dissertation"),
(2, "La consigne « Partagez-vous ce point de vue ? » appelle un plan :", "dialectique", "explicatif", "comparatif", "descriptif",
 "On examine la thèse puis ses limites.", "fr1-plans-dissertation"),
(2, "« Étayer une thèse » signifie :", "la soutenir par des arguments", "la contester", "la résumer", "la recopier",
 "Étayer, c'est appuyer, consolider."),
(2, "Réfuter une thèse, c'est :", "s'y opposer par des arguments", "la soutenir sans réserve", "l'illustrer par des exemples", "la reformuler",
 "On démontre qu'elle est fausse ou contestable."),
(3, "Quelle est la première étape de l'analyse d'un sujet ?", "séparer l'information de la consigne", "rédiger la conclusion", "chercher l'ouverture", "écrire directement le développement",
 "On ne peut choisir un plan qu'après avoir compris ce qui est demandé."),
(3, "La consigne « Comparez ces deux conceptions de la poésie » appelle surtout un plan :", "comparatif", "explicatif à une seule partie", "dialectique obligatoire", "chronologique",
 "On cherche ressemblances et différences."),
(3, "Pourquoi faut-il définir les mots clés de l'information ?", "pour bien cerner la thèse et éviter le hors-sujet", "pour allonger la copie", "pour remplacer les exemples", "parce que la consigne l'interdit",
 "Le sens précis des mots clés délimite le sujet."),
(3, "Une consigne demande « en vous appuyant sur des exemples précis ». L'élève n'en donne aucun. Son erreur est :", "il néglige une partie de la consigne", "il fait un plan comparatif", "il reformule trop la citation", "il écrit une conclusion",
 "Chaque élément de la consigne doit être respecté."),
(4, "« Appréciez cette affirmation » : quelle démarche convient ?", "montrer la part de vérité de la thèse puis ses limites", "énumérer seulement des arguments favorables", "résumer la citation en une ligne", "raconter la vie de l'auteur",
 "Apprécier, c'est évaluer : plan dialectique."),
(4, "Un élève fait un plan thèse-antithèse sur un sujet qui demande « Montrez que… ». Que risque-t-il ?", "un hors-sujet partiel, car on lui demandait de démontrer la thèse", "aucun risque, c'est le plan idéal", "une copie trop courte seulement", "une meilleure note automatique",
 "« Montrez » appelle un plan explicatif."),
]),

dict(
nom="Le résumé au quart et la production écrite argumentée",
fiche="""## L'épreuve
Elle comprend trois parties : des questions sur le texte, le résumé, puis une production écrite argumentée.

## Les questions
• Sur l'énonciation : thème, thèse, visée argumentative (convaincre, dénoncer, défendre…).
• Sur le lexique : expliquer un mot ou une expression dans son contexte.
• Sur la structure : plan du texte, connecteurs, organisation des arguments.

## Identifier la situation d'argumentation
Thème, thèse de l'auteur, thèse contraire éventuelle, arguments, exemples, indices d'énonciation (« je/nous » : l'auteur s'implique ; « on, il » : point de vue général), visée.

## Le résumé
Réduire le texte au quart (environ) de sa longueur, avec une marge de plus ou moins 10 %, en gardant l'ordre et la logique de l'auteur.
Calcul : texte de 600 mots → résumé de 150 mots ; acceptable de 135 à 165 mots.
Étapes :
1. Sélectionner les idées essentielles ; écarter exemples, répétitions, digressions, citations, chiffres, comparaisons.
2. Enchaîner les idées avec des connecteurs logiques.
3. Reformuler : synonymes, nominalisations, changement de construction ; ne pas recopier les phrases du texte.
4. Rédiger en restant fidèle : même énonciation que l'auteur (« je » reste « je »), aucun commentaire personnel.

## La production écrite
• Analyser le sujet : information (citation, thèse, mots clés) et consigne (étayer, réfuter, discuter).
• Chercher des idées dans plusieurs domaines (social, économique, culturel, politique) avec des exemples.
• Introduction : amorce, présentation de la thèse, annonce du plan.
• Développement : un paragraphe par argument (argument, explication, exemple).
• Conclusion : bilan, puis ouverture vers une question voisine.
Longueur habituelle en Première : 20 à 30 lignes.

## Pièges à éviter
• Écrire « l'auteur dit que… » dans le résumé : on parle à sa place.
• Garder les exemples au détriment des idées.
• Donner son avis dans le résumé.""",
questions=[
(1, "En Première, le résumé d'un texte argumentatif se fait en général :", "au quart de la longueur du texte", "à la moitié du texte", "en une seule phrase", "au double du texte",
 "C'est la contrainte habituelle de l'épreuve."),
(1, "Dans un résumé, on doit écarter en priorité :", "les exemples, répétitions et digressions", "la thèse de l'auteur", "les arguments principaux", "les connecteurs logiques essentiels",
 "On ne garde que les idées essentielles."),
(2, "Un texte compte 480 mots. Le résumé au quart doit compter environ :", "120 mots", "240 mots", "48 mots", "160 mots",
 "480 ÷ 4 = 120 mots."),
(2, "Pour un résumé de 150 mots avec une marge de 10 %, la longueur acceptable va de :", "135 à 165 mots", "140 à 150 mots", "100 à 200 mots", "150 à 180 mots",
 "10 % de 150 = 15 ; donc de 135 à 165."),
(2, "Dans le résumé, si l'auteur s'exprime à la 1re personne (« je »), l'élève doit :", "garder le « je » de l'auteur", "écrire « l'auteur dit que »", "passer au « tu »", "supprimer tous les pronoms",
 "Le résumé respecte le système d'énonciation du texte."),
(2, "Reformuler, dans un résumé, signifie :", "redire les idées avec ses propres mots et constructions", "recopier les phrases essentielles", "ajouter son avis", "traduire le texte en anglais",
 "Synonymes, nominalisations, changements de construction."),
(3, "La visée argumentative d'un texte correspond à :", "l'intention de l'auteur sur le lecteur (convaincre, dénoncer…)", "le nombre d'arguments", "la longueur des paragraphes", "le titre du journal",
 "C'est l'effet que l'auteur veut produire."),
(3, "Dans la production écrite, chaque paragraphe du développement contient :", "un argument, son explication et un exemple", "trois arguments sans exemple", "seulement une citation", "l'introduction et la conclusion",
 "C'est la structure du paragraphe argumentatif."),
(3, "Laquelle de ces phrases est interdite dans un résumé ?", "« Je trouve que l'auteur a tout à fait raison. »", "« Ainsi, la lecture forme l'esprit. »", "« Pourtant, elle exige des efforts. »", "« Par conséquent, l'école doit l'encourager. »",
 "Le résumé ne contient aucun avis personnel."),
(3, "La conclusion d'une production écrite comprend :", "un bilan et une ouverture", "un nouvel argument et un exemple", "seulement la reprise de la citation", "le plan détaillé",
 "On résume la réflexion puis on élargit."),
(4, "Un texte de 720 mots est à résumer au quart avec 10 % de marge. Quel résumé est acceptable ?", "un résumé de 170 mots", "un résumé de 200 mots", "un résumé de 150 mots", "un résumé de 120 mots",
 "720 ÷ 4 = 180 ; marge de 162 à 198 mots : seul 170 convient."),
(4, "Pourquoi faut-il garder les connecteurs logiques dans un résumé ?", "pour conserver l'enchaînement du raisonnement de l'auteur", "pour atteindre plus vite le nombre de mots", "parce qu'ils remplacent les idées", "parce que la consigne interdit les verbes",
 "Le résumé doit restituer la logique du texte."),
]),

dict(
nom="Le commentaire composé : des centres d'intérêt à la rédaction",
fiche="""## Définition
Le commentaire composé est un exercice écrit qui met en valeur un texte en étudiant ensemble le fond (les idées) et la forme (les procédés d'écriture). Il dégage le sens profond du texte, au-delà de ce qui est dit explicitement.

## Le libellé
• La tâche : « Vous ferez de ce texte un commentaire composé. »
• Les centres d'intérêt : les pistes d'étude proposées (en général deux).
Ex. : « Vous montrerez comment l'auteur exprime l'angoisse du personnage puis l'absurdité de la guerre. »

## Construire le sens
Identifier le genre (récit, dialogue, poème), la tonalité, le thème et l'idée générale.

## Organiser chaque centre d'intérêt
• Regrouper les indices en deux à quatre sous-thèmes (futurs paragraphes).
• Tableau à trois colonnes : repérages (que dit l'auteur ?), analyses (comment le dit-il ?), interprétations (pourquoi le dit-il ?).
• Terminer par une phrase de transition (bilan + annonce du centre suivant).

## Le paragraphe du commentaire
Idée directrice → indices cités entre guillemets → analyse des procédés → interprétation → phrase conclusive.
Fond et forme ne sont jamais séparés : on n'écrit pas une partie « idées » puis une partie « style ».

## L'introduction (un seul paragraphe)
1. Amorce (contexte littéraire, historique ou thématique).
2. Présentation de l'auteur, de l'œuvre et du texte (nature, tonalité, idée générale).
3. Annonce des centres d'intérêt.

## La conclusion
1. Bilan : rappel des résultats des centres d'intérêt.
2. Ouverture : rapprochement avec un autre texte ou une autre œuvre sur le même thème.

## Exemple de paragraphe
« Le poète traduit d'abord sa nostalgie. L'apostrophe « Ô mon village » et l'imparfait « nous chantions » évoquent un passé heureux disparu ; l'exclamation souligne la vivacité du regret. »

## Pièges à éviter
• Paraphraser le texte.
• Citer sans analyser, ou analyser sans citer.
• Changer les centres d'intérêt imposés par le libellé.""",
questions=[
(1, "Le commentaire composé étudie :", "à la fois le fond et la forme du texte", "seulement la biographie de l'auteur", "uniquement les fautes d'orthographe", "le résumé de l'œuvre entière",
 "Idées et procédés sont analysés ensemble."),
(1, "Dans le libellé, les pistes d'étude proposées s'appellent :", "les centres d'intérêt", "les didascalies", "les hypothèses", "les présupposés",
 "Il y en a généralement deux."),
(2, "Combien de paragraphes comporte l'introduction d'un commentaire composé ?", "un seul", "trois", "autant que de centres d'intérêt", "aucun",
 "Amorce, présentation et annonce tiennent en un paragraphe."),
(2, "Quel élément NE fait PAS partie de l'introduction ?", "le bilan des centres d'intérêt", "l'amorce", "la présentation du texte", "l'annonce des centres d'intérêt",
 "Le bilan appartient à la conclusion."),
(2, "La conclusion du commentaire composé comporte :", "un bilan et une ouverture", "une amorce et une annonce du plan", "un résumé du texte ligne à ligne", "de nouveaux centres d'intérêt",
 "On rappelle les résultats puis on rapproche d'un autre texte."),
(2, "Dans le tableau de préparation, la colonne « Pourquoi le dit-il ? » correspond :", "aux interprétations", "aux repérages", "aux analyses", "aux transitions",
 "Repérage = quoi ; analyse = comment ; interprétation = pourquoi."),
(3, "Pourquoi ne faut-il pas faire une partie « idées » puis une partie « style » ?", "parce que le sens naît de l'union du fond et de la forme", "parce que le style n'a aucune importance", "parce que les idées sont interdites", "parce que le texte est trop court",
 "Chaque procédé est analysé au service d'une idée."),
(3, "Un élève écrit : « Dans ce texte, le personnage marche, puis il voit un village, puis il pleure. » Son défaut est :", "la paraphrase", "l'excès d'analyse", "une ouverture trop large", "un plan dialectique",
 "Il raconte le texte au lieu de l'analyser."),
(3, "La phrase qui termine un centre d'intérêt et annonce le suivant s'appelle :", "une transition", "une amorce", "une ouverture", "une hypothèse",
 "Elle fait le bilan partiel et assure l'enchaînement."),
(3, "Dans un paragraphe de commentaire, l'ordre le plus efficace est :", "idée directrice, citation, analyse du procédé, interprétation", "citation, conclusion, idée directrice", "interprétation seule sans citation", "biographie, citation, ouverture",
 "On annonce l'idée, on la prouve par le texte et on l'interprète."),
(4, "Le libellé impose deux centres d'intérêt ; l'élève en choisit d'autres qui lui plaisent davantage. Conséquence :", "il s'écarte du sujet et sera pénalisé", "sa copie sera plus originale et mieux notée", "il n'y a aucune conséquence", "il doit seulement allonger la conclusion",
 "Les centres d'intérêt du libellé doivent être respectés."),
(4, "Quelle ouverture convient le mieux pour un commentaire sur un poème de la nostalgie du pays natal ?", "un rapprochement avec un autre poème sur l'exil ou le pays perdu", "la date de naissance de l'auteur", "un résumé du premier centre d'intérêt", "une nouvelle citation du même poème",
 "L'ouverture rapproche le texte d'une autre œuvre sur le même thème."),
]),

dict(
nom="La dissertation littéraire : analyse du sujet et plans",
fiche="""## Définition
La dissertation littéraire est une réflexion organisée sur une citation, une idée ou une opinion qui pose un problème littéraire. Elle ne s'appuie que sur des exemples tirés de la littérature (œuvres étudiées ou lues).

## Les types de sujets
• Avec citation : une information (la citation) et une consigne.
• Sans citation : la consigne est intégrée à la question (« Dans quelle mesure le personnage de roman permet-il de connaître le cœur humain ? »).

## Analyser le sujet
1. Relever et définir les mots clés.
2. Reformuler le sujet sans en changer le sens.
3. Dégager la problématique : de quoi parle le sujet (problème) ? quelle est la thèse ? existe-t-il une position opposée (antithèse) ?

## Rechercher les idées
Interroger sa culture littéraire : chaque argument est illustré par un exemple précis (auteur, œuvre, personnage, passage), puis expliqué.

## Choisir le plan
[[schema:fr1-plans-dissertation|Plan explicatif ou plan dialectique]]
• Expliquez, justifiez, montrez, commentez → plan explicatif (inventaire des aspects de la thèse).
• Discutez, appréciez, partagez-vous… ?, que vous inspire… ? → plan dialectique (thèse, transition, antithèse).

## La structure du développement
Phrase introductive de la partie → paragraphes argumentatifs (argument, explication, exemple, petite conclusion) → transition → seconde partie → phrase conclusive.

## L'introduction
1. Perspective générale (amorce par analogie, contraste ou définition).
2. Énoncé du sujet (cité s'il est court, reformulé s'il est long).
3. Problématique (souvent sous forme de question).
4. Annonce du plan.

## La conclusion
Bilan, jugement personnel, ouverture (une autre œuvre, un autre genre, une question voisine).

## Pièges à éviter
• Utiliser des exemples tirés de la vie quotidienne : en dissertation littéraire, les exemples sont littéraires.
• Raconter une œuvre au lieu de l'utiliser comme preuve.
• Oublier la problématique dans l'introduction.""",
questions=[
(1, "Les exemples d'une dissertation littéraire sont tirés :", "des œuvres littéraires", "de la vie quotidienne uniquement", "des statistiques économiques", "des faits divers",
 "La dissertation littéraire s'appuie sur la littérature."),
(1, "La dissertation littéraire porte sur :", "une citation, une idée ou une opinion qui pose un problème littéraire", "un fait scientifique à démontrer", "une recette à expliquer", "un calcul à résoudre",
 "Elle invite à réfléchir sur la littérature."),
(2, "Dégager la problématique, c'est :", "formuler le problème posé par le sujet, souvent sous forme de question", "recopier la citation", "énumérer des titres d'œuvres", "écrire la conclusion",
 "La problématique guide toute la réflexion."),
(2, "« Discutez cette affirmation » appelle :", "un plan dialectique", "un plan explicatif", "un plan chronologique", "un simple résumé",
 "Discuter, c'est examiner la thèse et ses limites.", "fr1-plans-dissertation"),
(2, "« Montrez que la poésie de la Négritude est engagée » appelle :", "un plan explicatif", "un plan dialectique", "un plan comparatif", "aucun plan",
 "On démontre les différents aspects de la thèse.", "fr1-plans-dissertation"),
(2, "Combien d'étapes compte l'introduction de la dissertation ?", "quatre : perspective générale, sujet, problématique, annonce du plan", "deux : sujet et conclusion", "une seule : la citation", "six, dont le bilan",
 "C'est la structure habituelle de l'introduction."),
(3, "Dans la conclusion d'une dissertation, on trouve :", "un bilan, un jugement personnel et une ouverture", "une nouvelle partie avec trois arguments", "l'énoncé du sujet et la problématique", "seulement la citation de départ",
 "La conclusion répond à la problématique et élargit."),
(3, "Reformuler le sujet consiste à :", "le redire avec d'autres mots sans en changer le sens", "le contredire", "en changer le thème", "le traduire en latin",
 "La reformulation montre qu'on a compris le sujet."),
(3, "Quelle est la place de la transition dans un plan dialectique ?", "entre la thèse et l'antithèse, pour conclure l'une et annoncer l'autre", "au tout début de l'introduction", "à la fin de la conclusion", "à l'intérieur de chaque exemple",
 "Elle assure le passage logique entre les deux parties."),
(3, "Quel est le défaut d'un paragraphe qui raconte longuement l'intrigue d'un roman ?", "l'exemple n'est pas mis au service de l'argument", "il est trop analytique", "il est trop court", "il contient un argument",
 "L'exemple doit être bref, précis et expliqué."),
(4, "Sujet : « Dans quelle mesure le personnage de roman permet-il de connaître le cœur humain ? » La formule « dans quelle mesure » invite à :", "évaluer la thèse, ses apports et ses limites", "approuver sans réserve", "raconter un roman", "parler uniquement de poésie",
 "Elle appelle une réponse nuancée : plan dialectique."),
(4, "Un élève illustre un argument sur le théâtre par l'exemple de son voisin. Que faut-il lui conseiller ?", "remplacer cet exemple par une œuvre littéraire précise", "garder l'exemple, il est vivant", "supprimer tous les exemples", "mettre l'exemple dans la conclusion",
 "Les preuves de la dissertation littéraire sont tirées des œuvres."),
]),

dict(
nom="Révision de l'année",
fiche="""## Lecture méthodique
• Démarche : situation du texte → lecture expressive → hypothèse générale (thème + genre/type + tonalité) → vérification par deux axes (entrées, repérages, analyses, interprétations, bilans partiels) → bilan final.
• Un axe est une idée à démontrer ; une entrée est un outil d'analyse.

## Genres et œuvres
• Poésie : lyrique, épique, didactique, satirique, parnassienne (l'art pour l'art), engagée (Négritude, années 1930).
• Théâtre : tragédie, drame bourgeois, drame romantique, théâtre de l'absurde ; didascalies, double énonciation, schéma actantiel (six actants).
• Roman : narrateur, personnage, espace, temps ; ellipse, sommaire, scène, pause, analepse, prolepse ; romans historique, autobiographique, d'analyse ; nouveau roman.

## Outils de la langue
• Focalisation : zéro (le narrateur sait tout), interne (un personnage), externe (caméra).
• Tonalités : lyrique, comique, tragique, épique, dramatique, pathétique, ironique, fantastique, réaliste, oratoire, polémique, didactique.
• Rythme : accent, césure (6//6), binaire, ternaire, croissant ; enjambement, rejet, contre-rejet.
• Temps : système du récit (passé simple, imparfait…) / système du discours (présent, passé composé, futur).
• Raisonnements : déductif (général → particulier), inductif (particulier → général), analogie, opposition, absurde, concession.
• Implicite : présupposé (résiste à la négation) / sous-entendu (dépend du contexte).

## Méthodes écrites
• Consigne : expliquez/justifiez/montrez → plan explicatif ; discutez/appréciez → plan dialectique.
• Résumé au quart (± 10 %), sans exemples ni avis, avec reformulation et connecteurs.
• Commentaire composé : centres d'intérêt du libellé, fond et forme liés, introduction en un paragraphe, conclusion = bilan + ouverture.
• Dissertation : mots clés, reformulation, problématique, exemples littéraires, introduction en quatre temps, conclusion = bilan + jugement + ouverture.

## Pièges fréquents
• Axe ≠ entrée : « les métaphores » n'est pas un axe.
• Lyrique ne veut pas dire joyeux ; ironique ne veut pas dire seulement comique.
• Enjambement (la phrase continue) ≠ rejet (mot court mis en relief).
• Le narrateur n'est pas l'auteur, sauf dans l'autobiographie.
• Résumé : ni « l'auteur dit que », ni avis personnel.
• Dissertation littéraire : des exemples tirés des œuvres, pas de la vie quotidienne.
• Toujours relier un procédé relevé à l'effet qu'il produit.""",
questions=[
(1, "Dans la lecture méthodique, l'hypothèse générale est vérifiée à l'aide :", "d'axes de lecture", "d'une dictée", "d'un résumé au quart", "d'une ouverture",
 "Chaque axe démontre une partie de l'hypothèse."),
(1, "Le narrateur qui sait tout des personnages adopte la focalisation :", "zéro", "externe", "interne", "dialoguée",
 "C'est le narrateur omniscient."),
(2, "« Hier, j'ai quitté Odienné » relève du système :", "du discours", "du récit", "de la poésie épique", "de la didascalie",
 "Le « je », « hier » et le passé composé ancrent l'énoncé dans la situation d'énonciation."),
(2, "Le mouvement littéraire qui défend « l'art pour l'art » est :", "le Parnasse", "la Négritude", "le théâtre de l'absurde", "le drame bourgeois",
 "Les Parnassiens recherchent la beauté formelle pure."),
(2, "« Paul ne joue plus au football. » Le présupposé est :", "Paul jouait au football avant.", "Paul est blessé.", "Paul déteste le sport.", "Paul jouera demain.",
 "« Ne… plus » présuppose une situation antérieure."),
(2, "« Expliquez cette affirmation » appelle un plan :", "explicatif", "dialectique", "comparatif", "narratif",
 "On développe et prouve la thèse.", "fr1-plans-dissertation"),
(3, "« Tous les oiseaux ont des plumes ; le calao est un oiseau ; donc il a des plumes. » Le raisonnement est :", "déductif", "inductif", "par analogie", "par l'absurde",
 "Une loi générale est appliquée à un cas particulier."),
(3, "Un texte de 640 mots résumé au quart doit compter environ :", "160 mots", "320 mots", "64 mots", "210 mots",
 "640 ÷ 4 = 160 mots (marge de 144 à 176)."),
(3, "Dans une pièce, une réplique qu'un personnage dit pour lui seul en présence d'autres personnages est :", "un aparté", "une didascalie", "une tirade", "une stichomythie",
 "Les autres personnages ne sont pas censés l'entendre."),
(3, "Un mot court placé au début du vers suivant et mis en relief est :", "un rejet", "un contre-rejet", "une césure", "un hémistiche",
 "Le contre-rejet est placé en fin de vers."),
(4, "Dans un commentaire composé, où place-t-on l'ouverture ?", "à la fin de la conclusion", "au début de l'introduction", "entre les deux centres d'intérêt", "dans chaque paragraphe",
 "La conclusion comprend le bilan puis l'ouverture."),
(4, "Un récit où l'on ne connaît que les gestes des personnages, sans leurs pensées, crée surtout :", "un effet de mystère lié à la focalisation externe", "une identification totale liée à la focalisation interne", "une vue omnisciente", "un registre didactique",
 "Le narrateur-caméra laisse le lecteur dans l'incertitude."),
]),
]
