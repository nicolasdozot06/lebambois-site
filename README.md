# Le Bambois – ébauche du nouveau site

Site statique (HTML/CSS/JS), déployé sur Render.

## Générer les pages
- `python3 gen.py` : toutes les pages (accueil, carte, salons, histoire, logements, contact, journal, 404, sitemap)
- `python3 carnet_build.py` : le carnet du chef (`/carnet/`), à partir de `src/carnet-src.html`
- Mise en ligne : Render lance `build.sh` (récupération des photos) puis publie le dossier.
- Le jour de la bascule sur lebambois.be : mettre `EN_LIGNE = True` dans `gen.py` (un seul réglage : adresse du site + référencement), relancer les deux scripts.
- L'accueil est un sommaire : le grand visuel, puis six thèmes qui ouvrent chacun leur page. Ils se règlent dans la liste `THEMES` de `gen.py` (adresse, titre, phrase, photo). Le détail vit dans les pages, pas sur l'accueil.
- `js/z.js` : l'affichage à 85 % sur ordinateur n'est gardé que dans les navigateurs qui le gèrent correctement (Chrome, Edge…) ; ailleurs (Safari) le site reste à 100 %.
