#!/usr/bin/env bash
# Récupère les photos du site actuel, redimensionnées (1920 px et 640 px), dans img/
set -e
mkdir -p img/lg img/sm
B="https://lebambois.be/_next/image?url=%2Fimages%2F"
get(){ # $1 chemin source (ex: lebambois%2Fcuisine.webp)  $2 nom de sortie
  curl -fsSL -H "Accept: image/webp" "${B}$1&w=1920&q=75" -o "img/lg/$2.webp"
  curl -fsSL -H "Accept: image/webp" "${B}$1&w=640&q=75"  -o "img/sm/$2.webp"
}
for f in bambois_hero cuisine salle_principale salle_principale2 salle_principale3 salle_principale4 salle_principale5 salle_principale6 \
         grande_salle grande_salle2 grande_salle3 grande_salle4 grande_salle5 petite_salle petite_salle2 deuxieme_petite_salle deuxieme_petite_salle2; do
  get "lebambois%2F$f.webp" "$f"
done
get "premathy%2Fdomaine-premathy.webp" "domaine-premathy"
curl -fsSL -H "Accept: image/webp" "${B}logo-noir.webp&w=640&q=75" -o img/logo.webp
ls -la img img/lg | head -40
