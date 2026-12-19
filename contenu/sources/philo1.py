NIVEAU, MATIERE = "1ère A", "Philosophie"
NIVEAUX = ["1ère A", "1ère C", "1ère D"]

CHAPITRES = [
dict(
nom="La méthode de lecture d'un texte philosophique",
fiche="""## Pourquoi une méthode de lecture ?
Un texte philosophique n'est pas un récit : c'est une argumentation. L'auteur pose une question, y répond et justifie sa réponse. Lire, c'est retrouver cette démarche avant de commenter.

## La grille de lecture
[[schema:ph1-grille-lecture|La grille de lecture d'un texte philosophique]]
• Le thème : ce dont parle le texte, en un groupe nominal (« la raison », « le bonheur »).
• La thèse : la position que défend l'auteur, en une phrase affirmative.
• Le problème : la question à laquelle la thèse répond, en phrase interrogative.
• La structure logique : les grands moments (mouvements) du texte, repérés par les lignes.
• Les connecteurs logiques : ils révèlent le raisonnement — « car », « en effet » (justification) ; « mais », « cependant » (opposition) ; « donc », « ainsi » (conclusion) ; « par exemple » (illustration).
• Les concepts : les mots clés que l'auteur emploie dans un sens précis ; il faut les définir.
• Les arguments : les raisons et exemples qui soutiennent la thèse.
• L'intérêt : ce que le texte apporte, sa portée et ses limites.

## Méthode pratique
1. Lire le texte plusieurs fois, crayon en main.
2. Entourer les connecteurs et souligner les concepts.
3. Dégager le thème, puis la thèse, puis le problème.
4. Découper le texte en mouvements et donner un titre à chacun.

## Exemple résolu (Descartes, Discours de la méthode, 1637)
« Le bon sens est la chose du monde la mieux partagée : car chacun pense en être si bien pourvu, que ceux même qui sont les plus difficiles à contenter en toute autre chose n'ont point coutume d'en désirer plus qu'ils en ont. […] la puissance de bien juger et distinguer le vrai d'avec le faux, qui est proprement ce qu'on nomme le bon sens ou la raison, est naturellement égale en tous les hommes ; et ainsi […] la diversité de nos opinions ne vient pas de ce que les uns sont plus raisonnables que les autres, mais seulement de ce que nous conduisons nos pensées par diverses voies […]. Car ce n'est pas assez d'avoir l'esprit bon, mais le principal est de l'appliquer bien. »
• Thème : la raison (le bon sens) et son usage.
• Thèse : la raison est égale chez tous les hommes ; nos désaccords viennent de la manière de s'en servir.
• Problème : si tous les hommes ont la même raison, d'où vient la diversité de leurs opinions ?
• Structure : 1) un constat (chacun est satisfait de son bon sens) ; 2) la thèse de l'égalité de la raison ; 3) la conséquence : l'essentiel est de bien appliquer son esprit (la méthode).

## Pièges à éviter
• Confondre thème (un sujet) et thèse (une affirmation).
• Formuler le problème comme une affirmation : un problème est toujours une question.
• Découper le texte phrase par phrase au lieu de suivre les étapes du raisonnement.""",
questions=[
(1, "Dans la grille de lecture, le thème d'un texte est :", "ce dont parle le texte", "la position défendue par l'auteur", "la question posée par l'auteur", "la conclusion du texte",
 "Le thème se formule en un groupe nominal ; la thèse est la position de l'auteur."),
(1, "La thèse d'un texte philosophique se formule :", "par une phrase affirmative qui dit la position de l'auteur", "par une question", "par un seul mot", "par le titre de l'œuvre",
 "La thèse est la réponse de l'auteur ; le problème, lui, est une question."),
(1, "Le problème d'un texte se formule :", "sous forme interrogative", "sous forme d'un groupe nominal", "sous forme d'une citation", "sous forme d'une date",
 "Le problème est la question à laquelle la thèse répond."),
(2, "Le connecteur « car » introduit généralement :", "une justification", "une opposition", "une conclusion", "une concession",
 "« Car » donne la raison de ce qui précède."),
(2, "Le connecteur « donc » sert à :", "tirer une conclusion", "introduire une objection", "donner un exemple", "ajouter une hypothèse",
 "« Donc », « ainsi », « par conséquent » marquent la conclusion."),
(2, "Dans la phrase « Le bon sens est la chose du monde la mieux partagée », le thème est :", "le bon sens (la raison)", "la richesse", "le partage des biens", "la méchanceté des hommes",
 "Descartes parle du bon sens, c'est-à-dire de la raison."),
(2, "Dégager la structure logique d'un texte, c'est :", "repérer ses grands moments et l'enchaînement des idées", "compter ses phrases", "résumer la vie de l'auteur", "relever les fautes d'orthographe",
 "On découpe le texte en mouvements, avec les lignes."),
(3, "Laquelle de ces formulations est une THÈSE et non un thème ?", "La raison est égale chez tous les hommes", "La raison humaine", "Le partage de la raison", "La raison est-elle égale chez tous ?",
 "La thèse est une affirmation ; un groupe nominal est un thème ; une question est un problème."),
(3, "Pour Descartes, la diversité des opinions vient :", "de ce que nous conduisons nos pensées par diverses voies", "de ce que certains hommes sont plus raisonnables", "de la différence des climats", "de la volonté de Dieu",
 "La raison est égale en tous ; c'est son usage qui diffère."),
(3, "Les concepts d'un texte sont :", "les mots clés employés dans un sens précis qu'il faut définir", "les exemples tirés de la vie courante", "les connecteurs logiques", "les noms propres cités",
 "Bien définir les concepts est la clé de la compréhension."),
(4, "Dans la phrase de Descartes « Car ce n'est pas assez d'avoir l'esprit bon, mais le principal est de l'appliquer bien », « mais » marque :", "une opposition qui met en valeur l'essentiel : bien appliquer son esprit", "une conclusion générale du texte", "un exemple concret", "une simple addition d'idées",
 "« Mais » oppose avoir l'esprit bon (insuffisant) et l'appliquer bien (le principal)."),
(4, "Quel est l'ordre logique conseillé pour lire un texte ?", "lire et annoter, dégager thème, thèse et problème, puis découper en mouvements", "découper en mouvements avant toute lecture", "rédiger l'introduction, puis lire le texte", "chercher l'intérêt du texte avant de le comprendre",
 "On comprend d'abord le texte avant de juger de son intérêt."),
]),

dict(
nom="L'introduction du commentaire de texte",
fiche="""## Rôle de l'introduction
L'introduction présente le texte au correcteur : de quoi il parle, quelle question il pose, quelle réponse il donne et comment il la construit. Elle ne juge pas encore la thèse.

## Les éléments de l'introduction
[[schema:ph1-intro-commentaire|Les quatre éléments de l'introduction du commentaire]]
1. Le thème : on présente le sujet du texte, éventuellement amené par une courte entrée en matière (un constat, une situation).
2. Le problème : on pose la question à laquelle répond le texte.
3. La thèse : on énonce la réponse de l'auteur.
4. La structure logique : on annonce les mouvements du texte (avec les lignes), ce qui annonce aussi le plan de l'étude.

## Règles de rédaction
• Rédiger un paragraphe suivi, pas une liste (pas de « Thème : … Thèse : … »).
• Être bref : une dizaine de lignes.
• Ne pas recopier le texte, ne pas raconter la biographie de l'auteur.
• Ne pas discuter la thèse dans l'introduction : la critique viendra dans l'intérêt philosophique.

## Exemple rédigé (texte de Descartes sur le bon sens)
« Dans la vie courante, chacun est convaincu d'avoir raison et accuse les autres de manquer de jugement. Ce texte de Descartes porte ainsi sur la raison et son usage. Il pose le problème suivant : si tous les hommes possèdent la même raison, d'où vient que leurs opinions soient si différentes ? Descartes soutient que la raison est naturellement égale en tous et que la diversité des opinions vient seulement de la manière dont chacun conduit ses pensées. Il part d'un constat ironique (chacun s'estime bien pourvu de bon sens), en tire la thèse de l'égalité de la raison, puis montre que l'essentiel est de bien appliquer son esprit. »

## Repérer chaque élément dans l'exemple
• Entrée en matière + thème : « Dans la vie courante… porte ainsi sur la raison et son usage. »
• Problème : « d'où vient que leurs opinions soient si différentes ? »
• Thèse : « Descartes soutient que… »
• Structure logique : « Il part de… en tire… puis montre… »

## Pièges à éviter
• Commencer par « Depuis la nuit des temps… » : entrée en matière vague.
• Oublier le problème ou le formuler comme une affirmation.
• Annoncer une structure qui ne correspond pas aux étapes réelles du texte.""",
questions=[
(1, "L'introduction du commentaire de texte présente :", "le thème, le problème, la thèse et la structure logique du texte", "la biographie complète de l'auteur", "la critique de la thèse", "un résumé ligne par ligne",
 "Ce sont les quatre éléments attendus."),
(1, "Dans l'introduction du commentaire, la thèse de l'auteur doit être :", "énoncée clairement", "critiquée longuement", "passée sous silence", "remplacée par l'avis de l'élève",
 "On expose la thèse ; la discussion viendra plus tard."),
(2, "Quel ordre suit habituellement l'introduction du commentaire ?", "thème, problème, thèse, structure logique", "thèse, critique, thème, problème", "structure, conclusion, thème, thèse", "problème, critique, ouverture, thème",
 "On présente le sujet, la question, la réponse de l'auteur, puis sa démarche."),
(2, "L'introduction du commentaire doit être rédigée :", "en un paragraphe suivi", "sous forme de liste avec des tirets", "sous forme de tableau", "en une seule phrase de trois mots",
 "On évite les étiquettes « Thème : », « Thèse : »."),
(2, "Dans l'introduction, annoncer la structure logique, c'est :", "indiquer les grands mouvements du texte", "dire si on est d'accord avec l'auteur", "citer d'autres philosophes", "proposer une ouverture",
 "Par exemple : « L'auteur part d'un constat (l. 1-3), puis… »."),
(3, "Dans l'introduction rédigée « Il pose le problème suivant : si tous les hommes possèdent la même raison, d'où vient que leurs opinions soient si différentes ? », cette phrase correspond :", "au problème", "à la thèse", "au thème", "à la structure logique",
 "C'est la question à laquelle le texte répond."),
(3, "La phrase « Descartes soutient que la raison est naturellement égale en tous » correspond, dans l'introduction :", "à la thèse", "au problème", "à l'entrée en matière", "à l'ouverture",
 "« Soutient que » introduit la position de l'auteur."),
(3, "Pourquoi éviter de discuter la thèse dès l'introduction ?", "parce que la critique relève de l'intérêt philosophique, dans le développement", "parce qu'il est interdit de critiquer un philosophe", "parce que la thèse est toujours vraie", "parce que l'introduction doit être vide",
 "L'introduction présente ; le développement explique puis discute."),
(3, "Laquelle de ces entrées en matière est la plus appropriée ?", "Dans la vie courante, chacun est convaincu d'avoir raison contre les autres.", "Depuis la nuit des temps, l'homme se pose des questions.", "Descartes est né en 1596 et mort en 1650.", "Ce texte est très intéressant.",
 "Elle est précise et conduit directement au thème du texte."),
(4, "Un élève écrit : « Le problème du texte est la raison. » Quelle est son erreur ?", "il donne un thème au lieu d'une question", "il donne une thèse au lieu d'un thème", "il cite trop longuement le texte", "il annonce une structure fausse",
 "« La raison » est un thème ; un problème est une question."),
(4, "Une structure logique bien annoncée doit :", "correspondre aux étapes réelles de l'argumentation du texte", "suivre toujours le plan thèse-antithèse-synthèse", "compter exactement trois parties", "être inventée par l'élève sans lien avec le texte",
 "On suit le texte tel qu'il est construit."),
]),

dict(
nom="La conclusion du commentaire de texte",
fiche="""## Rôle de la conclusion
La conclusion ferme le commentaire. Elle rappelle ce que le texte a établi et donne l'appréciation de l'élève sur l'intérêt du texte. Elle est brève (cinq à huit lignes).

## Les éléments de la conclusion
1. Le bilan : rappeler le problème posé et la réponse de l'auteur (la thèse), en résumant le chemin parcouru.
2. L'appréciation : dire, de façon argumentée, ce que vaut cette thèse (sa portée, ses limites), en reprenant ce qu'a montré l'intérêt philosophique.
3. L'ouverture (facultative) : élargir à une question voisine, sans lancer un nouveau développement.

## Règles
• Pas d'argument nouveau : la conclusion reprend ce qui a été établi.
• Pas de simple copie de l'introduction : on reformule à la lumière du travail fait.
• Une prise de position personnelle est attendue, mais toujours justifiée.

## Exemple rédigé (texte de Descartes sur le bon sens)
« Au terme de cette étude, il apparaît que Descartes répond au problème de la diversité des opinions en affirmant que la raison est également partagée entre les hommes : ce qui nous sépare n'est pas la capacité de juger, mais la façon de conduire nos pensées. Cette thèse a le mérite de fonder l'égale dignité de tous les esprits et de souligner l'importance de la méthode. Elle peut cependant paraître optimiste, car l'éducation, les passions et les préjugés semblent rendre les hommes inégaux devant le vrai. On peut alors se demander si l'école ne doit pas être le lieu où l'on apprend à bien appliquer son esprit. »

## Repérer chaque élément dans l'exemple
• Bilan : « Au terme de cette étude… la façon de conduire nos pensées. »
• Appréciation : « Cette thèse a le mérite… Elle peut cependant paraître optimiste… »
• Ouverture : « On peut alors se demander si l'école… »

## Pièges à éviter
• Finir par « Ce texte m'a beaucoup plu » : un avis sans argument n'est pas une appréciation.
• Ouvrir sur une question sans rapport avec le texte.
• Écrire une conclusion plus longue que l'introduction.""",
questions=[
(1, "La conclusion du commentaire commence par :", "un bilan qui rappelle le problème et la thèse de l'auteur", "une nouvelle citation à expliquer", "la biographie de l'auteur", "l'annonce du plan",
 "On rappelle d'abord ce que le texte a établi."),
(1, "Dans la conclusion du commentaire, on peut introduire un argument nouveau et développé.", "Faux : on reprend ce qui a été établi", "Vrai : c'est le lieu des idées nouvelles", "Vrai : surtout s'il est long", "Vrai : à condition de citer trois auteurs",
 "La conclusion ferme le travail, elle ne relance pas le débat."),
(2, "L'ouverture de la conclusion est :", "facultative et sert à élargir vers une question voisine", "obligatoire et doit faire une page", "une répétition du problème", "la thèse de l'auteur recopiée",
 "Elle reste brève et en lien avec le texte."),
(2, "Quels sont, dans l'ordre, les éléments de la conclusion du commentaire ?", "bilan, appréciation, ouverture", "ouverture, bilan, appréciation", "thème, problème, thèse", "appréciation, ouverture, bilan",
 "On rappelle, on juge, puis on élargit éventuellement."),
(2, "Une appréciation correcte de la thèse doit être :", "justifiée par des arguments", "seulement « j'aime » ou « je n'aime pas »", "toujours d'accord avec l'auteur", "toujours en désaccord avec l'auteur",
 "Une prise de position philosophique se justifie."),
(3, "Dans l'exemple, la phrase « Elle peut cependant paraître optimiste, car l'éducation, les passions et les préjugés semblent rendre les hommes inégaux devant le vrai » relève :", "de l'appréciation (limite de la thèse)", "du bilan", "de l'ouverture", "de la structure logique",
 "Elle juge la thèse en montrant une limite."),
(3, "La phrase « On peut alors se demander si l'école ne doit pas être le lieu où l'on apprend à bien appliquer son esprit » est :", "une ouverture", "un bilan", "une thèse de l'auteur", "un problème du texte",
 "Elle élargit la réflexion à une question voisine."),
(3, "Pourquoi la conclusion ne doit-elle pas recopier l'introduction ?", "parce qu'elle doit reformuler à la lumière de l'étude faite", "parce que l'introduction était fausse", "parce que la thèse a changé", "parce qu'il faut changer de texte",
 "Le bilan tient compte de ce que le développement a montré."),
(3, "La conclusion du commentaire doit être :", "brève", "plus longue que le développement", "absente si le temps manque", "rédigée en style télégraphique",
 "Cinq à huit lignes suffisent."),
(4, "Quelle conclusion est la mieux construite ?", "Bilan de la thèse, appréciation argumentée de sa portée et de ses limites, ouverture liée au thème", "Résumé de la vie de l'auteur puis remerciements", "Nouvelle analyse détaillée de la ligne 3", "Simple phrase : « Je suis d'accord avec l'auteur. »",
 "Elle contient les trois éléments attendus."),
(4, "Une ouverture sur « le réchauffement climatique » après un texte sur l'égalité de la raison est :", "maladroite, car sans rapport avec le texte", "excellente, car le sujet est actuel", "obligatoire dans tout commentaire", "la meilleure façon de faire le bilan",
 "L'ouverture doit prolonger la réflexion du texte."),
]),

dict(
nom="L'essai de problématisation d'un sujet de dissertation",
fiche="""## Qu'est-ce que problématiser ?
Un sujet de dissertation n'appelle pas une réponse immédiate (« oui » ou « non »). Problématiser, c'est montrer qu'il pose une difficulté, que plusieurs réponses sont possibles, et transformer le sujet en une question à examiner.

## Les étapes de la problématisation
[[schema:ph1-problematisation|Les étapes de l'essai de problématisation]]
1. Repérer et définir les mots essentiels du sujet, dans le sens que leur donne le sujet.
2. Reformuler le sujet avec d'autres mots, sans en changer le sens.
3. Dégager le problème et le formuler sous forme interrogative.
4. Dégager les axes d'analyse : les grandes directions de la réflexion, formulées elles aussi en questions.

## Exemple résolu : « L'argent fait-il le bonheur ? »
• Mots essentiels : argent (moyen d'échange, richesse matérielle) ; faire (produire, être la cause de) ; bonheur (état de satisfaction durable et complète).
• Reformulation : la richesse matérielle suffit-elle à rendre l'homme heureux ?
• Problème : le bonheur dépend-il des biens matériels ou d'autres conditions ?
• Axe 1 : en quoi l'argent contribue-t-il au bonheur ? (il satisfait les besoins, donne la sécurité, permet de soigner et d'aider les siens).
• Axe 2 : l'argent n'est-il pas insuffisant à lui seul pour rendre heureux ? (désirs sans fin, inquiétude de perdre ses biens ; le bonheur exige aussi la paix intérieure, l'amitié, la santé).

## Autre exemple : « Faut-il toujours dire la vérité ? »
• Mots essentiels : falloir (devoir moral) ; toujours (en toutes circonstances) ; vérité (parole conforme à ce que l'on pense ou à ce qui est).
• Reformulation : est-on moralement obligé d'être sincère en toutes circonstances ?
• Problème : le devoir de vérité est-il absolu ou admet-il des exceptions ?

## Les types de sujets
• Le sujet-question : « Peut-on être heureux sans les autres ? »
• Le sujet-citation ou thèse : « L'homme est la mesure de toutes choses. » Qu'en pensez-vous ?
• Le sujet-notion : « Le travail et la liberté ».

## Pièges à éviter
• Répondre tout de suite au sujet au lieu de le questionner.
• Négliger un mot du sujet (« toujours », « faut-il », « peut-on » changent tout).
• Formuler un problème qui est la copie exacte du sujet ou qui s'en éloigne (hors-sujet).""",
questions=[
(1, "Problématiser un sujet, c'est :", "montrer qu'il pose une difficulté et le transformer en question à examiner", "y répondre immédiatement par oui ou par non", "recopier le sujet", "réciter une leçon",
 "On montre que plusieurs réponses sont possibles."),
(1, "La première étape de l'essai de problématisation consiste à :", "repérer et définir les mots essentiels du sujet", "rédiger la conclusion", "chercher des citations", "annoncer le plan",
 "Sans définitions, on ne comprend pas le sujet."),
(2, "Quel est l'ordre correct des étapes de la problématisation ?", "mots essentiels, reformulation, problème, axes d'analyse", "axes d'analyse, problème, reformulation, mots essentiels", "problème, conclusion, reformulation, axes", "reformulation, ouverture, mots essentiels, problème",
 "On part des mots pour aboutir aux axes."),
(2, "Reformuler un sujet, c'est :", "le dire autrement sans en changer le sens", "le remplacer par un sujet plus facile", "y répondre", "le traduire en anglais",
 "La reformulation aide à comprendre ce qui est demandé."),
(2, "Le problème d'un sujet de dissertation doit être formulé :", "sous forme interrogative", "sous forme d'une affirmation", "par un seul mot", "par une citation sans commentaire",
 "Le problème est une question."),
(3, "Quelle est la meilleure reformulation de « L'argent fait-il le bonheur ? »", "La richesse matérielle suffit-elle à rendre l'homme heureux ?", "Comment gagner beaucoup d'argent ?", "Le bonheur existe-t-il ?", "Les riches sont malheureux.",
 "Elle garde les deux notions (argent, bonheur) et leur rapport."),
(3, "Dans le sujet « Faut-il toujours dire la vérité ? », le mot « toujours » invite à se demander :", "si le devoir de vérité vaut en toutes circonstances ou admet des exceptions", "à quelle heure il faut dire la vérité", "si la vérité existe", "si le mensonge est un art",
 "« Toujours » pose la question du caractère absolu du devoir."),
(3, "Les axes d'analyse sont :", "les grandes directions de la réflexion, formulées en questions", "les citations à apprendre", "les mots du sujet", "les exemples de la conclusion",
 "Ils préparent les parties du développement."),
(3, "Lequel est un sujet-citation ?", "« L'homme est la mesure de toutes choses. » Qu'en pensez-vous ?", "Peut-on être heureux sans les autres ?", "Le travail et la liberté", "Faut-il toujours dire la vérité ?",
 "Il propose la thèse d'un auteur à discuter (ici Protagoras)."),
(4, "Pour le sujet « L'argent fait-il le bonheur ? », quel problème est le mieux formulé ?", "Le bonheur dépend-il des biens matériels ou d'autres conditions ?", "L'argent fait le bonheur.", "Qu'est-ce que l'argent ?", "Faut-il interdire l'argent ?",
 "Il est interrogatif et met en tension deux réponses possibles."),
(4, "Pour le sujet « Peut-on être heureux sans les autres ? », un problème qui conduit au hors-sujet est :", "Comment devenir riche ?", "Le bonheur est-il une affaire personnelle ou suppose-t-il autrui ?", "Autrui est-il une condition du bonheur ?", "Peut-on trouver le bonheur dans la solitude ?",
 "La richesse n'est pas la question posée."),
(4, "Un élève définit « bonheur » comme « plaisir d'un instant ». Pourquoi est-ce discutable ?", "le bonheur désigne plutôt une satisfaction durable et complète", "le bonheur n'a pas de définition", "il fallait définir « argent » seulement", "les définitions sont interdites",
 "Il faut distinguer plaisir passager et bonheur durable."),
]),

dict(
nom="L'introduction de la dissertation",
fiche="""## Rôle de l'introduction
L'introduction amène le sujet, montre qu'il pose un problème et annonce la démarche. Elle ne donne pas la réponse finale.

## Les éléments de l'introduction
[[schema:ph1-intro-dissertation|Les étapes de l'introduction de la dissertation]]
1. L'entrée en matière (amorce) : un constat précis, une situation, une définition ou une citation qui conduit au sujet.
2. La position du sujet : on rappelle le sujet ou on le reformule, en faisant apparaître la tension (deux réponses possibles s'opposent).
3. Le problème : la question centrale, sous forme interrogative.
4. L'annonce des axes d'analyse : les grandes étapes du développement, souvent en questions.

## Règles de rédaction
• Un seul paragraphe, une dizaine de lignes.
• Pas de formule vague (« Depuis la nuit des temps… », « De tout temps les hommes… »).
• Pas de réponse au problème : l'introduction ouvre la réflexion.
• Les axes annoncés doivent être ceux du développement.

## Exemple rédigé : « L'argent fait-il le bonheur ? »
« À Abidjan comme ailleurs, beaucoup jouent au loto en rêvant qu'un gros gain changerait leur vie. On admet ainsi volontiers que la richesse rend heureux. Pourtant, bien des personnes aisées se disent insatisfaites, tandis que des gens modestes semblent vivre en paix. L'argent, moyen d'acquérir des biens matériels, suffit-il alors à procurer le bonheur, cet état de satisfaction durable ? Autrement dit, le bonheur dépend-il des biens matériels ou d'autres conditions ? Nous verrons d'abord en quoi l'argent contribue au bonheur, puis nous nous demanderons s'il n'est pas insuffisant à lui seul pour rendre heureux. »

## Repérer chaque élément dans l'exemple
• Entrée en matière : « À Abidjan… changerait leur vie. »
• Position du sujet et tension : « On admet… Pourtant… semblent vivre en paix. »
• Problème : « le bonheur dépend-il des biens matériels ou d'autres conditions ? »
• Annonce des axes : « Nous verrons d'abord… puis… »

## Différence avec le commentaire
• Dissertation : on part d'un sujet et on construit soi-même la réflexion.
• Commentaire : on présente la thèse et la structure d'un texte déjà écrit par un auteur.

## Pièges à éviter
• Répondre dès l'introduction (« Nous montrerons que l'argent ne fait pas le bonheur »).
• Oublier l'annonce du plan, ou annoncer un plan qu'on ne suit pas.""",
questions=[
(1, "L'introduction de la dissertation commence par :", "une entrée en matière qui amène le sujet", "la réponse définitive au sujet", "la conclusion", "un résumé du développement",
 "L'amorce conduit progressivement au sujet."),
(1, "L'introduction de la dissertation doit-elle donner la réponse finale au sujet ?", "Non, elle pose le problème sans le résoudre", "Oui, dès la première phrase", "Oui, à la fin de l'introduction", "Oui, sous forme de citation",
 "La réponse vient dans la conclusion."),
(2, "Quel est l'ordre des éléments de l'introduction de la dissertation ?", "entrée en matière, position du sujet, problème, annonce des axes", "annonce des axes, problème, conclusion, entrée en matière", "problème, entrée en matière, ouverture, bilan", "bilan, problème, entrée en matière, axes",
 "On amène, on pose, on questionne, on annonce."),
(2, "Pourquoi éviter « Depuis la nuit des temps… » comme entrée en matière ?", "c'est une formule vague qui n'amène pas précisément le sujet", "c'est une phrase trop courte", "c'est une citation interdite", "elle répond déjà au sujet",
 "L'amorce doit être précise et liée au sujet."),
(2, "L'annonce des axes d'analyse indique :", "les grandes étapes du développement", "la date de naissance des auteurs cités", "la réponse définitive au problème", "l'ouverture de la conclusion",
 "Par exemple : « Nous verrons d'abord… puis… »."),
(3, "Dans l'exemple, « Pourtant, bien des personnes aisées se disent insatisfaites » sert à :", "faire apparaître la tension du sujet", "annoncer le plan", "conclure la dissertation", "définir l'argent",
 "Elle oppose l'opinion courante à un fait contraire."),
(3, "Laquelle de ces phrases est une annonce de plan correcte ?", "Nous verrons d'abord en quoi l'argent contribue au bonheur, puis s'il n'est pas insuffisant à lui seul.", "Nous montrerons que l'argent ne fait pas le bonheur.", "L'argent est un moyen d'échange.", "Le bonheur est un état de satisfaction durable.",
 "Elle annonce deux axes sans donner la réponse finale."),
(3, "« Nous montrerons que l'argent ne fait pas le bonheur » est maladroit dans une introduction car :", "cela donne la réponse avant la réflexion", "c'est trop long", "cela contient une définition", "cela pose une question",
 "L'introduction ouvre la réflexion au lieu de la conclure."),
(3, "Une différence entre l'introduction de la dissertation et celle du commentaire est que, dans la dissertation :", "on construit soi-même la réflexion à partir d'un sujet", "on présente la thèse d'un texte donné", "on annonce la structure d'un texte", "on ne pose aucun problème",
 "Le commentaire présente la démarche d'un auteur ; la dissertation construit la sienne."),
(4, "Pour le sujet « Peut-on être heureux sans les autres ? », quelle entrée en matière est la plus pertinente ?", "Beaucoup rêvent de s'isoler loin du bruit, mais souffrent vite de la solitude.", "Depuis toujours, l'homme cherche des choses.", "Le bonheur est le contraire du malheur, c'est évident.", "Je vais parler du bonheur.",
 "Elle est concrète et fait déjà sentir la tension du sujet."),
(4, "Un élève annonce deux axes mais son développement en compte trois sur d'autres idées. Quel défaut ?", "l'annonce ne correspond pas au développement", "l'entrée en matière est trop précise", "le problème est trop clair", "il n'y a aucun défaut",
 "Les axes annoncés doivent être ceux qu'on traite."),
]),

dict(
nom="La conclusion de la dissertation",
fiche="""## Rôle de la conclusion
La conclusion répond au problème posé dans l'introduction. Elle fait le bilan du développement et exprime une prise de position argumentée.

## Les éléments de la conclusion
1. Le bilan : rappeler brièvement les étapes de la réflexion (ce qu'ont montré les axes).
2. La réponse au problème : une prise de position claire et nuancée, qui découle du développement.
3. L'ouverture (facultative) : une question voisine que la réflexion fait naître.

## Règles
• Rester bref : cinq à huit lignes.
• Aucune idée nouvelle ni citation nouvelle à expliquer.
• La réponse doit être cohérente avec le développement : on ne conclut pas le contraire de ce qu'on a démontré.

## Exemple rédigé : « L'argent fait-il le bonheur ? »
« En définitive, l'argent contribue au bonheur dans la mesure où il permet de satisfaire les besoins, de se soigner et de vivre en sécurité. Mais il ne suffit pas à lui seul, car les désirs qu'il fait naître sont sans fin et le bonheur exige aussi la santé, l'amitié et la paix intérieure. L'argent est donc une condition utile du bonheur, non sa cause suffisante. On peut alors se demander si le bonheur dépend de ce que l'on possède ou plutôt de la manière dont on règle ses désirs. »

## Repérer chaque élément dans l'exemple
• Bilan : « l'argent contribue… Mais il ne suffit pas… »
• Réponse au problème : « L'argent est donc une condition utile du bonheur, non sa cause suffisante. »
• Ouverture : « On peut alors se demander… »

## Introduction et conclusion se répondent
• L'introduction pose le problème ; la conclusion y répond.
• L'introduction annonce les axes ; la conclusion en fait le bilan.

## Pièges à éviter
• Conclure par « Chacun pense ce qu'il veut » : c'est refuser de répondre.
• Introduire un nouvel argument ou un nouvel auteur.
• Ouvrir sur une question sans lien avec le sujet.""",
questions=[
(1, "La conclusion de la dissertation doit :", "répondre au problème posé dans l'introduction", "poser un nouveau problème à traiter", "recopier le sujet", "annoncer le plan",
 "Elle apporte la réponse issue de la réflexion."),
(1, "Le premier élément de la conclusion de la dissertation est :", "le bilan du développement", "l'entrée en matière", "l'annonce des axes", "la définition des mots du sujet",
 "On rappelle ce qu'ont montré les axes."),
(2, "Dans la conclusion, l'ouverture est :", "facultative", "obligatoire et longue", "la partie la plus importante", "une répétition du bilan",
 "Elle élargit brièvement la réflexion."),
(2, "Quel ordre suit la conclusion de la dissertation ?", "bilan, réponse au problème, ouverture", "ouverture, bilan, réponse", "problème, amorce, axes", "réponse, amorce, bilan",
 "On résume, on répond, puis on élargit éventuellement."),
(2, "« Chacun pense ce qu'il veut » est une mauvaise conclusion car :", "elle refuse de répondre au problème", "elle est trop argumentée", "elle contient une citation", "elle annonce un plan",
 "Une réponse argumentée et nuancée est attendue."),
(3, "Dans l'exemple, la phrase « L'argent est donc une condition utile du bonheur, non sa cause suffisante » est :", "la réponse au problème", "l'entrée en matière", "l'ouverture", "un nouvel argument",
 "Elle tranche la question à partir des deux axes."),
(3, "Peut-on, dans la conclusion, développer une nouvelle citation de philosophe ?", "Non, la conclusion n'apporte pas d'élément nouveau à expliquer", "Oui, c'est conseillé", "Oui, si elle est longue", "Oui, à condition d'en citer deux",
 "Les références s'exploitent dans le développement."),
(3, "Le lien entre introduction et conclusion est que :", "l'introduction pose le problème et la conclusion y répond", "elles doivent être identiques mot pour mot", "la conclusion pose le problème et l'introduction y répond", "elles n'ont aucun rapport",
 "Les deux se répondent."),
(3, "Quelle ouverture convient au sujet « L'argent fait-il le bonheur ? » ?", "Le bonheur dépend-il de ce que l'on possède ou de la manière de régler ses désirs ?", "Quelle est la capitale du Japon ?", "Comment fabrique-t-on les billets de banque ?", "Faut-il aimer le football ?",
 "Elle prolonge la réflexion sur le bonheur."),
(4, "Après avoir montré dans ses deux axes que l'argent est utile mais insuffisant, un élève conclut : « L'argent fait entièrement le bonheur. » Quel est le défaut ?", "la réponse contredit le développement", "la conclusion est trop nuancée", "il manque une entrée en matière", "il n'y a aucun défaut",
 "La réponse doit découler de la réflexion menée."),
(4, "Une bonne réponse au problème dans la conclusion est surtout :", "claire, nuancée et justifiée par la réflexion menée", "un simple « oui »", "une question sans réponse", "une anecdote personnelle",
 "Elle synthétise les deux axes."),
]),

dict(
nom="La philosophie antique : l'être, la vérité et le bonheur",
fiche="""## Repères
La philosophie naît en Grèce vers le VIᵉ siècle avant J.-C. : l'explication rationnelle (logos) remplace le mythe (muthos).
[[schema:ph1-frise-periodes|Les quatre périodes de l'histoire de la philosophie]]

## Le discours sur l'être
• Les premiers penseurs cherchent le principe de toutes choses : l'eau pour Thalès.
• Héraclite : tout change (« on ne se baigne jamais deux fois dans le même fleuve »).
• Parménide : l'être est, le non-être n'est pas ; l'être est immobile et éternel.
• Aristote (384-322 av. J.-C.) fonde la « philosophie première », appelée plus tard métaphysique : la science de l'être en tant qu'être.

## Vérité et relativité de la vérité
• Les sophistes, maîtres d'éloquence payés, enseignent l'art de persuader. Protagoras : « L'homme est la mesure de toutes choses » : la vérité est relative à chacun. Gorgias : rien n'existe ; si quelque chose existait, on ne pourrait le connaître ; si on le connaissait, on ne pourrait le communiquer.
• Socrate (470-399 av. J.-C.) combat le relativisme : « Connais-toi toi-même ». Par l'ironie, il montre à l'interlocuteur son ignorance ; par la maïeutique, il l'aide à « accoucher » de la vérité. Il n'a rien écrit et est condamné à boire la ciguë.
• Platon (428-348 av. J.-C.), disciple de Socrate, distingue le monde sensible (apparences changeantes, opinion) et le monde intelligible des Idées (vérités éternelles). Allégorie de la caverne : les prisonniers prennent les ombres pour la réalité ; le philosophe sort vers la lumière du vrai. Il fonde l'Académie.
• Aristote, élève de Platon, fonde le Lycée ; il ramène les formes dans les choses (matière et forme) et fonde la logique (le syllogisme). « L'homme est par nature un animal politique. »

## Philosophie et bonheur
• L'épicurisme (Épicure, 341-270 av. J.-C.) : le plaisir est « le commencement et la fin de la vie bienheureuse » (Lettre à Ménécée). Mais il s'agit d'un plaisir mesuré : l'absence de douleur du corps (aponie) et de trouble de l'âme (ataraxie). Il classe les désirs : naturels et nécessaires (manger, boire), naturels non nécessaires, ni naturels ni nécessaires (richesse, gloire). « La mort n'est rien pour nous. »
• Le stoïcisme (Zénon de Citium, puis Sénèque, Épictète, Marc Aurèle) : vivre conformément à la nature et à la raison. Épictète : « Il y a ce qui dépend de nous et ce qui ne dépend pas de nous. » Le sage ne veut que ce qui dépend de lui (ses jugements, ses désirs) et accepte le reste. « Ce qui trouble les hommes, ce ne sont pas les choses, mais les jugements qu'ils portent sur les choses. »

## Pièges à éviter
• « Épicurien » ne veut pas dire « fêtard » : Épicure prône la sobriété.
• Ne pas confondre Socrate (oral, maïeutique) et Platon (qui a écrit les dialogues mettant Socrate en scène).""",
questions=[
(1, "La phrase « L'homme est la mesure de toutes choses » est de :", "Protagoras", "Socrate", "Épicure", "Descartes",
 "Protagoras, sophiste, en tire que la vérité est relative à chacun."),
(1, "« Connais-toi toi-même » est la devise reprise par :", "Socrate", "Gorgias", "Machiavel", "Hume",
 "Inscrite au temple de Delphes, elle résume la démarche socratique."),
(1, "L'allégorie de la caverne est due à :", "Platon", "Aristote", "Épictète", "Thomas More",
 "Elle se trouve dans La République."),
(2, "La maïeutique de Socrate consiste à :", "aider l'interlocuteur à découvrir lui-même la vérité", "persuader par de beaux discours payants", "douter de tout pour trouver une certitude", "observer la nature par des expériences",
 "Socrate « accouche » les esprits."),
(2, "Les sophistes étaient surtout :", "des maîtres d'éloquence qui enseignaient l'art de persuader", "des moines du Moyen Âge", "des savants expérimentateurs", "des disciples d'Épicure",
 "Ils se faisaient payer et soutenaient souvent la relativité du vrai."),
(2, "Pour Héraclite, la réalité est caractérisée par :", "le changement perpétuel", "l'immobilité absolue de l'être", "les Idées éternelles", "le plaisir mesuré",
 "« On ne se baigne jamais deux fois dans le même fleuve »."),
(2, "Pour Épictète, ce qui dépend de nous, ce sont :", "nos jugements et nos désirs", "notre corps et notre santé", "la richesse et la célébrité", "le pouvoir politique",
 "Le stoïcien ne veut que ce qui dépend de lui."),
(3, "Pour Épicure, le bonheur consiste surtout dans :", "l'absence de trouble de l'âme et de douleur du corps", "la recherche de tous les plaisirs sans limite", "la soumission au destin", "la contemplation des Idées",
 "Ataraxie et aponie ; le plaisir est mesuré."),
(3, "Chez Platon, le monde intelligible est :", "le monde des Idées, vérités éternelles saisies par la raison", "le monde des apparences perçues par les sens", "la cité idéale de Thomas More", "le monde des atomes",
 "Il s'oppose au monde sensible, changeant."),
(3, "Selon la classification d'Épicure, le désir de gloire est :", "ni naturel ni nécessaire", "naturel et nécessaire", "naturel mais non nécessaire", "nécessaire mais non naturel",
 "Les désirs vains (richesse, gloire) sont à écarter."),
(3, "« L'homme est par nature un animal politique » est une formule de :", "Aristote", "Platon", "Protagoras", "Sénèque",
 "Pour Aristote, l'homme ne s'accomplit que dans la cité."),
(4, "Socrate s'oppose aux sophistes parce qu'il pense que :", "la vérité est universelle et se recherche par le dialogue", "la vérité est relative à chaque individu", "l'art de persuader suffit pour bien vivre", "il faut se faire payer pour enseigner",
 "Face au relativisme, Socrate cherche des définitions valables pour tous."),
]),

dict(
nom="Le Moyen Âge et la Renaissance : religion, politique et humanisme",
fiche="""## Repères
• Moyen Âge : du Vᵉ au XVᵉ siècle. Les grandes religions monothéistes dominent la pensée.
• Renaissance : XVᵉ-XVIᵉ siècle. Redécouverte des textes antiques, imprimerie, grandes découvertes.

## Philosophie et religion
• Le problème central : comment accorder la raison (philosophie) et la foi (révélation) ?
• Saint Augustin (354-430), évêque d'Hippone en Afrique du Nord (actuelle Algérie). Œuvres : les Confessions, La Cité de Dieu. Foi et raison s'aident mutuellement : « Comprends pour croire, crois pour comprendre. » Il s'inspire de Platon ; la vérité est en Dieu, qui illumine l'esprit.
• Averroès (Ibn Rushd, 1126-1198), philosophe musulman de Cordoue, grand commentateur d'Aristote. Dans le Discours décisif, il soutient que la philosophie et la loi religieuse ne se contredisent pas : « la vérité ne contredit pas la vérité », elle s'accorde avec elle.
• Saint Thomas d'Aquin (1225-1274), auteur de la Somme théologique, accorde la pensée d'Aristote et la foi chrétienne. La raison et la foi viennent du même Dieu et ne peuvent se contredire ; certaines vérités (l'existence de Dieu) sont accessibles à la raison, d'autres (les mystères) dépassent la raison. Il propose cinq « voies » pour prouver l'existence de Dieu.
• La scolastique : l'enseignement philosophique et théologique des universités médiévales.

## Philosophie et politique (Renaissance)
• Nicolas Machiavel (1469-1527), Le Prince (1513) : la politique est séparée de la morale. Le prince doit savoir être « renard » (ruse) et « lion » (force) ; il est plus sûr d'être craint que d'être aimé. Sa virtù (énergie, habileté) doit maîtriser la fortune (le hasard).
• Thomas More (1478-1535), Utopie (1516) : une île imaginaire sans propriété privée, où les biens sont communs ; il critique les injustices de l'Angleterre de son temps. Le mot « utopie » signifie « lieu qui n'existe nulle part ».
• Érasme (vers 1467-1536), humaniste hollandais, Éloge de la folie (1511) : satire des abus de l'Église et des puissants. Il défend la paix et l'éducation ; dans son traité sur l'éducation des enfants (1529), il affirme que l'homme est façonné par l'éducation : « On ne naît pas homme, on le devient. »

## L'humanisme
• Courant qui place l'homme au centre de la réflexion, croit en sa dignité et en sa capacité de progrès par l'éducation et le savoir.
• Retour aux textes grecs et latins, esprit critique, tolérance. Rabelais : « Science sans conscience n'est que ruine de l'âme. »

## Pièges à éviter
• Machiavel n'a pas écrit « la fin justifie les moyens » : c'est un résumé populaire de sa pensée.
• Averroès est un penseur musulman ; Augustin et Thomas d'Aquin sont des penseurs chrétiens.""",
questions=[
(1, "Le Prince est l'œuvre de :", "Machiavel", "Thomas More", "Érasme", "Thomas d'Aquin",
 "Écrit en 1513, publié après la mort de l'auteur."),
(1, "L'Utopie (1516) est l'œuvre de :", "Thomas More", "Machiavel", "Averroès", "saint Augustin",
 "Elle décrit une île imaginaire sans propriété privée."),
(1, "Éloge de la folie est l'œuvre de :", "Érasme", "Machiavel", "Thomas d'Aquin", "Descartes",
 "Satire humaniste publiée en 1511."),
(2, "Saint Augustin résume le rapport entre la foi et la raison par :", "« Comprends pour croire, crois pour comprendre »", "« Je pense, donc je suis »", "« L'homme est la mesure de toutes choses »", "« L'existence précède l'essence »",
 "Pour Augustin, foi et raison s'éclairent mutuellement."),
(2, "Averroès est connu comme :", "un philosophe musulman de Cordoue, commentateur d'Aristote", "un évêque d'Hippone", "un humaniste hollandais", "un conseiller de Florence",
 "Ibn Rushd (1126-1198)."),
(2, "Le grand problème philosophique du Moyen Âge est :", "le rapport entre la raison et la foi", "la méthode expérimentale", "la lutte des classes", "la falsifiabilité des théories",
 "Les penseurs cherchent à accorder philosophie et religion."),
(2, "L'humanisme est un courant qui :", "place l'homme au centre et croit en sa dignité et en l'éducation", "rejette tous les textes de l'Antiquité", "affirme que l'homme est mauvais par nature", "interdit l'usage de la raison",
 "Il redécouvre les Anciens et valorise le savoir."),
(3, "Thomas d'Aquin s'est surtout efforcé de concilier la foi chrétienne avec la pensée de :", "Aristote", "Épicure", "Protagoras", "Machiavel",
 "La Somme théologique s'appuie largement sur Aristote."),
(3, "Pour Machiavel, le prince doit savoir être :", "renard et lion : rusé et fort", "toujours bon et sincère", "indifférent à son pouvoir", "soumis à l'autorité de l'Église",
 "La politique a ses propres règles, distinctes de la morale."),
(3, "Pour Averroès, la philosophie et la loi religieuse :", "ne se contredisent pas, car la vérité ne contredit pas la vérité", "s'opposent radicalement", "doivent être interdites toutes deux", "n'ont aucun objet commun",
 "C'est la thèse du Discours décisif."),
(3, "Chez Machiavel, la virtù désigne :", "l'énergie et l'habileté qui permettent de maîtriser la fortune", "la vertu morale chrétienne", "la richesse du prince", "la peur du peuple",
 "La fortune est le hasard ; la virtù cherche à la dominer."),
(4, "Pour Thomas d'Aquin, les mystères de la foi :", "dépassent la raison sans la contredire", "sont démontrés par l'expérience", "sont contraires à la raison et doivent être rejetés", "sont de simples mythes",
 "Raison et foi viennent du même Dieu ; certaines vérités dépassent la raison."),
(4, "Laquelle de ces affirmations sur Machiavel est exacte ?", "Il sépare la politique de la morale pour la penser telle qu'elle est", "Il a écrit mot pour mot « la fin justifie les moyens »", "Il décrit une île où tout est commun", "Il veut soumettre le prince au pape",
 "La formule « la fin justifie les moyens » est un résumé populaire, pas une citation."),
]),

dict(
nom="La philosophie moderne : les sources de la connaissance",
fiche="""## Le problème
D'où viennent nos connaissances ? De la raison seule, de l'expérience des sens, ou des deux ? (XVIIᵉ-XVIIIᵉ siècle)

## Le rationalisme : René Descartes (1596-1650)
• Œuvres : Discours de la méthode (1637), Méditations métaphysiques (1641).
• « Le bon sens est la chose du monde la mieux partagée. »
• Le doute méthodique : rejeter comme faux tout ce qui est douteux (les sens trompent, le rêve se confond avec la veille) pour trouver une première certitude : « Je pense, donc je suis. »
• Les quatre règles de la méthode : évidence (ne recevoir pour vrai que ce qui est clair et distinct), analyse (diviser les difficultés), ordre ou synthèse (aller du simple au complexe), dénombrement (tout vérifier).
• Les idées innées (l'idée de Dieu, les vérités mathématiques) : la raison est la source de la vraie connaissance.

## L'empirisme : John Locke et David Hume
• Locke (1632-1704), Essai sur l'entendement humain (1690) : il n'y a pas d'idées innées. L'esprit est à la naissance comme une feuille blanche (table rase) ; toutes nos idées viennent de l'expérience, par la sensation et la réflexion.
• Hume (1711-1776), Enquête sur l'entendement humain (1748) : nos idées sont des copies de nos impressions sensibles. La relation de cause à effet n'est pas vue : c'est l'habitude de voir deux faits se suivre qui nous la fait attendre. D'où un scepticisme modéré.

## Le criticisme : Emmanuel Kant (1724-1804)
• Critique de la raison pure (1781). Hume l'a « réveillé de son sommeil dogmatique ».
• « Si toute notre connaissance débute avec l'expérience, cela ne prouve pas qu'elle dérive toute de l'expérience. »
• La connaissance naît de la rencontre entre les données des sens et les formes de l'esprit (espace, temps, catégories comme la causalité) : « Des pensées sans contenu sont vides, des intuitions sans concepts sont aveugles. »
• Le criticisme examine les limites de la raison : on connaît les phénomènes (les choses telles qu'elles nous apparaissent), pas les choses en soi.

## Tableau de synthèse
• Rationalisme : source = la raison (Descartes).
• Empirisme : source = l'expérience (Locke, Hume).
• Criticisme : expérience + formes de l'esprit, et limites de la raison (Kant).

## Pièges à éviter
• Le doute cartésien est méthodique et provisoire, pas sceptique : il vise une certitude.
• « Table rase » appartient à Locke (empirisme), pas à Descartes.""",
questions=[
(1, "« Je pense, donc je suis » est de :", "Descartes", "Locke", "Kant", "Hume",
 "Première certitude atteinte au terme du doute méthodique."),
(1, "Le rationalisme affirme que la source principale de la connaissance est :", "la raison", "les sens seuls", "la révélation religieuse", "l'habitude",
 "Descartes en est le représentant."),
(1, "L'empirisme affirme que nos connaissances viennent :", "de l'expérience", "d'idées innées", "de la seule révélation", "du hasard",
 "Locke et Hume sont empiristes."),
(2, "Pour Locke, l'esprit à la naissance est comme :", "une feuille blanche (table rase)", "un trésor d'idées innées", "une prison de l'âme", "un miroir de Dieu",
 "Toutes nos idées viennent de l'expérience."),
(2, "Le doute de Descartes est dit méthodique parce qu'il :", "est un moyen provisoire pour atteindre une certitude", "conduit à ne jamais rien affirmer", "porte seulement sur la religion", "refuse l'usage de la raison",
 "Il se distingue du doute sceptique."),
(2, "Le criticisme est la philosophie de :", "Kant", "Descartes", "Hume", "Locke",
 "Kant examine les pouvoirs et les limites de la raison."),
(3, "Pour Hume, l'idée de cause à effet vient :", "de l'habitude de voir deux faits se succéder", "d'une idée innée", "d'une révélation divine", "d'une démonstration mathématique",
 "Nous ne voyons jamais la connexion nécessaire elle-même."),
(3, "Quelle règle de la méthode cartésienne consiste à diviser chaque difficulté en autant de parcelles que possible ?", "l'analyse", "l'évidence", "le dénombrement", "la synthèse",
 "Ensuite, la synthèse va du simple au complexe."),
(3, "« Des pensées sans contenu sont vides, des intuitions sans concepts sont aveugles » signifie que la connaissance exige :", "à la fois les données des sens et les concepts de l'esprit", "seulement les sens", "seulement la raison", "seulement la foi",
 "Kant dépasse l'opposition du rationalisme et de l'empirisme."),
(3, "Selon Kant, nous connaissons :", "les phénomènes, les choses telles qu'elles nous apparaissent", "les choses en soi", "uniquement Dieu", "rien du tout",
 "La raison a des limites : la chose en soi reste inconnaissable."),
(4, "Kant écrit : « Si toute notre connaissance débute avec l'expérience, cela ne prouve pas qu'elle dérive toute de l'expérience. » Il s'oppose ainsi :", "à un empirisme qui ferait tout venir des sens", "à toute idée d'expérience", "à l'existence de la raison", "à l'usage des mathématiques",
 "L'esprit apporte ses propres formes à la connaissance."),
(4, "Quel couple philosophe-courant est INEXACT ?", "Locke : rationalisme", "Descartes : rationalisme", "Hume : empirisme", "Kant : criticisme",
 "Locke est empiriste."),
]),

dict(
nom="La philosophie contemporaine : la science et la liberté",
fiche="""## L'épistémologie
L'épistémologie est l'étude critique des sciences : de leurs méthodes, de leurs principes et de la valeur de leurs résultats.

## La méthode expérimentale : Claude Bernard (1813-1878)
• Introduction à l'étude de la médecine expérimentale (1865).
• Démarche : observation d'un fait → hypothèse (idée) → expérience qui vérifie ou infirme l'hypothèse → conclusion. Dans les classes, on la résume souvent par OHERIC (observation, hypothèse, expérience, résultat, interprétation, conclusion).
• « Le fait suggère l'idée, l'idée dirige l'expérience, l'expérience juge l'idée. »
• Exemple : des lapins rapportés du marché ont une urine claire et acide comme celle des carnivores, alors que celle des herbivores est trouble et alcaline ; hypothèse : ils sont à jeun et se nourrissent de leur propre substance ; l'expérience (les nourrir d'herbe, puis les priver de nourriture) le confirme.

## L'élaboration de la connaissance scientifique : Gaston Bachelard (1884-1962)
• La formation de l'esprit scientifique (1938).
• La science se construit contre l'opinion et les premières impressions : « L'opinion pense mal ; elle ne pense pas. »
• L'obstacle épistémologique : ce qui, dans l'esprit, empêche le progrès scientifique (l'expérience première, les images familières, les généralisations hâtives).
• « Rien ne va de soi. Rien n'est donné. Tout est construit. » Le fait scientifique est construit.

## Le critère de scientificité : Karl Popper (1902-1994)
• Logique de la découverte scientifique (1934).
• Une théorie est scientifique si elle est falsifiable (réfutable) : on peut imaginer une expérience qui la démentirait.
• Mille cygnes blancs ne prouvent pas que tous les cygnes sont blancs ; un seul cygne noir suffit à réfuter cette affirmation.
• Une théorie n'est jamais définitivement vérifiée ; elle est seulement « pas encore réfutée ». Popper juge ainsi non scientifiques des doctrines qui expliquent tout et ne peuvent être démenties.

## Sartre et la liberté (1905-1980)
• L'existentialisme est un humanisme (1946) : « L'existence précède l'essence. » L'homme existe d'abord, puis se définit par ses actes ; il n'a pas de nature fixée à l'avance.
• « L'homme n'est rien d'autre que ce qu'il se fait. » « L'homme est condamné à être libre » : il ne peut pas ne pas choisir.
• Cette liberté entraîne une responsabilité totale. La mauvaise foi consiste à se mentir pour fuir sa liberté (« je n'avais pas le choix »).

## Pièges à éviter
• Pour Popper, une théorie scientifique n'est pas une théorie prouvée une fois pour toutes, mais une théorie qui accepte d'être testée.
• Pour Sartre, la liberté n'est pas « faire n'importe quoi » : elle engage la responsabilité.""",
questions=[
(1, "« L'existence précède l'essence » est une formule de :", "Sartre", "Bachelard", "Kant", "Platon",
 "Elle résume l'existentialisme."),
(1, "L'épistémologie est :", "l'étude critique des sciences", "l'étude des religions", "l'art de bien parler", "l'étude des plaisirs",
 "Elle examine les méthodes et la valeur des sciences."),
(1, "Le critère de falsifiabilité est associé à :", "Karl Popper", "Claude Bernard", "Jean-Paul Sartre", "John Locke",
 "Une théorie scientifique doit pouvoir être réfutée."),
(2, "Le grand théoricien de la méthode expérimentale en médecine est :", "Claude Bernard", "Gaston Bachelard", "René Descartes", "Thomas More",
 "Introduction à l'étude de la médecine expérimentale, 1865."),
(2, "Pour Bachelard, un obstacle épistémologique est :", "ce qui, dans l'esprit, freine le progrès de la connaissance scientifique", "un instrument de laboratoire", "une loi physique", "une expérience réussie",
 "Par exemple l'expérience première ou les images familières."),
(2, "Pour Sartre, « l'homme est condamné à être libre » signifie que :", "l'homme ne peut pas échapper au fait de choisir", "l'homme est prisonnier de sa nature", "la liberté est une punition de la société", "l'homme est déterminé par Dieu",
 "Même refuser de choisir est encore un choix."),
(3, "Dans la démarche de Claude Bernard, l'étape qui suit l'observation est :", "l'hypothèse", "la conclusion", "la publication", "l'interprétation",
 "« Le fait suggère l'idée, l'idée dirige l'expérience. »"),
(3, "Selon Popper, l'observation de mille cygnes blancs :", "ne prouve pas que tous les cygnes sont blancs", "prouve définitivement que tous les cygnes sont blancs", "prouve qu'il existe des cygnes noirs", "rend la théorie infalsifiable",
 "Un seul cygne noir suffirait à réfuter la généralisation."),
(3, "« L'opinion pense mal ; elle ne pense pas » exprime chez Bachelard l'idée que :", "la science se construit contre l'opinion", "l'opinion est la base de la science", "il faut suivre la majorité", "la science est inutile",
 "Il faut rompre avec les évidences premières."),
(3, "Chez Sartre, la mauvaise foi consiste à :", "se mentir à soi-même pour fuir sa liberté", "mentir aux autres pour s'enrichir", "douter de tout méthodiquement", "obéir aux lois de l'État",
 "Dire « je n'avais pas le choix » est un exemple de mauvaise foi."),
(4, "Pour Popper, une théorie qui explique tout et qu'aucune observation ne pourrait démentir est :", "non scientifique", "la plus scientifique de toutes", "définitivement prouvée", "une loi de la nature",
 "La scientificité suppose la possibilité d'être réfutée."),
(4, "« Rien ne va de soi. Rien n'est donné. Tout est construit » signifie que le fait scientifique :", "est construit par la raison et les instruments, non simplement constaté", "est donné tel quel par les sens", "n'existe pas", "dépend de l'opinion publique",
 "Pour Bachelard, la science est une construction rationnelle."),
]),

dict(
nom="Révision de l'année",
fiche="""## Lire un texte philosophique
• Grille de lecture : thème (de quoi ?), thèse (que soutient l'auteur ?), problème (à quelle question répond-il ?), structure logique (comment avance-t-il ?), connecteurs, concepts, arguments, intérêt.
• Thème = groupe nominal ; thèse = phrase affirmative ; problème = question.

## Le commentaire de texte
• Introduction : thème, problème, thèse, structure logique, en un paragraphe rédigé.
• Conclusion : bilan (problème et thèse), appréciation argumentée, ouverture facultative.

## La dissertation
• Problématisation : mots essentiels définis, reformulation, problème interrogatif, axes d'analyse.
• Introduction : entrée en matière, position du sujet (tension), problème, annonce des axes, sans réponse.
• Conclusion : bilan, réponse au problème, ouverture facultative, sans idée nouvelle.

## Histoire de la philosophie
[[schema:ph1-frise-periodes|Les quatre périodes et leurs philosophes]]
• Antiquité : Protagoras (« L'homme est la mesure de toutes choses ») ; Socrate (« Connais-toi toi-même », maïeutique) ; Platon (monde des Idées, caverne) ; Aristote (métaphysique, logique) ; Épicure (ataraxie) ; stoïciens (« ce qui dépend de nous »).
• Moyen Âge et Renaissance : Augustin (« Comprends pour croire, crois pour comprendre ») ; Averroès (accord de la philosophie et de la loi religieuse) ; Thomas d'Aquin (Somme théologique) ; Machiavel (Le Prince) ; Thomas More (Utopie) ; Érasme (Éloge de la folie) ; humanisme.
• Période moderne : Descartes (rationalisme, « Je pense, donc je suis ») ; Locke (table rase) et Hume (habitude, causalité) : empirisme ; Kant (criticisme).
• Période contemporaine : Claude Bernard (méthode expérimentale) ; Bachelard (obstacle épistémologique) ; Popper (falsifiabilité) ; Sartre (« L'existence précède l'essence »).

## Conseils
• Une citation n'a de valeur que si elle est expliquée et reliée au sujet.
• Toujours justifier une prise de position.""",
questions=[
(1, "Dans un texte, la question à laquelle l'auteur répond s'appelle :", "le problème", "le thème", "la thèse", "l'ouverture",
 "La thèse est la réponse ; le thème est le sujet."),
(1, "Le Discours de la méthode est l'œuvre de :", "Descartes", "Kant", "Machiavel", "Bachelard",
 "Publié en 1637."),
(2, "L'introduction de la dissertation se termine par :", "l'annonce des axes d'analyse", "la réponse définitive au sujet", "l'ouverture", "le bilan",
 "Le problème est suivi de l'annonce du plan."),
(2, "La conclusion du commentaire de texte comprend :", "un bilan, une appréciation argumentée et éventuellement une ouverture", "seulement la biographie de l'auteur", "une nouvelle analyse détaillée du texte", "l'annonce des mouvements du texte",
 "C'est la structure attendue."),
(2, "Quel philosophe appartient à la période antique ?", "Épicure", "Averroès", "Hume", "Popper",
 "Épicure (341-270 av. J.-C.)."),
(2, "Quel penseur est associé à l'humanisme de la Renaissance ?", "Érasme", "Protagoras", "Kant", "Sartre",
 "Éloge de la folie, 1511."),
(3, "Rangez dans l'ordre chronologique :", "Socrate, saint Augustin, Descartes, Sartre", "Descartes, Socrate, Sartre, saint Augustin", "saint Augustin, Socrate, Sartre, Descartes", "Sartre, Descartes, saint Augustin, Socrate",
 "Antiquité, Moyen Âge, période moderne, période contemporaine."),
(3, "Quelle formulation est un problème bien posé pour « Peut-on être heureux sans les autres ? » ?", "Le bonheur est-il une affaire purement personnelle ou suppose-t-il autrui ?", "Le bonheur est agréable.", "Les autres.", "Je pense que oui.",
 "Il est interrogatif et fait apparaître deux réponses possibles."),
(3, "L'opposition entre rationalisme et empirisme porte sur :", "l'origine de nos connaissances", "la meilleure forme de gouvernement", "le rapport entre plaisir et douleur", "le critère de falsifiabilité",
 "Raison ou expérience : d'où vient la connaissance ?"),
(3, "« Il est plus sûr d'être craint que d'être aimé » résume un conseil donné au prince par :", "Machiavel", "Thomas More", "Érasme", "Épictète",
 "Le Prince, chapitre XVII."),
(4, "Quelle association œuvre-auteur est INEXACTE ?", "La Cité de Dieu : Thomas d'Aquin", "Utopie : Thomas More", "Critique de la raison pure : Kant", "L'existentialisme est un humanisme : Sartre",
 "La Cité de Dieu est de saint Augustin."),
(4, "Un élève écrit en introduction de commentaire : « Thème : la liberté. Thèse : l'homme est libre. » Quel est le principal défaut ?", "l'introduction est une liste au lieu d'un paragraphe rédigé", "le thème est mal formulé car c'est un groupe nominal", "la thèse ne doit jamais apparaître", "il faut commencer par la conclusion",
 "Les éléments doivent être intégrés dans un texte suivi (et il manque problème et structure)."),
]),
]
