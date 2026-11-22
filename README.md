# CreaLife

Jeu de vie artificielle inspiré de la série *Creatures*, conçu pour le mobile (Godot 4, GDScript).
Tout le contenu est original : aucun fichier ni code du jeu Creatures n'est utilisé.

## État actuel : un élevage de chats

### Graphismes (pixel art, style Stardew Valley)

- **Chats** : un chat gris de profil généré par **PixelLab**, avec 11
  animations dessinées image par image (`art/pixellab`) : repos, marche,
  assis, toilette, manger, renifler, s'accroupir, colère, miauler (bâiller),
  couché pour dormir, saut sur le trampoline. `tools/build_cat_pixellab.py`
  les cadre et calcule des masques (position sur le corps, extrémités,
  blanc, plaques) ;
  un shader colore chaque chat selon ses gènes. **Rayures** calculées sur
  le corps et déformées par du bruit : ondulées, irrégulières et uniques à
  chaque chat (maquereau, marbré, moucheté, tiqueté ; bracelets aux pattes,
  anneaux à la queue, « M » sur le front). Marche calée sur la vitesse,
  clignement des yeux, demi-tour adouci. Affichés nets, à ×3.
- **Maison en coupe** : chambre, cuisine, salle de jeux, salle
  d'apprentissage, entrée, puis le **jardin** (pommier, potager, mare) et un
  fond lointain en parallaxe. `tools/build_decor_pixel.py`.
- **Objets** : gamelle (pleine ou vide), pelote, trampoline, boîte à
  musique, graine, pousse, plante, papillon, oiseau, souris, eau ; dérivés :
  lys (fleurs blanches), herbe à chat (feuillage gris-vert, épis mauves),
  pâtée, croquettes ; prêts pour plus tard : pomme, carotte, panier.
  `tools/build_objects_pixel.py`.

### Génétique du pelage (réelle, mendélienne)

- Deux allèles par gène, un de chaque parent, dominants ou récessifs.
- Noir, chocolat, cannelle et leurs dilutions (bleu, lilas, faon) ; roux
  et crème liés à l'X (écaille de tortue et calico presque toujours
  femelles).
- Tigré ou uni ; maquereau, classique, moucheté, tiqueté ; argenté/smoke.
- Colourpoint siamois : yeux bleus, extrémités qui foncent au froid,
  chatons pâles.
- Blanc : panachure (bicolore, arlequin, van) ou blanc dominant ; blancs
  aux yeux bleus sourds.
- Poil long (récessif), queue courte Manx (gène présent, pas encore
  dessiné), traits continus (tête, yeux, roux, blanc, contraste).
- Chaque chaton d'une portée a son propre mélange.

### Vie, cerveau et langage

- 36 substances et 6 organes, vie d'environ 10 h de jeu en 5 stades.
- Cerveau à lobes qui apprend par récompense et punition (caresser,
  gronder) ; l'âge règle la vitesse d'apprentissage.
- Langage : noms, verbes, besoins appris en écoutant, en regardant ou à
  l'écran ; ordres compris à proportion des mots connus ; ils parlent
  (bulles) et se transmettent leurs mots.
- Tempéraments héréditaires : curiosité (va devant l'écran, apprend
  mieux), espièglerie (va jouer), instinct parental.
- **Caractère** héréditaire : sociabilité (besoin de compagnie, câlins,
  ronronne ; un indépendant donne un coup de patte si on le câline trop),
  audace (un peureux s'enfuit devant ce qui l'effraie), agressivité (les
  bagarreurs cherchent querelle aux adultes de même sexe), énergie
  (fatigue, vitesse). **Amitiés et rivalités** : se parler, dormir côte à
  côte, s'accoupler rapproche ; les coups font des rivaux ; on va plus
  volontiers vers ses amis. Résumé dans le panneau, détail dans
  Observer → Famille.
- Climat : jour et nuit, saisons, météo, température ressentie ; la
  maison est tempérée.

### Famille et élevage

- Accouplements espacés, refus respectés ; gestation de 25 min puis
  **portée de 1 à 5 chatons**.
- **Allaitement** : les bébés tètent collés à leur mère et la suivent ;
  sevrage au stade enfant. Les parents apportent à manger et parlent aux
  petits.
- **Demandes d'adoption** : des familles cherchent un chat selon le
  pelage, le sexe, l'âge, le caractère ou les mots connus ; on choisit qui
  leur confier, la chatterie gagne de la réputation.
