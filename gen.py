#!/usr/bin/env python3
"""Génère toutes les pages du site à partir des blocs de src/.
Lancer : python3 gen.py   (puis commit des fichiers générés)."""
import json, os, re, html

# UN SEUL RÉGLAGE : False = démo sur Render (non référencée), True = site en ligne sur lebambois.be
EN_LIGNE = False
SITE = "https://lebambois.be" if EN_LIGNE else "https://lebambois.onrender.com"
NOINDEX = not EN_LIGNE
MAJ = "2026-12-25"   # date de dernière mise à jour du contenu (sitemap, données structurées)
WEBSITE_ID = SITE + "/#website"
# dimensions réelles des images de partage (og:image)
DIMS = {"bambois_hero": (1920, 1279), "salle_principale": (1600, 1067), "salle_principale2": (1600, 1067), "salle_principale3": (1600, 1067),
        "salle_principale4": (1600, 1067), "grande_salle2": (1600, 1067), "domaine-premathy": (1920, 1077),
        "article-gourmandise": (1206, 801), "article-reprend-vie": (1920, 1920)}

def src(n): return open(f"src/{n}").read()
def esc(t): return html.escape(t, quote=True)

RESTO_ID = SITE + "/#restaurant"
HOURS = [
    {"@type": "OpeningHoursSpecification", "dayOfWeek": ["Tuesday", "Thursday", "Friday"], "opens": "11:00", "closes": "15:00"},
    {"@type": "OpeningHoursSpecification", "dayOfWeek": ["Tuesday", "Thursday", "Friday"], "opens": "18:00", "closes": "23:00"},
    {"@type": "OpeningHoursSpecification", "dayOfWeek": ["Wednesday", "Saturday", "Sunday"], "opens": "11:00", "closes": "23:00"},
]
RESTO = {
    "@context": "https://schema.org", "@type": "Restaurant", "@id": RESTO_ID,
    "name": "Le Bambois – Chez Georgette", "alternateName": ["Le Bambois", "Chez Georgette"],
    "description": "Restaurant de cuisine de terroir belge au bord du lac de Bambois, à Fosses-la-Ville (province de Namur), depuis 1967. Cuisine de saison, producteurs locaux, terrasse au bord du lac et salons privatisables jusqu'à 30 personnes.",
    "url": SITE + "/", "image": [SITE + "/img/lg/bambois_hero.webp", SITE + "/img/lg/salle_principale4.webp", SITE + "/img/lg/grande_salle2.webp"],
    "logo": SITE + "/img/logo.webp", "telephone": "+32 71 18 69 82", "email": "info@lebambois.be",
    "address": {"@type": "PostalAddress", "streetAddress": "Rue de la Plage 97", "postalCode": "5070", "addressLocality": "Fosses-la-Ville", "addressRegion": "Province de Namur", "addressCountry": "BE"},
    "areaServed": ["Fosses-la-Ville", "Namur", "Profondeville", "Charleroi", "Province de Namur"],
    "hasMap": "https://www.google.com/maps/search/?api=1&query=Rue+de+la+Plage+97+5070+Fosses-la-Ville",
    "openingHoursSpecification": HOURS, "servesCuisine": ["Belge", "Cuisine de terroir", "Française"], "priceRange": "€€",
    "acceptsReservations": "True", "hasMenu": SITE + "/carte/", "foundingDate": "1967-05-13",
    "legalName": "Lotren Bambois SRL", "vatID": "BE1037175666", "currenciesAccepted": "EUR", "knowsLanguage": ["fr"],
    "founder": {"@type": "Person", "name": "Georgette"},
    "potentialAction": {"@type": "ReserveAction", "target": {"@type": "EntryPoint", "urlTemplate": "https://lebamboischezgeorgette.reservation.barestho.com/", "inLanguage": "fr", "actionPlatform": ["http://schema.org/DesktopWebPlatform", "http://schema.org/MobileWebPlatform"]}, "result": {"@type": "FoodEstablishmentReservation", "name": "Réserver une table"}},
    "amenityFeature": [
        {"@type": "LocationFeatureSpecification", "name": "Terrasse au bord du lac", "value": True},
        {"@type": "LocationFeatureSpecification", "name": "Salles privatisables jusqu'à 30 personnes", "value": True},
        {"@type": "LocationFeatureSpecification", "name": "Écran de projection pour réunions", "value": True},
        {"@type": "LocationFeatureSpecification", "name": "Menu enfant", "value": True},
        {"@type": "LocationFeatureSpecification", "name": "Plats végétariens", "value": True}],
    "sameAs": ["https://www.facebook.com/lebambois"],
}
ORG_REF = {"@id": RESTO_ID}
WEBSITE = {"@context": "https://schema.org", "@type": "WebSite", "@id": WEBSITE_ID, "url": SITE + "/", "name": "Le Bambois – Chez Georgette",
           "alternateName": "Le Bambois", "inLanguage": "fr-BE", "publisher": ORG_REF, "about": ORG_REF}

NAV = [("/carte/", "La carte"), ("/lieu/", "Les salons"), ("/histoire/", "Notre histoire"),
       ("/logements/", "Séjourner"), ("/contact/", "Contact")]

def header(active):
    def a(href, t):
        return f'<a href="{href}"{" class=\"actif\" aria-current=\"page\"" if href == active else ""}>{t}</a>'
    left = "\n      ".join(a(h, t) for h, t in NAV[:3])
    right = "\n      ".join(a(h, t) for h, t in NAV[3:])
    mob = "\n  ".join(a(h, t) for h, t in NAV)
    return f'''<a href="#contenu" class="skip">Aller au contenu</a>
<header>
  <div class="wrap bar">
    <nav aria-label="Navigation principale">
      {left}
    </nav>
    <a href="/" class="logo" aria-label="Le Bambois – Chez Georgette, accueil"><img width="640" height="640" src="/img/logo.webp" alt="Le Bambois – Chez Georgette"></a>
    <nav class="right" aria-label="Navigation secondaire">
      {right}
      <button class="btn btn-or" data-resa>Réserver</button>
    </nav>
    <button class="burger" aria-label="Ouvrir le menu" aria-expanded="false" aria-controls="menu-mobile"><svg width="30" height="30" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.3" aria-hidden="true"><path d="M3 8h18M3 16h18"/></svg></button>
  </div>
</header>
<div class="bord-haut s" aria-hidden="true"></div><div class="bord-haut c" aria-hidden="true"></div>
<div class="mobile-nav" id="menu-mobile" role="dialog" aria-modal="true" aria-label="Menu" inert hidden>
  <button class="x" aria-label="Fermer le menu"><svg width="26" height="26" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.3" aria-hidden="true"><path d="M5 5l14 14M19 5L5 19"/></svg></button>
  <nav aria-label="Menu principal">
  <a href="/"{' class="actif" aria-current="page"' if active == "/" else ''}>Accueil</a>
  {mob}
  <a href="/carnet/">Le carnet du chef</a>
  <a href="/articles/"{' class="actif" aria-current="page"' if active == "/articles/" else ''}>Le journal</a>
  </nav>
  <button class="btn btn-or" data-resa>Réserver une table</button>
  <p class="mn-pied"><a href="tel:+3271186982">071 18 69 82</a><span>Rue de la Plage 97, Fosses-la-Ville</span></p>
</div>
'''

