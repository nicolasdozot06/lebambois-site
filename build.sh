#!/usr/bin/env bash
# Récupère les photos (1920 px et 640 px) dans img/ au moment de la mise en ligne sur Render
set -e
mkdir -p img/lg img/sm
B="https://lebambois.be/_next/image?url=%2F"
get(){ # $1 chemin encodé  $2 nom de sortie
  curl -fsSL -H "Accept: image/webp" "${B}$1&w=1920&q=75" -o "img/lg/$2.webp"
  curl -fsSL -H "Accept: image/webp" "${B}$1&w=640&q=75"  -o "img/sm/$2.webp"
}
for f in bambois_hero cuisine salle_principale salle_principale2 salle_principale3 salle_principale4 salle_principale5 salle_principale6 \
         grande_salle grande_salle2 grande_salle3 grande_salle4 grande_salle5 petite_salle petite_salle2 deuxieme_petite_salle deuxieme_petite_salle2; do
  get "images%2Flebambois%2F$f.webp" "$f"
done
get "images%2Fpremathy%2Fdomaine-premathy.webp" "domaine-premathy"
get "uploads%2F4fe9fae5-098a-4cb3-baed-4c5a5f78c2d9.webp" "article-gourmandise"
get "uploads%2F6f7f6c09-b2d8-4b0d-b28d-40c79b52ab5d.webp" "article-reprend-vie"
curl -fsSL -H "Accept: image/webp" "${B}images%2Flogo-noir.webp&w=640&q=75" -o img/logo.webp
ls img/lg | wc -l

# Ne publier que le site : les fichiers de travail sont vidés (Render garde en ligne les anciens fichiers supprimés,
# on publie donc des fichiers vides à la place pour qu'aucun contenu de travail ne reste visible)
for f in gen.py carnet_build.py README.md render.yaml .gitignore build.sh src/*.html src/*.json dessins/*.md __pycache__/*.pyc; do
  if [ -f "$f" ]; then : > "$f"; fi
done
mkdir -p __pycache__ && : > __pycache__/gen.cpython-313.pyc
echo "Fichiers de travail vidés avant publication"
