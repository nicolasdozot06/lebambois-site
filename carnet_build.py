#!/usr/bin/env python3
"""Construit /carnet/index.html (le carnet du chef) à partir de src/carnet-src.html,
aux couleurs du site, avec un mode intégré (?embed et ?embed=mini) pour la carte et l'accueil."""
import re, os, html, json
from gen import SITE, NOINDEX, MAJ, PLATS, RESTO_ID, WEBSITE_ID, DIMS  # réutilise les réglages du site
s = open("src/carnet-src.html").read()

# --- en-tête HTML
robots = '<meta name="robots" content="noindex, follow">' if NOINDEX else '<meta name="robots" content="index, follow, max-image-preview:large">'
desc = "Le carnet du chef du Bambois : chaque plat de la carte dessiné au crayon et à l'aquarelle, avec ses ingrédients annotés à la main."
URL = SITE + "/carnet/"
TITRE = "Le carnet du chef · Le Bambois – Chez Georgette"
IW, IH = DIMS["bambois_hero"]
ALT = "Le restaurant Le Bambois – Chez Georgette, au bord du lac de Bambois"
NB = sum(len(i) for _, i in PLATS)
LD = [
 {"@context": "https://schema.org", "@type": "CollectionPage", "@id": URL + "#webpage", "url": URL, "name": TITRE, "description": desc, "inLanguage": "fr-BE",
  "isPartOf": {"@id": WEBSITE_ID}, "about": {"@id": RESTO_ID}, "dateModified": MAJ,
  "primaryImageOfPage": {"@type": "ImageObject", "url": SITE + "/img/lg/bambois_hero.webp", "width": IW, "height": IH},
  "speakable": {"@type": "SpeakableSpecification", "cssSelector": ["h1", ".after h2", ".pts span"]},
  "mainEntity": {"@type": "ItemList", "name": "Les croquis des plats de la carte", "numberOfItems": NB, "itemListElement": [
     {"@type": "ListItem", "position": k + 1, "name": n, "url": f"{URL}#{i}"} for k, (i, n, d, p) in enumerate(x for _, its in PLATS for x in its)]}},
 {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
     {"@type": "ListItem", "position": 1, "name": "Accueil", "item": SITE + "/"}, {"@type": "ListItem", "position": 2, "name": "La carte", "item": SITE + "/carte/"},
     {"@type": "ListItem", "position": 3, "name": "Le carnet du chef", "item": URL}]}]
LDS = "".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>\n' for x in LD)
E = html.escape
s = re.sub(r'<title>.*?</title>', '<title>Le carnet du chef · Le Bambois – Chez Georgette</title>', s)
s = re.sub(r'<meta name="claude:search"[^>]*>', f'<meta name="description" content="{html.escape(desc)}">\n{robots}\n<link rel="canonical" href="{URL}">\n<link rel="alternate" hreflang="fr-BE" href="{URL}">\n<link rel="alternate" hreflang="x-default" href="{URL}">\n<meta property="og:type" content="website">\n<meta property="og:locale" content="fr_BE">\n<meta property="og:site_name" content="Le Bambois – Chez Georgette">\n<meta property="og:title" content="{E(TITRE)}">\n<meta property="og:description" content="{E(desc)}">\n<meta property="og:url" content="{URL}">\n<meta property="og:image" content="{SITE}/img/lg/bambois_hero.webp">\n<meta property="og:image:width" content="{IW}">\n<meta property="og:image:height" content="{IH}">\n<meta property="og:image:alt" content="{E(ALT)}">\n<meta name="twitter:card" content="summary_large_image">\n<meta name="twitter:title" content="{E(TITRE)}">\n<meta name="twitter:description" content="{E(desc)}">\n<meta name="twitter:image" content="{SITE}/img/lg/bambois_hero.webp">\n<meta name="twitter:image:alt" content="{E(ALT)}">\n<meta name="geo.region" content="BE-WNA">\n<meta name="geo.placename" content="Fosses-la-Ville">\n<link rel="sitemap" type="application/xml" href="/sitemap.xml">\n{LDS}<link rel="icon" type="image/webp" href="/img/logo.webp">\n<meta name="theme-color" content="#171513">', s)
s = s.replace('family=Caveat:wght@500;700&family=Fraunces:opsz,wght@9..144,400;9..144,500&family=Instrument+Sans:wght@400;500;600',
              'family=Caveat:wght@500;700&family=Cormorant+Garamond:ital,wght@0,400;0,500;1,400;1,500&family=Jost:wght@300;400;500')
