#!/usr/bin/env python3
"""Construit /carnet/index.html (le carnet du chef) à partir de src/carnet-src.html,
aux couleurs du site, avec un mode intégré (?embed et ?embed=mini) pour la carte et l'accueil."""
import re, os, html
from gen import SITE, NOINDEX  # réutilise les réglages du site
s = open("src/carnet-src.html").read()

# --- en-tête HTML
robots = '<meta name="robots" content="noindex, follow">' if NOINDEX else '<meta name="robots" content="index, follow, max-image-preview:large">'
desc = "Le carnet du chef du Bambois : chaque plat de la carte dessiné au crayon et à l'aquarelle, avec ses ingrédients annotés à la main."
s = re.sub(r'<title>.*?</title>', '<title>Le carnet du chef · Le Bambois – Chez Georgette</title>', s)
s = re.sub(r'<meta name="claude:search"[^>]*>', f'<meta name="description" content="{html.escape(desc)}">\n{robots}\n<link rel="canonical" href="{SITE}/carnet/">\n<meta property="og:title" content="Le carnet du chef · Le Bambois">\n<meta property="og:description" content="{html.escape(desc)}">\n<meta property="og:image" content="{SITE}/img/lg/bambois_hero.webp">\n<link rel="icon" type="image/webp" href="/img/logo.webp">\n<meta name="theme-color" content="#171513">', s)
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
  '<span>Le carnet du chef<small>Le Bambois – Chez Georgette · chaque plat, dessiné à la main</small></span></a>'
  '<a class="tag" href="/carte/" style="text-decoration:none">← Retour à la carte</a>', s, flags=re.S)

# --- texte sous le carnet (version publique, sans « démo »)
s = re.sub(r'<section class="after">.*?</section>', '''<section class="after">
 <h2>Le carnet du chef</h2>
 <div class="pts">
  <div><b>Toute la carte, à la main</b><span>Des entrées aux desserts, chaque assiette se dessine sous vos yeux : le trait au crayon, puis l'aquarelle, puis les notes du chef.</span></div>
  <div><b>Ce qu'il y a dans l'assiette</b><span>Les annotations vous disent ce qui compose le plat avant de le commander.</span></div>
  <div><b>Une table vous attend</b><span><a href="/carte/" style="color:var(--acc)">Voir la carte complète</a> · <a href="/#reserver" style="color:var(--acc)">Réserver une table</a></span></div>
 </div>
 <p class="note">Croquis d'illustration : le dressage réel peut varier selon la saison et l'arrivage. Les prix sont ceux de la carte en vigueur.</p>
</section>''', s, flags=re.S)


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
html.embed .scroll{height:auto}
.price{font-variant-numeric:lining-nums;font-feature-settings:\"lnum\" 1}
html.embed .stage{position:static;height:100svh;padding:10px 14px}
html.embed header,html.embed .menu,html.embed .hint,html.embed .after{display:none!important}
html.embed body{background:transparent;overflow:hidden}
html.mini .txt{display:none}
html.mini .main{grid-template-columns:1fr!important}
html.mini .stage{--chrome:40px!important}
</style>
<script>(function(){var q=new URLSearchParams(location.search).get('embed');if(q!==null){document.documentElement.classList.add('embed');if(q==='mini')document.documentElement.classList.add('mini');
var last='';setInterval(function(){var n=document.getElementById('name'),b=document.getElementById('play');if(n&&b&&n.textContent&&n.textContent+location.hash!==last){last=n.textContent+location.hash;setTimeout(function(){b.click()},300)}},250);}})();</script>
'''
s = s.replace('</head>', embed + '</head>', 1) if '</head>' in s else s.replace('<body>', embed + '<body>', 1)

# --- écrans d'ordinateur : affichage à 85 % hors mode intégré (hauteurs vh compensées)
def _zvh(m):
    return re.sub(r'(?<![\w.])(\d+(?:\.\d+)?)(s?vh)\b', r'calc(\1\2/var(--z))', m.group(0))
s = re.sub(r'<style>.*?</style>', _zvh, s, flags=re.S)
s = s.replace('</head>', '<style>:root{--z:1}@media (min-width:1024px){:root:not(.embed){zoom:.85;--z:.85}}</style>\n</head>', 1)
os.makedirs("carnet", exist_ok=True)
open("carnet/index.html", "w").write(s)
print("carnet ok", len(s))
