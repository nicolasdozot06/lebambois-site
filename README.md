# Le Bambois – ébauche du nouveau site

Site statique (HTML/CSS/JS), déployé sur Render.

## Générer les pages
- `python3 gen.py` : toutes les pages (accueil, carte, salons, histoire, logements, contact, journal, 404, sitemap)
- `python3 carnet_build.py` : le carnet du chef (`/carnet/`), à partir de `src/carnet-src.html`
- Mise en ligne : Render lance `build.sh` (récupération des photos) puis publie le dossier.
- Le jour de la bascule sur lebambois.be : mettre `EN_LIGNE = True` dans `gen.py` (un seul réglage : adresse du site + référencement), relancer les deux scripts.
