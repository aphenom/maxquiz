NIVEAU, MATIERE = "2nde C", "Physique-Chimie"
NIVEAUX = ["2nde A", "2nde C"]

CHAPITRES = [
dict(
nom="Le mouvement d'un point matériel",
niveaux=["2nde C"],
fiche="""## Relativité du mouvement
Un objet est en mouvement ou au repos PAR RAPPORT À un autre objet choisi comme référence : le référentiel.
• Référentiel terrestre : le sol, une route, un bâtiment (mouvements sur Terre).
• Un passager assis dans un car Abidjan–Bouaké est immobile par rapport au car, mais en mouvement par rapport à la route.
Pour repérer un point mobile, on associe au référentiel un repère d'espace (origine O, axes) et un repère de temps (origine des dates, unité : la seconde).

## Trajectoire
C'est l'ensemble des positions successives occupées par le point au cours du temps.
• Rectiligne (droite), circulaire (cercle), curviligne (courbe quelconque).
• Une chronophotographie montre les positions M0, M1, M2… notées à intervalles de temps égaux τ.
[[schema:pc2c-chronophotographie|Deux enregistrements : écarts constants (en haut), écarts croissants (en bas)]]

## Vitesse
• Vitesse moyenne : vm = d / Δt (d en m, Δt en s, vm en m/s). 1 m/s = 3,6 km/h.
• Vitesse instantanée en Mi : vi ≈ Mi−1Mi+1 / 2τ.
• Vecteur vitesse en Mi : origine Mi ; direction tangente à la trajectoire ; sens du mouvement ; valeur vi.
[[schema:pc2c-vecteur-vitesse|Construction du vecteur vitesse en M2]]

## Mouvements particuliers
• Rectiligne uniforme : vecteur vitesse constant (même direction, même sens, même valeur). Équation horaire : x = v·t + x0.
• Circulaire uniforme : valeur de la vitesse constante, mais direction variable. v = R·ω (ω vitesse angulaire en rad/s).
  Période T = 2π / ω (en s) ; fréquence f = 1 / T (en Hz).
• Accéléré : la vitesse augmente ; retardé (ralenti) : la vitesse diminue.

## Exemple résolu
Sur un enregistrement, τ = 40 ms et M1M3 = 4 cm. v2 = 0,04 / (2 × 0,040) = 0,5 m/s.

## Pièges à éviter
• Toujours préciser le référentiel avant de dire « immobile » ou « en mouvement ».
• Convertir en unités SI : cm → m, ms → s, km/h → m/s (diviser par 3,6).
• Dans vi = Mi−1Mi+1 / 2τ, la durée est 2τ, pas τ.""",
questions=[
(1, "Pour dire qu'un objet est en mouvement, il faut d'abord préciser :", "le référentiel choisi", "la masse de l'objet", "la couleur de la trajectoire", "la forme de l'objet",
 "Le mouvement est relatif : il se décrit par rapport à un référentiel."),
(1, "Un passager est assis dans un car qui roule d'Abidjan vers Bouaké. Il est :", "immobile par rapport au car", "immobile par rapport à la route", "en mouvement par rapport au car", "immobile par rapport aux arbres du bord de route",
 "Sa position ne change pas par rapport au car, mais elle change par rapport au sol."),
(1, "72 km/h correspondent à :", "20 m/s", "7,2 m/s", "200 m/s", "259,2 m/s",
 "On divise par 3,6 : 72 / 3,6 = 20 m/s."),
(2, "Un car parcourt les 240 km entre Abidjan et Yamoussoukro en 3 h. Sa vitesse moyenne est :", "80 km/h", "720 km/h", "60 km/h", "24 km/h",
 "vm = d / Δt = 240 / 3 = 80 km/h."),
(2, "Sur l'enregistrement 1, les positions sont alignées et également espacées. Le mouvement est :", "rectiligne uniforme", "rectiligne accéléré", "circulaire uniforme", "rectiligne retardé",
 "Trajectoire droite et distances égales parcourues pendant des durées égales.", "pc2c-chronophotographie"),
(2, "Sur l'enregistrement 2, les écarts entre positions successives augmentent. Le mouvement est :", "rectiligne accéléré", "rectiligne uniforme", "rectiligne retardé", "circulaire uniforme",
 "Des distances de plus en plus grandes pendant la même durée τ : la vitesse augmente.", "pc2c-chronophotographie"),
(2, "En un point de la trajectoire, le vecteur vitesse est :", "tangent à la trajectoire", "perpendiculaire à la trajectoire", "toujours vertical", "dirigé vers l'origine du repère",
 "Il a la direction de la tangente et le sens du mouvement."),
(3, "τ = 40 ms et M1M3 = 4 cm (distance réelle). La vitesse instantanée en M2 vaut :", "0,5 m/s", "1 m/s", "0,05 m/s", "0,25 m/s",
 "v2 = M1M3 / 2τ = 0,04 m / 0,08 s = 0,5 m/s."),
(3, "Un mobile a pour équation horaire x = 3t + 2 (x en m, t en s). Sa position à t = 4 s est :", "14 m", "12 m", "20 m", "9 m",
 "x = 3 × 4 + 2 = 14 m."),
(3, "Un point de la périphérie d'une roue de rayon 0,3 m tourne à ω = 10 rad/s. Sa vitesse est :", "3 m/s", "33 m/s", "0,03 m/s", "30 m/s",
 "v = R·ω = 0,3 × 10 = 3 m/s."),
(2, "Un mouvement circulaire uniforme a une période T = 0,5 s. Sa fréquence est :", "2 Hz", "0,5 Hz", "5 Hz", "3,14 Hz",
 "f = 1 / T = 1 / 0,5 = 2 Hz."),
(4, "A part de x = 0 à 20 m/s ; au même instant B part de x = 1000 m vers A à 30 m/s (mouvements uniformes). Ils se croisent :", "à t = 20 s, à 400 m du départ de A", "à t = 20 s, à 600 m du départ de A", "à t = 50 s, à 1000 m du départ de A", "à t = 100 s, à 2000 m du départ de A",
 "xA = 20t et xB = 1000 − 30t ; 20t = 1000 − 30t donne t = 20 s, puis x = 20 × 20 = 400 m."),
]),
dict(
nom="Généralités sur les forces",
niveaux=["2nde C"],
fiche="""## Actions mécaniques et leurs effets
Un objet exerce une action mécanique sur un autre s'il peut :
• effet dynamique : le mettre en mouvement ou modifier son mouvement (vitesse, trajectoire) ;
• effet statique : le déformer ou le maintenir en équilibre.
Actions de contact (localisées en un point ou réparties sur une surface) et actions à distance (attraction terrestre, aimant, électrisation).

## La force
Une action mécanique est modélisée par une force, représentée par un vecteur. Ses 4 caractéristiques :
• point d'application ; • droite d'action (direction) ; • sens ; • intensité, en newton (N), mesurée au dynamomètre.
On la dessine avec une échelle, par exemple 1 cm ↔ 10 N.
[[schema:pc2c-vecteur-force|Les quatre caractéristiques d'une force]]

## Forces usuelles
• Poids P : action à distance de la Terre. Point d'application : centre de gravité G ; verticale ; vers le bas ; P = m·g (g ≈ 10 N/kg sur Terre).
• Tension d'un fil : le long du fil, dirigée du solide vers le point d'attache.
• Réaction d'un support : perpendiculaire au support s'il n'y a pas de frottement.
• Tension d'un ressort : T = k·|Δl| (k raideur en N/m, Δl = l − l0 en m).

## Système, forces intérieures et extérieures
Après avoir choisi le système, une force exercée par un objet extérieur au système est extérieure ; une force entre deux parties du système est intérieure.

## Principe des actions réciproques
Si A exerce sur B la force F(A/B), alors B exerce sur A la force F(B/A) : même droite d'action, même intensité, sens opposés. F(A/B) = −F(B/A).

## Exemple résolu
Un sac de riz de 25 kg : P = 25 × 10 = 250 N. Avec l'échelle 1 cm ↔ 50 N, on trace une flèche verticale de 5 cm vers le bas à partir de G.

## Pièges à éviter
• Ne pas confondre masse (kg, invariable) et poids (N, dépend de g).
• Convertir les grammes en kilogrammes et les cm en m avant de calculer.""",
questions=[
(1, "L'unité d'intensité d'une force est :", "le newton (N)", "le kilogramme (kg)", "le joule (J)", "le watt (W)",
 "L'intensité d'une force s'exprime en newtons."),
(1, "On mesure l'intensité d'une force avec :", "un dynamomètre", "une balance Roberval", "un ampèremètre", "un chronomètre",
 "Le dynamomètre est un ressort gradué en newtons."),
(1, "Parmi ces actions, laquelle est une action à distance ?", "l'attraction de la Terre sur une mangue", "la tension d'un fil", "la réaction d'une table", "la poussée d'une main sur une porte",
 "Le poids s'exerce sans contact."),
(1, "Lequel de ces effets est un effet dynamique ?", "mettre en mouvement un ballon", "écraser une éponge", "maintenir un tableau accroché au mur", "allonger un ressort immobile",
 "Un effet dynamique modifie ou crée un mouvement ; les trois autres sont des effets statiques."),
(2, "Quel est le poids d'un sac de riz de 25 kg (g = 10 N/kg) ?", "250 N", "25 N", "2,5 N", "2 500 N",
 "P = m·g = 25 × 10 = 250 N."),
(2, "Le poids d'un objet est appliqué :", "au centre de gravité, vertical, vers le bas", "au point de contact avec le sol, vers le haut", "au centre de gravité, horizontal", "au point le plus haut, vers le bas",
 "Le poids est vertical, dirigé vers le bas, appliqué en G."),
(2, "Un ressort de raideur k = 50 N/m est allongé de 4 cm. La tension vaut :", "2 N", "200 N", "12,5 N", "0,08 N",
 "T = k·Δl = 50 × 0,04 = 2 N."),
(2, "Avec l'échelle 1 cm ↔ 10 N, une force de 35 N est représentée par une flèche de :", "3,5 cm", "35 cm", "0,35 cm", "7 cm",
 "35 / 10 = 3,5 cm."),
(3, "Un livre est posé sur une table. La force du livre sur la table et celle de la table sur le livre ont :", "la même droite d'action, la même intensité et des sens opposés", "le même sens et la même intensité", "des intensités différentes", "des droites d'action perpendiculaires",
 "Principe des actions réciproques : F(A/B) = −F(B/A)."),
(3, "En l'absence de frottement, la réaction d'un support sur un solide est :", "perpendiculaire au support", "parallèle au support", "toujours verticale", "dirigée vers le support",
 "Sans frottement, la réaction est normale (perpendiculaire) à la surface de contact."),
(3, "Pour le système {voiture + remorque}, la force exercée par la voiture sur la remorque est :", "une force intérieure", "une force extérieure", "une action à distance", "le poids de la remorque",
 "La voiture et la remorque font toutes deux partie du système."),
(4, "Un objet de 6 kg est transporté sur la Lune (g = 1,6 N/kg). Sur la Lune :", "sa masse vaut 6 kg et son poids 9,6 N", "sa masse vaut 1 kg et son poids 9,6 N", "sa masse vaut 6 kg et son poids 60 N", "sa masse vaut 9,6 kg et son poids 9,6 N",
 "La masse ne change pas ; P = 6 × 1,6 = 9,6 N."),
]),
dict(
nom="Équilibre d'un solide soumis à deux forces",
niveaux=["2nde C"],
fiche="""## Condition d'équilibre
Un solide soumis à deux forces F1 et F2 est en équilibre (au repos dans un référentiel terrestre) si :
• la somme vectorielle est nulle : F1 + F2 = 0 (vecteur nul) ;
• les deux forces ont la même droite d'action.
Autrement dit : même droite d'action, même intensité, sens contraires.
[[schema:pc2c-equilibre-deux-forces|Solide suspendu : la tension T compense le poids P]]

## Méthode de résolution
1. Préciser le système étudié et le référentiel.
2. Faire le bilan des forces extérieures (poids, tension, réaction…).
3. Écrire la condition d'équilibre, puis en déduire l'intensité et la direction de la force inconnue.
4. Représenter les forces à l'échelle.

## Applications
• Solide suspendu à un fil : T = P = m·g ; le fil est vertical (principe du fil à plomb).
• Solide posé sur un support horizontal : R = P ; la réaction est verticale, vers le haut.
• Solide posé et immobile sur un plan incliné (avec frottement) : la réaction est verticale, opposée au poids, donc NON perpendiculaire au plan.
• Ressort vertical portant une masse : k·Δl = m·g. On en déduit k = m·g / Δl ou Δl = m·g / k.

## Exemple résolu
Un ressort de longueur à vide l0 = 12 cm et de raideur k = 40 N/m s'allonge jusqu'à l = 17 cm quand on suspend une masse m.
Δl = 0,05 m ; T = k·Δl = 40 × 0,05 = 2 N = P ; m = P / g = 2 / 10 = 0,2 kg = 200 g.

## Étalonnage d'un ressort
On suspend des masses connues et on mesure Δl : la courbe T = f(Δl) est une droite passant par l'origine, de pente k.

## Pièges à éviter
• Δl est l'allongement (l − l0), pas la longueur totale l.
• L'égalité T = P concerne les intensités ; les vecteurs, eux, sont opposés.""",
questions=[
(1, "Un solide soumis à deux forces est en équilibre si ces forces ont :", "même droite d'action, même intensité et des sens contraires", "même sens et même intensité", "des droites d'action perpendiculaires", "des intensités différentes",
 "Condition d'équilibre : F1 + F2 = 0 et même droite d'action."),
(1, "À l'équilibre, la somme vectorielle des deux forces est :", "le vecteur nul", "égale au poids", "dirigée vers le haut", "égale au double de chaque force",
 "F1 + F2 = 0."),
(1, "Un fil à plomb immobile indique :", "la verticale du lieu", "l'horizontale", "la direction du Nord", "la pente du sol",
 "Le fil est tendu selon la droite d'action du poids, qui est verticale."),
(2, "Un solide de masse 500 g est suspendu à un fil (g = 10 N/kg). La tension du fil vaut :", "5 N", "500 N", "50 N", "0,5 N",
 "T = P = 0,5 × 10 = 5 N."),
(2, "Sur le schéma, le solide suspendu au fil est en équilibre. Que peut-on dire de T et P ?", "T et P ont la même intensité et des sens opposés", "T est plus grande que P", "T et P ont le même sens", "T est nulle",
 "Deux forces seulement : elles se compensent.", "pc2c-equilibre-deux-forces"),
(2, "Une masse de 100 g est suspendue à un ressort de raideur 20 N/m (g = 10 N/kg). L'allongement vaut :", "5 cm", "2 cm", "0,5 cm", "20 cm",
 "Δl = m·g / k = 1 / 20 = 0,05 m = 5 cm."),
(2, "Un ressort s'allonge de 8 cm sous une masse de 200 g (g = 10 N/kg). Sa raideur est :", "25 N/m", "16 N/m", "0,25 N/m", "2,5 N/m",
 "k = m·g / Δl = 2 / 0,08 = 25 N/m."),
(3, "Un dynamomètre auquel est suspendu un objet immobile indique 3 N (g = 10 N/kg). La masse de l'objet est :", "300 g", "30 g", "3 kg", "30 kg",
 "m = P / g = 3 / 10 = 0,3 kg = 300 g."),
(3, "Un livre est posé, immobile, sur une table horizontale. La réaction de la table est :", "verticale, vers le haut, de même intensité que le poids", "horizontale", "verticale, vers le bas", "plus grande que le poids",
 "R et P se compensent : même droite, même intensité, sens contraires."),
(3, "Une brique reste immobile sur un plan incliné rugueux. Elle n'est soumise qu'à P et R. La réaction R est :", "verticale, vers le haut", "perpendiculaire au plan incliné", "parallèle au plan incliné", "horizontale",
 "R doit compenser P : elle est verticale ; elle n'est donc pas normale au plan (il y a frottement)."),
(4, "Un ressort (l0 = 12 cm, k = 40 N/m) mesure 17 cm quand on y suspend une masse m (g = 10 N/kg). m vaut :", "200 g", "680 g", "20 g", "480 g",
 "Δl = 0,05 m ; m = k·Δl / g = 40 × 0,05 / 10 = 0,2 kg."),
]),
dict(
nom="Équilibre d'un solide soumis à trois forces non parallèles",
niveaux=["2nde C"],
fiche="""## Conditions d'équilibre
Un solide soumis à trois forces non parallèles F1, F2, F3 est en équilibre si :
• la somme vectorielle est nulle : F1 + F2 + F3 = 0 ;
• les trois droites d'action sont dans un même plan et concourantes (elles se coupent en un même point).
[[schema:pc2c-equilibre-trois-forces|Boule sur un plan incliné sans frottement, retenue par un fil]]

## Méthode graphique : le triangle des forces
On trace les trois vecteurs bout à bout, à l'échelle : à l'équilibre, ils forment un triangle fermé.
On mesure alors sur la figure les côtés inconnus et on les convertit grâce à l'échelle.

## Méthode analytique : la projection
On choisit deux axes perpendiculaires (souvent l'un parallèle au plan incliné) et on projette :
somme des projections sur x = 0 et somme des projections sur y = 0.

## Réaction avec ou sans frottement
• Sans frottement : R est perpendiculaire au support.
• Avec frottement : R est inclinée ; elle a une composante normale RN et une composante tangentielle f (force de frottement), opposée au glissement possible.

## Exemple résolu
Boule de masse 2 kg sur un plan incliné de 30° sans frottement, retenue par un fil parallèle au plan (g = 10 N/kg) ; P = 20 N.
• Sur l'axe parallèle au plan : T − P·sin 30° = 0 → T = 20 × 0,5 = 10 N.
• Sur l'axe perpendiculaire : R − P·cos 30° = 0 → R = 20 × 0,866 ≈ 17,3 N.

## Valeurs utiles
sin 30° = 0,5 ; cos 30° ≈ 0,866 ; sin 45° = cos 45° ≈ 0,707 ; cos 60° = 0,5.

## Pièges à éviter
• Vérifier que les trois droites d'action se coupent : sinon, pas d'équilibre.
• Bien repérer l'angle : sur un plan incliné d'angle α, l'angle entre P et la normale au plan vaut aussi α.""",
questions=[
(1, "À l'équilibre sous trois forces non parallèles, les droites d'action sont :", "coplanaires et concourantes", "parallèles entre elles", "perpendiculaires deux à deux", "confondues",
 "C'est l'une des deux conditions d'équilibre."),
(1, "À l'équilibre, la somme F1 + F2 + F3 est :", "le vecteur nul", "égale à F1", "égale au poids", "dirigée vers le haut",
 "La somme vectorielle des forces est nulle."),
(2, "À l'équilibre, les trois vecteurs forces placés bout à bout forment :", "un triangle fermé", "une ligne droite", "un triangle ouvert", "un carré",
 "C'est la traduction graphique de F1 + F2 + F3 = 0."),
(2, "Sur le schéma, la boule repose sur un plan sans frottement. La réaction R est :", "perpendiculaire au plan incliné", "verticale", "parallèle au plan incliné", "horizontale",
 "Sans frottement, la réaction est normale au support.", "pc2c-equilibre-trois-forces"),
(3, "Boule de 2 kg sur un plan incliné de 30° sans frottement, fil parallèle au plan (g = 10 N/kg). La tension vaut :", "10 N", "20 N", "17,3 N", "40 N",
 "T = P·sin α = 20 × 0,5 = 10 N.", "pc2c-equilibre-trois-forces"),
(3, "Même boule (2 kg, plan à 30°, sans frottement, g = 10 N/kg). La réaction du plan vaut environ :", "17,3 N", "10 N", "20 N", "11,5 N",
 "R = P·cos α = 20 × 0,866 ≈ 17,3 N."),
(3, "Un solide est immobile sur un plan incliné rugueux. La réaction du plan :", "est inclinée par rapport à la normale au plan", "est perpendiculaire au plan", "est toujours nulle", "est parallèle au support",
 "Elle a une composante normale et une composante tangentielle (le frottement)."),
(2, "Dans un triangle des forces, deux forces perpendiculaires mesurent 3 cm et 4 cm (échelle 1 cm ↔ 10 N). La troisième force vaut :", "50 N", "70 N", "10 N", "5 N",
 "Hypoténuse : √(3² + 4²) = 5 cm, soit 50 N."),
(3, "Un objet de poids 40 N est suspendu par deux fils symétriques faisant chacun 60° avec la verticale. Chaque tension vaut :", "40 N", "20 N", "23,1 N", "80 N",
 "2·T·cos 60° = 40, donc T = 40 / (2 × 0,5) = 40 N."),
(4, "Un bloc de poids 30 N est maintenu sur un plan incliné à 45° sans frottement par une force F horizontale. F vaut :", "30 N", "21,2 N", "42,4 N", "15 N",
 "Projection sur le plan : F·cos 45° = P·sin 45°, donc F = P·tan 45° = 30 N."),
(4, "Une lampe de poids 20 N est tenue par un fil horizontal et un fil incliné de 45° sur la verticale. La tension du fil incliné vaut :", "28,3 N", "20 N", "14,1 N", "40 N",
 "Verticale : T·cos 45° = 20, donc T = 20 / 0,707 ≈ 28,3 N."),
]),
dict(
nom="Équilibre d'un solide mobile autour d'un axe fixe",
niveaux=["2nde C"],
fiche="""## Effet de rotation d'une force
Une force peut faire tourner un solide mobile autour d'un axe fixe Δ (porte, robinet, clé, levier).
• Une force dont la droite d'action est parallèle à l'axe, ou rencontre l'axe, n'a aucun effet de rotation.
• L'effet de rotation est d'autant plus grand que la force est intense et que sa droite d'action est loin de l'axe.

## Moment d'une force
M(F) = ± F × d, en newton-mètre (N·m).
d est le bras de levier : la distance de l'axe à la droite d'action (et non la distance au point d'application).
Signe : on choisit un sens positif de rotation ; M > 0 si la force tend à tourner dans ce sens, M < 0 sinon.
[[schema:pc2c-moment-force|Le bras de levier d est la distance OH, perpendiculaire à la droite d'action]]
Si la force fait un angle θ avec la tige et s'applique à la distance OA de l'axe : d = OA × sin θ.

## Théorème des moments
Un solide mobile autour d'un axe fixe est en équilibre si :
• la somme algébrique des moments des forces par rapport à l'axe est nulle : Σ M(F) = 0 ;
• la somme vectorielle des forces est nulle (la réaction de l'axe en tient compte).

## Couple de forces
Deux forces de même intensité F, de droites d'action parallèles, de sens opposés, distantes de d : moment du couple C = F × d (volant, tournevis).

## Exemple résolu
Balançoire à bascule : un enfant de poids 300 N est assis à 2 m de l'axe. Où placer un enfant de 400 N pour l'équilibre ?
300 × 2 = 400 × d → d = 600 / 400 = 1,5 m de l'autre côté.

## Pièges à éviter
• Le bras de levier se mesure perpendiculairement à la droite d'action.
• Convertir les cm en m pour obtenir des N·m.
• Ne pas oublier les signes des moments.""",
questions=[
(1, "Le moment d'une force s'exprime en :", "newton-mètre (N·m)", "newton par mètre (N/m)", "joule par seconde (J/s)", "kilogramme-mètre (kg·m)",
 "M = F × d : newtons × mètres."),
(1, "Le moment d'une force par rapport à un axe est nul quand :", "sa droite d'action passe par l'axe", "la force est très grande", "la force est horizontale", "la force s'applique loin de l'axe",
 "Le bras de levier est alors nul."),
(1, "À l'équilibre d'un solide mobile autour d'un axe fixe, la somme algébrique des moments par rapport à l'axe est :", "nulle", "positive", "égale au poids", "égale au moment le plus grand",
 "C'est le théorème des moments."),
(2, "Une force de 20 N a un bras de levier de 0,3 m. Son moment a pour valeur absolue :", "6 N·m", "66,7 N·m", "0,015 N·m", "20,3 N·m",
 "|M| = F × d = 20 × 0,3 = 6 N·m."),
(2, "Pour ouvrir une porte avec le moins d'effort, on pousse :", "loin des gonds, perpendiculairement à la porte", "près des gonds", "parallèlement à la porte", "vers les gonds",
 "Le bras de levier est alors maximal."),
(2, "Une force parallèle à l'axe de rotation :", "n'a aucun effet de rotation", "a un effet de rotation maximal", "a un moment toujours positif", "fait toujours tourner le solide",
 "Une force parallèle à l'axe ne peut pas faire tourner le solide autour de cet axe."),
(2, "Un couple est formé de deux forces de 15 N dont les droites d'action sont distantes de 0,2 m. Son moment vaut :", "3 N·m", "75 N·m", "30 N·m", "1,5 N·m",
 "C = F × d = 15 × 0,2 = 3 N·m."),
(3, "Une tige est mobile autour de O. Un poids de 60 N agit à 0,4 m d'un côté ; quelle force verticale F, à 1,2 m de l'autre côté, assure l'équilibre ?", "20 N", "180 N", "60 N", "28,8 N",
 "60 × 0,4 = F × 1,2, donc F = 24 / 1,2 = 20 N."),
(3, "Un enfant de 300 N est à 2 m de l'axe d'une balançoire à bascule. Un enfant de 400 N doit s'asseoir de l'autre côté à :", "1,5 m", "2,7 m", "2 m", "0,75 m",
 "300 × 2 = 400 × d, donc d = 1,5 m."),
(3, "On tourne un robinet avec un couple de deux forces de 5 N dont les droites d'action sont distantes de 4 cm. Le moment du couple vaut :", "0,2 N·m", "20 N·m", "0,4 N·m", "1,25 N·m",
 "C = F × d = 5 × 0,04 = 0,2 N·m."),
(4, "Une force de 10 N s'applique à 0,5 m de l'axe et fait un angle de 60° avec la tige. Son moment a pour valeur absolue :", "4,33 N·m", "2,5 N·m", "5 N·m", "20 N·m",
 "d = 0,5 × sin 60° ≈ 0,433 m, donc |M| = 10 × 0,433 ≈ 4,33 N·m.", "pc2c-moment-force"),
]),
dict(
nom="Le courant électrique",
niveaux=["2nde C"],
fiche="""## Nature du courant électrique
• Dans un métal : déplacement d'ensemble des électrons libres, de la borne − vers la borne + du générateur, à l'extérieur de celui-ci.
• Dans une solution (électrolyte) : déplacement des ions ; les cations dans le sens du courant, les anions en sens inverse.
• Sens conventionnel du courant : de la borne + vers la borne − à l'extérieur du générateur (inverse du sens des électrons).

## Quantité d'électricité
• Q = I × t (Q en coulombs C, I en ampères A, t en secondes s).
• Q = n × e, avec e = 1,6 × 10⁻¹⁹ C (charge élémentaire) et n le nombre d'électrons.
• Unité pratique : l'ampère-heure, 1 Ah = 3 600 C (capacité d'une batterie).

## Intensité du courant
• Mesurée avec un ampèremètre branché EN SÉRIE ; le courant entre par la borne A (ou mA) et sort par la borne COM.
• Lecture sur un appareil à aiguille : I = calibre × (nombre de divisions lues) / (nombre total de divisions).
• Commencer par le plus grand calibre, puis descendre.

## Lois des intensités
• Circuit série : l'intensité est la même en tout point (loi d'unicité).
• Loi des nœuds : la somme des intensités qui arrivent à un nœud est égale à la somme de celles qui en repartent.
[[schema:pc2c-loi-noeuds|Loi des nœuds]]
[[schema:pc2c-circuit-mesures|Montage avec ampèremètre en série et voltmètre en dérivation]]

## Exemple résolu
Une batterie de 60 Ah débite 2 A : elle peut fonctionner t = 60 / 2 = 30 h. Q = 60 × 3 600 = 216 000 C.

## Pièges à éviter
• Convertir mA → A et minutes → secondes.
• Ne jamais brancher un ampèremètre en dérivation : il court-circuiterait le dipôle.
• Électrons et courant conventionnel circulent en sens contraires.""",
questions=[
(1, "À l'extérieur du générateur, le sens conventionnel du courant va :", "de la borne + vers la borne −", "de la borne − vers la borne +", "dans les deux sens à la fois", "du dipôle vers le générateur seulement",
 "Par convention, le courant sort par la borne +."),
(1, "Dans un fil de cuivre, le courant électrique est dû au déplacement :", "des électrons libres", "des ions positifs", "des protons", "des atomes de cuivre",
 "Dans les métaux, ce sont les électrons libres qui se déplacent."),
(1, "Pour mesurer l'intensité du courant, l'ampèremètre se branche :", "en série", "en dérivation", "aux bornes du générateur seul", "sans être traversé par le courant",
 "Le courant à mesurer doit traverser l'ampèremètre."),
(2, "Un courant de 0,5 A circule pendant 2 minutes. La quantité d'électricité transportée est :", "60 C", "1 C", "0,25 C", "240 C",
 "Q = I × t = 0,5 × 120 = 60 C."),
(2, "Combien d'électrons transportent une charge de 1,6 C (e = 1,6 × 10⁻¹⁹ C) ?", "10¹⁹", "10⁻¹⁹", "1,6 × 10¹⁹", "2,56 × 10⁻¹⁹",
 "n = Q / e = 1,6 / (1,6 × 10⁻¹⁹) = 10¹⁹."),
(2, "Au nœud N, I = 2 A et I1 = 0,5 A. L'intensité I2 vaut :", "1,5 A", "2,5 A", "1 A", "0,5 A",
 "Loi des nœuds : I = I1 + I2, donc I2 = 2 − 0,5 = 1,5 A.", "pc2c-loi-noeuds"),
(2, "Dans une solution conductrice, le courant est dû au déplacement :", "des ions", "des électrons libres seulement", "des molécules d'eau", "des protons seuls",
 "Les cations se déplacent dans le sens du courant, les anions en sens inverse."),
(3, "Calibre 1 A, l'aiguille s'arrête sur la division 60 d'une échelle de 100 divisions. L'intensité vaut :", "0,6 A", "60 A", "6 A", "0,06 A",
 "I = 1 × 60 / 100 = 0,6 A."),
(3, "Une batterie a une capacité de 50 Ah. Cela correspond à une quantité d'électricité de :", "180 000 C", "3 000 C", "50 C", "72 C",
 "Q = 50 × 3 600 = 180 000 C."),
(3, "Une lampe et un résistor sont en série. Avant la lampe, I = 0,3 A. Après le résistor, l'intensité vaut :", "0,3 A", "0,15 A", "0,6 A", "0 A",
 "En série, l'intensité est la même en tout point."),
(4, "Une batterie de 60 Ah débite un courant constant de 2 A. Elle peut fonctionner pendant :", "30 h", "120 h", "60 h", "3 h",
 "t = Q / I = 60 Ah / 2 A = 30 h."),
(4, "Dans le circuit extérieur d'une pile, les électrons se déplacent :", "de la borne − vers la borne +", "de la borne + vers la borne −", "dans le même sens que le courant conventionnel", "uniquement à l'intérieur de la pile",
 "Les électrons circulent en sens inverse du sens conventionnel."),
]),
dict(
nom="La tension électrique",
niveaux=["2nde C"],
fiche="""## Tension et potentiel
• La tension entre A et B est une différence de potentiel : UAB = VA − VB, en volts (V).
• UBA = −UAB. On la représente par une flèche dont la pointe est en A.
• La masse d'un circuit sert de référence des potentiels (V = 0).

## Mesure
• Voltmètre branché EN DÉRIVATION aux bornes du dipôle.
• Pour lire UAB : borne V reliée à A, borne COM reliée à B. Un multimètre affiche V(borne V) − V(borne COM), avec son signe.

## Lois des tensions
• Additivité (relation de Chasles) : UAC = UAB + UBC.
• Loi des mailles : en parcourant une maille, la somme algébrique des tensions est nulle.
• Circuit série : la tension du générateur est égale à la somme des tensions aux bornes des récepteurs.
• Dipôles en dérivation : ils ont la même tension à leurs bornes.

## Oscilloscope
• Tension continue : U = sensibilité verticale (V/div) × déviation (div).
• Tension alternative périodique : période T = vitesse de balayage (ms/div) × nombre de divisions d'une période ; f = 1 / T.
• Tension sinusoïdale : Ueff = Umax / √2 (le voltmètre en mode AC indique Ueff).
[[schema:tension-alternative|Tension alternative : valeur maximale et période]]

## Exemple résolu
Générateur de 12 V en série avec deux résistors ; on mesure U1 = 5 V. Loi des mailles : U2 = 12 − 5 = 7 V.
Secteur : Ueff = 220 V, donc Umax = 220 × √2 ≈ 311 V.

## Pièges à éviter
• Ne pas confondre UAB et UBA (signe opposé).
• Le voltmètre ne se met jamais en série dans le circuit.""",
questions=[
(1, "L'unité de la tension électrique est :", "le volt (V)", "l'ampère (A)", "l'ohm (Ω)", "le coulomb (C)",
 "La tension s'exprime en volts."),
(1, "Pour mesurer une tension, le voltmètre se branche :", "en dérivation aux bornes du dipôle", "en série avec le dipôle", "à la place du générateur", "entre deux points d'un même fil",
 "Le voltmètre se place en parallèle sur le dipôle."),
(1, "Si UAB = 6 V, alors UBA vaut :", "−6 V", "6 V", "0 V", "12 V",
 "UBA = −UAB."),
(2, "Les potentiels valent VA = 9 V et VB = 3 V. La tension UAB vaut :", "6 V", "12 V", "−6 V", "3 V",
 "UAB = VA − VB = 9 − 3 = 6 V."),
(2, "On mesure UAB = 4 V et UBC = 8 V. La tension UAC vaut :", "12 V", "4 V", "−4 V", "32 V",
 "Additivité : UAC = UAB + UBC = 12 V."),
(2, "Un générateur de 12 V alimente deux résistors en série. La tension aux bornes du premier est 5 V. Celle du second est :", "7 V", "17 V", "5 V", "12 V",
 "Loi des mailles : 12 = 5 + U2, donc U2 = 7 V."),
(2, "Deux lampes en dérivation sont branchées sur une pile de 4,5 V. La tension aux bornes de chaque lampe est :", "4,5 V", "2,25 V", "9 V", "0 V",
 "Des dipôles en dérivation ont la même tension à leurs bornes."),
(3, "Sensibilité verticale 2 V/div : le spot est dévié de 3 divisions vers le haut. La tension continue vaut :", "6 V", "1,5 V", "5 V", "0,67 V",
 "U = 2 × 3 = 6 V."),
(3, "Une période occupe 4 divisions avec un balayage de 5 ms/div. La fréquence vaut :", "50 Hz", "20 Hz", "0,05 Hz", "200 Hz",
 "T = 4 × 5 = 20 ms = 0,02 s ; f = 1 / 0,02 = 50 Hz."),
(3, "Une tension sinusoïdale a une valeur maximale de 311 V. Sa valeur efficace est d'environ :", "220 V", "440 V", "311 V", "155 V",
 "Ueff = Umax / √2 = 311 / 1,414 ≈ 220 V."),
(4, "Borne V du multimètre en B, borne COM en A ; l'écran affiche −3,2 V. On en déduit :", "UAB = 3,2 V", "UAB = −3,2 V", "UBA = 3,2 V", "VA = −3,2 V",
 "L'appareil affiche UBA = −3,2 V, donc UAB = +3,2 V."),
]),
dict(
nom="Les dipôles passifs",
niveaux=["2nde C"],
fiche="""## Caractéristique d'un dipôle
C'est la courbe U = f(I) (ou I = f(U)) obtenue en faisant varier l'intensité et en mesurant la tension.
• Dipôle passif : sa caractéristique passe par l'origine (U = 0 quand I = 0) ; il ne fournit pas de courant seul.
• Dipôle symétrique : il se comporte de la même façon quel que soit le sens de branchement (résistor).
• Dipôle linéaire : caractéristique droite.

## Le résistor : loi d'Ohm
U = R × I (U en V, I en A, R en ohms Ω). La caractéristique est une droite passant par l'origine, de pente R.
Conductance : G = 1 / R, en siemens (S).
[[schema:loi-ohm|Caractéristique d'un résistor : une droite passant par l'origine]]

## Associations de résistors
• En série : Req = R1 + R2 + …
• En dérivation : 1 / Req = 1 / R1 + 1 / R2 + … (pour deux : Req = R1·R2 / (R1 + R2)).
• n résistors identiques R en dérivation : Req = R / n.
• Diviseur de tension (R1 et R2 en série sous U) : U2 = U × R2 / (R1 + R2).

## Autres dipôles passifs (non linéaires)
• Diode à jonction : laisse passer le courant dans le sens passant au-delà de sa tension de seuil (≈ 0,6 V) ; bloquée dans l'autre sens.
• Lampe à incandescence : caractéristique courbée.

## Exemple résolu
R1 = 10 Ω en série avec l'association R2 = R3 = 20 Ω en dérivation, sous 12 V.
R2 // R3 = 10 Ω ; Req = 10 + 10 = 20 Ω ; I = 12 / 20 = 0,6 A.

## Pièges à éviter
• En dérivation, Req est plus petite que la plus petite des résistances.
• Convertir mA → A et kΩ → Ω avant d'appliquer U = R·I.""",
questions=[
(1, "La loi d'Ohm pour un résistor s'écrit :", "U = R × I", "U = R / I", "I = R × U", "R = U × I",
 "La tension est proportionnelle à l'intensité, de coefficient R."),
(1, "La caractéristique d'un dipôle passif :", "passe par l'origine", "ne passe jamais par l'origine", "est toujours horizontale", "coupe l'axe des tensions à une valeur non nulle",
 "Sans courant, la tension aux bornes d'un dipôle passif est nulle."),
(2, "Un résistor de 100 Ω est parcouru par un courant de 50 mA. La tension à ses bornes vaut :", "5 V", "5 000 V", "2 V", "0,5 V",
 "U = R × I = 100 × 0,05 = 5 V."),
(2, "La caractéristique d'un résistor est une droite passant par l'origine et par le point (I = 0,1 A ; U = 2 V). Sa résistance vaut :", "20 Ω", "0,05 Ω", "2 Ω", "200 Ω",
 "R = U / I = 2 / 0,1 = 20 Ω."),
(2, "Deux résistors de 47 Ω et 33 Ω sont associés en série. La résistance équivalente est :", "80 Ω", "14 Ω", "19,4 Ω", "1 551 Ω",
 "En série, les résistances s'ajoutent."),
(2, "Une diode à jonction branchée dans le sens passant conduit le courant :", "au-delà de sa tension de seuil", "dès que la tension est négative", "dans les deux sens", "jamais",
 "Elle conduit dans le sens passant si U dépasse la tension de seuil."),
(3, "Deux résistors de 30 Ω et 60 Ω sont associés en dérivation. La résistance équivalente est :", "20 Ω", "90 Ω", "45 Ω", "30 Ω",
 "Req = 30 × 60 / (30 + 60) = 1 800 / 90 = 20 Ω."),
(3, "Un résistor de 50 Ω a pour conductance :", "0,02 S", "50 S", "0,5 S", "2 S",
 "G = 1 / R = 1 / 50 = 0,02 S."),
(3, "Trois résistors identiques de 90 Ω sont montés en dérivation. La résistance équivalente vaut :", "30 Ω", "270 Ω", "90 Ω", "45 Ω",
 "Req = R / n = 90 / 3 = 30 Ω."),
(3, "Un résistor soumis à 12 V est traversé par 0,4 A. Sa résistance vaut :", "30 Ω", "4,8 Ω", "0,033 Ω", "12,4 Ω",
 "R = U / I = 12 / 0,4 = 30 Ω."),
(4, "R1 = 10 Ω est en série avec deux résistors de 20 Ω montés en dérivation ; l'ensemble est sous 12 V. L'intensité principale vaut :", "0,6 A", "0,24 A", "1,2 A", "0,4 A",
 "20 // 20 = 10 Ω ; Req = 20 Ω ; I = 12 / 20 = 0,6 A."),
(4, "R1 = 1 kΩ et R2 = 2 kΩ sont en série sous 9 V. La tension aux bornes de R2 vaut :", "6 V", "3 V", "4,5 V", "18 V",
 "Diviseur de tension : U2 = 9 × 2 / (1 + 2) = 6 V."),
]),
dict(
nom="Les dipôles actifs",
niveaux=["2nde C"],
fiche="""## Dipôle actif
Un dipôle actif présente une tension à ses bornes même lorsqu'il ne débite pas (I = 0) : pile, batterie, dynamo, photopile.
Sa caractéristique ne passe donc pas par l'origine.

## Le générateur linéaire
• Caractéristique : U = E − r·I (convention générateur : le courant sort par la borne +).
• E : force électromotrice (f.é.m.) en V, égale à la tension à vide (I = 0).
• r : résistance interne en Ω (r·I est la chute de tension interne).
• Intensité de court-circuit : Icc = E / r (U = 0).
[[schema:pc2c-caracteristique-generateur|Caractéristiques d'un générateur et d'un résistor ; P est le point de fonctionnement]]

## Point de fonctionnement
Quand un générateur alimente un résistor R, le point de fonctionnement est l'intersection des deux caractéristiques.
Par le calcul (loi de Pouillet) : E − r·I = R·I, donc I = E / (R + r).

## Associations de générateurs
• En série (borne + de l'un reliée à la borne − du suivant) : Eeq = E1 + E2 + … et req = r1 + r2 + …
• En opposition : les f.é.m. se retranchent.

## Récepteur actif (électrolyseur, moteur)
U = E' + r'·I (E' force contre-électromotrice).

## Exemple résolu
Pile E = 4,5 V, r = 1,5 Ω, I = 1 A : U = 4,5 − 1,5 × 1 = 3 V ; Icc = 4,5 / 1,5 = 3 A.

## Pièges à éviter
• Sur la caractéristique, E se lit à I = 0 et r est la valeur absolue de la pente.
• Ne pas oublier r dans la loi de Pouillet.""",
questions=[
(1, "La force électromotrice E d'un générateur est égale à :", "la tension à ses bornes quand il ne débite pas (I = 0)", "la tension en court-circuit", "l'intensité maximale", "sa résistance interne",
 "À vide, U = E − r × 0 = E."),
(1, "Un dipôle actif se reconnaît à ce que sa caractéristique :", "ne passe pas par l'origine", "passe toujours par l'origine", "est toujours horizontale", "est une courbe fermée",
 "Il existe une tension non nulle à ses bornes quand I = 0."),
(2, "Une pile (E = 4,5 V ; r = 1,5 Ω) débite 1 A. La tension à ses bornes vaut :", "3 V", "6 V", "4,5 V", "1,5 V",
 "U = E − r·I = 4,5 − 1,5 = 3 V."),
(2, "Un générateur (E = 9 V ; r = 2 Ω) est mis en court-circuit. L'intensité de court-circuit vaut :", "4,5 A", "18 A", "11 A", "0,22 A",
 "Icc = E / r = 9 / 2 = 4,5 A."),
(2, "On associe en série trois piles identiques (1,5 V ; 0,5 Ω). Le générateur équivalent a pour caractéristiques :", "E = 4,5 V et r = 1,5 Ω", "E = 1,5 V et r = 1,5 Ω", "E = 4,5 V et r = 0,5 Ω", "E = 4,5 V et r = 0,17 Ω",
 "En série, les f.é.m. et les résistances internes s'ajoutent."),
(3, "Un générateur (E = 12 V ; r = 1 Ω) alimente un résistor de 5 Ω. L'intensité du courant vaut :", "2 A", "2,4 A", "12 A", "0,5 A",
 "Loi de Pouillet : I = E / (R + r) = 12 / 6 = 2 A."),
(3, "D'après la caractéristique orange du générateur, E et r valent :", "E = 6 V et r = 1 Ω", "E = 6 V et r = 6 Ω", "E = 4 V et r = 2 Ω", "E = 6 V et r = 0,5 Ω",
 "À I = 0, U = 6 V ; U s'annule pour I = 6 A, donc r = 6 / 6 = 1 Ω.", "pc2c-caracteristique-generateur"),
(3, "Sur ce graphique, le point de fonctionnement P correspond à :", "I = 2 A et U = 4 V", "I = 4 A et U = 2 V", "I = 6 A et U = 0 V", "I = 0 A et U = 6 V",
 "C'est l'intersection des caractéristiques : 6 − I = 2I, d'où I = 2 A et U = 4 V.", "pc2c-caracteristique-generateur"),
(3, "Un électrolyseur (E' = 2 V ; r' = 3 Ω) est traversé par 0,5 A. La tension à ses bornes vaut :", "3,5 V", "0,5 V", "2 V", "5 V",
 "U = E' + r'·I = 2 + 3 × 0,5 = 3,5 V."),
(4, "Un générateur (E = 12 V ; r = 2 Ω) alimente deux résistors de 4 Ω et 6 Ω en série. L'intensité vaut :", "1 A", "1,2 A", "6 A", "0,5 A",
 "Req = 4 + 6 = 10 Ω ; I = E / (Req + r) = 12 / 12 = 1 A."),
(4, "Un générateur (E = 12 V ; r = 1 Ω) débite 2 A. La chute de tension interne r·I vaut :", "2 V", "10 V", "12 V", "0,5 V",
 "r·I = 1 × 2 = 2 V ; la tension aux bornes est alors U = 12 − 2 = 10 V."),
]),
dict(
nom="Révision de physique",
niveaux=["2nde C"],
fiche="""## Mouvement
• Le mouvement est relatif au référentiel. Trajectoire : rectiligne, circulaire, curviligne.
• vm = d / Δt ; vi ≈ Mi−1Mi+1 / 2τ ; 1 m/s = 3,6 km/h.
• Vecteur vitesse : tangent à la trajectoire, dans le sens du mouvement.
• Rectiligne uniforme : x = v·t + x0. Circulaire uniforme : v = R·ω ; T = 2π / ω ; f = 1 / T.

## Forces
• 4 caractéristiques : point d'application, droite d'action, sens, intensité (N, dynamomètre).
• P = m·g (g ≈ 10 N/kg) ; tension d'un ressort T = k·Δl ; réaction normale sans frottement.
• Actions réciproques : F(A/B) = −F(B/A).

## Équilibres
• Deux forces : F1 + F2 = 0, même droite d'action.
• Trois forces non parallèles : somme vectorielle nulle, droites coplanaires et concourantes (triangle des forces fermé).
• Solide mobile autour d'un axe : Σ M = 0 avec M = ± F × d (d = bras de levier, en m ; M en N·m). Couple : C = F × d.

## Courant et tension
• Courant conventionnel de + vers − à l'extérieur du générateur ; électrons en sens inverse.
• Q = I·t ; Q = n·e ; 1 Ah = 3 600 C. Ampèremètre en série.
• Loi des nœuds ; unicité de l'intensité en série.
• UAB = VA − VB ; additivité ; loi des mailles ; même tension en dérivation. Voltmètre en dérivation.
• Oscilloscope : U = sensibilité × divisions ; T = balayage × divisions ; Ueff = Umax / √2.

## Dipôles
• Résistor : U = R·I ; série : Req = R1 + R2 ; dérivation : 1 / Req = 1 / R1 + 1 / R2.
• Générateur : U = E − r·I ; Icc = E / r ; récepteur : U = E' + r'·I.
• Loi de Pouillet : I = E / (R + r).

## Méthode générale
1. Lire l'énoncé et identifier le système ou le circuit.
2. Convertir toutes les grandeurs en unités SI.
3. Écrire la loi adaptée, puis calculer et vérifier l'ordre de grandeur et l'unité.""",
questions=[
(1, "54 km/h correspondent à :", "15 m/s", "5,4 m/s", "194,4 m/s", "150 m/s",
 "54 / 3,6 = 15 m/s."),
(1, "L'intensité du courant se mesure avec un appareil branché :", "en série", "en dérivation", "aux bornes du générateur uniquement", "en court-circuit",
 "C'est l'ampèremètre, branché en série."),
(2, "Un objet de 750 g a un poids de (g = 10 N/kg) :", "7,5 N", "750 N", "75 N", "0,75 N",
 "P = 0,75 × 10 = 7,5 N."),
(2, "Un cycliste parcourt 600 m en 2 minutes. Sa vitesse moyenne est :", "5 m/s", "300 m/s", "1,2 m/s", "50 m/s",
 "vm = 600 / 120 = 5 m/s."),
(2, "Deux résistors de 40 Ω sont associés en dérivation. La résistance équivalente vaut :", "20 Ω", "80 Ω", "40 Ω", "1 600 Ω",
 "Deux résistances identiques en dérivation : R / 2 = 20 Ω."),
(2, "Un solide en équilibre sous trois forces non parallèles : les droites d'action sont :", "concourantes", "parallèles", "confondues", "perpendiculaires deux à deux",
 "Elles sont coplanaires et se coupent en un même point."),
(3, "Une force de 25 N a un bras de levier de 40 cm. Son moment a pour valeur absolue :", "10 N·m", "1 000 N·m", "62,5 N·m", "0,625 N·m",
 "|M| = 25 × 0,40 = 10 N·m."),
(3, "Un ressort de raideur 30 N/m s'allonge de 10 cm. La tension vaut :", "3 N", "300 N", "0,33 N", "40 N",
 "T = k·Δl = 30 × 0,10 = 3 N."),
(3, "Un courant de 0,2 A circule pendant 5 minutes. La quantité d'électricité vaut :", "60 C", "1 C", "25 C", "1 500 C",
 "Q = I·t = 0,2 × 300 = 60 C."),
(3, "Un générateur (E = 6 V ; r = 0,5 Ω) débite 2 A. La tension à ses bornes vaut :", "5 V", "7 V", "6 V", "1 V",
 "U = 6 − 0,5 × 2 = 5 V."),
(4, "Un générateur (E = 9 V ; r = 1 Ω) alimente deux résistors de 4 Ω en série. La tension aux bornes de chaque résistor vaut :", "4 V", "4,5 V", "9 V", "1 V",
 "I = 9 / (8 + 1) = 1 A ; U = 4 × 1 = 4 V pour chacun."),
(4, "Un enfant de 250 N est assis à 1,6 m de l'axe d'une bascule. Quel poids faut-il placer à 2 m de l'autre côté pour l'équilibre ?", "200 N", "312,5 N", "250 N", "160 N",
 "250 × 1,6 = P × 2, donc P = 400 / 2 = 200 N."),
]),
]