s = s.replace('"Instrument Sans"', 'Jost').replace('Fraunces,', '"Cormorant Garamond",')
# palette du site
s = s.replace('--bg:#14231c', '--bg:#171513').replace('--acc:#e2755c', '--acc:#c59d5f').replace('rgba(226,117,92,.14)', 'rgba(197,157,95,.16)')
# rough.js hébergé sur le site
s = s.replace('https://cdn.jsdelivr.net/npm/roughjs@4.6.6/bundled/rough.js', '/js/rough.js')

# --- bandeau : logo du site + retour à la carte
s = re.sub(r'<div class="logo serif">Le Bambois<small>.*?</small></div>\s*<div class="tag">Démo · le carnet du chef</div>',
  '<a class="logo serif" href="/" style="text-decoration:none;display:flex;align-items:center;gap:14px"><img src="/img/logo.webp" alt="" width="52" height="52" style="filter:invert(1)">'
  '<h1 class="pg">Le carnet du chef <small>Le Bambois – Chez Georgette · chaque plat, dessiné à la main</small></h1></a>'
  '<a class="tag" href="/carte/" style="text-decoration:none">← Retour à la carte</a>', s, flags=re.S)

# --- texte sous le carnet (version publique, sans « démo »)
s = re.sub(r'<section class="after">.*?</section>', '''<section class="after">
 <h2>Le carnet du chef</h2>
 <div class="pts">
  <div><b>Toute la carte, à la main</b><span>Des entrées aux desserts, chaque assiette se dessine sous vos yeux : le trait au crayon, puis l'aquarelle, puis les notes du chef.</span></div>
  <div><b>Ce qu'il y a dans l'assiette</b><span>Les annotations vous disent ce qui compose le plat avant de le commander.</span></div>
  <div><b>Une table vous attend</b><span><a href="/carte/" style="color:var(--acc)">Voir la carte complète</a> · <a href="/#reserver" style="color:var(--acc)">Réserver une table</a></span></div>
 </div>
 __LISTE__
 <p class="note">Croquis d'illustration : le dressage réel peut varier selon la saison et l'arrivage. Les prix sont ceux de la carte en vigueur.</p>
</section>''', s, flags=re.S)
LISTE = f'<details class="tous-d"><summary><h2 class="tous">Les {NB} croquis du carnet</h2><span>Voir la liste</span></summary>\n <p class="tous-intro">Tous les plats de <a href="/carte/">la carte du Bambois</a>, restaurant au bord du lac de Bambois à Fosses-la-Ville. Choisissez un plat pour voir son croquis se dessiner.</p>\n <div class="tous-grid">' + "".join(
    f'<div><h3>{E(sec)}</h3><ul>' + "".join(f'<li><a href="#{i}">{E(n)}</a><span>{p.replace(".", ",")} €</span></li>' for i, n, d, p in its) + '</ul></div>' for sec, its in PLATS) + '</div>\n <p class="tous-liens"><a href="/">Accueil</a> · <a href="/carte/">La carte</a> · <a href="/lieu/">Les salons</a> · <a href="/histoire/">Notre histoire</a> · <a href="/contact/">Contact &amp; accès</a></p></details>'
