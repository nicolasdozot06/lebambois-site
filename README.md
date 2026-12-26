# Le Bambois – ébauche du nouveau site

Site statique (HTML/CSS/JS), déployé sur Render.

## Générer les pages
- `python3 gen.py` : toutes les pages (accueil, carte, salons, histoire, logements, contact, journal, 404, sitemap)
- `python3 carnet_build.py` : le carnet du chef (`/carnet/`), à partir de `src/carnet-src.html`
- Mise en ligne : Render lance `build.sh` (récupération des photos) puis publie le dossier.
- Le jour de la bascule sur lebambois.be : mettre `EN_LIGNE = True` dans `gen.py` (un seul réglage : adresse du site + référencement), relancer les deux scripts.
- L'accueil est un sommaire : le grand visuel, puis six thèmes qui ouvrent chacun leur page. Ils se règlent dans la liste `THEMES` de `gen.py` (adresse, titre, phrase, photo). Le détail vit dans les pages, pas sur l'accueil.
- Safari sur iPhone et iPad (depuis iOS 26) colore sa barre du haut et la zone de sa barre d'adresse d'après la page : un élément fixe collé au bord lui donne une barre pleine de sa couleur ; sans élément fixe, la page se voit à travers, teintée par le fond de `<body>`. Règles à ne pas défaire : (1) une fenêtre fermée (menu, réservation) porte l'attribut `hidden`, donc n'est plus affichée du tout, sinon Safari la prend pour un élément fixe ; (2) rien de fixe en bas de l'écran, pour garder la transparence ; (3) le fond de page suit ce qui passe en bas de l'écran (`fond()` dans `site.js`, classe `fond-clair`), sauf tout en haut d'une page qui s'ouvre sur une photo, où il reste sombre ; (4) l'en-tête plein est opaque et change de couleur sans fondu sur téléphone, c'est lui qui colore la barre du haut. Ne pas ajouter de bande fixe « pour Safari » : essayé, elle apparaît comme un trait quand la barre se replie. La première photo de l'accueil dépasse le bas de l'écran de 5 rem sur téléphone, parce que Safari dessine la page sous sa barre flottante.
- Noms des plats : la référence est la carte du restaurant (lebambois.be/carte), mot pour mot (« Salade Caesar », « Pâte Crudaiola », « Boulette sauce tomate »…). Seules les fautes de frappe sont corrigées (bœuf, 350 g, risotto crémeux, sous-bois, céleri-rave). La carte (`src/carte-body.html`, `src/menu.json`) et les croquis (`src/carnet-src.html`) portent le même nom.
- `js/z.js` : l'affichage à 85 % sur ordinateur n'est gardé que dans les navigateurs qui le gèrent correctement (Chrome, Edge…) ; ailleurs (Safari) le site reste à 100 %.