- Population maximale de 14 chats ; les naissances équilibrent les sexes.
- **Nourriture de chat** : distributeur de croquettes en cuisine (il se
  remplit seul, le pousser en donne plus), gamelle d'eau et mare, **pâtée**
  donnée par le joueur (3 portions, une revient toutes les 10 min),
  **proies** au jardin (souris qui fuient, oiseaux qui s'envolent) avec un
  **instinct de chasse** héréditaire. **Goûts** héréditaires : chaque
  aliment fait plus ou moins plaisir, le cerveau apprend ce qu'il préfère
  (affiché dans le panneau). Le foie fabrique du glucose à partir des
  protéines (carnivore). Réflexe de survie : affamé, un chat mange ce qu'il
  voit ou part chercher. On dort mieux dans la chambre.

### Écosystème du jardin

- **Plantes** : une graine tombe de temps en temps au jardin (moins en
  hiver), germe en quelques minutes, devient pousse puis plante (une
  demi-heure à une heure en tout). L'hiver, elles fanent (brunies) ; elles
  repoussent au printemps. Dix au plus. Trois sortes : plante ordinaire,
  **herbe à chat**, **lys**. Les chats aiment les renifler (instinct).
- **Herbe à chat** : un chat adulte sensible qui la renifle ou la mâche est
  grisé une minute et demie (plus d'ennui, il joue avec ce qu'il trouve,
  petite récompense), puis s'en lasse 25 min. Environ un chat sur trois y
  est insensible : c'est héréditaire (deux allèles dans le gène « gout »,
  sensibilité dominante, visibles dans l'onglet Gènes : S/S, S/i, i/i). Les
  chatons n'y réagissent pas.
- **Lys** (toxique) : le manger rend malade (toxines, douleur) sans tuer un
  adulte. Le cerveau est puni pour « manger une plante » poussé par le
  besoin du moment, et le chat garde un **dégoût** du lys (quelques heures) :
  il ne cherche plus à en manger (il peut encore le renifler).
- **Papillons** : le jour, aux beaux jours, surtout près des fleurs. Les
  chats espiègles et chasseurs leur courent après : c'est un jeu, pas un
  repas ; touché, le papillon s'envole.
- **Souris** : elles font des petits lentement (huit au plus au jardin) ;
  si les chats chassent beaucoup, elles se raréfient, et quand il n'en reste
  presque plus, une arrive parfois d'ailleurs. Une proie attrapée et pas
  mangée disparaît au bout de 10 min. Les oiseaux passent comme avant.
- Nouveau mot : **plante** (aussi compris : herbe, fleur, lys, graine), montré
  par l'écran de la salle d'apprentissage ; « papillon » désigne une proie.

## Feuille de route

Cap : un **vrai jeu d'élevage de chats**. La génétique réelle et des chats
qui apprennent restent le cœur du jeu.

Décisions prises :
- **Argent** : gagné avec les adoptions (puis les expositions), dépensé
  au magasin, chez le vétérinaire et pour acquérir des chats.
- **Langage simplifié** : plus de vocabulaire ni de bulles de mots ; un chat
  apprend **son nom et quelques ordres** (viens, non, descends...),
  miaule, ronronne, crache. Le cerveau qui apprend reste. La salle
  d'apprentissage devient une salle de dressage ; le critère d'adoption
  « mots connus » devient « obéissant ».

Étapes, dans l'ordre :

1. **Nouveau style des chats** — fait : sprites PixelLab (6 à 12 images
   par animation, toilette, saut). Reste : une version à poil long (les
   chats à poil long s'affichent pour l'instant à poil court), et des
   animations en plus selon les besoins (course, jeu, bébés).
2. **Interface refaite** dans le style pixel art : boutons plus petits,
   panneaux bois et papier, police pixel.
3. **Argent et magasin** : croquettes de plus ou moins bonne qualité (prix,
   goût, effet sur la santé), pâtée, litière, objets de confort (paniers,
   coussins), litière automatique, distributeur de croquettes, jouets.
4. **Soins par le joueur** : remplir les gamelles, changer les litières.
   Les chats font leurs besoins (déchets de la chimie) et apprennent la
   litière ; une litière sale stresse et rend malade. Distributeur et
   litière automatiques en confort payant.
5. **Langage simplifié** (voir plus haut).
6. **Chats de départ au choix** parmi une liste tirée au hasard ; refuge
   ou éleveur pour en acquérir d'autres plus tard.
7. **Maladies et vétérinaire** : maladies contagieuses (coryza, puces),
   héréditaires selon les lignées, système immunitaire existant ;
   diagnostic, soins, vaccins. Brossage des poils longs. Handicaps avec
   adaptation naturelle.
8. **Jouets et arbres à chats** (grimper, se percher, sauter), avec leurs
   animations.
9. **Outils d'éleveur** : stérilisation, test génétique, prédiction des
   portées, races reconnues, consanguinité ; expositions.
10. **Chatterie** : la réputation et l'argent débloquent des choses (étage
    avec escalier, meilleures familles).