s = s.replace('__LISTE__', LISTE, 1)
s = s.replace('<html lang="fr">', '<html lang="fr-BE">', 1)
# un seul h1 (le titre de la page) : le nom du plat devient un h2 de même apparence
assert '<h1 id="name"></h1>' in s
s = s.replace('<h1 id="name"></h1>', '<h2 id="name" class="nom"></h2>', 1)
# place réservée aux menus et au texte avant leur remplissage (évite que la page « saute » au chargement)
s = s.replace('</style>', '#cats{min-height:50px}#menu{min-height:56px}\n@media(max-width:1039px){html:not(.embed) .txt{min-height:254px}}\n</style>', 1)
s = s.replace('</style>', 'h1.pg{font-size:inherit;font-weight:inherit;line-height:inherit;margin:0}\n.txt h2.nom{font-size:clamp(26px,3.6vw,42px);margin:4px 0 8px}\n</style>', 1)
s = s.replace('</style>', '''.tous-d{margin-top:56px;border-top:1px solid var(--line);border-bottom:1px solid var(--line)}
.tous-d summary{list-style:none;cursor:pointer;display:flex;align-items:center;justify-content:space-between;gap:16px;padding:18px 0}
.tous-d summary::-webkit-details-marker{display:none}
.tous-d summary span{font-size:12px;letter-spacing:.18em;text-transform:uppercase;color:var(--acc);white-space:nowrap}
.tous-d[open] summary span{display:none}
.tous-d[open]{padding-bottom:26px}
.after h2.tous{margin:0;font-size:clamp(22px,3vw,30px)}
body{font-variant-numeric:lining-nums}
html:not(.embed){background:var(--bg);overscroll-behavior-y:none}
.tous-intro{color:var(--soft);max-width:70ch;margin-top:10px}.tous-intro a,.tous-liens a{color:var(--acc)}
.tous-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(260px,100%),1fr));gap:26px 40px;margin-top:26px;max-width:1300px}
.tous-grid h3{font-family:"Cormorant Garamond",serif;font-weight:500;font-size:21px;margin:0 0 8px;color:var(--acc)}
.tous-grid ul{list-style:none;margin:0;padding:0}.tous-grid li{display:flex;justify-content:space-between;gap:14px;padding:5px 0;border-bottom:1px solid var(--line);font-size:15px}
.tous-grid li a{color:inherit;text-decoration:none}.tous-grid li a:hover,.tous-grid li a:focus-visible{color:var(--acc);text-decoration:underline}
.tous-grid li span{color:var(--soft);white-space:nowrap;font-variant-numeric:lining-nums}
.tous-liens{margin-top:30px;font-size:14px;color:var(--soft)}
</style>''', 1)


# --- rythme « simultané lent » (validé sur la maquette) : tous les éléments d'une étape se dessinent ensemble, durée 6,5 s
SIM = r"""
function simultane(target){
  const all=[...lines,...washes,...texts];if(!all.length)return target;
  const B=[0,.16,.555,.6,.78,1.0001],K=[1,.12,.25,.15,.35];
  const ph=B.slice(0,-1).map(()=>({els:[],len:0}));
  all.forEach(x=>{let j=B.findIndex((b,k)=>x.a>=b&&x.a<B[k+1]);if(j<0)j=4;const o=(x.a-B[j])*K[j],L=x.b-x.a;x._o=o;x._L=L;ph[j].els.push(x);ph[j].len=Math.max(ph[j].len,o+L)});
  let t=0;ph.forEach(P=>{P.start=t;t+=P.len});
  if(D&&D.caps)D.caps=D.caps.map(([c,l])=>{if(c>=1)return[c,l];let j=B.findIndex((b,k)=>c>=b&&c<B[k+1]);if(j<0)j=4;return[(ph[j].start+Math.min((c-B[j])*K[j],ph[j].len))/t,l]});
  ph.forEach(P=>P.els.forEach(x=>{x.a=(P.start+x._o)/t;x.b=(P.start+x._o+x._L)/t}));
  return Math.max(Math.round(t*9000),target);
}
"""
assert '/9000' in s and 'd.build(kit());' in s and 'function render(p){' in s
s = s.replace('/9000', '/(window.__DUR||6500)')
s = s.replace('d.build(kit());', 'd.build(kit());window.__DUR=simultane(6500);')
s = s.replace('function render(p){', SIM + 'function render(p){', 1)