FOOTER = '''<footer>
  <div class="wrap">
    <img loading="lazy" width="640" height="640" src="/img/logo.webp" alt="Le Bambois – Chez Georgette">
    <address>Le Bambois – Chez Georgette · Rue de la Plage 97, 5070 Fosses-la-Ville · <a href="tel:+3271186982">071 18 69 82</a> · <a href="mailto:info@lebambois.be">info@lebambois.be</a></address>
    <div class="links">
      <a href="/carte/">La carte</a><a href="/carnet/">Le carnet du chef</a><a href="/lieu/">Les salons</a><a href="/histoire/">Notre histoire</a><a href="/logements/">Séjourner</a><a href="/articles/">Le journal</a><a href="/contact/">Contact</a><a href="https://www.facebook.com/lebambois" target="_blank" rel="noopener">Facebook</a>
    </div>
    <div class="legal"><span>© 2026 Le Bambois – Chez Georgette · Restaurant à Fosses-la-Ville, province de Namur</span><span><a href="/mentions-legales/">Mentions légales &amp; confidentialité</a> · Photographies : Lalydosogne Photography</span></div>
    <p class="credit">Site conçu et réalisé par <strong>Nicolas Dozot</strong></p>
  </div>
</footer>
'''

TEXTES = []   # (chemin, titre, description, corps HTML) de chaque page, pour llms-full.txt et les versions .md

def crumbs(items):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": SITE + u} for i, (n, u) in enumerate(items)]}

def page(path, title, desc, body, active=None, ld=(), image="/img/lg/bambois_hero.webp", og_type="website", preload=None, wp_type="WebPage", img_alt="Le restaurant Le Bambois – Chez Georgette, au bord du lac de Bambois", speak=("h1", ".faq summary", ".faq details p")):
    url = SITE + path
    assert len(desc) <= 160, (path, len(desc))
    iw, ih = DIMS[image.rsplit("/", 1)[1][:-5]]
    if path != "/404.html":
        wp = {"@context": "https://schema.org", "@type": wp_type, "@id": url + "#webpage", "url": url, "name": title, "description": desc,
              "inLanguage": "fr-BE", "isPartOf": {"@id": WEBSITE_ID}, "about": ORG_REF, "dateModified": MAJ,
              "primaryImageOfPage": {"@type": "ImageObject", "url": SITE + image, "width": iw, "height": ih},
              "speakable": {"@type": "SpeakableSpecification", "cssSelector": list(speak)}}
        ld = list(ld) + [wp] + ([WEBSITE] if path == "/" else [])
    lds = "".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>\n' for x in ld)
    pre = f'<link rel="preload" as="image" href="{preload}" imagesrcset="{preload.replace("/lg/", "/sm/")} 640w, {preload} 1920w" imagesizes="100vw">\n' if preload else ""
    robots = '<meta name="robots" content="noindex, follow">\n' if NOINDEX else '<meta name="robots" content="index, follow, max-image-preview:large">\n'
    # pages qui s'ouvrent sur fond clair (titre sans photo) : fond de page clair dès le premier affichage ; site.js le règle ensuite
    clair = ' class="clair fond-clair"' if 'class="page-head"' in body else ""
    doc = f'''<!DOCTYPE html>
<html lang="fr-BE"{clair}>
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
{robots}<link rel="canonical" href="{url}">
<link rel="alternate" hreflang="fr-BE" href="{url}">
<link rel="alternate" hreflang="x-default" href="{url}">
<meta property="og:type" content="{og_type}">
<meta property="og:locale" content="fr_BE">
<meta property="og:site_name" content="Le Bambois – Chez Georgette">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}{image}">
<meta property="og:image:width" content="{iw}">
<meta property="og:image:height" content="{ih}">
<meta property="og:image:alt" content="{esc(img_alt)}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{esc(title)}">
<meta name="twitter:description" content="{esc(desc)}">
<meta name="twitter:image" content="{SITE}{image}">
<meta name="twitter:image:alt" content="{esc(img_alt)}">
<meta name="geo.region" content="BE-WNA">
<meta name="geo.placename" content="Fosses-la-Ville">
<meta http-equiv="Content-Security-Policy" content="default-src 'self'; script-src 'self'; style-src 'self' 'unsafe-inline'; img-src 'self' data:; font-src 'self'; connect-src 'self'; frame-src 'self' https://lebamboischezgeorgette.reservation.barestho.com; object-src 'none'; base-uri 'self'; form-action 'self' https://lebamboischezgeorgette.reservation.barestho.com; upgrade-insecure-requests">
<meta name="referrer" content="strict-origin-when-cross-origin">
<link rel="preload" href="/fonts/cormorant-garamond-latin-400-italic.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/fonts/jost-latin-300-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/fonts/fonts.css">
<link rel="stylesheet" href="/style.css">
<script src="/js/z.js"></script>
<noscript><style>.reveal{{opacity:1!important;transform:none!important;animation:none!important}}</style></noscript>
<meta name="theme-color" content="#171513">
<link rel="icon" type="image/webp" href="/img/logo.webp">
<link rel="apple-touch-icon" href="/img/logo.webp">
<link rel="sitemap" type="application/xml" href="/sitemap.xml">
{pre}{lds}</head>
<body>
{header(active)}
<main id="contenu">
{body}
</main>

{FOOTER}
<script src="/site.js"></script>
</body>
</html>
'''
    out = "index.html" if path == "/" else path.strip("/") + "/index.html"
    if path == "/404.html": out = "404.html"
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    # chemins absolus pour les pages en sous-dossier
    doc = re.sub(r'(src|href|srcset)="img/', r'\1="/img/', doc).replace(', img/', ', /img/')
    open(out, "w").write(doc)
    if path != "/404.html": TEXTES.append((path, title, desc, body))
    return path

def page_hero(img, label, h1, sub=""):
    return f'''<section class="page-hero">
  <img fetchpriority="high" width="1920" height="1280" src="/img/lg/{img}.webp" srcset="/img/sm/{img}.webp 640w, /img/lg/{img}.webp 1920w" sizes="100vw" alt="">
  <div class="inner"><p class="label" style="color:var(--or)">{label}</p><h1>{h1}</h1>{f'<p class="page-sub">{sub}</p>' if sub else ''}</div>
</section>
'''

def fil(items):
    li = "".join(f'<li><a href="{u}">{n}</a></li>' if u else f'<li aria-current="page">{n}</li>' for n, u in items)
    return f'<nav class="fil" aria-label="Fil d\'Ariane"><ol class="wrap">{li}</ol></nav>\n'

def faq_block(items, label="Questions fréquentes", h2="Bon à <em>savoir</em>"):
    d = "".join(f'    <details class="reveal"><summary>{q.replace(" ?", "\u00a0?")}</summary><p>{a}</p></details>\n' for q, a in items)
    plus = '    <button class="faq-plus lien" type="button" hidden>Voir toutes les questions</button>\n' if len(items) > 4 else ""
    return f'<section class="faq" id="faq">\n  <div class="wrap-s">\n    <div class="head-c reveal"><p class="label">{label}</p><h2>{h2}</h2></div>\n{d}{plus}  </div>\n</section>\n'

