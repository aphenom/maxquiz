NIVEAU, MATIERE = "1ère A", "SVT"

CHAPITRES = [
dict(
nom="La formation des gamètes et les anomalies chromosomiques",
fiche="""## Les gamètes et les gonades
• Les gamètes sont les cellules reproductrices : spermatozoïdes chez l'homme, ovules chez la femme.
• Ils se forment dans les gonades : les testicules (spermatogenèse) et les ovaires (ovogenèse). C'est la gamétogenèse.
• Une cellule du corps humain possède 46 chromosomes (2n = 46) : elle est diploïde. Un gamète n'en a que 23 (n = 23) : il est haploïde.
• Caryotype : ensemble des chromosomes d'une cellule classés par paires. 22 paires d'autosomes + 1 paire d'hétérosomes (chromosomes sexuels) : 44 + XX chez la femme, 44 + XY chez l'homme.

## La méiose
• Division propre à la formation des gamètes : une cellule diploïde (2n) donne 4 cellules haploïdes (n).
• Elle comporte deux divisions successives :
  – division I, réductionnelle : les chromosomes homologues se séparent, le nombre de chromosomes est divisé par deux ;
  – division II, équationnelle : les chromatides de chaque chromosome se séparent (comme dans une mitose).
• La méiose mélange les chromosomes d'origine paternelle et maternelle : chaque gamète est unique (brassage génétique).
[[schema:sv1a-meiose|La méiose : de 2n à n]]

## Spermatogenèse et ovogenèse
• Spermatogenèse (tubes séminifères du testicule) : continue de la puberté à un âge avancé. Étapes : multiplication, accroissement, maturation (méiose), différenciation. 1 spermatocyte I donne 4 spermatozoïdes.
• Ovogenèse (ovaire) : commence avant la naissance, se bloque, reprend à la puberté à chaque cycle et s'arrête à la ménopause. Pas de différenciation. 1 ovocyte I donne 1 seul ovule et des globules polaires qui dégénèrent.
• La 2e division de méiose ne s'achève qu'au moment de la fécondation.
[[schema:sv1a-gametogenese|Spermatogenèse et ovogenèse comparées]]

## Les anomalies chromosomiques
• Elles naissent surtout d'une mauvaise séparation des chromosomes pendant la méiose (non-disjonction).
• Anomalies de nombre : trisomie 21 (47 chromosomes, trois chromosomes 21) ; syndrome de Turner (45, X0, fille stérile) ; syndrome de Klinefelter (47, XXY, garçon stérile).
• Anomalies de structure : délétion (perte d'un morceau, ex. maladie du « cri du chat »), translocation (un morceau passe sur un autre chromosome).
• Le risque de trisomie 21 augmente avec l'âge de la mère. Le caryotype permet le diagnostic.

## Pièges à éviter
• La méiose donne 4 cellules haploïdes ; la mitose donne 2 cellules identiques à la cellule mère.
• Chez la femme, un seul ovule par ovocyte I, pas quatre.
• Trisomie = un chromosome en trop ; monosomie = un chromosome en moins.""",
questions=[
(1, "La formation des gamètes dans les gonades s'appelle :", "la gamétogenèse", "la fécondation", "la nidation", "la mitose",
 "Gamétogenèse = spermatogenèse (testicule) + ovogenèse (ovaire)."),
(1, "Chez l'homme, les spermatozoïdes sont produits dans :", "les testicules", "la prostate", "les ovaires", "la vessie",
 "Les testicules sont les gonades mâles ; ils produisent les spermatozoïdes dans les tubes séminifères."),
(1, "Combien de chromosomes possède un gamète humain normal ?", "23", "46", "44", "47",
 "Le gamète est haploïde : n = 23."),
(2, "La méiose transforme une cellule diploïde en :", "4 cellules haploïdes", "2 cellules diploïdes identiques", "4 cellules diploïdes", "2 cellules haploïdes identiques",
 "Deux divisions successives à partir d'une cellule 2n donnent 4 cellules n.", "sv1a-meiose"),
(2, "La formule chromosomique d'une femme normale est :", "44 + XX", "44 + XY", "46 + XX", "22 + X",
 "22 paires d'autosomes (44) + 2 chromosomes sexuels XX."),
(2, "La première division de la méiose est dite réductionnelle car :", "elle divise par deux le nombre de chromosomes", "elle réduit la taille de la cellule", "elle supprime le noyau", "elle détruit les gamètes anormaux",
 "Les chromosomes homologues se séparent : on passe de 2n à n."),
(2, "Un ovocyte I qui achève sa méiose donne :", "un seul ovule et des globules polaires", "quatre ovules", "deux ovules identiques", "quatre spermatides",
 "Contrairement à la spermatogenèse, l'ovogenèse ne produit qu'un seul gamète par ovocyte I.", "sv1a-gametogenese"),
(3, "Quelle étape existe dans la spermatogenèse mais pas dans l'ovogenèse ?", "la différenciation", "la multiplication", "l'accroissement", "la maturation",
 "Les spermatides se différencient en spermatozoïdes (flagelle) ; l'ovogenèse n'a pas cette étape."),
(3, "Un enfant dont le caryotype montre trois chromosomes 21 est atteint :", "de trisomie 21", "du syndrome de Turner", "du syndrome de Klinefelter", "de la maladie du cri du chat",
 "Trois exemplaires du chromosome 21 : 47 chromosomes au total."),
(3, "Le syndrome de Turner correspond à la formule :", "45, X0", "47, XXY", "47, XX + 21", "46, XY",
 "Il manque un chromosome X : fille de petite taille et stérile."),
(4, "Une non-disjonction pendant la méiose d'un parent peut donner un gamète à 24 chromosomes. Fécondé par un gamète normal, il donne un œuf à :", "47 chromosomes", "46 chromosomes", "48 chromosomes", "45 chromosomes",
 "24 + 23 = 47 chromosomes : c'est une trisomie."),
]),

dict(
nom="Les cycles sexuels chez la femme",
fiche="""## Des cycles de la puberté à la ménopause
• De la puberté à la ménopause, l'appareil reproducteur de la femme fonctionne par cycles d'environ 28 jours (de 21 à 35 jours selon les femmes).
• Le cycle commence le 1er jour des règles (menstruations). L'ovulation a lieu environ 14 jours avant les règles suivantes, donc vers le 14e jour dans un cycle de 28 jours.

## Le cycle ovarien
• Phase folliculaire (J1 à J14) : plusieurs follicules grossissent, un seul arrive à maturité (follicule mûr).
• Ovulation (vers J14) : le follicule mûr éclate et libère l'ovocyte II dans la trompe.
• Phase lutéale (J15 à J28) : le follicule vide devient le corps jaune, qui sécrète de la progestérone (et des œstrogènes). Sans fécondation, il dégénère à la fin du cycle.

## Le cycle utérin
• Règles (3 à 5 jours) : la muqueuse utérine (endomètre) se détruit et s'élimine avec du sang.
• Puis l'endomètre se reconstitue et s'épaissit ; vers J21, il forme la « dentelle utérine », très riche en vaisseaux et en glandes, prête à accueillir un embryon.
• Sans grossesse, la chute des hormones entraîne de nouvelles règles.
[[schema:sv1a-cycle-sexuel|Cycles ovarien et utérin, et taux des hormones]]

## Les hormones
• Hypothalamus → GnRH, qui commande l'hypophyse.
• Hypophyse → FSH (croissance des follicules) et LH (son pic déclenche l'ovulation et forme le corps jaune).
• Ovaire → œstrogènes (œstradiol), produits par les follicules : ils reconstruisent l'endomètre ; progestérone, produite par le corps jaune : elle prépare l'utérus à la nidation.
[[schema:sv1a-axe-hormonal|Le complexe hypothalamo-hypophysaire commande l'ovaire]]

## La régulation
• Rétrocontrôle négatif : les hormones ovariennes freinent en temps normal la sécrétion de FSH et LH.
• Rétrocontrôle positif : juste avant l'ovulation, un taux élevé d'œstradiol provoque le pic de LH.
• Expérience : si on enlève les ovaires, FSH et LH augmentent fortement (le frein disparaît).

## Exemple résolu
Cycle de 30 jours : l'ovulation a lieu vers 30 – 14 = J16.

## Pièges à éviter
• Le cycle ne commence pas à l'ovulation mais au 1er jour des règles.
• La progestérone vient du corps jaune, pas de l'hypophyse.""",
questions=[
(1, "Le premier jour du cycle sexuel correspond :", "au premier jour des règles", "au jour de l'ovulation", "au dernier jour des règles", "au 14e jour après les règles",
 "Par convention, le cycle commence avec les menstruations."),
(1, "La libération de l'ovocyte par l'ovaire s'appelle :", "l'ovulation", "la nidation", "la menstruation", "la fécondation",
 "Le follicule mûr éclate et libère l'ovocyte II."),
(1, "L'hormone qui déclenche l'ovulation par un pic brutal est :", "la LH", "la progestérone", "la FSH seule", "l'insuline",
 "Le pic de LH, vers J13-J14, provoque l'éclatement du follicule mûr.", "sv1a-cycle-sexuel"),
(2, "Après l'ovulation, le follicule vide se transforme en :", "corps jaune", "follicule mûr", "endomètre", "ovocyte I",
 "Le corps jaune sécrète surtout de la progestérone pendant la phase lutéale."),
(2, "La progestérone est produite principalement par :", "le corps jaune", "l'hypophyse", "l'hypothalamus", "l'utérus",
 "Son taux est maximal vers J21, au cours de la phase lutéale."),
(2, "La « dentelle utérine » correspond :", "à un endomètre épais et très vascularisé", "aux règles", "au follicule mûr", "à la glaire du col",
 "Vers J21, l'endomètre est prêt à accueillir un embryon."),
(2, "L'hormone hypothalamique qui commande l'hypophyse est :", "la GnRH", "la FSH", "l'œstradiol", "la progestérone",
 "Hypothalamus (GnRH) → hypophyse (FSH, LH) → ovaire.", "sv1a-axe-hormonal"),
(3, "Chez une femme dont le cycle dure 32 jours, l'ovulation a lieu vers :", "le 18e jour", "le 14e jour", "le 16e jour", "le 21e jour",
 "L'ovulation a lieu environ 14 jours avant la fin du cycle : 32 – 14 = 18."),
(3, "Les règles surviennent à la fin du cycle parce que :", "les taux d'œstrogènes et de progestérone chutent", "le taux de LH monte brusquement", "un nouveau follicule éclate", "la FSH disparaît totalement",
 "Sans fécondation, le corps jaune dégénère : la chute des hormones ovariennes détruit l'endomètre."),
(3, "Juste avant l'ovulation, un taux élevé d'œstradiol augmente fortement la sécrétion de LH. C'est :", "un rétrocontrôle positif", "un rétrocontrôle négatif", "une absence de régulation", "une action de la progestérone",
 "L'œstradiol stimule ici l'hypophyse au lieu de la freiner."),
(4, "Après ablation des deux ovaires, les taux sanguins de FSH et LH :", "augmentent fortement", "deviennent nuls", "restent inchangés", "diminuent fortement",
 "Les hormones ovariennes exerçaient un rétrocontrôle négatif ; sans elles, l'hypophyse n'est plus freinée."),
]),

dict(
nom="La régulation des naissances",
fiche="""## Pourquoi espacer les naissances ?
• Contraception : ensemble des moyens utilisés volontairement pour éviter une grossesse.
• Avantages : protéger la santé de la mère et de l'enfant (grossesses trop rapprochées = risques d'anémie, de bébé de petit poids), choisir le moment d'avoir un enfant, mieux nourrir, soigner et scolariser les enfants, équilibre du budget familial.
• On parle aussi de planification familiale. Les centres de santé et le personnel médical conseillent gratuitement ou à faible coût.

## Les méthodes naturelles (peu sûres)
• Elles reposent sur le repérage de la période fertile, autour de l'ovulation.
• Méthode du calendrier (Ogino) : ovulation environ 14 jours avant les règles suivantes ; on évite les rapports quelques jours avant et après. Inefficace si le cycle est irrégulier.
• Méthode des températures : la température du matin monte d'environ 0,3 à 0,5 °C juste après l'ovulation.
• Méthode de la glaire (Billings) : glaire abondante et filante autour de l'ovulation.
• Retrait (coït interrompu) : taux d'échec élevé.

## Les méthodes mécaniques (barrières)
• Préservatif masculin ou féminin : retient le sperme et empêche les spermatozoïdes d'entrer dans les voies génitales de la femme. C'est la seule méthode qui protège aussi des IST et du VIH/sida.
• Diaphragme : coupelle qui recouvre le col de l'utérus, souvent associée à un spermicide.
• Stérilet (DIU) : placé dans l'utérus par un professionnel de santé pour plusieurs années ; il empêche la fécondation ou la nidation.

## Les méthodes hormonales et chimiques
• Pilule (œstrogène + progestatif) : bloque l'ovulation, épaissit la glaire et rend l'endomètre impropre à la nidation. Elle se prend chaque jour à heure régulière, selon la plaquette ; un oubli peut la rendre inefficace.
• Injection de progestatif (efficace 1 à 3 mois) ou implant sous la peau du bras (efficace 3 à 5 ans).
• Spermicides : crèmes ou ovules vaginaux qui détruisent les spermatozoïdes.
• Ces méthodes se choisissent avec un agent de santé, selon l'état de santé de chacun.

## Les méthodes définitives
• Ligature des trompes chez la femme, vasectomie (ligature des canaux déférents) chez l'homme : chirurgicales, presque irréversibles.

## Pour les adolescents
• Retarder les premiers rapports (abstinence) reste le moyen le plus sûr d'éviter grossesse précoce et IST.
• En cas de rapport, le préservatif bien utilisé protège à la fois de la grossesse et des IST.

## Pièges à éviter
• La pilule ne protège pas contre les IST.
• Les méthodes naturelles ont un taux d'échec élevé, surtout chez les jeunes aux cycles irréguliers.""",
questions=[
(1, "L'ensemble des moyens utilisés pour éviter une grossesse s'appelle :", "la contraception", "la fécondation", "la gestation", "l'ovulation",
 "La contraception permet d'espacer ou de limiter les naissances."),
(1, "Quelle méthode protège à la fois contre la grossesse et contre les IST ?", "le préservatif", "la pilule", "le stérilet", "la méthode des températures",
 "Seul le préservatif forme une barrière contre les microbes transmis lors des rapports."),
(1, "Un avantage de l'espacement des naissances est :", "de préserver la santé de la mère et de l'enfant", "d'augmenter le nombre d'enfants par an", "de supprimer les règles définitivement", "de protéger contre le paludisme",
 "Des grossesses trop rapprochées épuisent la mère et fragilisent les bébés."),
(2, "La pilule contraceptive agit principalement en :", "bloquant l'ovulation", "tuant les spermatozoïdes dans le vagin", "fermant les trompes définitivement", "détruisant les ovules déjà formés",
 "Ses hormones freinent FSH et LH : pas de pic de LH, donc pas d'ovulation."),
(2, "Le stérilet est placé :", "dans l'utérus", "dans le vagin juste avant le rapport", "dans les trompes par l'homme", "sous la peau du bras",
 "Le DIU est posé dans la cavité utérine par un professionnel de santé."),
(2, "La méthode Ogino se base sur :", "le calcul de la période fertile d'après la durée des cycles", "la prise d'une hormone chaque jour", "l'usage d'une barrière en caoutchouc", "une opération chirurgicale",
 "Elle repère la date probable de l'ovulation (14 jours avant les règles suivantes)."),
(2, "La ligature des trompes est une méthode :", "définitive", "naturelle", "temporaire de quelques jours", "qui protège contre le VIH",
 "Elle est chirurgicale et pratiquement irréversible."),
(3, "Pour une femme au cycle régulier de 28 jours, la période la plus fertile se situe :", "autour du 14e jour", "pendant les 3 premiers jours", "entre le 24e et le 28e jour", "le 1er jour du cycle",
 "L'ovulation a lieu vers J14 ; les spermatozoïdes survivent quelques jours, d'où une période fertile autour de J14."),
(3, "Dans la méthode des températures, la montée de température du matin indique que :", "l'ovulation vient d'avoir lieu", "les règles vont commencer le lendemain", "la femme est enceinte de trois mois", "le corps jaune n'existe pas",
 "La progestérone du corps jaune élève la température d'environ 0,3 à 0,5 °C après l'ovulation."),
(3, "Pourquoi les méthodes naturelles sont-elles peu fiables chez les adolescentes ?", "leurs cycles sont souvent irréguliers", "elles n'ont pas d'ovulation", "elles n'ont pas de glaire cervicale", "leur température ne varie jamais",
 "Un cycle irrégulier rend la date d'ovulation impossible à prévoir."),
(4, "Une femme a des cycles réguliers de 30 jours. Selon la méthode Ogino (ovulation ± 3 jours), la période à risque va de :", "J13 à J19", "J11 à J17", "J14 à J20", "J10 à J16",
 "Ovulation vers 30 – 14 = J16 ; 16 – 3 = 13 et 16 + 3 = 19."),
]),

dict(
nom="La biosynthèse des protéines",
fiche="""## Les protéines et l'information génétique
• Les protéines (hémoglobine, enzymes, kératine, anticorps…) sont des chaînes d'acides aminés reliés par des liaisons peptidiques. Il existe 20 acides aminés différents.
• L'ordre des acides aminés d'une protéine est dicté par l'ADN, situé dans le noyau.
• Gène : portion d'ADN qui porte l'information pour fabriquer une protéine. L'information génétique est la suite des bases de l'ADN (A, T, C, G).

## Les acteurs de la synthèse
• ADN (noyau) : porte le message, il ne sort pas du noyau.
• ARN messager (ARNm) : copie du gène, il porte le message vers le cytoplasme. Ses bases : A, U, C, G (U remplace T).
• Ribosomes (cytoplasme) : lisent l'ARNm et assemblent les acides aminés.
• ARN de transfert (ARNt) : apportent les acides aminés ; chacun porte un anticodon complémentaire d'un codon.
• Enzymes et énergie (ATP).

## Étape 1 : la transcription (dans le noyau)
• Un brin d'ADN sert de modèle pour fabriquer l'ARNm, par complémentarité des bases : A de l'ADN → U ; T → A ; C → G ; G → C.

## Étape 2 : la traduction (dans le cytoplasme)
• Le ribosome lit l'ARNm codon par codon (un codon = 3 bases) et l'ARNt correspondant apporte l'acide aminé.
• Initiation : départ au codon AUG (méthionine). Élongation : les acides aminés s'enchaînent. Terminaison : arrêt à un codon stop (UAA, UAG, UGA).
[[schema:sv1a-transcription-traduction|Transcription puis traduction]]

## Le code génétique
• Correspondance entre les codons de l'ARNm et les acides aminés. 4 bases groupées par 3 → 4 × 4 × 4 = 64 codons.
• Il est universel (le même chez presque tous les êtres vivants) et redondant (plusieurs codons pour un même acide aminé).

## Exemple résolu
Brin d'ADN transcrit : TAC CGA ATT → ARNm : AUG GCU UAA → méthionine – alanine – stop.

## Pièges à éviter
• Pas de T dans l'ARN : il est remplacé par U.
• La transcription se fait dans le noyau ; la traduction dans le cytoplasme.
• Un codon stop ne code aucun acide aminé.""",
questions=[
(1, "Les protéines sont formées par l'enchaînement :", "d'acides aminés", "de glucides", "de bases azotées", "de lipides",
 "Les acides aminés sont reliés par des liaisons peptidiques."),
(1, "Où se trouve l'ADN dans une cellule animale ?", "dans le noyau", "dans les ribosomes", "dans la membrane", "dans les vacuoles",
 "L'ADN des chromosomes est dans le noyau et n'en sort pas."),
(1, "La fabrication de l'ARNm à partir de l'ADN s'appelle :", "la transcription", "la traduction", "la mitose", "la réplication",
 "Transcription = copie d'un gène en ARNm dans le noyau.", "sv1a-transcription-traduction"),
(2, "La traduction de l'ARNm en protéine a lieu :", "dans le cytoplasme, au niveau des ribosomes", "dans le noyau", "dans le chromosome", "dans la mitochondrie seulement",
 "L'ARNm sort du noyau et se fixe aux ribosomes du cytoplasme."),
(2, "Dans l'ARN, la base thymine (T) est remplacée par :", "l'uracile (U)", "l'adénine (A)", "la guanine (G)", "la cytosine (C)",
 "L'ARN contient A, U, C et G."),
(2, "Un codon est formé de :", "3 bases de l'ARNm", "2 bases de l'ADN", "3 acides aminés", "1 seule base",
 "Chaque codon de 3 bases correspond à un acide aminé ou à un signal stop."),
(2, "Le codon qui marque le début de la traduction est :", "AUG", "UAA", "UGA", "GCU",
 "AUG code la méthionine et sert de codon initiateur."),
(3, "Le brin d'ADN transcrit est TAC GGT. L'ARNm obtenu est :", "AUG CCA", "ATG CCA", "UAC GGU", "AUC CCA",
 "Complémentarité : T→A, A→U, C→G, G→C, T→A : AUG CCA."),
(3, "Combien de codons différents le code génétique compte-t-il ?", "64", "20", "16", "61",
 "4 bases groupées par 3 : 4 × 4 × 4 = 64 codons."),
(3, "On dit que le code génétique est redondant car :", "plusieurs codons peuvent coder le même acide aminé", "chaque codon code plusieurs acides aminés", "il change d'une espèce à l'autre", "il ne contient que des codons stop",
 "Ex. : la leucine ou la sérine ont chacune 6 codons."),
(4, "Un ARNm contient la séquence AUG UUU GGC UAG. Combien d'acides aminés la protéine contient-elle ?", "3", "4", "12", "2",
 "AUG, UUU et GGC codent chacun un acide aminé ; UAG est un codon stop qui n'en code aucun."),
]),

dict(
nom="La transmission des caractères héréditaires",
fiche="""## Vocabulaire
• Caractère héréditaire : trait transmis des parents aux enfants (groupe sanguin, albinisme, drépanocytose…).
• Gène : portion d'ADN qui gouverne un caractère ; il occupe un emplacement précis (locus) sur un chromosome.
• Allèles : versions différentes d'un même gène (ex. A « peau pigmentée » et a « albinos »).
• Génotype : les deux allèles d'un individu (ex. Aa). Phénotype : caractère visible, noté entre crochets (ex. [A]).
• Homozygote : deux allèles identiques (AA ou aa). Hétérozygote : deux allèles différents (Aa).

## Dominance et codominance
• Allèle dominant (majuscule) : s'exprime même en un seul exemplaire. Allèle récessif (minuscule) : ne s'exprime que chez l'homozygote.
• Codominance : les deux allèles s'expriment. Ex. groupes sanguins : A et B codominants, O récessif ; un individu AB a le groupe AB.

## L'échiquier de croisement
• Chaque parent donne un seul allèle par gamète. On croise tous les gamètes possibles dans un tableau.
• Ex. drépanocytose : deux parents AS (porteurs sains) → 1/4 AA, 1/2 AS, 1/4 SS (malade). Chaque enfant a 1 risque sur 4 d'être drépanocytaire.
[[schema:sv1a-echiquier|Échiquier du croisement de deux hétérozygotes]]

## Lire un arbre généalogique
• Deux parents sains ont un enfant atteint → l'allèle de la maladie est récessif et les parents sont hétérozygotes.
• Gène autosomal : garçons et filles touchés de la même manière (albinisme, drépanocytose).
• Gène lié au chromosome X (récessif) : touche surtout les garçons (daltonisme, hémophilie). Un homme XY n'a qu'un X : un seul allèle suffit pour être atteint.
• Le père donne son X à ses filles et son Y à ses fils : c'est le spermatozoïde qui détermine le sexe.

## Exemple lié au sexe (drosophile)
• Femelle yeux rouges × mâle yeux blancs → F1 toute aux yeux rouges.
• Croisement inverse : femelle yeux blancs × mâle yeux rouges → femelles yeux rouges, mâles yeux blancs.
• Résultats différents selon le sens du croisement → gène porté par le chromosome X.

## Conseil génétique
• Le test de l'électrophorèse de l'hémoglobine avant le mariage permet de savoir si un couple risque d'avoir un enfant drépanocytaire.

## Pièges à éviter
• Un phénotype dominant peut cacher un génotype hétérozygote.
• 1/4 est une probabilité pour chaque enfant, pas un « 1 enfant sur 4 » garanti.""",
questions=[
(1, "Les différentes versions d'un même gène s'appellent :", "des allèles", "des chromosomes", "des codons", "des phénotypes",
 "Ex. : A (pigmenté) et a (albinos) sont deux allèles du même gène."),
(1, "Un individu qui possède deux allèles identiques d'un gène est :", "homozygote", "hétérozygote", "hybride", "haploïde",
 "AA ou aa : homozygote ; Aa : hétérozygote."),
(1, "Le phénotype désigne :", "le caractère visible d'un individu", "l'ensemble des allèles d'un individu", "la place d'un gène sur le chromosome", "le nombre de chromosomes",
 "Le génotype est la combinaison d'allèles ; le phénotype est ce qui s'exprime."),
(2, "Deux parents sains ont un enfant albinos. On en déduit que l'allèle de l'albinisme est :", "récessif", "dominant", "codominant", "porté par le chromosome Y",
 "L'allèle était masqué chez les deux parents hétérozygotes Aa."),
(2, "Un individu de groupe sanguin AB illustre :", "la codominance", "la récessivité de A", "la dominance de B sur A", "une anomalie chromosomique",
 "Les allèles A et B s'expriment tous les deux."),
(2, "Chez l'Homme, le sexe de l'enfant est déterminé par :", "le chromosome sexuel apporté par le spermatozoïde", "le chromosome apporté par l'ovule", "l'âge de la mère", "le nombre d'autosomes",
 "L'ovule porte toujours X ; le spermatozoïde porte X (fille) ou Y (garçon)."),
(3, "Deux parents Aa (A dominant) ont un enfant. La probabilité qu'il soit de phénotype [a] est :", "1/4", "1/2", "3/4", "0",
 "Échiquier : AA, Aa, Aa, aa → 1 case sur 4 est aa.", "sv1a-echiquier"),
(3, "Deux parents AS (porteurs sains de la drépanocytose) : quelle proportion d'enfants porteurs sains AS attend-on ?", "1/2", "1/4", "3/4", "0",
 "AS × AS → 1/4 AA, 1/2 AS, 1/4 SS."),
(3, "Une maladie récessive liée au chromosome X touche surtout :", "les garçons", "les filles", "garçons et filles de façon égale", "uniquement les personnes âgées",
 "Un garçon n'a qu'un X : un seul allèle muté suffit pour être atteint."),
(3, "Un père hémophile (allèle récessif sur X) et une mère non porteuse auront :", "toutes leurs filles porteuses saines", "tous leurs fils hémophiles", "des filles toutes hémophiles", "aucun enfant porteur de l'allèle",
 "Le père transmet son X muté à chaque fille (hétérozygote, saine) et son Y à chaque fils (sain)."),
(4, "Chez la drosophile, le croisement femelle yeux rouges × mâle yeux blancs donne une F1 homogène, mais le croisement inverse donne des femelles rouges et des mâles blancs. On conclut que le gène est :", "porté par le chromosome X", "porté par un autosome", "porté par le chromosome Y", "codominant",
 "Des résultats différents selon le sens du croisement indiquent un gène lié au sexe, porté par X."),
]),

dict(
nom="L'arc réflexe et le réflexe conditionnel",
fiche="""## Le réflexe inné
• Réflexe : réponse involontaire, rapide et automatique à une stimulation. Ex. retirer la main d'un objet brûlant, le genou qui se lève quand on frappe le tendon, saliver quand on a de la nourriture en bouche.
• Le réflexe inné (absolu) existe dès la naissance, chez tous les individus de l'espèce ; il est permanent et prévisible. Il protège l'organisme.
• Influx nerveux : message qui se propage le long des fibres nerveuses.

## L'arc réflexe
• Trajet de l'influx nerveux du récepteur jusqu'à l'effecteur. Il comprend 5 éléments :
  1. un récepteur (peau, langue…) qui capte la stimulation ;
  2. une fibre (neurone) sensitive qui conduit l'influx sensitif ;
  3. un centre nerveux (moelle épinière pour les réflexes médullaires) ;
  4. une fibre (neurone) motrice qui conduit l'influx moteur ;
  5. un effecteur (muscle, glande) qui répond.
• Si un seul élément est détruit, le réflexe disparaît.
[[schema:sv1a-arc-reflexe|Les cinq éléments de l'arc réflexe]]

## Le réflexe conditionnel (expérience de Pavlov)
• Un chien salive quand on lui donne de la viande (excitant absolu) : réflexe inné.
• On allume une lampe juste avant de donner la viande, et on répète plusieurs fois.
• Ensuite, la lumière seule fait saliver le chien : la lumière, d'abord excitant neutre, est devenue excitant conditionnel.
• Une nouvelle liaison (temporaire) s'est créée dans le cortex cérébral entre l'aire visuelle et l'aire gustative, qui commande le centre salivaire du bulbe rachidien.
[[schema:sv1a-pavlov|Le circuit du réflexe conditionnel]]

## Conditions d'établissement
• Le stimulus conditionnel doit précéder (ou accompagner) l'excitant absolu, jamais le suivre.
• Répétitions nombreuses, sujet calme et non distrait, stimulus d'intensité modérée et constante.
• Le cortex cérébral est indispensable.
• Le réflexe s'éteint s'il n'est pas entretenu (si la lumière n'est plus suivie de viande).

## Comparaison
• Inné : héréditaire, permanent, identique chez tous, centre moelle épinière ou bulbe.
• Conditionnel : acquis par apprentissage, temporaire, individuel, fait intervenir le cortex.
• Rôle chez l'Homme : automatismes (conduire, écrire, nager), éducation, bonnes habitudes ; dressage chez l'animal.

## Pièges à éviter
• L'effecteur est le muscle ou la glande qui répond, pas l'organe des sens.
• Un réflexe conditionnel n'est pas héréditaire : chacun doit l'apprendre.""",
questions=[
(1, "Le trajet de l'influx nerveux du récepteur jusqu'à l'effecteur s'appelle :", "l'arc réflexe", "la synapse", "le cortex", "le neurone moteur",
 "L'arc réflexe relie récepteur, fibre sensitive, centre nerveux, fibre motrice et effecteur.", "sv1a-arc-reflexe"),
(1, "Retirer brusquement la main d'une marmite brûlante est :", "un réflexe inné", "un réflexe conditionnel", "un acte volontaire réfléchi", "un automatisme appris par dressage",
 "Réponse involontaire et rapide, présente chez tous dès la naissance."),
(1, "Dans un réflexe, l'organe qui répond (muscle ou glande) est :", "l'effecteur", "le récepteur", "le centre nerveux", "la fibre sensitive",
 "Ex. : le muscle qui se contracte, la glande salivaire qui sécrète."),
(2, "Le centre nerveux des réflexes innés médullaires est :", "la moelle épinière", "le cortex cérébral", "le muscle", "la peau",
 "Les réflexes médullaires ne passent pas par le cortex."),
(2, "La fibre qui conduit l'influx vers le centre nerveux est :", "la fibre sensitive", "la fibre motrice", "le tendon", "le muscle",
 "La fibre sensitive va du récepteur au centre ; la fibre motrice va du centre à l'effecteur."),
(2, "Dans l'expérience de Pavlov, la viande qui fait saliver le chien est :", "l'excitant absolu", "l'excitant conditionnel", "l'excitant neutre", "l'effecteur",
 "Elle déclenche naturellement la salivation, sans apprentissage."),
(2, "Si on coupe la fibre motrice d'un arc réflexe :", "le réflexe disparaît", "le réflexe devient plus rapide", "seul le récepteur cesse de fonctionner", "le réflexe devient conditionnel",
 "L'influx moteur n'atteint plus l'effecteur."),
(3, "Après de nombreuses répétitions lumière puis viande, la lumière seule fait saliver le chien. La lumière est devenue :", "un excitant conditionnel", "un excitant absolu", "un effecteur", "une fibre motrice",
 "D'abord neutre, elle déclenche la réponse grâce à l'apprentissage.", "sv1a-pavlov"),
(3, "Pour établir un réflexe conditionnel, le stimulus conditionnel doit :", "précéder ou accompagner l'excitant absolu", "suivre toujours l'excitant absolu", "être très violent", "être donné une seule fois",
 "S'il vient après l'excitant absolu, aucune association ne se forme."),
(3, "Quelle caractéristique distingue le réflexe conditionnel du réflexe inné ?", "il est acquis et disparaît s'il n'est pas entretenu", "il est héréditaire et permanent", "il ne fait intervenir aucun centre nerveux", "il est identique chez tous les individus",
 "Le réflexe conditionnel est appris, individuel et temporaire."),
(4, "Un élève conduit un vélo sans penser à chaque geste après des semaines d'entraînement. Cela montre que :", "les réflexes conditionnels créent des automatismes", "les réflexes innés s'apprennent", "le cortex n'intervient pas dans l'apprentissage", "les automatismes sont héréditaires",
 "La répétition crée et renforce des liaisons nerveuses nouvelles."),
]),

dict(
nom="Les drogues et les troubles du comportement",
fiche="""## Définitions
• Drogue : substance qui agit sur le système nerveux et modifie les sensations, l'humeur, la perception et le comportement.
• Toxicomanie (pharmacodépendance) : consommation régulière d'une drogue qui entraîne une dépendance.
• Dépendance psychique : envie irrésistible de reprendre le produit. Dépendance physique : malaise du corps en cas d'arrêt (état de manque).
• Accoutumance (tolérance) : il faut augmenter la dose pour obtenir le même effet.
• L'alcool et le tabac sont aussi des drogues, même s'ils sont légaux pour les adultes.

## Pourquoi certains jeunes consomment
• Causes psychologiques : timidité, stress, besoin de s'affirmer, mal-être.
• Causes sociales : curiosité, pression du groupe d'amis, manque de dialogue en famille, méconnaissance des dangers, fuite des problèmes.

## Comment les drogues agissent
• Les neurones communiquent au niveau des synapses grâce à des substances chimiques : les neuromédiateurs (dopamine, noradrénaline…).
• Drogues stimulantes : augmentent l'activité nerveuse (plus de neuromédiateurs libérés ou moins recapturés). Ex. cocaïne, crack, amphétamines, nicotine, caféine (stimulant mineur).
• Drogues dépressives (inhibitrices) : ralentissent l'activité nerveuse. Ex. héroïne, morphine, alcool, somnifères (benzodiazépines).
• Drogues perturbatrices (hallucinogènes) : déforment la perception. Ex. cannabis, LSD.
• Elles agissent sur le cerveau, notamment le « circuit du plaisir » (système limbique), le cortex et le cervelet (équilibre).

## Conséquences
• Sur la santé : troubles de la mémoire et de l'attention, hallucinations, maladies du foie, du cœur, des poumons ; overdose parfois mortelle ; VIH et hépatites par seringues partagées.
• Sur le comportement : agressivité ou repli, accidents de la route, échec scolaire, vols, rupture avec la famille, délinquance.

## Soigner et prévenir
• Le toxicomane est un malade qui doit être aidé : sevrage médical, traitement de substitution, soutien psychologique, réinsertion dans des centres spécialisés.
• Prévention : informer, savoir dire non à la pression du groupe, pratiquer le sport et des loisirs sains, dialoguer avec les parents, enseignants et agents de santé.
• L'État lutte contre le trafic : la production, la vente et l'usage de drogues illicites sont punis par la loi.

## Pièges à éviter
• « Drogue douce » ne veut pas dire sans danger : le cannabis perturbe la mémoire et peut déclencher des troubles mentaux.
• L'alcool est une drogue dépressive, pas stimulante, même s'il semble désinhiber au début.""",
questions=[
(1, "Une substance qui agit sur le système nerveux et modifie le comportement est :", "une drogue", "une vitamine", "un antibiotique", "un sel minéral",
 "Les drogues modifient les sensations, l'humeur et le comportement."),
(1, "L'envie irrésistible de reprendre une drogue s'appelle :", "la dépendance psychique", "l'accoutumance", "le sevrage", "la vaccination",
 "La dépendance physique, elle, se manifeste par des malaises du corps à l'arrêt."),
(1, "Parmi ces produits, lequel est une drogue légale pour les adultes ?", "le tabac", "l'héroïne", "la cocaïne", "le crack",
 "Le tabac (nicotine) et l'alcool sont légaux pour les adultes, mais restent des drogues."),
(2, "La cocaïne est classée parmi les drogues :", "stimulantes", "dépressives", "hallucinogènes", "sans effet nerveux",
 "Elle augmente l'activité du système nerveux (excitation, hyperactivité)."),
(2, "L'héroïne et la morphine sont des drogues :", "dépressives", "stimulantes", "hallucinogènes", "sans risque de dépendance",
 "Elles ralentissent l'activité nerveuse et entraînent une forte dépendance physique."),
(2, "Les drogues agissent sur les neurones principalement au niveau :", "des synapses", "des os", "des globules rouges", "des muscles du squelette",
 "Elles modifient la libération ou la recapture des neuromédiateurs."),
(2, "Le fait de devoir augmenter la dose pour obtenir le même effet s'appelle :", "l'accoutumance", "le sevrage", "la réinsertion", "la prévention",
 "On parle aussi de tolérance au produit."),
(3, "Une drogue stimulante peut agir en :", "empêchant la recapture d'un neuromédiateur comme la dopamine", "bloquant toute libération de neuromédiateur", "détruisant la moelle épinière", "remplaçant les globules blancs",
 "Le neuromédiateur reste plus longtemps dans la synapse : l'activité nerveuse augmente."),
(3, "Le cannabis et le LSD sont surtout des drogues :", "perturbatrices (hallucinogènes)", "stimulantes mineures", "dépressives pures", "sans effet sur le cerveau",
 "Ils déforment la perception et peuvent provoquer des hallucinations."),
(3, "Un camarade te propose une drogue « pour essayer ». La meilleure attitude est :", "refuser et en parler à un adulte de confiance", "accepter une seule fois", "accepter si le groupe insiste", "la garder pour plus tard",
 "Savoir dire non à la pression du groupe est la base de la prévention."),
(4, "L'alcool donne parfois une impression d'euphorie au début, mais il est classé parmi les drogues dépressives car :", "il ralentit l'activité du système nerveux", "il accélère le cœur durablement", "il provoque toujours des hallucinations", "il augmente les réflexes",
 "La désinhibition vient du ralentissement du contrôle cérébral ; les réflexes diminuent, d'où les accidents."),
]),

dict(
nom="Révision de l'année",
fiche="""## Reproduction et vie familiale
• Méiose : 1 cellule 2n → 4 cellules n. Gamète humain : 23 chromosomes. Spermatogenèse : 4 spermatozoïdes par spermatocyte I ; ovogenèse : 1 ovule par ovocyte I.
• Anomalies : trisomie 21 (47 chromosomes), Turner (45, X0), Klinefelter (47, XXY) ; causes : non-disjonction pendant la méiose.
• Cycle de 28 jours : règles (J1), phase folliculaire, ovulation (vers J14, pic de LH), phase lutéale (corps jaune, progestérone), dentelle utérine vers J21.
• Commande : hypothalamus (GnRH) → hypophyse (FSH, LH) → ovaire (œstradiol, progestérone) ; rétrocontrôles négatif et positif.
• Ovulation ≈ 14 jours avant les règles suivantes.

## Contraception
• Naturelles (calendrier, températures, glaire, retrait) : peu sûres.
• Barrières : préservatif (protège aussi des IST), diaphragme ; stérilet dans l'utérus.
• Hormonales : pilule (bloque l'ovulation), injection, implant. Définitives : ligature des trompes, vasectomie.

## Hérédité
• ADN → (transcription, noyau) → ARNm → (traduction, ribosomes du cytoplasme) → protéine. Codon = 3 bases ; AUG = départ ; UAA, UAG, UGA = stop ; 64 codons.
• Allèles dominant (majuscule) / récessif (minuscule) ; codominance (groupe AB).
• Aa × Aa → 3/4 [A] et 1/4 [a]. Gène lié à X récessif : touche surtout les garçons.

## Communication nerveuse et comportement
• Arc réflexe : récepteur → fibre sensitive → centre nerveux → fibre motrice → effecteur.
• Réflexe conditionnel (Pavlov) : excitant neutre associé à un excitant absolu → devient conditionnel ; nécessite le cortex ; s'éteint sans entretien.
• Drogues : stimulantes (cocaïne, amphétamines, nicotine), dépressives (héroïne, alcool), perturbatrices (cannabis, LSD) ; elles agissent sur les synapses ; dépendance et accoutumance.

## Méthode pour les exercices
• Lis les données, repère les mots clés (sain, atteint, dominant, sexe…).
• Fais un schéma ou un échiquier, puis rédige une phrase de conclusion claire.""",
questions=[
(1, "Un spermatozoïde humain normal contient :", "23 chromosomes", "46 chromosomes", "44 chromosomes", "92 chromosomes",
 "Les gamètes sont haploïdes (n = 23)."),
(1, "L'hormone produite par le corps jaune est surtout :", "la progestérone", "la FSH", "la GnRH", "la LH",
 "Le corps jaune se forme après l'ovulation et sécrète la progestérone."),
(1, "Le récepteur, le centre nerveux et l'effecteur font partie :", "de l'arc réflexe", "du code génétique", "du cycle utérin", "de la méiose",
 "Avec les fibres sensitive et motrice, ils forment l'arc réflexe."),
(2, "La seule méthode contraceptive citée qui protège aussi contre le VIH est :", "le préservatif", "la pilule", "le stérilet", "la ligature des trompes",
 "Barrière physique contre les sécrétions et les microbes."),
(2, "La traduction de l'ARNm en protéine se déroule :", "sur les ribosomes du cytoplasme", "dans le noyau", "dans l'ovaire", "dans la synapse",
 "La transcription a lieu dans le noyau, la traduction dans le cytoplasme."),
(2, "Le cannabis est une drogue :", "perturbatrice", "stimulante mineure comme la caféine", "sans aucun effet sur la mémoire", "sans danger car c'est une « drogue douce »",
 "Il modifie la perception et perturbe la mémoire et l'attention."),
(2, "Le syndrome de Klinefelter correspond à la formule :", "47, XXY", "45, X0", "47, XX + 21", "46, XX",
 "Garçon porteur d'un chromosome X supplémentaire, stérile."),
(3, "Une femme a un cycle régulier de 26 jours. Son ovulation a lieu vers :", "le 12e jour", "le 14e jour", "le 13e jour", "le 16e jour",
 "26 – 14 = 12 : l'ovulation a lieu environ 14 jours avant les règles suivantes."),
(3, "Le brin d'ADN transcrit TTA donne le codon d'ARNm :", "AAU", "AAT", "UUA", "TTA",
 "T→A, T→A, A→U : AAU."),
(3, "Deux parents de groupe sanguin AO et BO peuvent-ils avoir un enfant de groupe O ?", "oui, avec une probabilité de 1/4", "non, c'est impossible", "oui, avec une probabilité de 1/2", "oui, tous les enfants seront O",
 "Chaque parent donne O avec une probabilité 1/2 : 1/2 × 1/2 = 1/4 pour un enfant OO."),
(3, "Un réflexe conditionnel qui n'est plus entretenu :", "finit par s'éteindre", "devient héréditaire", "se transforme en réflexe inné", "devient plus fort",
 "Sans répétition de l'association, la liaison nerveuse nouvelle disparaît."),
(4, "Un garçon daltonien (allèle récessif lié à X) a des parents à la vision normale. L'allèle lui vient :", "de sa mère, porteuse saine", "de son père", "de ses deux parents à parts égales", "du chromosome Y",
 "Le garçon reçoit son X de sa mère ; elle est hétérozygote, donc vision normale mais porteuse."),
]),
]