# --- polices hébergées sur le site, en-têtes de sécurité, repères d'accessibilité
s = re.sub(r'<link rel="preconnect" href="https://fonts\.(googleapis|gstatic)\.com"[^>]*>\s*', '', s)
s = re.sub(r'<link rel="stylesheet" href="https://fonts\.googleapis\.com/css2[^"]*">', '<link rel="stylesheet" href="/fonts/fonts.css">', s)
assert 'fonts.googleapis' not in s, 'police Google restante'
CSP = "default-src 'self'; script-src 'self' 'unsafe-inline'; style-src 'self' 'unsafe-inline'; img-src 'self' data:; font-src 'self'; connect-src 'self'; frame-src 'self'; object-src 'none'; base-uri 'self'; upgrade-insecure-requests"
s = s.replace('<meta charset="utf-8">', '<meta charset="utf-8">\n<meta http-equiv="Content-Security-Policy" content="' + CSP + '">\n<meta name="referrer" content="strict-origin-when-cross-origin">\n<script>(function(){if(top!==self){try{void top.location.href}catch(e){top.location=self.location.href}}})();</script>', 1)
assert 'Content-Security-Policy' in s
s = s.replace('<section class="scroll" id="scroll">', '<main id="contenu"><section class="scroll" id="scroll">', 1)
s = re.sub(r'(<section class="after">.*?</section>)', r'\1</main>', s, count=1, flags=re.S)
s = s.replace('<p class="note">Croquis d\'illustration', '<p class="note"><a href="/mentions-legales/" style="color:inherit">Mentions légales</a> · Site conçu et réalisé par Nicolas Dozot.<br>Croquis d\'illustration', 1)
s = s.replace('</style>', 'a.logo,a.logo:visited{color:var(--ink,#f3ede2)}\n@media(max-width:600px){header a.tag{display:inline-block!important;font-size:12px;padding:6px 10px}a.logo small{display:none}a.logo img{width:38px;height:38px}}\n</style>', 1)


# --- vitesse : rough.js chargé juste avant le script principal (plus en tête de page) + préchargement des polices
s = s.replace('<script src="/js/rough.js"></script>', '', 1)
_m = s.index('</main>')
_k = s.index('<script', _m)
s = s[:_k] + '<script src="/js/rough.js"></script>\n' + s[_k:]
s = s.replace('<link rel="stylesheet" href="/fonts/fonts.css">', '<link rel="preload" href="/fonts/cormorant-garamond-latin-500-normal.woff2" as="font" type="font/woff2" crossorigin>\n<link rel="preload" href="/fonts/jost-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>\n<link rel="preload" href="/fonts/caveat-latin-500-normal.woff2" as="font" type="font/woff2" crossorigin>\n<link rel="stylesheet" href="/fonts/fonts.css">', 1)

# --- mode intégré
embed = '''<style>
.price{font-variant-numeric:lining-nums;font-feature-settings:\"lnum\" 1}
html.embed .stage{position:static;height:100svh;padding:10px 14px}
html.embed header,html.embed .menu,html.embed .after{display:none!important}
html.embed body{background:transparent;overflow:hidden}
html.mini .txt{display:none}
html.mini .main{grid-template-columns:1fr!important}
html.mini .stage{--chrome:14px!important;padding:6px!important}
</style>
<script>(function(){var q=new URLSearchParams(location.search).get('embed');if(q!==null){document.documentElement.classList.add('embed');if(q==='mini')document.documentElement.classList.add('mini');}})();</script>
'''
# --- Le croquis se dessine tout seul, du début à la fin, dès qu'il est à l'écran (demande du client).
#     Le défilement de la page ne pilote plus le dessin : on ne peut ni l'arrêter ni le faire reculer.
#     À la fin, le bouton permet seulement de le revoir.
def _swap(old, new):
    global s
    assert s.count(old) == 1, (s.count(old), old[:60])
    s = s.replace(old, new, 1)