def faq_ld(items):
    return {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": re.sub("<.*?>", "", a)}} for q, a in items]}

# ---------------- FAQ ----------------
FAQ_GEN = [
    ("Le Bambois est-il ouvert le lundi ?", "Non, le restaurant est fermé le lundi. Il est ouvert le mardi, jeudi et vendredi de 11h à 15h et de 18h à 23h, et le mercredi, samedi et dimanche de 11h à 23h."),
    ("Comment réserver une table au Bambois ?", "Vous pouvez réserver en ligne directement sur le site, via le bouton « Réserver une table », ou par téléphone au 071 18 69 82."),
    ("Où se trouve le restaurant ?", "Le Bambois se trouve Rue de la Plage 97 à 5070 Fosses-la-Ville, au bord du lac de Bambois, dans la province de Namur, à environ 8 minutes de la sortie 14 de l'autoroute E42."),
    ("Y a-t-il une terrasse ?", "Oui, le Bambois dispose d'une terrasse au bord du lac de Bambois, idéale aux beaux jours pour un repas, un verre ou une planche à partager."),
    ("Y a-t-il des plats végétariens et un menu enfant ?", "Oui, la carte propose des plats végétariens (croquettes de chou-fleur et basilic, palet de céleri-rave) et des plats enfants à 12 €."),
    ("Peut-on privatiser une salle pour un groupe ou une réunion ?", "Oui. Deux salons accueillent jusqu'à 10 personnes et la grande salle, équipée d'un écran, jusqu'à 30 personnes, avec ou sans service traiteur. <a href=\"/lieu/\">Découvrir les salons</a>."),
    ("Peut-on dormir à proximité ?", "Oui, le Domaine du Pré Mathy à Lesve, à quelques minutes, propose des Tiny Houses avec jacuzzi ou bain nordique, des gîtes, des chambres d'hôte et des écuries. <a href=\"/logements/\">Voir les logements</a>."),
]
FAQ_LIEU = [
    ("Combien de personnes peut-on accueillir pour un événement privé ?", "Le Bambois dispose de deux salons pour 10 personnes chacun et d'une grande salle pouvant accueillir jusqu'à 30 convives."),
    ("La salle de réunion est-elle équipée ?", "Oui, la grande salle dispose d'un écran pour vos présentations, réunions d'équipe ou séminaires."),
    ("Peut-on organiser une communion, un anniversaire ou un repas de famille ?", "Bien sûr : fêtes de famille, communions, anniversaires, retrouvailles entre amis ou repas d'affaires, avec ou sans service traiteur."),
    ("Comment obtenir un devis ?", "Écrivez-nous à <a href=\"mailto:info@lebambois.be\">info@lebambois.be</a> en indiquant la date, le nombre de personnes et le type d'événement, ou appelez le 071 18 69 82. Réponse sous 24 heures."),
]

FAQ_LOGE = [
    ("Où dormir près du restaurant Le Bambois ?", "Au Domaine du Pré Mathy, Rue Pré Mathy 39 à 5170 Lesve (Profondeville), à quelques minutes du Bambois : sept Tiny Houses, deux gîtes et des chambres d'hôte."),
    ("Combien de personnes les logements peuvent-ils accueillir ?", "Le gîte Le Relais des Anges accueille jusqu'à 16 personnes et La Bergerie 6 personnes. Les sept Tiny Houses disposent chacune d'un jacuzzi ou d'un bain nordique privatif."),
    ("À quelle heure peut-on arriver et repartir ?", "L'arrivée se fait à partir de 16h et le départ avant 11h."),
    ("Peut-on venir avec son cheval ?", "Oui. Le domaine abrite un centre équestre pluridisciplinaire, avec écuries, carrières et chemins de randonnée sur 150 hectares."),
    ("Comment réserver un logement au Pré Mathy ?", "Contactez le domaine au <a href=\"tel:+32471456308\">+32 471 45 63 08</a> ou par e-mail à <a href=\"mailto:logements@premathy.be\">logements@premathy.be</a>."),
]

# ---------------- Articles ----------------
ARTICLES = [
    {"slug": "la-gourmandise-est-tres-joli-defaut", "date": "2026-06-10", "date_fr": "10 juin 2026", "cat": "La carte",
     "title": "La gourmandise est un très joli défaut", "img": "article-gourmandise", "alt": "La nouvelle carte du Bambois",
     "desc": "Une nouvelle carte pleine de saveurs au Bambois, à Fosses-la-Ville : l'équipe vous retrouve avec les nouvelles créations de ses chefs.",
     "body": """<p>Après deux jours de repos, toute l'équipe est ravie de vous retrouver avec une nouvelle carte pleine de saveurs, de gourmandise et de belles découvertes à partager.</p>
<p>Parce que la cuisine est avant tout une histoire de convivialité, de plaisir et de moments passés ensemble autour d'une table, nous avons hâte de vous faire découvrir les nouvelles créations de nos chefs.</p>
<blockquote>« Il n'y a pas de bonne cuisine si au départ elle n'est pas faite par amitié pour celui ou celle à qui elle est destinée. » <cite>Paul Bocuse</cite></blockquote>
<p>Alors venez partager un bon moment en famille, entre amis ou entre collègues, et laissez-vous tenter par <a href="/carte/">notre nouvelle carte</a> !</p>"""},
    {"slug": "le-bambois-chez-georgette-reprend-vie", "date": "2026-05-05", "date_fr": "5 mai 2026", "cat": "La maison",
     "title": "Le Bambois, Chez Georgette, reprend vie", "img": "article-reprend-vie", "alt": "Le programme de réouverture du Bambois",
     "desc": "Brocante, ouverture de la terrasse au bord du lac et grande réouverture du restaurant Le Bambois à Fosses-la-Ville au printemps 2026.",
     "body": """<p>Tous les jours, nous recevons des messages concernant notre ouverture… Nous avons décidé de partager notre programme avec vous !</p>
<p>Le 15 mai, la grande brocante a eu lieu en face du restaurant, avec comme un petit air de fête chez nous : de jolies planches apéritives à partager, des bruschettas gourmandes et des glaces à emporter.</p>
<p>Dès le 16 mai, notre terrasse au bord du lac a ouvert chaque jour de 12h à 21h. Un verre au soleil, une petite faim, un moment entre amis, un passage en famille…</p>
<p>Puis est venu le moment que nous attendions avec beaucoup de bonheur : <strong>le vendredi 22 mai à 18h, la grande ouverture du restaurant</strong>. Les fourneaux ont repris, la salle a revécu, et toute l'équipe a retrouvé ses convives autour de la table.</p>
<p>— L'équipe du Bambois, chez Georgette</p>"""},
    {"slug": "une-nouvelle-page-s-ecrit-au-bambois", "date": "2026-05-04", "date_fr": "4 mai 2026", "cat": "La maison",
     "title": "Une nouvelle page s'écrit au Bambois", "img": "salle_principale", "alt": "La salle du restaurant Le Bambois",
     "desc": "Depuis 1967, Le Bambois raconte une histoire de famille, de terroir et de passion. Aujourd'hui, une nouvelle génération reprend le flambeau.",
     "body": """<p>Il y a des maisons où l'on entre et où l'on sait, tout de suite, qu'on est au bon endroit. Le Bambois est l'une d'elles.</p>
<h2>Trois générations, une même table</h2>
<p>Tout a commencé le 13 mai 1967, quand Georgette a ouvert les portes de sa maison au bord du lac de Bambois. Pas un restaurant au sens strict : une table de famille, ouverte aux autres. On y venait pour sa cuisine franche, ses produits choisis, et cette façon qu'elle avait de vous faire sentir chez vous.</p>
<p>Pendant quarante ans, Georgette a tenu sa maison avec une conviction simple : on ne peut pas faire de bonne cuisine si on n'aime pas les gens. En 2007, Laurence, sa petite-fille, a pris la suite : seize années à perpétuer l'héritage et à inscrire cette cuisine de terroir dans son époque.</p>
<h2>Le flambeau continue</h2>
<p>Aujourd'hui, c'est Manu qui reprend cette histoire, avec le même respect du produit, la même attention portée à chaque assiette, et cette envie intacte de vous recevoir comme on reçoit les siens.</p>
<p>La carte évolue au fil des saisons. Les producteurs sont toujours les artisans de la région, ceux qu'on connaît et en qui on a confiance. Et la terrasse au bord du lac vous attend, comme elle attend depuis bientôt soixante ans.</p>
<h2>Ce qui vous attend</h2>
<p>Que vous veniez pour un déjeuner dominical en famille, un dîner entre amis ou un repas d'affaires dans notre <a href="/lieu/">salle de réunion</a>, vous trouverez ici ce que Georgette a toujours voulu offrir : une cuisine de terroir sincère, dans une maison où l'on prend le temps.</p>
<p>— L'équipe du Bambois</p>"""},
]

def article_cards(arts):
    return "".join(f'''<a class="art-card reveal" href="/articles/{a["slug"]}/">
  <span class="label">{a["cat"]} · <time datetime="{a["date"]}">{a["date_fr"]}</time></span>
  <span class="serif">{a["title"]}</span>
  <span class="ex">{a["desc"]}</span>
</a>''' for a in arts)

# ================= PAGES =================
pages = []
# --- accueil : la page ne montre que les grands thèmes ; chaque thème ouvre sa page
def _photo(nom, alt):
    return (f'<img loading="lazy" decoding="async" width="{DIMS.get(nom, (1920, 1280))[0]}" height="{DIMS.get(nom, (1920, 1280))[1]}" src="/img/lg/{nom}.webp" '
            f'srcset="/img/sm/{nom}.webp 640w, /img/lg/{nom}.webp 1920w" sizes="(max-width: 1252px) 45vw, 30vw" alt="{esc(alt)}">')
THEMES = [
    # (adresse, étiquette, titre, phrase, libellé du lien, photo, texte alternatif)
    ("/carte/", "À table", "La carte", "Les classiques belges au fil des saisons, et le croquis de chaque plat.", "Voir la carte", None, ""),
    ("/lieu/", "Recevoir", "Les salons", "Quatre espaces à privatiser pour vos fêtes, repas d'affaires et séminaires.", "Découvrir les salons", "grande_salle", "La grande salle du Bambois dressée pour une réception"),
    ("/histoire/", "Depuis 1967", "Notre histoire", "De Georgette en 1967 à Manu aujourd'hui, la même envie de recevoir.", "Lire l'histoire", "salle_principale6", "La salle du Bambois au coin du feu"),
    ("/logements/", "Le Pré Mathy", "Séjourner", "Tiny Houses, gîtes et chambres d'hôte au Pré Mathy, à quelques minutes.", "Voir les logements", "domaine-premathy", "Le Domaine du Pré Mathy à Lesve"),
    ("/contact/", "Fosses-la-Ville", "Contact & accès", "Adresse, horaires, itinéraire et réponses aux questions fréquentes.", "Venir au Bambois", "salle_principale", "Tables dressées près des fenêtres du Bambois"),
    ("/articles/", "Les nouvelles", "Le journal", "La carte du moment, la vie de la maison, les rendez-vous de la saison.", "Lire le journal", "cuisine", "Les cuisiniers du Bambois au travail"),
]
def _theme(href, label, titre, phrase, lien, photo, alt):
    visuel = (f'<div class="t-img">{_photo(photo, alt)}</div>' if photo else
              '<div class="t-img"><iframe data-src="/carnet/?embed=mini#vol-au-vent" title="Croquis animé du vol-au-vent" loading="lazy" tabindex="-1"></iframe></div>')
    return (f'      <article class="theme{"" if photo else " theme-croquis"} reveal">\n        {visuel}\n'
            f'        <div class="t-txt"><p class="label">{label}</p><h3><a href="{href}">{titre}</a></h3><p class="t-phrase">{phrase}</p><span class="t-lien" aria-hidden="true">{lien}</span></div>\n      </article>\n')
home = (src("hero.html").replace('href="carte.html"', 'href="/carte/"') + f'''<section class="themes" id="decouvrir">
  <div class="wrap">
    <div class="head-c reveal">
      <p class="label">Bienvenue chez Georgette</p>
      <h2>Le raffinement d'une belle table, <em>la chaleur d'une maison de famille</em></h2>
      <p class="accroche">Au Bambois, on vient pour bien manger, mais surtout pour se sentir bien. Une vieille maison de pierres au bord du lac, sa terrasse les pieds presque dans l'eau, des assiettes généreuses et soignées, et ce service attentif qui ne se presse jamais.</p>
    </div>
    <div class="themes-grid">
{"".join(_theme(*t) for t in THEMES)}    </div>
    <div class="pratique reveal">
      <p class="serif">Rue de la Plage 97, 5070 Fosses-la-Ville</p>
      <p class="statut"></p>
      <div class="pr-btns"><button class="btn btn-or" data-resa>Réserver une table</button><a class="btn btn-ligne" href="tel:+3271186982">071 18 69 82</a><a class="btn btn-ligne" href="https://www.google.com/maps/dir/?api=1&amp;destination=Rue+de+la+Plage+97,+5070+Fosses-la-Ville" target="_blank" rel="noopener">Itinéraire</a></div>
    </div>
  </div>
</section>
''')
pages.append(page("/", "Le Bambois – Chez Georgette · Restaurant à Fosses-la-Ville",
    "Restaurant de terroir au bord du lac de Bambois, à Fosses-la-Ville près de Namur, depuis 1967. Terrasse, salons privés et réservation en ligne.",
    home, "/", [RESTO], preload="/img/lg/bambois_hero.webp", speak=("h1", ".accroche", ".t-phrase")))

# --- carte
menu = json.loads(src("menu.json")); menu["url"] = SITE + "/carte/"; menu["isPartOf"] = ORG_REF
carte = src("carte-body.html")
CARNET_IDS = ['planche-mixte','crevettes-nobashi','chinoiseries','bruschetta','saumon-fume','carpaccio-boeuf','carpaccio-holstein','foie-gras-maison','fondus-fromage','croquettes-crevettes','duo-croquettes','scampis-ail-creme','ravioles-homard','croquette-chou-fleur','tartare','vol-au-vent','souris-agneau','lapin-pruneaux','jambonneau','americain','joues-boeuf','hamburger-mer','hamburger-angus','ris-de-veau','entrecote','filet-rossini','piece-angus','boulettes-tomates','pate-crudaiola','pate-volaille-wok','spaghetti-bolognaise','filet-saumon','cassolette-mer','cabillaud-florentine','thon-rouge','croquettes-chou-fleur-risotto','palet-celeri','salade-mer','salade-caesar','salade-chevre','salade-butternut','dame-blanche','mousse-chocolat','brioche-perdue','creme-brulee','tartelette-pommes','craquant-meringue','moelleux-chocolat','cafe-gourmand','assiette-fromages','dessert-du-jour','enfant-poulet','enfant-boulette','enfant-vol-au-vent','enfant-tagliatelle']
_ext = carte.index('<section id="extras"')
_head, _tail = carte[:_ext], carte[_ext:]
_it = iter(CARNET_IDS)
def _mark(m):
    cid = next(_it)
    return f'<div class="item" data-carnet="{cid}"><span class="n">{m.group(1)}<button class="croquis-btn" data-carnet-open="{cid}" aria-label="Voir le croquis du plat">Croquis</button>'
_head = re.sub(r'<div class="item"><span class="n">(.*?)(?=<small>|</span>)', _mark, _head)
assert next(_it, None) is None, "correspondance carte/carnet incomplète"
carte = _head + _tail
carte = carte.replace('<div class="menu-full"><div class="wrap-s">', '<div class="menu-full"><div class="wrap-s">\n<p class="carnet-intro reveal">Chaque plat a son croquis : touchez <span class="croquis-btn demo">Croquis</span> pour le voir se dessiner, ou <a href="/carnet/">ouvrez le carnet du chef</a>.</p>', 1)
_i = carte.index("</section>") + 10
carte = carte[:_i] + "\n" + fil([("Accueil", "/"), ("La carte", None)]) + carte[_i:]
pages.append(page("/carte/", "La carte · Le Bambois, restaurant à Fosses-la-Ville",
    "La carte du Bambois à Fosses-la-Ville, avec les prix : croquettes de crevettes, vol-au-vent, ris de veau, poissons, plats végétariens et desserts maison.",
    carte, "/carte/", [menu, crumbs([("Accueil", "/"), ("La carte", "/carte/")])], image="/img/lg/salle_principale3.webp", img_alt="La salle du restaurant Le Bambois", speak=("h1", ".menu-full h2")))

# --- lieu (salons)
occasions = '''<section class="occasions">
  <div class="wrap">
    <div class="head-c reveal"><p class="label">Privatisation</p><h2>Pour toutes <em>vos occasions</em></h2>
    <p>Au bord du lac de Bambois, entre Namur et Charleroi, nos salons accueillent vos événements privés et professionnels, avec ou sans service traiteur.</p></div>
    <div class="occ-grid reveal">
      <div><span class="serif">Fêtes de famille</span><p>Communions, baptêmes, anniversaires, retrouvailles : de 10 à 30 convives, dans une ambiance chaleureuse.</p></div>
      <div><span class="serif">Repas d'affaires</span><p>Un salon au calme pour recevoir vos clients ou partenaires autour d'une belle table.</p></div>
      <div><span class="serif">Réunions & séminaires</span><p>La grande salle est équipée d'un écran : réunion le matin, déjeuner sur place, terrasse au bord du lac pour la pause.</p></div>
    </div>
    <div class="event reveal">
      <div><h3>Demander une offre</h3><p>Indiquez-nous la date, le nombre de personnes et le type d'événement : nous revenons vers vous sous 24 heures avec une proposition.</p></div>
      <a href="mailto:info@lebambois.be?subject=Demande%20de%20privatisation" class="btn btn-or">Écrire au Bambois</a>
    </div>
  </div>
</section>
'''
lieu_body = (page_hero("grande_salle2", "Le Bambois – Chez Georgette", "Les salons", "Salle de réception et salle de réunion à Fosses-la-Ville")
    + fil([("Accueil", "/"), ("Les salons", None)])
    + src("salons.html").replace('<h2>Recevoir <em>chez Georgette</em></h2>', '<h2>Quatre espaces, <em>une même chaleur</em></h2>')
    + occasions + faq_block(FAQ_LIEU, "Privatisation", "Vos <em>questions</em>"))
pages.append(page("/lieu/", "Salle de réception à Fosses-la-Ville · Le Bambois",
    "Privatisez un salon au Bambois, à Fosses-la-Ville près de Namur : fêtes de famille, communions, repas d'affaires et séminaires, de 10 à 30 personnes.",
    lieu_body, "/lieu/", [faq_ld(FAQ_LIEU), crumbs([("Accueil", "/"), ("Les salons", "/lieu/")])], image="/img/lg/grande_salle2.webp", img_alt="La grande salle privatisable du Bambois"))

# --- histoire
hist = (page_hero("salle_principale4", "Depuis le 13 mai 1967", "Notre histoire", "Trois générations au bord du lac de Bambois")
 + fil([("Accueil", "/"), ("Notre histoire", None)]) + '''<section class="article-body">
  <div class="wrap-s">
    <p class="big serif reveal">Il y a des maisons où l'on entre et où l'on sait, tout de suite, qu'on est au bon endroit. Le Bambois est l'une d'elles.</p>
    <h2>1967 · Georgette ouvre sa maison</h2>
    <p>Le 13 mai 1967, Georgette ouvre les portes de sa maison au bord du lac de Bambois, à Fosses-la-Ville. Ce ne sont pas seulement les portes d'un restaurant qui s'ouvrent ce jour-là, mais celles d'une cuisine de famille, celle qu'on prépare pour ceux qu'on aime.</p>
    <p>Pendant quarante ans, Georgette tient sa maison : le terroir belge en cuisine, l'attention au produit, la patience du feu, le rituel du service. Beaucoup se souviennent encore des soirées dansantes, des éclats de rire et de cette ambiance simple où chacun se sentait un peu chez soi.</p>
    <figure class="reveal"><img loading="lazy" decoding="async" width="1920" height="1280" src="/img/lg/salle_principale6.webp" srcset="/img/sm/salle_principale6.webp 640w, /img/lg/salle_principale6.webp 1920w" sizes="(max-width:800px) 100vw, 780px" alt="La salle du Bambois au coin du feu"><figcaption>Le coin du feu, cœur de la maison depuis toujours.</figcaption></figure>
    <h2>2007 · Laurence prend la suite</h2>
    <p>En mai 2007, Laurence, la petite-fille de Georgette, reprend la maison. Pendant seize ans, elle perpétue la cuisine familiale tout en l'inscrivant dans son époque, et continue d'écrire avec succès l'histoire commencée par sa grand-mère.</p>
    <h2>2026 · Un nouveau chapitre</h2>
    <p>Aujourd'hui, c'est Manu et sa nouvelle équipe qui reprennent le flambeau, avec le même respect du produit, la même attention portée à chaque assiette et cette envie intacte de recevoir comme on reçoit les siens. Le restaurant a rouvert ses portes le 22 mai 2026.</p>
    <p>Notre souhait le plus profond : que, lorsque vous franchirez la porte, vous ressentiez cette chaleur familière, un peu comme lorsqu'on arrive chez sa grand-mère. Un lieu où l'on prend le temps, où l'on partage, où l'on se sent bien.</p>
    <p>Que ce soit pour un déjeuner entre amis, un dîner à deux au coin du feu ou une grande tablée du dimanche, la maison vous reçoit comme on reçoit ses proches.</p>
    <p class="big serif">Au Bambois, on est toujours chez Georgette.</p>
    <p><a href="/carte/" class="btn btn-or">Découvrir la carte</a></p>
  </div>
</section>
''' + src("esprit.html"))
pages.append(page("/histoire/", "Notre histoire depuis 1967 · Le Bambois – Chez Georgette",
    "Ouvert en 1967 par Georgette au bord du lac de Bambois, repris par sa petite-fille Laurence en 2007, le Bambois écrit un nouveau chapitre avec Manu.",
    hist, "/histoire/", [crumbs([("Accueil", "/"), ("Notre histoire", "/histoire/")])], image="/img/lg/salle_principale4.webp", wp_type="AboutPage", img_alt="La salle du Bambois, maison de Georgette depuis 1967", speak=("h1", ".big")))

# --- logements
loge = (page_hero("domaine-premathy", "Le Bambois × le Pré Mathy", "Séjourner", "Tiny Houses, gîtes et chambres d'hôte à quelques minutes du restaurant")
 + fil([("Accueil", "/"), ("Séjourner", None)]) + '''<section class="article-body">
  <div class="wrap-s">
    <p class="big serif reveal">Prolongez l'expérience du Bambois par une nuit au cœur de la campagne namuroise.</p>
    <p>À quelques minutes du Bambois, le Domaine du Pré Mathy vous accueille dans un écrin de verdure de 150 hectares au cœur de la vallée de la Meuse. Sept Tiny Houses, chacune avec jacuzzi ou bain nordique privatif, construites en matériaux biosourcés, offrent une bulle de douceur où le temps s'arrête.</p>
    <div class="occ-grid">
      <div><span class="serif">Les Tiny Houses</span><p>Sept maisonnettes uniques, avec jacuzzi ou bain nordique privatif et vue sur la campagne.</p></div>
      <div><span class="serif">Le Relais des Anges</span><p>Un gîte pouvant accueillir jusqu'à 16 personnes, au milieu du domaine.</p></div>
      <div><span class="serif">La Bergerie</span><p>Un gîte pour 6 personnes, idéal pour les familles ou les petits groupes.</p></div>
      <div><span class="serif">Les chambres d'hôte</span><p>Dans le corps de ferme historique du domaine.</p></div>
    </div>
    <h2>Venez avec votre cheval</h2>
    <p>Le domaine abrite un centre équestre pluridisciplinaire : écuries, carrières et chemins de randonnée sur 150 hectares. Cavaliers et cavalières peuvent séjourner dans les logements tout en profitant des installations.</p>
    <h2>Au cœur de la campagne namuroise</h2>
    <p>Profondeville, la vallée de la Meuse, les villages de Lesve, Sosoye et Falaën : un terroir wallon à découvrir à pied, à vélo ou à cheval, à quelques minutes du Bambois.</p>
    <div class="infos-mini">
      <p><strong>Domaine du Pré Mathy</strong><br>Rue Pré Mathy 39, 5170 Lesve (Profondeville)<br><a href="tel:+32471456308">+32 471 45 63 08</a> · <a href="mailto:logements@premathy.be">logements@premathy.be</a><br>Arrivée à partir de 16h · Départ avant 11h</p>
    </div>
  </div>
</section>
''' + faq_block(FAQ_LOGE, "Séjourner", "Vos <em>questions</em>"))
lodging = {"@context": "https://schema.org", "@type": "LodgingBusiness", "name": "Domaine du Pré Mathy",
    "description": "Tiny Houses avec jacuzzi ou bain nordique, gîtes, chambres d'hôte et centre équestre sur 150 hectares dans la vallée de la Meuse.",
    "address": {"@type": "PostalAddress", "streetAddress": "Rue Pré Mathy 39", "postalCode": "5170", "addressLocality": "Lesve", "addressRegion": "Province de Namur", "addressCountry": "BE"},
    "telephone": "+32 471 45 63 08", "email": "logements@premathy.be", "checkinTime": "16:00", "checkoutTime": "11:00",
    "image": SITE + "/img/lg/domaine-premathy.webp", "url": SITE + "/logements/"}
pages.append(page("/logements/", "Dormir près du Bambois : Tiny Houses au Pré Mathy",
    "À quelques minutes du Bambois, le Domaine du Pré Mathy à Lesve propose Tiny Houses avec jacuzzi, gîtes jusqu'à 16 personnes, chambres d'hôte et écuries.",
    loge, "/logements/", [lodging, faq_ld(FAQ_LOGE), crumbs([("Accueil", "/"), ("Séjourner", "/logements/")])], image="/img/lg/domaine-premathy.webp", img_alt="Le Domaine du Pré Mathy à Lesve"))

# --- contact
contact = (page_hero("salle_principale2", "Le Bambois – Chez Georgette", "Contact & accès", "Rue de la Plage 97, 5070 Fosses-la-Ville")
 + fil([("Accueil", "/"), ("Contact", None)]) + src("infos.html") + faq_block(FAQ_GEN) + src("social.html"))
pages.append(page("/contact/", "Contact, horaires et accès · Le Bambois à Fosses-la-Ville",
    "Adresse, horaires, téléphone et itinéraire du restaurant Le Bambois, Rue de la Plage 97 à Fosses-la-Ville, à 8 minutes de la sortie 14 de l'E42.",
    contact, "/contact/", [faq_ld(FAQ_GEN), crumbs([("Accueil", "/"), ("Contact", "/contact/")])], image="/img/lg/salle_principale2.webp", wp_type="ContactPage", img_alt="La salle du restaurant Le Bambois"))

# --- journal
jl = ('<section class="page-head"><div class="wrap-s"><p class="label">Récits, saisons &amp; producteurs</p><h1>Le journal</h1><p class="page-intro">Les nouvelles du Bambois – Chez Georgette, restaurant au bord du lac de Bambois à Fosses-la-Ville : la carte du moment, la vie de la maison et les rendez-vous de la saison.</p></div></section>\n'
      + fil([("Accueil", "/"), ("Le journal", None)])
      + f'<section class="journal"><div class="wrap"><div class="art-grid">{article_cards(ARTICLES)}</div></div></section>\n')
blog = {"@context": "https://schema.org", "@type": "Blog", "name": "Le journal du Bambois", "url": SITE + "/articles/", "publisher": ORG_REF,
        "blogPost": [{"@type": "BlogPosting", "headline": a["title"], "url": f'{SITE}/articles/{a["slug"]}/', "datePublished": a["date"]} for a in ARTICLES]}
pages.append(page("/articles/", "Le journal du Bambois · Restaurant à Fosses-la-Ville",
    "Nouvelles de la carte, de la maison et des producteurs : le journal du restaurant Le Bambois – Chez Georgette, au bord du lac de Bambois.",
    jl, "/articles/", [blog, crumbs([("Accueil", "/"), ("Le journal", "/articles/")])], wp_type="CollectionPage", speak=("h1", ".page-intro")))
for a in ARTICLES:
    others = [x for x in ARTICLES if x is not a]
    aw, ah = DIMS[a["img"]]
    fig = f'<figure class="art-fig"><img src="/img/lg/{a["img"]}.webp" width="{aw}" height="{ah}" alt="{esc(a["alt"])}" loading="lazy" decoding="async"></figure>\n' if a["img"].startswith("article-") else ""
    body = (f'<section class="page-head"><div class="wrap-s"><p class="label">{a["cat"]} · {a["date_fr"]}</p><h1>{a["title"]}</h1></div></section>\n' 
        + fil([("Accueil", "/"), ("Le journal", "/articles/"), (a["title"], None)])
        + f'<article class="article-body"><div class="wrap-s"><p class="big serif">{a["desc"]}</p>\n{fig}{a["body"]}\n'
        + f'<p class="meta">Publié le <time datetime="{a["date"]}">{a["date_fr"]}</time> par l\'équipe du Bambois</p></div></article>\n'
        + f'<section class="journal"><div class="wrap"><div class="head-c"><p class="label">À lire aussi</p></div><div class="art-grid two">{article_cards(others)}</div></div></section>\n')
    bp = {"@context": "https://schema.org", "@type": "BlogPosting", "headline": a["title"], "description": a["desc"], "datePublished": a["date"], "dateModified": a["date"],
          "inLanguage": "fr-BE", "image": {"@type": "ImageObject", "url": f'{SITE}/img/lg/{a["img"]}.webp', "width": aw, "height": ah}, "url": f'{SITE}/articles/{a["slug"]}/',
          "mainEntityOfPage": {"@id": f'{SITE}/articles/{a["slug"]}/#webpage'}, "articleSection": a["cat"], "wordCount": len(re.sub("<.*?>", " ", a["body"]).split()),
          "author": {"@type": "Organization", "@id": RESTO_ID, "name": "L'équipe du Bambois", "url": SITE + "/"}, "publisher": ORG_REF, "about": ORG_REF}
    pages.append(page(f'/articles/{a["slug"]}/', f'{a["title"]} · Le Bambois', a["desc"], body, "/articles/",
        [bp, crumbs([("Accueil", "/"), ("Le journal", "/articles/"), (a["title"], f'/articles/{a["slug"]}/')])], image=f'/img/lg/{a["img"]}.webp', og_type="article", img_alt=a["alt"], speak=("h1", ".big")))


# --- mentions légales & confidentialité
ml = ('<section class="page-head"><div class="wrap-s"><p class="label">Informations légales</p><h1>Mentions légales &amp; confidentialité</h1></div></section>\n'
 + fil([("Accueil", "/"), ("Mentions légales", None)]) + """<section class="article-body legal-page"><div class="wrap-s">
<h2>Éditeur du site</h2>
<p>Le restaurant <strong>Le Bambois – Chez Georgette</strong> est exploité par la société <strong>Lotren Bambois SRL</strong>, représentée par Emmanuel Nonet, gérant.</p>
<p>Siège social : Rue Pré Mathy 39, boîte 2, 5170 Profondeville (Belgique)<br>Restaurant : Rue de la Plage 97, 5070 Fosses-la-Ville (Belgique)<br>Numéro d'entreprise (BCE) : 1037.175.666 · TVA : BE 1037.175.666<br>Téléphone : <a href="tel:+3271186982">071 18 69 82</a> · E-mail : <a href="mailto:info@lebambois.be">info@lebambois.be</a></p>
<h2>Conception et réalisation</h2>
<p>Site conçu et réalisé par Nicolas Dozot.</p>
<h2>Hébergement</h2>
<p>Render Services, Inc., San Francisco (États-Unis), via le réseau de diffusion Cloudflare.</p>
<h2>Crédits</h2>
<p>Photographies : Lalydosogne Photography. Polices de caractères Cormorant Garamond, Jost et Caveat (licence SIL Open Font License), hébergées sur ce site.</p>
<h2>Données personnelles</h2>
<p>Ce site ne contient aucun formulaire et ne collecte lui-même aucune donnée personnelle. Lorsque vous nous écrivez par e-mail ou nous appelez, vos coordonnées servent uniquement à vous répondre et à gérer votre demande.</p>
<p>Les réservations en ligne sont gérées par notre partenaire <strong>Barestho</strong> (Avenue de la Bourgogne 96, 7700 Mouscron, Belgique). Les données que vous saisissez lors d'une réservation (nom, coordonnées, date, nombre de couverts) sont traitées par Barestho pour le compte du restaurant, dans le seul but de gérer votre réservation.</p>
<p>Conformément au RGPD, vous pouvez demander l'accès, la rectification ou l'effacement de vos données en écrivant à <a href="mailto:info@lebambois.be">info@lebambois.be</a>. Vous pouvez aussi introduire une réclamation auprès de l'Autorité de protection des données (<a href="https://www.autoriteprotectiondonnees.be" target="_blank" rel="noopener">autoriteprotectiondonnees.be</a>).</p>
<h2>Cookies</h2>
<p><strong>Ce site ne dépose aucun cookie</strong> et n'utilise aucun outil de mesure d'audience ni de publicité.</p>
<p>Le module de réservation de Barestho, qui ne s'ouvre que si vous cliquez sur « Réserver » et après votre accord, peut déposer ses propres cookies : des cookies techniques et de sécurité des paiements (Stripe) et des cookies de mesure d'audience (Google Analytics). Si vous préférez les éviter, vous pouvez réserver par téléphone au 071 18 69 82.</p>
<p>Votre choix concernant le module de réservation est mémorisé dans votre navigateur. Vous pouvez le modifier à tout moment :</p>
<p><button class="btn btn-ligne" data-reset-resa>Réinitialiser mon choix</button></p>
<p class="meta">Dernière mise à jour : 15 décembre 2026</p>
</div></section>
""")
pages.append(page("/mentions-legales/", "Mentions légales & confidentialité · Le Bambois",
    "Mentions légales, données personnelles et cookies du site du restaurant Le Bambois – Chez Georgette à Fosses-la-Ville.",
    ml, None, [crumbs([("Accueil", "/"), ("Mentions légales", "/mentions-legales/")])]))

# --- 404
page("/404.html", "Page introuvable · Le Bambois – Chez Georgette", "Cette page n'existe pas ou plus.",
     page_hero("salle_principale3", "Oups", "Page introuvable", "Cette page n'existe pas ou a changé d'adresse.")
     + '<section class="article-body"><div class="wrap-s" style="text-align:center"><p><a class="btn btn-or" href="/">Retour à l\'accueil</a> <a class="btn btn-ligne" href="/carte/">Voir la carte</a></p></div></section>\n')

# --- plats du carnet (pour la page /carnet/ : liste des croquis)
PLATS = []
_ids = iter(CARNET_IDS)
for _s in menu["hasMenuSection"][:-1]:
    PLATS.append((_s["name"], [(next(_ids), _i["name"], _i.get("description", ""), _i["offers"]["price"]) for _i in _s["hasMenuItem"]]))
assert next(_ids, None) is None

# --- versions texte pour les moteurs de réponse IA : llms.txt, llms-full.txt et une version .md de chaque page
from html.parser import HTMLParser
class _MD(HTMLParser):
    BLOCS = {"p", "li", "h1", "h2", "h3", "h4", "summary", "figcaption", "blockquote", "address", "dt", "dd", "div", "section", "article", "details", "ol", "ul", "figure", "header", "footer", "tr"}
    SKIP = {"script", "style", "svg", "button", "iframe", "nav", "template"}
    def __init__(self):
        super().__init__(); self.out = []; self.buf = []; self.skip = 0; self.pre = ""; self.href = []
    def flush(self):
        t = re.sub(r"\s+", " ", "".join(self.buf)).strip(); self.buf = []
        t = re.sub(r"\s+([,.)])", r"\1", t)
        if t and t not in ("×",): self.out.append(self.pre + t)
        self.pre = ""
    def handle_starttag(self, tag, a):
        a = dict(a)
        if tag in self.SKIP: self.skip += 1; return
        if self.skip: return
        if tag in self.BLOCS: self.flush()
        if tag in ("h1", "h2", "h3", "h4"): self.pre = "#" * int(tag[1]) + " "
        elif tag in ("li", "summary"): self.pre = "- " if tag == "li" else "**Q.** "
        elif tag == "div" and ({"item", "ligne"} & set((a.get("class") or "").split())):
            self.pre = "- "; self.ligne = "ligne" in a.get("class", "")
        elif tag == "b" and getattr(self, "ligne", False): self.buf.append(" : ")
        elif tag == "br": self.buf.append(" ")
        elif tag in ("span", "td") and (a.get("class") or "") != "p" and "".join(self.buf).strip() and not "".join(self.buf).rstrip().endswith(("(", "[", ":", "·", "–")):
            self.buf.append(" – " if self.pre.startswith("#") else " : ")
        elif tag == "small": self.buf.append(" (")
        elif tag == "span" and (a.get("class") or "") == "p":
            if not "".join(self.buf).rstrip().endswith(":"): self.buf.append(" : ")
        elif tag == "a":
            h = a.get("href", ""); self.href.append(SITE + h if h.startswith("/") else h); self.buf.append("[")
    def handle_endtag(self, tag):
        if tag in self.SKIP: self.skip = max(0, self.skip - 1); return
        if self.skip: return
        if tag == "small": self.buf.append(")")
        elif tag == "b" and getattr(self, "ligne", False): self.ligne = False
        elif tag in ("span", "b", "strong", "em", "time"): self.buf.append(" ")
        elif tag == "a" and self.href:
            h = self.href.pop(); self.buf.append(f"]({h})" if h and not h.startswith("#") else "]")
        if tag in self.BLOCS: self.flush()
    def handle_data(self, d):
        if not self.skip: self.buf.append(d)
def en_markdown(corps):
    p = _MD(); p.feed(corps); p.flush()
    res = []
    for l in p.out:
        l = re.sub(r"\[([^\]\[]*)\](?!\()", r"\1", l)          # liens d'ancre : texte seul
        res.append(("\n" if res and l.startswith("- ") and res[-1].lstrip("\n").startswith("- ") else "\n\n") + l)
    return "".join(res).strip()

_carnet_md = "Le carnet du chef présente chaque plat de la carte sous forme de croquis animé, dessiné au crayon puis à l'aquarelle, avec ses ingrédients annotés.\n\n" + "\n\n".join(
    f"## {sec}\n\n" + "\n".join(f"- [{n}]({SITE}/carnet/#{i}){' (' + d + ')' if d else ''} : {pr.replace('.', ',')} €" for i, n, d, pr in items) for sec, items in PLATS)
_docs = [(p, t, d, en_markdown(b)) for p, t, d, b in TEXTES] + [("/carnet/", "Le carnet du chef · Le Bambois – Chez Georgette", "Chaque plat de la carte du Bambois dessiné au crayon et à l'aquarelle, avec ses ingrédients annotés à la main.", "# Le carnet du chef\n\n" + _carnet_md)]
for p, t, d, md in _docs:
    f = ("index.html.md" if p == "/" else p.strip("/") + "/index.html.md")
    os.makedirs(os.path.dirname(f) or ".", exist_ok=True)
    open(f, "w").write(f"---\ntitre: {t}\nadresse: {SITE}{p}\nmise à jour: {MAJ}\n---\n\n> {d}\n\n{md}\n")

PRATIQUE = f"""## Informations pratiques
- Adresse : Rue de la Plage 97, 5070 Fosses-la-Ville, Belgique (à environ 8 minutes de la sortie 14 de l'E42)
- Téléphone : +32 71 18 69 82
- E-mail : info@lebambois.be
- Horaires : mardi, jeudi, vendredi 11h–15h et 18h–23h ; mercredi, samedi, dimanche 11h–23h ; fermé le lundi
- Terrasse au bord du lac de Bambois
- Réservation : en ligne sur le site (bouton « Réserver une table ») ou par téléphone
- Gamme de prix : entrées 15–30 €, plats 20–41 €, desserts 10–15 €, plats enfants 12 €
- Société exploitante : Lotren Bambois SRL (BCE 1037.175.666)"""
RESUME = "Restaurant de cuisine de terroir belge au bord du lac de Bambois, à Fosses-la-Ville (province de Namur, Belgique), fondé le 13 mai 1967 par Georgette. Cuisine de saison, généreuse et soignée, produits de producteurs locaux, ambiance conviviale. Salons privatisables de 10 à 30 personnes."
_notes = {"/": "présentation de la maison et accès aux rubriques (carte, salons, histoire, séjour, contact, journal)", "/carte/": "carte complète avec prix (à partager, entrées, plats, pâtes, poissons, végétariens, salades, desserts, enfants)",
          "/lieu/": "privatisation, fêtes de famille, réunions et séminaires (10 à 30 personnes, écran)", "/histoire/": "de Georgette (1967) à Laurence (2007) puis Manu (2026), l'esprit de la maison (terroir, partage, temps)",
          "/logements/": "logements au Domaine du Pré Mathy à Lesve, questions fréquentes", "/contact/": "adresse, horaires, itinéraire, questions fréquentes",
          "/articles/": "nouvelles de la maison", "/mentions-legales/": "société exploitante, données personnelles, cookies", "/carnet/": "les 55 plats de la carte en croquis animés"}
_noms = {"/": "Accueil", "/carte/": "La carte", "/lieu/": "Les salons", "/histoire/": "Notre histoire", "/logements/": "Séjourner", "/contact/": "Contact", "/articles/": "Le journal",
         "/mentions-legales/": "Mentions légales", "/carnet/": "Le carnet du chef"}
def _ligne(p, t, d):
    return f"- [{_noms.get(p, t.split(' · ')[0])}]({SITE}{p}): {_notes.get(p, d)}"
_princ = [x for x in _docs if not x[0].startswith("/articles/") or x[0] == "/articles/"]
_arts = [x for x in _docs if x[0].startswith("/articles/") and x[0] != "/articles/"]
open("llms.txt", "w").write(f"""# Le Bambois – Chez Georgette

> {RESUME}

{PRATIQUE}

## Pages
{chr(10).join(_ligne(p, t, d) for p, t, d, _ in _princ if p != "/mentions-legales/")}

## Articles du journal
{chr(10).join(_ligne(p, t, d) for p, t, d, _ in _arts)}

## Histoire
Ouvert en 1967 par Georgette, repris en 2007 par sa petite-fille Laurence, le Bambois a rouvert le 22 mai 2026 avec Manu et une nouvelle équipe, dans le même esprit familial.

## À proximité
Le Domaine du Pré Mathy (Rue Pré Mathy 39, 5170 Lesve), maison sœur du Bambois : Tiny Houses avec jacuzzi ou bain nordique, gîtes, chambres d'hôte et centre équestre.

## Réseaux
- Facebook : https://www.facebook.com/lebambois

## Optional
- [Tout le contenu du site en un seul fichier texte]({SITE}/llms-full.txt): carte complète avec prix, questions fréquentes, histoire, articles
- [Mentions légales]({SITE}/mentions-legales/): {_notes["/mentions-legales/"]}
- Chaque page existe aussi en version texte : ajouter « index.html.md » à son adresse (exemple : {SITE}/carte/index.html.md)
""")
open("llms-full.txt", "w").write(f"# Le Bambois – Chez Georgette : contenu complet du site\n\n> {RESUME}\n\nDernière mise à jour : {MAJ}. Source : {SITE}/\n\n{PRATIQUE}\n\n"
    + "\n\n".join(f"---\n\n<!-- page : {SITE}{p} -->\n\n{md}" for p, t, d, md in _docs) + "\n")

# --- robots.txt
_ia = ["GPTBot", "OAI-SearchBot", "ChatGPT-User", "ClaudeBot", "Claude-User", "Claude-SearchBot", "anthropic-ai", "PerplexityBot", "Perplexity-User", "Google-Extended",
       "Applebot", "Applebot-Extended", "Bingbot", "meta-externalagent", "MistralAI-User", "CCBot", "Amazonbot", "DuckAssistBot", "cohere-ai", "YouBot"]
open("robots.txt", "w").write("User-agent: *\nAllow: /\n\n# Robots des moteurs de recherche et de réponse IA : bienvenus\n" + "".join(f"User-agent: {b}\n" for b in _ia)
    + f"Allow: /\n\nSitemap: {SITE}/sitemap.xml\n")

# --- sitemap
today = MAJ
pages.append("/carnet/")
urls = "".join(f'  <url><loc>{SITE}{p}</loc><lastmod>{today}</lastmod></url>\n' for p in pages)
open("sitemap.xml", "w").write(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}</urlset>\n')
print("pages :", len(pages))
