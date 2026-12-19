NIVEAU, MATIERE = "1ère C", "Physique-Chimie"
NIVEAUX = ["1ère C", "1ère D"]

CHAPITRES = [
dict(
nom="Travail et puissance d'une force",
fiche="""## Travail d'une force constante
• Une force est constante si sa direction, son sens et sa valeur ne changent pas pendant le déplacement.
• Le travail de la force F constante lors d'un déplacement rectiligne de A à B : W(F) = F × AB × cos α, où α est l'angle entre F et le déplacement AB.
• Unité : le joule (J). 1 kWh = 3,6·10⁶ J.
[[schema:p1c-travail-force|Travail d'une force constante lors d'un déplacement rectiligne]]
• 0 ≤ α < 90° : travail moteur (W > 0) ; α = 90° : travail nul ; 90° < α ≤ 180° : travail résistant (W < 0).
• Une force de frottement f constante, opposée au déplacement sur une longueur L : W = − f × L.

## Travail du poids
• Avec un axe vertical Oz orienté vers le haut : W(P) = m g (zA − zB).
• Il ne dépend pas du chemin suivi, seulement de la différence d'altitude : W > 0 à la descente, W < 0 à la montée.
• Sur un plan incliné d'angle α : h = AB × sin α.
[[schema:p1c-plan-incline|Solide sur un plan incliné]]

## Travail de la tension d'un ressort
• Tension d'un ressort de raideur k allongé de x : T = k × x (k en N/m).
• Travail de la tension quand l'allongement passe de xA à xB : W(T) = ½ k (xA² − xB²). L'opérateur qui tend le ressort fournit l'opposé.

## Travail d'une force dans un mouvement de rotation
• Un couple de moment M constant qui fait tourner un solide d'un angle Δθ (en radians) : W = M × Δθ. Un tour = 2π rad.

## Puissance
• Puissance moyenne : P = W / Δt, en watts (W). 1 ch ≈ 736 W.
• Puissance instantanée en translation : P = F × v × cos α ; si F et v sont colinéaires et de même sens : P = F × v.
• En rotation : P = M × ω, avec ω en rad/s (ω = 2π N si N est en tours par seconde).

## Exemple résolu
• Une force de 20 N fait un angle de 60° avec un déplacement de 5 m : W = 20 × 5 × cos 60° = 50 J.
• Fait en 10 s : P = 50 / 10 = 5 W.

## Pièges à éviter
• Convertir les km/h en m/s (diviser par 3,6), les cm en m et les tours en radians.
• Le travail du poids ne dépend pas de la longueur du trajet.
• Ne pas confondre travail (J) et puissance (W = J/s).""",
questions=[
(1, "Quelle est l'unité du travail d'une force ?", "le joule (J)", "le watt (W)", "le newton (N)", "le newton par mètre (N/m)",
 "Le travail est une énergie : il s'exprime en joules."),
(1, "Le travail d'une force perpendiculaire au déplacement est :", "nul", "maximal", "moteur", "résistant",
 "cos 90° = 0, donc W = F × AB × cos 90° = 0."),
(2, "D'après ce schéma, une force de 20 N fait un angle α = 60° avec le déplacement AB = 5 m. Son travail vaut :", "50 J", "100 J", "86,6 J", "25 J",
 "W = 20 × 5 × cos 60° = 20 × 5 × 0,5 = 50 J.", "p1c-travail-force"),
(2, "Un objet de 2 kg descend d'une hauteur de 3 m (g = 10 N/kg). Le travail de son poids est :", "+ 60 J", "− 60 J", "+ 6 J", "+ 20 J",
 "W(P) = m g (zA − zB) = 2 × 10 × 3 = + 60 J : travail moteur à la descente."),
(2, "Le travail du poids d'un corps entre deux points A et B dépend :", "uniquement de la différence d'altitude entre A et B", "du chemin suivi entre A et B", "de la longueur du trajet", "de la vitesse du corps",
 "W(P) = m g (zA − zB) : seules les altitudes de départ et d'arrivée comptent."),
(2, "Une force de frottement constante de 3 N s'oppose au déplacement d'un solide sur 4 m. Son travail est :", "− 12 J", "+ 12 J", "− 0,75 J", "0 J",
 "La force est opposée au déplacement (α = 180°) : W = − f × L = − 3 × 4 = − 12 J."),
(3, "Un ressort de raideur 100 N/m passe d'un allongement nul à un allongement de 10 cm. Le travail de sa tension sur l'objet accroché est :", "− 0,5 J", "+ 0,5 J", "− 5 J", "− 1 J",
 "W(T) = ½ k (xA² − xB²) = ½ × 100 × (0 − 0,1²) = − 0,5 J."),
(2, "Une force effectue un travail de 1 200 J en 1 minute. Sa puissance moyenne est :", "20 W", "1 200 W", "72 000 W", "2 W",
 "P = W / Δt = 1 200 / 60 = 20 W (1 min = 60 s)."),
(3, "Un véhicule roule à 72 km/h sous l'action d'une force motrice de 500 N colinéaire à la vitesse. La puissance de cette force est :", "10 kW", "36 kW", "1 kW", "25 W",
 "v = 72 / 3,6 = 20 m/s ; P = F × v = 500 × 20 = 10 000 W = 10 kW."),
(3, "Un couple de moment constant 4 N·m fait tourner un solide de 10 tours. Son travail vaut environ :", "251 J", "40 J", "25,1 J", "2 513 J",
 "Δθ = 10 × 2π = 20π rad ; W = M × Δθ = 4 × 20π = 80π ≈ 251 J."),
(3, "Un moteur exerce un couple de moment 20 N·m à la vitesse de 3 000 tr/min. Sa puissance mécanique vaut environ :", "6,28 kW", "60 kW", "1 kW", "628 W",
 "ω = 3 000 × 2π / 60 = 100π rad/s ; P = M × ω = 20 × 100π ≈ 6 283 W."),
(4, "D'après ce schéma, un solide de 500 g monte de A à B sur un plan incliné d'angle α = 30°, avec AB = 2 m (g = 10 N/kg). Le travail de son poids est :", "− 5 J", "+ 5 J", "− 8,66 J", "− 10 J",
 "h = AB × sin 30° = 1 m ; W(P) = − m g h = − 0,5 × 10 × 1 = − 5 J (montée).", "p1c-plan-incline"),
]),
dict(
nom="Énergie cinétique",
fiche="""## Énergie cinétique d'un solide en translation
• Tous les points du solide ont la même vitesse v : Ec = ½ m v².
• Ec en joules (J), m en kg, v en m/s. L'énergie cinétique est toujours positive ou nulle.
• Si la vitesse double, Ec est multipliée par 4.

## Solide en rotation autour d'un axe fixe Δ
• Chaque point tourne à la même vitesse angulaire ω (rad/s) ; un point à la distance r de l'axe a la vitesse v = r ω.
• Ec = ½ JΔ ω², où JΔ est le moment d'inertie du solide par rapport à l'axe.
• JΔ = Σ mi ri² ; unité : kg·m². Plus la masse est loin de l'axe, plus J est grand.

## Moments d'inertie usuels (axe passant par le centre d'inertie G)
• Anneau ou cylindre creux de rayon R (axe de révolution) : J = m R².
• Disque ou cylindre plein (axe de révolution) : J = ½ m R².
• Tige fine de longueur L (axe perpendiculaire en son milieu) : J = m L² / 12.
• Sphère pleine : J = (2/5) m R².

## Théorème de Huygens
• Pour un axe Δ parallèle à l'axe ΔG passant par G, à la distance d : JΔ = JG + m d².
• Exemple : tige tournant autour d'une extrémité : J = m L²/12 + m (L/2)² = m L²/3.

## Théorème de l'énergie cinétique
• Dans un référentiel galiléen, la variation d'énergie cinétique d'un solide entre deux instants est égale à la somme des travaux des forces extérieures : Ec(B) − Ec(A) = Σ W(Fext).
• Il sert à calculer une vitesse, une distance de freinage ou une force inconnue.

## Méthode
1. Choisir le système et le référentiel ; faire le bilan des forces.
2. Calculer le travail de chaque force entre les deux positions.
3. Écrire le théorème et résoudre.

## Exemples résolus
• Véhicule de 2 000 kg à 72 km/h (20 m/s) : Ec = ½ × 2 000 × 20² = 4·10⁵ J.
• Chute libre de 5 m sans vitesse initiale (g = 10 N/kg) : ½ m v² = m g h, d'où v = √(2 g h) = 10 m/s.

## Pièges à éviter
• Convertir les tr/min en rad/s : ω = 2π N / 60.
• Ne pas oublier le travail des forces de frottement ; la réaction normale d'un support ne travaille pas.""",
questions=[
(1, "L'énergie cinétique d'un solide de masse m en translation à la vitesse v s'écrit :", "Ec = ½ m v²", "Ec = m v²", "Ec = ½ m v", "Ec = m g v",
 "En translation, Ec = ½ m v²."),
(2, "Une voiture de 1 000 kg roule à 36 km/h. Son énergie cinétique vaut :", "5·10⁴ J", "6,48·10⁵ J", "1·10⁵ J", "5·10³ J",
 "v = 36 / 3,6 = 10 m/s ; Ec = ½ × 1 000 × 10² = 50 000 J."),
(2, "Si la vitesse d'un solide en translation double, son énergie cinétique est :", "multipliée par 4", "multipliée par 2", "multipliée par 8", "divisée par 2",
 "Ec est proportionnelle à v² : (2v)² = 4 v²."),
(1, "Quelle est l'unité du moment d'inertie ?", "le kg·m²", "le kg/m²", "le N·m", "le J·s",
 "J = Σ m r² s'exprime en kg·m²."),
(2, "Le moment d'inertie d'un disque homogène de masse m et de rayon R par rapport à son axe de révolution est :", "½ m R²", "m R²", "m R² / 12", "(2/5) m R²",
 "Disque ou cylindre plein : J = ½ m R² ; m R² correspond à un anneau."),
(3, "Une tige homogène de masse m et de longueur L tourne autour d'un axe perpendiculaire passant par une extrémité. Son moment d'inertie est :", "m L² / 3", "m L² / 12", "m L²", "m L² / 4",
 "Huygens : J = m L²/12 + m (L/2)² = m L²/12 + 3 m L²/12 = m L²/3."),
(3, "Un disque homogène de 2 kg et de rayon 0,2 m tourne à 10 rad/s autour de son axe. Son énergie cinétique vaut :", "2 J", "4 J", "0,4 J", "20 J",
 "J = ½ × 2 × 0,2² = 0,04 kg·m² ; Ec = ½ × 0,04 × 10² = 2 J."),
(3, "Un anneau de masse 0,5 kg et de rayon 0,1 m a pour moment d'inertie par rapport à son axe :", "5·10⁻³ kg·m²", "2,5·10⁻³ kg·m²", "1·10⁻³ kg·m²", "5·10⁻² kg·m²",
 "Anneau : J = m R² = 0,5 × 0,1² = 5·10⁻³ kg·m²."),
(2, "Le théorème de l'énergie cinétique affirme que la variation d'énergie cinétique d'un solide est égale :", "à la somme des travaux des forces extérieures", "à la somme des forces extérieures", "au travail du poids seul", "à la variation de son énergie potentielle",
 "ΔEc = Σ W(Fext), dans un référentiel galiléen."),
(3, "Un objet tombe en chute libre sans vitesse initiale d'une hauteur de 5 m (g = 10 N/kg). Sa vitesse à l'arrivée est :", "10 m/s", "50 m/s", "7,07 m/s", "100 m/s",
 "½ m v² = m g h ⇒ v = √(2 × 10 × 5) = √100 = 10 m/s."),
(4, "Une voiture de 1 000 kg roulant à 20 m/s freine et s'arrête sur 50 m. La force de freinage, supposée constante, vaut :", "4 000 N", "400 N", "8 000 N", "2 000 N",
 "0 − ½ × 1 000 × 20² = − f × 50 ⇒ f = 200 000 / 50 = 4 000 N."),
(4, "D'après ce schéma, un solide part du repos en B et glisse sans frottement jusqu'en A, avec AB = 2,5 m et α = 30° (g = 10 N/kg). Sa vitesse en A est :", "5 m/s", "7,07 m/s", "25 m/s", "2,5 m/s",
 "½ m v² = m g L sin 30° ⇒ v² = 2 × 10 × 2,5 × 0,5 = 25 ⇒ v = 5 m/s (R ne travaille pas).", "p1c-plan-incline"),
]),
dict(
nom="Énergie potentielle et énergie mécanique",
fiche="""## Énergie potentielle de pesanteur
• Avec un axe vertical Oz orienté vers le haut : Ep = m g z + constante.
• On choisit un état de référence où Ep = 0 (souvent z = 0) : alors Ep = m g z.
• Sa valeur dépend de la référence choisie ; sa variation n'en dépend pas.
• Lien avec le travail du poids : ΔEp = Ep(B) − Ep(A) = − W(P).

## Énergie potentielle élastique
• Ressort de raideur k déformé de x (allongement ou compression) : Ep = ½ k x², nulle quand le ressort est au repos.
• Pendule de torsion de constante C tourné d'un angle θ : Ep = ½ C θ².

## Énergie mécanique
• Em = Ec + Ep.
• Le poids, la tension d'un ressort et la force électrostatique sont des forces conservatives.
• Si seules des forces conservatives travaillent (pas de frottement) : Em se conserve.
• Sinon : ΔEm = W(forces non conservatives). Avec des frottements, Em diminue et l'énergie perdue se retrouve sous forme de chaleur.

## Le pendule simple
• Écarté d'un angle θ puis lâché, la masse descend d'une hauteur h = ℓ (1 − cos θ).
• Sans frottement, vitesse au point le plus bas : v = √(2 g ℓ (1 − cos θ)).
[[schema:p1c-pendule|Pendule simple écarté d'un angle θ]]

## Méthode
1. Choisir la référence de l'énergie potentielle.
2. Calculer Em dans un état connu.
3. Écrire Em(A) = Em(B) sans frottement, ou Em(B) − Em(A) = W(f) avec frottement.

## Exemple résolu
• Bille de 200 g lancée à 5 m/s depuis 1,5 m (référence au sol, g = 10 N/kg) : Em = ½ × 0,2 × 25 + 0,2 × 10 × 1,5 = 2,5 + 3 = 5,5 J.
• Sans frottement, au sol : ½ × 0,2 × v² = 5,5 J, d'où v = √55 ≈ 7,4 m/s.

## Pièges à éviter
• Garder la même référence du début à la fin du calcul.
• Ep élastique : x en mètres et au carré.
• Une variation d'énergie mécanique n'est jamais due au poids : il est conservatif.""",
questions=[
(1, "Avec un axe vertical orienté vers le haut et la référence en z = 0, l'énergie potentielle de pesanteur d'un corps de masse m à l'altitude z est :", "m g z", "½ m g z", "m g / z", "½ m z²",
 "Ep = m g z + constante ; la constante est nulle si Ep = 0 en z = 0."),
(2, "Un corps de 5 kg est placé à 10 m au-dessus du sol pris comme référence (g = 10 N/kg). Son énergie potentielle de pesanteur vaut :", "500 J", "50 J", "5 000 J", "250 J",
 "Ep = m g z = 5 × 10 × 10 = 500 J."),
(2, "La valeur de l'énergie potentielle de pesanteur d'un corps :", "dépend de l'état de référence choisi", "ne dépend que de la masse du corps", "est toujours positive", "ne dépend pas de l'altitude",
 "Ep = m g z + constante : sa valeur dépend de la référence, mais pas sa variation."),
(2, "La variation d'énergie potentielle de pesanteur d'un corps entre A et B est égale :", "à l'opposé du travail du poids entre A et B", "au travail du poids entre A et B", "à la variation de son énergie cinétique", "au travail des frottements",
 "ΔEp = − W(P) : quand le poids travaille positivement (descente), Ep diminue."),
(2, "Un ressort de raideur 200 N/m est comprimé de 5 cm. Son énergie potentielle élastique vaut :", "0,25 J", "5 J", "0,5 J", "2 500 J",
 "Ep = ½ k x² = ½ × 200 × 0,05² = 0,25 J."),
(1, "L'énergie mécanique d'un système est :", "la somme de son énergie cinétique et de son énergie potentielle", "le produit de son énergie cinétique et de son énergie potentielle", "la différence entre énergie cinétique et énergie potentielle", "son énergie cinétique seule",
 "Em = Ec + Ep."),
(2, "Laquelle de ces forces n'est pas conservative ?", "la force de frottement", "le poids", "la tension d'un ressort", "la force électrostatique",
 "Le travail des frottements dépend du chemin suivi : ils dissipent l'énergie mécanique en chaleur."),
(3, "Une bille de 200 g est lancée à 5 m/s depuis une hauteur de 1,5 m (référence au sol, g = 10 N/kg). Son énergie mécanique vaut :", "5,5 J", "2,5 J", "3 J", "0,5 J",
 "Em = ½ × 0,2 × 5² + 0,2 × 10 × 1,5 = 2,5 + 3 = 5,5 J."),
(3, "D'après ce schéma, un pendule de longueur ℓ = 0,8 m est écarté de θ = 60° puis lâché sans vitesse (g = 10 N/kg, sans frottement). Sa vitesse au point B est environ :", "2,83 m/s", "4 m/s", "8 m/s", "1,41 m/s",
 "h = 0,8 × (1 − cos 60°) = 0,4 m ; v = √(2 × 10 × 0,4) = √8 ≈ 2,83 m/s.", "p1c-pendule"),
(3, "Un solide de 1 kg part du repos à 2 m de hauteur et arrive en bas d'une piste à 6 m/s (g = 10 N/kg). Le travail des forces de frottement vaut :", "− 2 J", "+ 2 J", "− 18 J", "− 20 J",
 "Em(départ) = 1 × 10 × 2 = 20 J ; Em(arrivée) = ½ × 1 × 36 = 18 J ; W(f) = 18 − 20 = − 2 J."),
(4, "Un ressort horizontal de raideur 100 N/m, comprimé de 10 cm, lance sans frottement un solide de 100 g. La vitesse du solide quand le ressort reprend sa longueur à vide est environ :", "3,16 m/s", "10 m/s", "1 m/s", "0,32 m/s",
 "½ × 100 × 0,1² = 0,5 J = ½ × 0,1 × v² ⇒ v² = 10 ⇒ v ≈ 3,16 m/s."),
(4, "Un objet est lancé verticalement vers le haut à 8 m/s depuis 1 m au-dessus du sol (g = 10 N/kg, sans frottement). L'altitude maximale atteinte, mesurée par rapport au sol, est :", "4,2 m", "3,2 m", "7,4 m", "5,0 m",
 "Montée : v² / (2g) = 64 / 20 = 3,2 m au-dessus du point de lancement, soit 1 + 3,2 = 4,2 m."),
]),
dict(
nom="Calorimétrie",
fiche="""## Chaleur (quantité de chaleur)
• La chaleur Q est une énergie échangée à cause d'une différence de température ; elle s'exprime en joules.
• Convention : Q > 0 si le corps reçoit de la chaleur, Q < 0 s'il en cède.

## Variation de température sans changement d'état
• Q = m × c × (θf − θi), avec c la capacité thermique massique (J·kg⁻¹·K⁻¹ ou J·kg⁻¹·°C⁻¹).
• Eau liquide : c ≈ 4 185 J·kg⁻¹·K⁻¹ (valeur souvent arrondie à 4 180 ou 4 200).
• Capacité thermique d'un corps : C = m × c (J/K), d'où Q = C × (θf − θi).
• Un écart de 1 °C est égal à un écart de 1 K.

## Changement d'état
• À pression constante, un corps pur change d'état à température constante.
• Q = m × L, avec L la chaleur latente (J/kg). Fusion de la glace : Lf ≈ 3,34·10⁵ J/kg ; vaporisation de l'eau : Lv ≈ 2,26·10⁶ J/kg.
• Q > 0 pour la fusion et la vaporisation ; Q < 0 pour la solidification et la liquéfaction.

## Le calorimètre
• Récipient qui limite les échanges de chaleur avec l'extérieur (système isolé).
• Bilan à l'équilibre thermique : Σ Q = 0 (la chaleur cédée par les corps chauds est reçue par les corps froids).
• Valeur en eau μ : masse d'eau qui aurait la même capacité thermique que le calorimètre et ses accessoires : C = μ × ceau.
[[schema:p1c-calorimetre|Le calorimètre]]

## Méthode des mélanges
1. Écrire Q pour chaque corps, sans oublier le calorimètre.
2. Écrire Σ Q = 0 et résoudre (température d'équilibre, c ou C inconnu).

## Exemple résolu
• Calorimètre contenant 250 g d'eau à 18 °C ; on ajoute 300 g d'eau à 80 °C ; équilibre à 50 °C (ceau = 4 185 J·kg⁻¹·K⁻¹).
• 0,25 × 4 185 × 32 + C × 32 + 0,3 × 4 185 × (− 30) = 0 ⇒ 33 480 + 32 C − 37 665 = 0 ⇒ C ≈ 131 J/K, soit μ ≈ 31 g.

## Pièges à éviter
• Masses en kg ; toujours θf − θi (final moins initial).
• Le calorimètre suit la température de l'eau qu'il contient au départ.
• Avec de la glace, penser aux étapes : réchauffement jusqu'à 0 °C, fusion, puis réchauffement de l'eau obtenue.""",
questions=[
(1, "L'unité de la capacité thermique massique est :", "J·kg⁻¹·K⁻¹", "J·kg⁻¹", "J·K⁻¹", "W·kg⁻¹",
 "Q = m c Δθ ⇒ c = Q / (m Δθ) en J·kg⁻¹·K⁻¹."),
(1, "Une quantité de chaleur Q négative signifie que le corps :", "cède de la chaleur", "reçoit de la chaleur", "change forcément d'état", "garde la même énergie",
 "Par convention, Q < 0 pour une chaleur cédée."),
(2, "On chauffe 2 kg d'eau de 20 °C à 70 °C (ceau = 4 185 J·kg⁻¹·K⁻¹). La chaleur reçue est :", "418 500 J", "209 250 J", "585 900 J", "8 370 J",
 "Q = 2 × 4 185 × (70 − 20) = 418 500 J."),
(2, "Un vase en fer de 190 g passe de 21 °C à 41 °C (cfer = 380 J·kg⁻¹·K⁻¹). La chaleur reçue est :", "1 444 J", "7 220 J", "144 400 J", "72 J",
 "Q = 0,19 × 380 × (41 − 21) = 1 444 J."),
(2, "Quelle chaleur faut-il pour faire fondre 100 g de glace à 0 °C (Lf = 3,34·10⁵ J/kg) ?", "3,34·10⁴ J", "3,34·10⁷ J", "3,34·10³ J", "3,34·10⁵ J",
 "Q = m Lf = 0,1 × 3,34·10⁵ = 3,34·10⁴ J."),
(2, "Pendant le changement d'état d'un corps pur sous pression constante, sa température :", "reste constante", "augmente régulièrement", "diminue régulièrement", "varie au hasard",
 "Toute la chaleur échangée sert au changement d'état : la température reste fixe (palier)."),
(2, "Le rôle d'un calorimètre est de :", "limiter les échanges de chaleur avec l'extérieur", "produire de la chaleur", "mesurer une masse", "refroidir rapidement les corps",
 "Le calorimètre isole thermiquement son contenu : on peut alors écrire Σ Q = 0."),
(3, "On mélange 200 g d'eau à 20 °C et 300 g d'eau à 70 °C dans un calorimètre de capacité négligeable. La température d'équilibre est :", "50 °C", "45 °C", "40 °C", "55 °C",
 "0,2 c (θ − 20) + 0,3 c (θ − 70) = 0 ⇒ θ = (4 + 21) / 0,5 = 50 °C."),
(3, "Un calorimètre a une capacité thermique de 125,55 J/K (ceau = 4 185 J·kg⁻¹·K⁻¹). Sa valeur en eau est :", "30 g", "300 g", "3 g", "125,55 g",
 "μ = C / ceau = 125,55 / 4 185 = 0,030 kg = 30 g."),
(3, "Quelle chaleur faut-il pour vaporiser 50 g d'eau à 100 °C (Lv = 2,26·10⁶ J/kg) ?", "1,13·10⁵ J", "1,13·10⁸ J", "4,52·10⁷ J", "2,26·10⁵ J",
 "Q = m Lv = 0,05 × 2,26·10⁶ = 1,13·10⁵ J."),
(4, "D'après ce schéma, un calorimètre contient 250 g d'eau à 18 °C. On ajoute 300 g d'eau à 80 °C ; l'équilibre s'établit à 50 °C (ceau = 4 185 J·kg⁻¹·K⁻¹). La capacité thermique du calorimètre est environ :", "131 J/K", "65 J/K", "262 J/K", "4 185 J/K",
 "33 480 + 32 C − 37 665 = 0 ⇒ C = 4 185 / 32 ≈ 131 J/K.", "p1c-calorimetre"),
(4, "Un bloc métallique de 200 g à 100 °C est plongé dans 400 g d'eau à 20 °C ; l'équilibre est à 22 °C (capacité du calorimètre négligeable, ceau = 4 185 J·kg⁻¹·K⁻¹). La capacité thermique massique du métal est environ :", "215 J·kg⁻¹·K⁻¹", "107 J·kg⁻¹·K⁻¹", "429 J·kg⁻¹·K⁻¹", "860 J·kg⁻¹·K⁻¹",
 "Eau : 0,4 × 4 185 × 2 = 3 348 J ; métal : 0,2 × c × (− 78) ; 3 348 = 15,6 c ⇒ c ≈ 215 J·kg⁻¹·K⁻¹."),
]),
dict(
nom="Force et champ électrostatiques",
fiche="""## Charges électriques
• La charge électrique q s'exprime en coulombs (C). Charge élémentaire : e = 1,6·10⁻¹⁹ C (électron : − e ; proton : + e).
• Deux charges de même signe se repoussent ; deux charges de signes contraires s'attirent.

## Loi de Coulomb
• Deux charges ponctuelles qA et qB distantes de r exercent l'une sur l'autre des forces opposées, portées par la droite qui les joint, de valeur : F = k |qA × qB| / r².
• k = 9·10⁹ N·m²·C⁻² (k = 1 / (4π ε0), ε0 = 8,85·10⁻¹² F/m).
• Si la distance double, la force est divisée par 4.

## Champ électrostatique
• Une charge q placée en un point M où règne un champ E subit la force F = q × E (vecteurs).
• q > 0 : F a le sens de E ; q < 0 : F est de sens opposé à E.
• Valeur : E = F / |q|, en volts par mètre (V/m) ou N/C.
• Charge ponctuelle Q : champ radial de valeur E = k |Q| / r², dirigé vers l'extérieur si Q > 0, vers la charge si Q < 0.
• Plusieurs charges : le champ total est la somme vectorielle des champs (superposition).

## Lignes de champ
• Courbes tangentes au champ en chaque point, orientées dans le sens de E : elles partent des charges positives et vont vers les charges négatives.
[[schema:p1c-champ-charges|Lignes de champ d'une charge ponctuelle positive et négative]]

## Champ uniforme
• Entre deux plaques parallèles chargées (condensateur plan), le champ est uniforme : même direction, même sens, même valeur en tout point.
• E est perpendiculaire aux plaques, dirigé de la plaque positive vers la plaque négative, de valeur E = U / d.
[[schema:p1c-condensateur-plan|Champ uniforme entre deux plaques parallèles]]

## Exemple résolu
• q1 = 1 µC et q2 = 2 µC à 3 cm : F = 9·10⁹ × 1·10⁻⁶ × 2·10⁻⁶ / (0,03)² = 20 N.

## Pièges à éviter
• Distances en mètres, charges en coulombs (1 µC = 10⁻⁶ C ; 1 nC = 10⁻⁹ C).
• Ne pas oublier le carré de la distance.
• Pour un électron, la force est opposée au champ.""",
questions=[
(1, "L'unité de la valeur du champ électrostatique est :", "le volt par mètre (V/m)", "le coulomb (C)", "le volt (V)", "le newton-mètre (N·m)",
 "E = F / |q| s'exprime en N/C, c'est-à-dire en V/m."),
(1, "Deux charges électriques de même signe :", "se repoussent", "s'attirent", "n'exercent aucune force", "s'attirent puis se repoussent",
 "Charges de même signe : répulsion ; de signes contraires : attraction."),
(2, "Deux charges ponctuelles de 1 µC et 2 µC sont distantes de 3 cm (k = 9·10⁹ SI). La force qu'elles exercent l'une sur l'autre vaut :", "20 N", "0,6 N", "2·10⁻³ N", "200 N",
 "F = 9·10⁹ × 2·10⁻¹² / (0,03)² = 18·10⁻³ / 9·10⁻⁴ = 20 N."),
(2, "Si la distance entre deux charges ponctuelles double, la force de Coulomb est :", "divisée par 4", "divisée par 2", "multipliée par 2", "inchangée",
 "F est proportionnelle à 1 / r² : (2r)² = 4 r²."),
(2, "Une charge négative placée dans un champ électrostatique E subit une force :", "de sens opposé à E", "de même sens que E", "perpendiculaire à E", "toujours nulle",
 "F = q E avec q < 0 : F et E sont de sens contraires."),
(2, "D'après ce schéma, autour d'une charge ponctuelle positive, les lignes de champ sont :", "radiales et dirigées vers l'extérieur", "radiales et dirigées vers la charge", "des cercles centrés sur la charge", "des droites parallèles",
 "Le champ d'une charge positive est centrifuge : les lignes partent de la charge.", "p1c-champ-charges"),
(3, "Une charge ponctuelle Q = 2 nC crée en un point situé à 3 cm un champ de valeur (k = 9·10⁹ SI) :", "2·10⁴ V/m", "600 V/m", "2·10² V/m", "2·10⁶ V/m",
 "E = k |Q| / r² = 9·10⁹ × 2·10⁻⁹ / (0,03)² = 18 / 9·10⁻⁴ = 2·10⁴ V/m."),
(3, "Un électron (e = 1,6·10⁻¹⁹ C) est placé dans un champ uniforme de 2·10⁴ V/m. La force qu'il subit vaut :", "3,2·10⁻¹⁵ N", "8·10⁻²⁴ N", "3,2·10⁻¹¹ N", "1,25·10²³ N",
 "F = |q| E = 1,6·10⁻¹⁹ × 2·10⁴ = 3,2·10⁻¹⁵ N."),
(3, "D'après ce schéma, deux plaques parallèles distantes de 4 cm sont soumises à une tension de 200 V. Le champ entre les plaques vaut :", "5 000 V/m", "50 V/m", "8 V/m", "8 000 V/m",
 "E = U / d = 200 / 0,04 = 5 000 V/m.", "p1c-condensateur-plan"),
(2, "Entre deux plaques parallèles chargées, le champ électrostatique est dirigé :", "de la plaque positive vers la plaque négative", "de la plaque négative vers la plaque positive", "parallèlement aux plaques", "dans un sens qui change d'un point à l'autre",
 "Les lignes de champ partent de la plaque positive et arrivent sur la plaque négative."),
(4, "Deux charges identiques + q sont placées en A et en B. Le champ électrostatique total au milieu O de [AB] est :", "nul", "égal à 8 k q / AB², dirigé vers B", "égal à k q / AB², dirigé vers A", "égal à 4 k q / AB², perpendiculaire à AB",
 "Les deux champs en O ont la même valeur et des sens opposés : leur somme est nulle."),
(4, "Une charge + q est en A et une charge − q en B, avec AB = 2a. Le champ électrostatique au milieu O de [AB] :", "vaut 2 k q / a² et est dirigé vers B", "est nul", "vaut 2 k q / a² et est dirigé vers A", "vaut k q / a² et est dirigé vers B",
 "Chaque charge crée k q / a² dirigé vers B (on s'éloigne de + q, on va vers − q) : les champs s'ajoutent."),
]),
dict(
nom="Travail de la force électrostatique et énergie potentielle électrostatique",
fiche="""## Travail dans un champ uniforme
• Une charge q se déplace de A à B dans un champ uniforme E : W(F) = q × E × AB × cos α, avec α l'angle entre E et AB.
• Ce travail ne dépend pas du chemin suivi : la force électrostatique est conservative.

## Potentiel et tension
• Le travail s'écrit W(A→B) = q (VA − VB) = q × UAB, où VA et VB sont les potentiels électriques (en volts).
• Le champ est dirigé dans le sens des potentiels décroissants.
• Dans un champ uniforme, avec un axe Ox orienté dans le sens de E : VA − VB = E × (xB − xA). Entre deux plaques : U = E × d.
• Surfaces équipotentielles d'un champ uniforme : plans perpendiculaires aux lignes de champ ; le travail entre deux points d'une même équipotentielle est nul.

## Énergie potentielle électrostatique
• Une charge q en un point de potentiel V possède l'énergie potentielle Ep = q × V (à une constante près).
• ΔEp = − W(F). Si seule la force électrostatique travaille, Ec + Ep se conserve : Ec(B) − Ec(A) = q (VA − VB).

## L'électronvolt
• 1 eV est l'énergie acquise par une charge e accélérée sous une tension de 1 V : 1 eV = 1,6·10⁻¹⁹ J.
• Une particule de charge e partant du repos et accélérée sous U volts acquiert U eV ; une particule α (charge 2e) acquiert 2U eV.

## Méthode (accélération d'une particule)
1. Appliquer le théorème de l'énergie cinétique : ½ m vB² − ½ m vA² = q (VA − VB).
2. Vérifier le signe : la particule est accélérée si q (VA − VB) > 0.

## Exemple résolu
• Électron (me = 9,1·10⁻³¹ kg) accéléré du repos sous 2 000 V : Ec = 2 000 eV = 3,2·10⁻¹⁶ J.
• v = √(2 Ec / m) = √(2 × 3,2·10⁻¹⁶ / 9,1·10⁻³¹) ≈ 2,65·10⁷ m/s.

## Pièges à éviter
• Pour un électron, q = − e : il est accéléré vers les potentiels croissants.
• Ne pas confondre potentiel (V, en volts) et énergie potentielle (Ep, en joules).
• UAB = VA − VB, dans cet ordre.""",
questions=[
(1, "Un électronvolt vaut :", "1,6·10⁻¹⁹ J", "1,6·10¹⁹ J", "1 J", "9,1·10⁻³¹ J",
 "1 eV = e × 1 V = 1,6·10⁻¹⁹ J."),
(1, "Le travail de la force électrostatique sur une charge q allant de A à B s'écrit :", "W = q (VA − VB)", "W = q (VB − VA)", "W = (VA − VB) / q", "W = q VA VB",
 "W(A→B) = q (VA − VB) = q UAB."),
(2, "Une charge q = 2 µC va de A à B avec UAB = 100 V. Le travail de la force électrostatique est :", "2·10⁻⁴ J", "− 2·10⁻⁴ J", "2·10⁻⁸ J", "5·10⁷ J",
 "W = q UAB = 2·10⁻⁶ × 100 = 2·10⁻⁴ J."),
(2, "Un électron passe d'un point A de potentiel 0 V à un point B de potentiel 100 V. Le travail de la force électrostatique est :", "+ 1,6·10⁻¹⁷ J", "− 1,6·10⁻¹⁷ J", "+ 1,6·10⁻²¹ J", "+ 100 J",
 "W = q (VA − VB) = (− 1,6·10⁻¹⁹) × (0 − 100) = + 1,6·10⁻¹⁷ J."),
(2, "Le champ électrostatique est toujours dirigé :", "vers les potentiels décroissants", "vers les potentiels croissants", "le long d'une équipotentielle", "vers les charges positives",
 "Le long d'une ligne de champ, le potentiel diminue dans le sens de E."),
(2, "Une charge q placée en un point de potentiel V a pour énergie potentielle électrostatique :", "q V", "q / V", "V / q", "½ q V²",
 "Ep = q V (à une constante près)."),
(3, "Le travail de la force électrostatique entre deux points d'une même surface équipotentielle est :", "nul", "toujours positif", "toujours négatif", "égal à q E",
 "VA = VB, donc W = q (VA − VB) = 0."),
(3, "Dans un champ uniforme de 10⁴ V/m, A et B sont sur la même ligne de champ, B étant 2 cm plus loin que A dans le sens du champ. La tension UAB vaut :", "200 V", "− 200 V", "2·10⁴ V", "5·10⁻⁷ V",
 "VA − VB = E × AB = 10⁴ × 0,02 = 200 V (le potentiel diminue dans le sens de E)."),
(3, "Un électron partant du repos est accéléré sous une tension de 1 000 V. Son énergie cinétique finale vaut :", "1,6·10⁻¹⁶ J", "1,6·10⁻²² J", "1 000 J", "1,6·10⁻¹⁹ J",
 "Ec = 1 000 eV = 1 000 × 1,6·10⁻¹⁹ = 1,6·10⁻¹⁶ J."),
(4, "Un électron (m = 9,1·10⁻³¹ kg) partant du repos est accéléré sous 2 000 V. Sa vitesse finale est environ :", "2,65·10⁷ m/s", "7,0·10¹⁴ m/s", "1,9·10⁷ m/s", "2,65·10⁵ m/s",
 "Ec = 3,2·10⁻¹⁶ J ; v = √(2 × 3,2·10⁻¹⁶ / 9,1·10⁻³¹) ≈ 2,65·10⁷ m/s."),
(4, "Une particule α (charge 2e) partant du repos est accélérée sous une tension de 10⁴ V. Son énergie cinétique finale vaut :", "3,2·10⁻¹⁵ J", "1,6·10⁻¹⁵ J", "3,2·10⁻²³ J", "10⁴ J",
 "Ec = 2e × U = 2 × 1,6·10⁻¹⁹ × 10⁴ = 3,2·10⁻¹⁵ J (soit 2·10⁴ eV)."),
(2, "Dans un champ uniforme, les surfaces équipotentielles sont :", "des plans perpendiculaires aux lignes de champ", "des plans parallèles aux lignes de champ", "des sphères centrées sur une charge", "inexistantes",
 "Le potentiel ne varie pas perpendiculairement au champ : les équipotentielles sont des plans orthogonaux à E."),
]),
dict(
nom="Puissance et énergie électriques dans un circuit",
fiche="""## Énergie et puissance électriques
• Un dipôle soumis à une tension U et traversé par un courant I reçoit (ou fournit) la puissance P = U × I et, pendant Δt, l'énergie W = U × I × Δt.
• Unités : P en watts (W), W en joules (J) ; 1 kWh = 3,6·10⁶ J.

## Effet Joule
• Un conducteur ohmique de résistance R transforme toute l'énergie reçue en chaleur : P = R I² = U² / R ; W = R I² Δt.

## Récepteur actif (moteur, électrolyseur)
• Loi d'Ohm : U = E′ + r′ I (E′ : force contre-électromotrice en V ; r′ : résistance interne en Ω).
• Bilan : U I = E′ I + r′ I² ; E′ I est la puissance utile (mécanique ou chimique), r′ I² est perdue par effet Joule.
• Rendement : ηr = E′ I / (U I) = E′ / U.

## Générateur
• Loi d'Ohm : U = E − r I (E : force électromotrice ; r : résistance interne).
• Bilan : E I = U I + r I² ; E I est la puissance électrique totale produite, U I la puissance fournie au circuit.
• Rendement : ηg = U / E.

## Loi de Pouillet (circuit série)
• I = (Σ E − Σ E′) / (Σ R + Σ r + Σ r′).
[[schema:p1c-circuit-moteur|Circuit série : générateur, moteur et conducteur ohmique]]

## Exemples résolus
• Fer à repasser 1 200 W sous 220 V : I = P / U ≈ 5,45 A ; en 40 min : W = 1,2 kW × (2/3) h = 0,8 kWh = 2,88·10⁶ J.
• E = 12 V, r = 1 Ω, moteur E′ = 6 V, r′ = 1 Ω, R = 4 Ω : I = (12 − 6) / (1 + 1 + 4) = 1 A.
• Électrolyseur recevant 120 W sous 10 A, avec 100 W perdus par effet Joule : r′ = 100 / 10² = 1 Ω ; E′ = 20 / 10 = 2 V.

## Pièges à éviter
• Dans la loi de Pouillet, la f.c.é.m. E′ se retranche.
• Ne pas confondre la puissance totale du générateur (E I) et la puissance fournie au circuit (U I).
• Un rendement est toujours inférieur à 1 (100 %).""",
questions=[
(1, "La puissance électrique reçue par un dipôle s'écrit :", "P = U × I", "P = U / I", "P = R × I", "P = U + I",
 "P = U I, en watts."),
(2, "Un fer à repasser de 1 100 W fonctionne sous 220 V. L'intensité du courant est :", "5 A", "0,2 A", "50 A", "1 320 A",
 "I = P / U = 1 100 / 220 = 5 A."),
(2, "Un conducteur ohmique de 10 Ω est traversé par un courant de 2 A. La puissance dissipée par effet Joule est :", "40 W", "20 W", "5 W", "400 W",
 "P = R I² = 10 × 2² = 40 W."),
(2, "Un appareil de 2 kW fonctionne pendant 3 h. L'énergie consommée est :", "6 kWh", "1,5 kWh", "0,67 kWh", "5 kWh",
 "W = P × Δt = 2 kW × 3 h = 6 kWh."),
(2, "Un générateur de f.é.m. E = 12 V et de résistance interne r = 0,5 Ω débite 2 A. La tension à ses bornes est :", "11 V", "13 V", "12 V", "10 V",
 "U = E − r I = 12 − 0,5 × 2 = 11 V."),
(2, "Un moteur de f.c.é.m. E′ = 10 V et de résistance interne r′ = 2 Ω est traversé par 1 A. La tension à ses bornes est :", "12 V", "8 V", "10 V", "20 V",
 "U = E′ + r′ I = 10 + 2 × 1 = 12 V."),
(3, "D'après ce schéma, avec E = 12 V, r = 1 Ω, E′ = 6 V, r′ = 1 Ω et R = 4 Ω, l'intensité du courant est :", "1 A", "3 A", "2 A", "0,5 A",
 "Pouillet : I = (12 − 6) / (1 + 1 + 4) = 1 A.", "p1c-circuit-moteur"),
(3, "Un électrolyseur reçoit 120 W sous un courant de 10 A et perd 100 W par effet Joule. Sa force contre-électromotrice est :", "2 V", "12 V", "10 V", "1 V",
 "Puissance utile E′ I = 120 − 100 = 20 W ⇒ E′ = 20 / 10 = 2 V."),
(3, "Un moteur de f.c.é.m. 10 V fonctionne sous une tension de 12 V. Son rendement est environ :", "83 %", "120 %", "17 %", "50 %",
 "ηr = E′ / U = 10 / 12 ≈ 0,83."),
(3, "Un générateur (E = 12 V ; r = 0,5 Ω) débite 2 A. La puissance perdue par effet Joule en son sein est :", "2 W", "24 W", "22 W", "1 W",
 "P = r I² = 0,5 × 2² = 2 W."),
(4, "Un générateur (E = 9 V ; r = 1 Ω) alimente un conducteur ohmique R = 8 Ω. La puissance reçue par le conducteur ohmique est :", "8 W", "9 W", "81 W", "1 W",
 "I = 9 / (8 + 1) = 1 A ; P = R I² = 8 × 1² = 8 W."),
(2, "Pour un moteur, le terme E′ I représente :", "la puissance utile convertie en puissance mécanique", "la puissance perdue par effet Joule", "la puissance totale reçue", "la puissance produite par le générateur",
 "U I = E′ I + r′ I² : E′ I est la puissance utile, r′ I² la perte par effet Joule."),
]),
dict(
nom="Le condensateur",
fiche="""## Description
• Un condensateur est formé de deux armatures conductrices séparées par un isolant appelé diélectrique.
• Charges des armatures : qA = − qB ; on appelle charge du condensateur q = qA (armature A).

## Capacité
• La charge est proportionnelle à la tension : q = C × uAB.
• C est la capacité, en farads (F) ; sous-multiples : µF (10⁻⁶ F), nF (10⁻⁹ F), pF (10⁻¹² F).
• Condensateur plan : C = ε0 εr S / d (S : surface en regard en m² ; d : distance des armatures en m ; ε0 = 8,85·10⁻¹² F/m ; εr : permittivité relative du diélectrique, 1 pour l'air).
• Champ entre les armatures : E = U / d. Au-delà de la tension de claquage, le diélectrique devient conducteur.

## Charge à courant constant
• Si le condensateur se charge sous une intensité constante I : q = I × t, donc u = I t / C (u croît proportionnellement au temps).

## Énergie emmagasinée
• W = ½ C u² = q² / (2C) = ½ q u, en joules.

## Associations
• En parallèle (même tension) : C = C1 + C2 + … (les capacités s'ajoutent).
• En série (même charge) : 1 / C = 1 / C1 + 1 / C2 + … ; pour deux condensateurs : C = C1 C2 / (C1 + C2).
[[schema:p1c-associations-condensateurs|Associations de condensateurs]]

## Exemples résolus
• C = 10 µF sous 12 V : q = 10·10⁻⁶ × 12 = 1,2·10⁻⁴ C ; W = ½ × 10·10⁻⁶ × 12² = 7,2·10⁻⁴ J.
• C1 = 4 µF chargé sous 10 V relié à C2 = 1 µF déchargé : la charge 40 µC se répartit, u = 40 / (4 + 1) = 8 V.

## Pièges à éviter
• Convertir les µF en F et les cm² en m².
• En série, la capacité équivalente est plus petite que la plus petite des capacités (contraire des résistors).
• Si d double, C est divisée par 2.""",
questions=[
(1, "L'unité de la capacité d'un condensateur est :", "le farad (F)", "le coulomb (C)", "le henry (H)", "l'ohm (Ω)",
 "La capacité C = q / u s'exprime en farads."),
(1, "La charge q d'un condensateur de capacité C soumis à la tension u est :", "q = C × u", "q = C / u", "q = u / C", "q = ½ C u²",
 "La charge est proportionnelle à la tension : q = C u."),
(1, "Le diélectrique d'un condensateur est :", "l'isolant placé entre les armatures", "l'une des armatures", "le fil de connexion", "la borne positive",
 "Les deux armatures conductrices sont séparées par un isolant : le diélectrique."),
(2, "Un condensateur de 10 µF est chargé sous 12 V. Sa charge vaut :", "1,2·10⁻⁴ C", "120 C", "8,3·10⁻⁷ C", "1,2·10⁻⁶ C",
 "q = C u = 10·10⁻⁶ × 12 = 1,2·10⁻⁴ C."),
(2, "Un condensateur de 100 µF est chargé sous 20 V. L'énergie emmagasinée vaut :", "0,02 J", "0,04 J", "2·10⁻³ J", "2·10⁴ J",
 "W = ½ C u² = ½ × 10⁻⁴ × 20² = 0,02 J."),
(2, "D'après ce schéma, deux condensateurs de 2 µF et 3 µF montés en parallèle sont équivalents à :", "5 µF", "1,2 µF", "6 µF", "1 µF",
 "En parallèle, les capacités s'ajoutent : 2 + 3 = 5 µF.", "p1c-associations-condensateurs"),
(3, "D'après ce schéma, deux condensateurs de 2 µF et 3 µF montés en série sont équivalents à :", "1,2 µF", "5 µF", "6 µF", "2,5 µF",
 "C = C1 C2 / (C1 + C2) = 6 / 5 = 1,2 µF.", "p1c-associations-condensateurs"),
(2, "Si l'on double la distance entre les armatures d'un condensateur plan, sa capacité est :", "divisée par 2", "multipliée par 2", "divisée par 4", "inchangée",
 "C = ε0 εr S / d : C est inversement proportionnelle à d."),
(3, "Un condensateur plan à air a des armatures de 100 cm² distantes de 1 mm (ε0 = 8,85·10⁻¹² F/m). Sa capacité est :", "8,85·10⁻¹¹ F", "8,85·10⁻⁸ F", "8,85·10⁻¹⁴ F", "8,85·10⁻⁶ F",
 "C = 8,85·10⁻¹² × 0,01 / 0,001 = 8,85·10⁻¹¹ F (88,5 pF)."),
(3, "Un condensateur de 100 µF, initialement déchargé, est chargé sous une intensité constante de 0,5 mA pendant 20 s. La tension à ses bornes devient :", "100 V", "10 V", "1 V", "1 000 V",
 "q = I t = 0,5·10⁻³ × 20 = 10⁻² C ; u = q / C = 10⁻² / 10⁻⁴ = 100 V."),
(3, "Un condensateur plan dont les armatures sont distantes de 0,5 mm est soumis à 100 V. Le champ entre les armatures vaut :", "2·10⁵ V/m", "200 V/m", "5·10⁻⁶ V/m", "2·10³ V/m",
 "E = U / d = 100 / 5·10⁻⁴ = 2·10⁵ V/m."),
(4, "Un condensateur de 4 µF chargé sous 10 V est relié à un condensateur de 1 µF déchargé (montage en parallèle). La tension commune finale est :", "8 V", "10 V", "5 V", "2 V",
 "La charge 4 µF × 10 V = 40 µC se conserve et se répartit sur 5 µF : u = 40 / 5 = 8 V."),
]),
dict(
nom="L'amplificateur opérationnel",
fiche="""## Présentation
• Circuit intégré à deux entrées et une sortie : entrée non inverseuse E+, entrée inverseuse E−, sortie S.
• Il est alimenté par une source symétrique (par exemple + 15 V et − 15 V) ; les tensions se mesurent par rapport à la masse.
• Tension différentielle d'entrée : ε = V+ − V−.

## Modèle de l'AOP idéal
• Les courants d'entrée sont nuls : i+ = i− = 0.
• Régime linéaire (la sortie est reliée à l'entrée E−, par une résistance ou directement) : ε = 0, donc V+ = V−.
• Régime saturé : vs = + Vsat si ε > 0, vs = − Vsat si ε < 0 (Vsat est proche de la tension d'alimentation).
• La sortie ne peut jamais dépasser ± Vsat.

## Le comparateur (sans contre-réaction)
• L'AOP compare V+ et V− : la sortie bascule entre + Vsat et − Vsat.

## Montages en régime linéaire
• Inverseur : vs = − (R2 / R1) × ve.
[[schema:p1c-aop-inverseur|Montage amplificateur inverseur]]
• Non inverseur : vs = (1 + R2 / R1) × ve (amplification toujours supérieure ou égale à 1).
[[schema:p1c-aop-non-inverseur|Montage amplificateur non inverseur]]
• Suiveur (sortie reliée directement à E−, ve sur E+) : vs = ve. Il ne prélève aucun courant sur la source : il sert d'adaptateur d'impédance.
• Sommateur inverseur : vs = − R (v1 / R1 + v2 / R2) ; si R1 = R2 = R : vs = − (v1 + v2).
[[schema:p1c-aop-sommateur|Montage sommateur inverseur]]

## Méthode de démonstration (inverseur)
1. V+ = 0 (relié à la masse) et V+ = V−, donc V− = 0.
2. i− = 0 : le même courant traverse R1 et R2 : i = ve / R1 = − vs / R2.
3. D'où vs = − (R2 / R1) ve.

## Exemple résolu
• Inverseur avec R1 = 10 kΩ, R2 = 20 kΩ, ve = 1 V : vs = − 2 V.
• Même montage avec ve = 10 V et Vsat = 15 V : le calcul donne − 20 V, impossible : l'AOP sature, vs = − 15 V.

## Pièges à éviter
• Vérifier toujours que |vs| ≤ Vsat.
• Ne pas confondre les formules de l'inverseur et du non inverseur.""",
questions=[
(1, "Dans le modèle de l'AOP idéal, les intensités des courants d'entrée i+ et i− sont :", "nulles", "égales à l'intensité de sortie", "très grandes", "opposées et non nulles",
 "AOP idéal : i+ = i− = 0."),
(1, "L'entrée de l'AOP repérée par le signe « − » est appelée :", "entrée inverseuse", "entrée non inverseuse", "sortie", "masse",
 "E− est l'entrée inverseuse, E+ l'entrée non inverseuse."),
(2, "En régime linéaire, un AOP idéal vérifie :", "V+ = V−", "V+ = 0 et V− = Vsat", "vs = 0", "i+ = − i− ≠ 0",
 "En régime linéaire, ε = V+ − V− = 0."),
(2, "Un AOP fonctionne en comparateur avec V+ = 2 V, V− = 3 V et Vsat = 14 V. La tension de sortie est :", "− 14 V", "+ 14 V", "− 1 V", "0 V",
 "ε = V+ − V− = − 1 V < 0 : la sortie sature à − Vsat = − 14 V."),
(2, "D'après ce schéma, avec R1 = 10 kΩ, R2 = 20 kΩ et ve = 1 V, la tension de sortie de l'inverseur est :", "− 2 V", "+ 2 V", "− 0,5 V", "+ 3 V",
 "vs = − (R2 / R1) ve = − 2 × 1 = − 2 V.", "p1c-aop-inverseur"),
(3, "D'après ce schéma, avec R1 = 10 kΩ, R2 = 40 kΩ et ve = 0,5 V, la tension de sortie du montage non inverseur est :", "2,5 V", "− 2 V", "2 V", "0,625 V",
 "vs = (1 + R2 / R1) ve = (1 + 4) × 0,5 = 2,5 V.", "p1c-aop-non-inverseur"),
(2, "Dans un montage suiveur, la tension de sortie est :", "égale à la tension d'entrée", "opposée à la tension d'entrée", "nulle", "le double de la tension d'entrée",
 "Suiveur : vs = ve."),
(3, "Le principal intérêt du montage suiveur est :", "de ne prélever aucun courant sur la source (adaptation d'impédance)", "d'amplifier fortement la tension", "d'inverser le signe de la tension", "d'additionner deux tensions",
 "i+ = 0 : le suiveur recopie la tension sans débiter de courant sur la source."),
(3, "D'après ce schéma, avec R1 = R2 = R = 10 kΩ, v1 = 1 V et v2 = 2 V, la tension de sortie du sommateur est :", "− 3 V", "+ 3 V", "− 1 V", "− 2 V",
 "vs = − R (v1 / R1 + v2 / R2) = − (1 + 2) = − 3 V.", "p1c-aop-sommateur"),
(3, "On veut un montage inverseur tel que vs = − 5 ve avec R1 = 2 kΩ. Il faut choisir R2 égale à :", "10 kΩ", "0,4 kΩ", "8 kΩ", "12 kΩ",
 "R2 / R1 = 5 ⇒ R2 = 5 × 2 = 10 kΩ."),
(4, "Un montage inverseur a une amplification de − 10. On applique ve = 2 V ; l'AOP est saturé à ± 15 V. La tension de sortie est :", "− 15 V", "− 20 V", "+ 20 V", "+ 15 V",
 "Le calcul donne − 20 V, valeur impossible : la sortie sature à − Vsat = − 15 V."),
(4, "Un sommateur inverseur a R1 = 10 kΩ, R2 = 20 kΩ et R = 20 kΩ ; on applique v1 = v2 = 1 V. La tension de sortie est :", "− 3 V", "− 2 V", "− 1,5 V", "+ 3 V",
 "vs = − R (v1 / R1 + v2 / R2) = − (2 × 1 + 1 × 1) = − 3 V."),
]),
dict(
nom="Révision de physique",
fiche="""## Travail, puissance, énergies mécaniques
• W(F) = F × AB × cos α ; W(P) = m g (zA − zB) ; W(T) = ½ k (xA² − xB²) ; rotation : W = M Δθ.
• P = W / Δt ; P = F v (force colinéaire à la vitesse) ; P = M ω.
• Ec = ½ m v² ; rotation : Ec = ½ J ω² ; J anneau = m R², disque = ½ m R², tige = m L²/12 ; Huygens : JΔ = JG + m d².
• Théorème de l'énergie cinétique : ΔEc = Σ W(Fext).
• Ep = m g z ; Ep = ½ k x² ; Em = Ec + Ep, conservée sans frottement ; sinon ΔEm = W(frottements).

## Calorimétrie
• Q = m c (θf − θi) ; Q = m L ; C = m c ; à l'équilibre dans un calorimètre : Σ Q = 0 ; valeur en eau μ = C / ceau.

## Électrostatique
• Coulomb : F = k |qA qB| / r², k = 9·10⁹ SI.
• F = q E ; charge ponctuelle E = k |Q| / r² ; champ uniforme entre plaques E = U / d, de la plaque + vers la plaque −.
• W(A→B) = q (VA − VB) ; Ep = q V ; 1 eV = 1,6·10⁻¹⁹ J.

## Électrocinétique
• P = U I ; effet Joule P = R I² ; générateur U = E − r I, ηg = U / E ; récepteur U = E′ + r′ I, ηr = E′ / U.
• Pouillet : I = (Σ E − Σ E′) / (Σ R + Σ r + Σ r′).

## Condensateur
• q = C u ; C = ε0 εr S / d ; W = ½ C u² ; parallèle C = C1 + C2 ; série 1/C = 1/C1 + 1/C2.

## Amplificateur opérationnel idéal
• i+ = i− = 0 ; régime linéaire V+ = V− ; saturation ± Vsat.
• Inverseur vs = − (R2/R1) ve ; non inverseur vs = (1 + R2/R1) ve ; suiveur vs = ve ; sommateur vs = − R (v1/R1 + v2/R2).

## Conseils
• Toujours convertir dans les unités SI (m, kg, s, C, F, rad).
• Vérifier le signe d'un travail et la vraisemblance d'un résultat (rendement < 1, |vs| ≤ Vsat).""",
questions=[
(1, "L'unité de la puissance est :", "le watt (W)", "le joule (J)", "le newton (N)", "le kilowattheure (kWh)",
 "La puissance (énergie par unité de temps) s'exprime en watts ; le kWh est une unité d'énergie."),
(2, "Un objet de 3 kg monte de 4 m (g = 10 N/kg). Le travail de son poids est :", "− 120 J", "+ 120 J", "− 12 J", "+ 7 J",
 "W(P) = m g (zA − zB) = 3 × 10 × (− 4) = − 120 J."),
(2, "Un solide de 0,5 kg se déplace à 4 m/s. Son énergie cinétique vaut :", "4 J", "1 J", "2 J", "8 J",
 "Ec = ½ × 0,5 × 4² = 4 J."),
(3, "Une bille est lâchée sans vitesse d'une hauteur de 0,45 m (g = 10 N/kg, sans frottement). Sa vitesse au sol est :", "3 m/s", "9 m/s", "4,5 m/s", "0,9 m/s",
 "Conservation de Em : v = √(2 g h) = √(2 × 10 × 0,45) = √9 = 3 m/s."),
(2, "On chauffe 500 g d'eau de 20 °C à 60 °C (ceau = 4 185 J·kg⁻¹·K⁻¹). La chaleur reçue est :", "83 700 J", "167 400 J", "125 550 J", "2 092 J",
 "Q = 0,5 × 4 185 × 40 = 83 700 J."),
(2, "Si l'on triple la distance entre deux charges ponctuelles, la force de Coulomb est :", "divisée par 9", "divisée par 3", "multipliée par 3", "multipliée par 9",
 "F est proportionnelle à 1 / r² : (3r)² = 9 r²."),
(3, "Un proton (charge e) partant du repos est accéléré sous une tension de 500 V. Son énergie cinétique finale vaut :", "8·10⁻¹⁷ J", "500 J", "3,2·10⁻²² J", "1,6·10⁻¹⁹ J",
 "Ec = e U = 1,6·10⁻¹⁹ × 500 = 8·10⁻¹⁷ J (500 eV)."),
(2, "Un générateur (E = 6 V ; r = 1 Ω) alimente un conducteur ohmique de 2 Ω. L'intensité du courant est :", "2 A", "3 A", "6 A", "1,5 A",
 "Pouillet : I = 6 / (1 + 2) = 2 A."),
(3, "Un condensateur de 20 µF est chargé sous 50 V. L'énergie emmagasinée vaut :", "0,025 J", "0,05 J", "5·10⁻⁴ J", "1·10⁻³ J",
 "W = ½ C u² = ½ × 20·10⁻⁶ × 50² = 0,025 J."),
(3, "Un montage inverseur a R1 = 5 kΩ et R2 = 15 kΩ ; on applique ve = − 1 V. La tension de sortie est :", "+ 3 V", "− 3 V", "+ 4 V", "− 0,33 V",
 "vs = − (R2 / R1) ve = − 3 × (− 1) = + 3 V."),
(4, "Un disque homogène de 1 kg et de rayon 0,2 m tourne autour d'un axe perpendiculaire à son plan passant par un point de sa périphérie. Son moment d'inertie est :", "0,06 kg·m²", "0,02 kg·m²", "0,04 kg·m²", "0,08 kg·m²",
 "Huygens : J = ½ m R² + m R² = 0,02 + 0,04 = 0,06 kg·m²."),
(4, "Une grue soulève à vitesse constante une charge de 200 kg sur 15 m en 30 s (g = 10 N/kg). La puissance moyenne de la force de levage est :", "1 000 W", "100 W", "30 000 W", "9 000 W",
 "W = m g h = 200 × 10 × 15 = 30 000 J ; P = 30 000 / 30 = 1 000 W."),
]),
]