_swap("let D=null,cur=-1,t0=0,play=null,held=null;", "let D=null,cur=-1,play=null,fini=false,vu=!('IntersectionObserver' in window);\nconst pb=$('play'),etat=()=>{pb.disabled=!fini;pb.textContent=fini?'Revoir le dessin':'Le croquis se dessine…'};")
_swap("cur=-1;play=null;held=null;t0=performance.now();if(!reduce)scrollTo(0,0)}", "cur=-1;play=null;fini=false;etat();scrollTo(0,0)}")
s, _n = re.subn(r"const sprog=\(\)=>\{.*?\};\nfunction target\(now\)\{.*?\(now-t0\)/1600\)\}",
    "function target(now){\n if(!vu)return 0;\n if(play===null)play=now+350;\n const q=(now-play)/(window.__DUR||6500);\n if(q>=1){if(!fini){fini=true;etat()}return 1}\n return q<0?0:q}", s, flags=re.S)
assert _n == 1, _n
_swap("$('play').addEventListener('click',()=>{held=null;play=performance.now()});", "pb.addEventListener('click',()=>{if(fini){fini=false;etat();play=performance.now()+150}});\nif(!vu)new IntersectionObserver((e,o)=>{if(e.some(x=>x.isIntersecting)){vu=true;o.disconnect()}},{threshold:.3}).observe(document.querySelector('.paper'));")
_swap('<button class="btn" id="play">Dessiner le plat</button>', '<button class="btn" id="play" disabled>Le croquis se dessine…</button>')
_swap('    <p class="hint">Faites défiler la page : le croquis se trace sous vos yeux.</p>\n', '')
s, _n = re.subn(r"\.scroll\{height:[^}]*\}", ".scroll{height:auto}", s, count=1); assert _n == 1
_swap(".stage{position:sticky;top:0;", ".stage{position:static;")
s = s.replace('</style>', '.btn:disabled{opacity:.6;cursor:default}\n.btn:disabled:hover{border-color:var(--line)}\n#play{min-width:13.5em}\n</style>', 1)
assert "sprog" not in s and "held" not in s.split("<script>")[-1], "restes de l'ancien pilotage par défilement"

# Safari : une zone de découpe vide n'y masque rien, donc toutes les annotations s'affichaient d'un coup dès le début.
# Chaque annotation reste donc cachée tant que son écriture n'a pas commencé ; elle s'écrit ensuite comme ailleurs.
_swap("texts.push({r,w,a:t0+(t1-t0)*.3+u*i,b:t0+(t1-t0)*.3+u*(i+1)})", "texts.push({r,w,e:t,a:t0+(t1-t0)*.3+u*i,b:t0+(t1-t0)*.3+u*(i+1)})")
_swap("for(const t of texts)t.r.setAttribute('width',(t.w*clamp((p-t.a)/(t.b-t.a))).toFixed(1));", "for(const t of texts){const q=clamp((p-t.a)/(t.b-t.a));t.r.setAttribute('width',(q>0?Math.max(1,t.w*q):0).toFixed(1));t.e.style.visibility=q>0?'visible':'hidden'}")