Les animations s'ajoutent au fur et à mesure que les chats gagnent de
nouveaux comportements.

### Commandes

| Geste | Effet |
|---|---|
| Toucher une créature | La sélectionner (la caméra la suit) |
| Toucher la créature sélectionnée / **Caresser** | Récompense ce qu'elle est en train de faire |
| **Suivante** | Sélectionne la créature suivante |
| **Parler** | Ouvre le bandeau de paroles : toucher un mot le dit aussitôt ; une phrase s'écrit puis **Dire**. La créature sélectionnée (et ses voisines) l'entend |
| Bandeau ouvert : toucher un objet ou une autre créature | Le lui montre (flèche jaune) : elle le regarde 15 s, le temps de lui en dire le nom |
| Toucher l'écran de la salle d'apprentissage | Change ce qu'il montre (noms, verbes, besoins) |
| **Observer** | Chimie, cerveau, mots connus, gènes, famille de la créature sélectionnée |
| Bouton **Gronder** | Punit ce qu'elle fait (elle le fera moins dans cette situation) |
| Toucher le décor / bouton **Pâtée** | Donne de la pâtée (stock limité, qui revient) |
| Glisser | Déplace la caméra (**Suivre** pour la recentrer) |
| **x1 / x2 / x4 / x16** | Vitesse du temps |
| **Adoptions** | Les demandes des familles ; toucher un chat pour le leur confier |
| **Nouvelle lignée** | Apparaît si toutes les créatures sont mortes |
| **Menu** → **Recommencer** | Efface la partie et repart avec deux nouvelles créatures |

## Jouer sur Android (Galaxy S25 Ultra)

Une seule fois :

```sh
# Dans Termux
pkg install git
termux-setup-storage            # autorise l'accès au stockage partagé
mkdir -p ~/storage/shared/Godot
cd ~/storage/shared/Godot
git clone https://github.com/Ankool29/crealife.git
```

Puis dans l'appli **Godot Editor** (Play Store) : *Importer* → dossier
`Godot/crealife` → `project.godot`, et appuyer sur ▶.

Pour récupérer les mises à jour (projet fermé dans Godot), avec la
commande `majcl` installée dans Termux :

```sh
majcl
```

## Architecture

```
data/                 Catalogue des substances, souche de départ
src/sim/genetics/     Gènes typés, génome, croisement, mutations
src/sim/biology/      Substances, réactions, émetteurs, récepteurs,
                      organes, cycle de vie
src/sim/brain/        Cerveau à lobes, langage
src/sim/creature_sim.gd  Un chat : corps, chimie, cerveau, actions
src/sim/creature/     Ses modules : famille (accouplement, mise bas,
                      allaitement, soins), alimentation (goûts, chasse,
                      réflexe de survie), caractère (peur, amitiés),
                      jardin (herbe à chat, lys, papillons)
src/sim/world_sim.gd  Monde : maison, jardin, climat, objets
src/sim/world/        Climat, catalogue d'objets, écosystème du jardin
                      (plantes, papillons, souris)
src/sim/adoption.gd   Demandes d'adoption, réputation
src/save_store.gd     Sauvegarde sûre (fichier temporaire, copie de secours)
src/view/, src/ui/    Affichage (shader du pelage) et interface tactile
art/                  Planches pixel art d'origine (ChatGPT), ignorées par Godot
tools/                Souche de départ, découpe des chats, décors et objets (Python)
tests/                Tests de la simulation
```

Tests (sur PC ou Termux avec Godot en ligne de commande) :

```sh
godot --headless --script res://tests/test_sim.gd -- rapide   # ~20 s, à chaque modification
godot --headless --script res://tests/test_sim.gd             # tout, ~10 min (vies entières, générations)
```