_r = "const reduce=matchMedia('(prefers-reduced-motion: reduce)').matches;"
assert _r in s
s = s.replace(_r, "const reduce=false;", 1)
s, _n = re.subn(r"@media ?\(prefers-reduced-motion: ?reduce\)\{(?:[^{}]*\{[^{}]*\})*\}\n?", "", s)
assert _n == 2, _n
s = s.replace("addEventListener('hashchange',()=>show(location.hash.slice(1)));", "addEventListener('hashchange',()=>show(location.hash.slice(1)));document.addEventListener('click',e=>{const a=e.target.closest('.tous-grid a');if(a)scrollTo({top:0,behavior:reduce?'auto':'smooth'})});", 1)
assert ".tous-grid a" in s
s = s.replace('</head>', embed + '</head>', 1) if '</head>' in s else s.replace('<body>', embed + '<body>', 1)

# --- taille du dessin selon la place réellement disponible
TAILLES = '''<style>
/* page complète en une colonne (téléphone, tablette) : le dessin prend la largeur, sans dépasser un écran de haut */
@media(max-width:1039px){
html:not(.embed) .stage{height:auto}
html:not(.embed) .main{align-content:start;padding-top:8px}
html:not(.embed) .paper{width:min(100%,calc((100svh - 28px)*1.4634))}
}
/* fenêtre intégrée (carte) : ni en-tête ni menus, donc toute la place pour le dessin et son texte */
html.embed:not(.mini) body{overflow:hidden auto;overscroll-behavior:contain}
html.embed .stage{--chrome:300px}
html.embed .main{gap:14px}
@media(min-width:1040px){html.embed .stage{--chrome:44px}}
@media(max-height:560px){html.embed:not(.mini) #desc{display:none}html.embed:not(.mini) .stage{--chrome:226px}}
/* fenêtre minuscule (très fort zoom) : le dessin garde une taille lisible et la fenêtre défile */
html.embed:not(.mini) .paper{min-width:min(100%,210px)}
/* fenêtre large mais basse (téléphone tenu en paysage) : dessin à gauche, texte à droite */
@media(max-height:430px) and (min-width:520px) and (max-width:1039px){
html.embed:not(.mini) .stage{--chrome:26px}
html.embed:not(.mini) .main{grid-template-columns:auto minmax(170px,1fr);gap:22px}
html.embed:not(.mini) .paper{width:min(60vw,calc((100svh - var(--chrome))*1.4634))}
html.embed:not(.mini) .txt h2.nom{font-size:22px}
}
</style>
'''
s = s.replace('</head>', TAILLES + '</head>', 1)
# Safari sur iPhone : deux fines bandes fixes, sombres, contre le haut et le bas de l'écran ; il y prend la couleur pleine de ses barres
# (voir le README). Uniquement sur la page complète du carnet, pas dans les fenêtres intégrées.
BORDS = '''<style>
.bord{display:none;position:fixed;left:0;right:0;height:14px;z-index:30;background:#171513;pointer-events:none}
.bord.haut{top:-8px}.bord.bas{bottom:-8px}
@supports (-webkit-touch-callout:none){@media (max-width:767px){html:not(.embed) .bord{display:block}}}
</style>
'''
s = s.replace('</head>', BORDS + '</head>', 1)
assert s.count('</body>') == 1
s = s.replace('</body>', '<div class="bord haut" aria-hidden="true"></div><div class="bord bas" aria-hidden="true"></div>\n</body>', 1)

# --- écrans d'ordinateur : affichage à 85 % hors mode intégré (hauteurs vh compensées)
def _zvh(m):
    return re.sub(r'(?<![\w.])(\d+(?:\.\d+)?)(s?vh)\b', r'calc(\1\2/var(--z))', m.group(0))
s = re.sub(r'<style>.*?</style>', _zvh, s, flags=re.S)
s = s.replace('</head>', '<style>:root{--z:1}@media (min-width:1024px){:root:not(.embed){zoom:.85;--z:.85}:root.sans-zoom{zoom:1;--z:1}}</style>\n<script src="/js/z.js"></script>\n</head>', 1)
os.makedirs("carnet", exist_ok=True)
open("carnet/index.html", "w").write(s)
print("carnet ok", len(s))
