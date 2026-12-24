#!/usr/bin/env python3
"""Générateur du site statique Nevixo.
Modifier les données ci-dessous (CONFIG, PROJETS) puis relancer :  python3 build.py
Les pages HTML sont écrites dans ../site/
"""
import json, os, datetime

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "site")

# ------------------------------------------------------------------ CONFIG
CONFIG = {
    # URL définitive du site (à remplacer par le vrai nom de domaine une fois acheté)
    "site_url": "https://nevixo-normandie.netlify.app",
    "brand": "Nevixo",
    "owner": "Thomas Le Corre",
    # Cofondateurs affichés sur le site (le premier est l'exploitant légal de la micro-entreprise)
    "team": [
        {"nom": "Thomas Le Corre", "init": "TL", "tel": "06 49 58 18 55", "tel_intl": "+33649581855"},
        {"nom": "Raphael Prins", "init": "RP", "tel": "07 71 74 25 81", "tel_intl": "+33771742581"},
    ],
    "statut": "Entrepreneur individuel (micro-entreprise)",
    "siret": "En cours d’immatriculation",
    "tva": "TVA non applicable, article 293 B du Code général des impôts",
    "cp": "76240",
    "ville": "Le Mesnil-Esnard",
    "ville_au": "au Mesnil-Esnard",
    "region": "Normandie",
    "email": "nevixo.web@gmail.com",
    "tel": "06 49 58 18 55",
    "tel_intl": "+33649581855",
    "wa": "https://wa.me/33649581855",
    "prix": 300,
    "abo": 15,
    "places_lancement": 3,
    "maj": "24 décembre 2026",
}
C = CONFIG

# Projets affichés sur la page « Maquettes ». Ajouter un dict pour un nouveau site.
PROJETS = [
    {
        "nom": "Atelier Nevixo",
        "secteur": "Site vitrine",
        "ville": "Design & animations",
        "statut": "Démo",
        "url": "https://atelier-nevixo-demo.netlify.app/",
        "img_desktop": "assets/img/atelier-desktop.webp",
        "img_desktop_fallback": "assets/img/atelier-desktop.jpg",
        "img_mobile": "assets/img/atelier-mobile.webp",
        "alt": "Page d’accueil du site de démonstration Atelier Nevixo",
        "resume": "Un site de démonstration, sans commerce derrière, pour montrer ce qu’un site vitrine bien conçu peut faire : une typographie qui a du caractère, des animations fluides et des composants utiles qu’on peut essayer directement.",
        "features": [
            "Animations au scroll et section qui défile à l’horizontale",
            "Statut « ouvert / fermé » calculé en direct",
            "Formulaire de contact avec validation",
            "Galerie et questions fréquentes interactives",
            "Pensé d’abord pour le mobile, rapide à charger",
        ],
        "note": "Site de démonstration : aucun commerce réel, aucun client inventé.",
    },
    {
        "nom": "Garage Delorme",
        "secteur": "Garage automobile",
        "ville": "Établissement fictif",
        "statut": "Maquette",
        "url": "https://garage-delorme.netlify.app/",
        "img_desktop": "assets/img/garage-desktop.webp",
        "img_desktop_fallback": "assets/img/garage-desktop.jpg",
        "img_mobile": "assets/img/garage-mobile.webp",
        "alt": "Page d’accueil de la maquette Garage Delorme, garage automobile",
        "resume": "Un site de garage pensé pour faire venir à l’atelier : on estime le prix de son entretien en quelques clics, on parcourt les véhicules d’occasion et on réserve un créneau sans avoir à téléphoner.",
        "features": [
            "Devis express : estimation de prix interactive",
            "Prise de rendez-vous avec choix du jour et du créneau",
            "Catalogue de véhicules d’occasion avec filtres et tri",
            "Statut « ouvert / fermé » et horaires en direct",
            "Diaporama plein écran et animations soignées",
        ],
        "note": "Établissement fictif créé pour montrer notre savoir-faire.",
    },
    {
        "nom": "Mirabelle",
        "secteur": "Épicerie fine & primeur",
        "ville": "Établissement fictif",
        "statut": "Maquette",
        "url": "https://epicerie-mirabelle.netlify.app/",
        "img_desktop": "assets/img/mirabelle-desktop.webp",
        "img_desktop_fallback": "assets/img/mirabelle-desktop.jpg",
        "img_mobile": "assets/img/mirabelle-mobile.webp",
        "alt": "Page d’accueil de la maquette Mirabelle, épicerie fine et primeur",
        "resume": "Une épicerie de quartier qui vend aussi en ligne : on fait le tour des rayons depuis son canapé, on remplit son panier, puis on choisit le retrait en boutique ou la livraison. Un univers solaire et gourmand, à l’opposé du garage.",
        "features": [
            "Boutique en ligne par rayons, avec panier",
            "Retrait en boutique ou livraison locale",
            "Arrivages et sélection de la semaine mis en avant",
            "Barre d’actions fixe sur mobile : contact, itinéraire, panier",
            "Bandeau cookies : tout refuser, tout accepter ou personnaliser",
        ],
        "note": "Établissement fictif : nom, produits, prix et coordonnées sont provisoires.",
    },
    {
        "nom": "Nacre",
        "secteur": "Salon de coloration",
        "ville": "Établissement fictif",
        "statut": "Maquette",
        "url": "https://nacre-rouen.netlify.app/",
        "img_desktop": "assets/img/nacre-desktop.webp",
        "img_desktop_fallback": "assets/img/nacre-desktop.jpg",
        "img_mobile": "assets/img/nacre-mobile.webp",
        "alt": "Page d’accueil de la maquette Nacre, atelier de coloration à Rouen",
        "resume": "Un salon de coiffure-coloriste à l’allure de magazine de mode. Le site fonctionne comme un nuancier : le visiteur choisit une teinte de cheveux et tout le site en prend la couleur. Clair, élégant, à l’opposé des autres maquettes.",
        "features": [
            "Nuancier interactif : le site entier change de teinte",
            "Mèches de cheveux animées qui suivent la souris",
            "Comparateur avant / après à faire glisser",
            "Carte des prestations et tarifs indicatifs",
            "Réservation en ligne, horaires en direct, barre d’actions mobile",
        ],
        "note": "Établissement fictif créé pour montrer notre savoir-faire.",
    },
]

# ------------------------------------------------------------------ ICÔNES (style Lucide, classe .i)
def ic(path, extra=""):
    return f'<svg class="i{extra}" viewBox="0 0 24 24" aria-hidden="true">{path}</svg>'

I = {
    "arrow": ic('<path d="M5 12h14M13 6l6 6-6 6"/>', " arrow"),
    "ext": ic('<path d="M7 17 17 7M8 7h9v9"/>'),
    "phone": ic('<path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a1 1 0 0 1-1 1A15 15 0 0 1 4 5a1 1 0 0 1 1-1z"/>'),
    "mail": ic('<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M4 7l8 6 8-6"/>'),
    "pin": ic('<path d="M20 10c0 6-8 12-8 12S4 16 4 10a8 8 0 0 1 16 0z"/><circle cx="12" cy="10" r="3"/>'),
    "clock": ic('<circle cx="12" cy="12" r="8"/><path d="M12 8v4l3 2"/>'),
    "check": ic('<path d="M5 12l4 4L19 6"/>'),
    "chat": ic('<path d="M7.9 20A9 9 0 1 0 4 16.1L2 22z"/>'),
    "search": ic('<circle cx="11" cy="11" r="7"/><path d="M20 20l-4-4"/>'),
    "euro": ic('<path d="M17 6.5A7 7 0 1 0 17 17.5M4 10h9M4 14h9"/>'),
    "hourglass": ic('<path d="M6 3h12M6 21h12M7 3c0 5 10 5 10 9s-10 4-10 9M17 3c0 5-10 5-10 9"/>'),
    "palette": ic('<circle cx="12" cy="12" r="9"/><circle cx="8" cy="10" r="1.2"/><circle cx="12" cy="7.5" r="1.2"/><circle cx="16" cy="10" r="1.2"/><path d="M12 21a3 3 0 0 1 0-6h2a3 3 0 0 0 3-3"/>'),
    "phone2": ic('<rect x="7" y="2.5" width="10" height="19" rx="2.5"/><path d="M11 18h2"/>'),
    "form": ic('<rect x="4" y="4" width="16" height="16" rx="2"/><path d="M8 9h8M8 13h8M8 17h5"/>'),
    "map": ic('<path d="M9 4 3 6v14l6-2 6 2 6-2V4l-6 2z"/><path d="M9 4v14M15 6v14"/>'),
    "google": ic('<circle cx="11" cy="11" r="7"/><path d="M20 20l-4-4M8.5 11h5"/>'),
    "globe": ic('<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c3 3 3 15 0 18M12 3c-3 3-3 15 0 18"/>'),
    "edit": ic('<path d="M4 20h4L19 9l-4-4L4 16z"/><path d="M13.5 6.5l4 4"/>'),
    "shield": ic('<path d="M12 3l7 3v6c0 4.5-3 7.5-7 9-4-1.5-7-4.5-7-9V6z"/><path d="M9 12l2 2 4-4"/>'),
    "left": ic('<path d="M15 5l-7 7 7 7"/>'),
    "right": ic('<path d="M9 5l7 7-7 7"/>'),
    "menu": ic('<path d="M4 7h16M4 12h16M4 17h16"/>'),
    "logo": '<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"><path d="M5 19V5l14 14V5"/></svg>',
    "wa": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M17.5 14.4c-.3-.1-1.8-.9-2-1-.3-.1-.5-.1-.7.1-.2.3-.8 1-.9 1.2-.2.2-.3.2-.6.1-.3-.1-1.2-.5-2.4-1.5-.9-.8-1.5-1.8-1.6-2.1-.2-.3 0-.5.1-.6l.4-.5.3-.5v-.5c0-.1-.7-1.6-.9-2.2-.2-.6-.5-.5-.7-.5h-.6c-.2 0-.5.1-.8.4-.3.3-1 1-1 2.5s1.1 2.9 1.2 3.1c.1.2 2.1 3.2 5.1 4.5.7.3 1.3.5 1.7.6.7.2 1.4.2 1.9.1.6-.1 1.8-.7 2-1.4.2-.7.2-1.3.2-1.4-.1-.1-.3-.2-.6-.3zM12 21.8c-1.8 0-3.5-.5-5-1.4l-.4-.2-3.7 1 1-3.6-.2-.4A9.8 9.8 0 1 1 12 21.8zm8.4-18.2A11.8 11.8 0 0 0 1.7 17.9L0 24l6.3-1.6A11.8 11.8 0 0 0 24 12a11.7 11.7 0 0 0-3.6-8.4z"/></svg>',
}

# Le paysage de la vallée de la Seine, repris de l'outil Prospects
SCENE = """<svg id="scene" viewBox="0 0 1600 1000" preserveAspectRatio="xMidYMid slice" aria-hidden="true">
 <defs>
  <linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" style="stop-color:var(--s1)"/><stop offset=".62" style="stop-color:var(--s2)"/><stop offset="1" style="stop-color:var(--s3)"/></linearGradient>
  <radialGradient id="sun"><stop offset="0" stop-color="#fff" stop-opacity=".95"/><stop offset=".12" stop-color="#fff3d8" stop-opacity=".9"/><stop offset=".4" style="stop-color:var(--s3)" stop-opacity=".55"/><stop offset="1" style="stop-color:var(--s3)" stop-opacity="0"/></radialGradient>
  <linearGradient id="riv" x1="0" y1="0" x2="0" y2="1"><stop offset="0" style="stop-color:var(--s3)"/><stop offset="1" style="stop-color:var(--s2)"/></linearGradient>
  <linearGradient id="hl" x1="0" y1="0" x2="0" y2="1"><stop offset="0" style="stop-color:var(--h2)"/><stop offset="1" style="stop-color:var(--h3)"/></linearGradient>
 </defs>
 <rect width="1600" height="1000" fill="url(#sky)"/>
 <g class="stars" fill="#fff"><circle cx="120" cy="90" r="1.6"/><circle cx="260" cy="170" r="1.2"/><circle cx="420" cy="70" r="1.8"/><circle cx="610" cy="140" r="1.1"/><circle cx="760" cy="60" r="1.5"/><circle cx="930" cy="120" r="1.3"/><circle cx="1080" cy="50" r="1.7"/><circle cx="1230" cy="150" r="1.2"/><circle cx="1380" cy="80" r="1.6"/><circle cx="1520" cy="190" r="1.1"/><circle cx="340" cy="260" r="1"/><circle cx="1160" cy="260" r="1"/></g>
 <circle cx="1090" cy="505" r="420" fill="url(#sun)"/>
 <g fill="#fff"><path opacity=".22" d="M90 210c60-34 118-20 150-8 40-34 124-30 158 6 46-10 92 4 118 24H40c10-14 28-22 50-22z"/><path opacity=".16" d="M940 150c70-30 150-22 190 0 50-22 128-14 160 16 40-6 80 6 100 22H880c12-20 32-34 60-38z"/><path opacity=".25" d="M560 352c50-20 104-14 130 0 44-16 92-8 116 14H500c12-8 34-14 60-14z"/></g>
 <g class="hills"><path style="fill:var(--h1)" d="M0 560c140-54 262-46 380-18 130-52 270-40 392-4 150-34 290-30 430 6 140-40 270-36 398-8v440H0z"/>
 <g style="fill:var(--h2)" opacity=".9"><path d="M690 606v-60l8-10 8 10v60zM720 606v-78h10l8-16 8 16h10v78zM764 606v-92l5-10 4-118 1.5-26 1.5 26 4 118 5 10v92zM800 606v-52l9-12 9 12v52z"/><path d="M430 606v-28h30v-14l16-12 16 12v14h36v-18h28v18h44v-26l14-12 14 12v26h70v28zM820 606v-34h40v-16h26v16h48v-24l12-10 12 10v24h60v-14h34v14h52v34z"/></g>
 <path style="fill:var(--h2)" opacity=".72" d="M0 606c220-22 420-14 640-6 300-8 640-14 960 0v394H0z"/></g>
 <g class="hills"><path fill="url(#riv)" d="M1600 640c-300-14-560-8-760 14-210 24-320 62-250 104 90 52 380 46 520 104 90 38 60 96-40 138H640c60-40 40-86-90-118-190-46-330-96-240-168 90-70 420-98 1290-106z"/>
 <path fill="#fff" opacity=".5" d="M1010 646h170l-14 6h-130zM1040 662h120l-20 6h-80zM960 684h190l-30 7h-120zM800 716h180l-20 7H850zM620 766h150l40 8H650z"/>
 <path fill="url(#hl)" d="M1600 690c-180-22-330 0-420 38-70 32-10 60 60 92 110 50 130 110 60 180h300z"/>
 <path fill="url(#hl)" d="M0 660c150-20 280-6 340 30 40 26-40 60-60 96-26 50 60 84 170 116 90 26 110 62 60 98H0z"/></g>
 <g class="hills" style="fill:var(--h3)"><path d="M0 880c70-60 130-40 170-14 24-60 100-60 128-8 60-30 118 0 130 50 60-6 96 30 110 92v60H0z"/><path d="M1600 850c-50-40-110-20-134 18-40-46-110-30-126 26-60-16-110 20-116 60-30 4-50 24-56 46v60h432z"/></g>
</svg>"""

NAV = [("index.html", "Accueil"), ("index.html#offre", "L’offre"), ("maquettes.html", "Maquettes"), ("contact.html", "Contact")]
TEAM = C["team"]
NOMS = " et ".join(m["nom"] for m in TEAM)


def head(title, desc, path, extra_ld=None, noindex=False):
    url = C["site_url"] + "/" + ("" if path == "index.html" else path)
    ld = {
        "@context": "https://schema.org", "@type": "ProfessionalService", "@id": C["site_url"] + "/#nevixo",
        "name": "Nevixo", "description": "Création de sites internet pour les commerces et artisans locaux en Normandie.",
        "url": C["site_url"] + "/", "logo": C["site_url"] + "/assets/img/icon-192.png", "image": C["site_url"] + "/assets/img/og-nevixo.jpg",
        "telephone": C["tel_intl"], "email": C["email"],
        "founder": [{"@type": "Person", "name": m["nom"], "telephone": m["tel_intl"]} for m in TEAM],
        "address": {"@type": "PostalAddress", "addressLocality": C["ville"], "postalCode": C["cp"], "addressRegion": C["region"], "addressCountry": "FR"},
        "areaServed": [{"@type": "AdministrativeArea", "name": "Normandie"}, {"@type": "City", "name": "Rouen"}],
        "priceRange": f"{C['prix']} €",
        "makesOffer": [
            {"@type": "Offer", "name": "Création de site vitrine", "price": str(C["prix"]), "priceCurrency": "EUR"},
            {"@type": "Offer", "name": "Hébergement et suivi", "price": str(C["abo"]), "priceCurrency": "EUR",
             "priceSpecification": {"@type": "UnitPriceSpecification", "price": str(C["abo"]), "priceCurrency": "EUR", "unitText": "mois"}},
        ],
    }
    lds = "\n".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in [ld] + (extra_ld or []))
    robots = '<meta name="robots" content="noindex">' if noindex else ""
    return f"""<!DOCTYPE html>
<html lang="fr" class="no-js">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
{robots}
<link rel="canonical" href="{url}">
<meta name="theme-color" content="#23479f">
<meta property="og:type" content="website"><meta property="og:locale" content="fr_FR"><meta property="og:site_name" content="Nevixo">
<meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:url" content="{url}">
<meta property="og:image" content="{C['site_url']}/assets/img/og-nevixo.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" type="image/png" sizes="32x32" href="assets/img/favicon-32.png">
<link rel="apple-touch-icon" href="assets/img/apple-touch-icon.png">
<link rel="preload" href="assets/fonts/space-grotesk-latin-600-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="assets/fonts/instrument-sans-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="assets/css/style.css">
{lds}
</head>"""


def header(active, intro=False):
    links = "".join(f'<a href="{h}"{" class=\"cur\" aria-current=\"page\"" if h == active else ""}>{t}</a>' for h, t in NAV)
    intro_html = '<div id="intro" aria-hidden="true"><b>Nevixo</b><span>vue sur la vallée, cap sur votre vitrine</span></div>' if intro else ""
    return f"""<body>
<a class="skip" href="#contenu">Aller au contenu</a>
{SCENE}
{intro_html}
<header class="site-header">
  <div class="bar">
    <a class="logo" href="index.html" aria-label="Nevixo, accueil"><i>{I['logo']}</i>Nevixo</a>
    <nav class="nav" id="nav" aria-label="Navigation principale"><span class="blob" aria-hidden="true"></span>{links}</nav>
    <a class="tel" href="tel:{C['tel_intl']}">{I['phone']}{C['tel']}</a>
    <a class="btn w" href="contact.html">Nous contacter</a>
    <button class="burger" aria-label="Ouvrir le menu" aria-expanded="false" aria-controls="nav">{I['menu']}</button>
  </div>
</header>
<main id="contenu">"""


THEMES = [("jour", "Ciel de jour", "#23479f", "#8fa6e4"), ("aube", "Aube", "#2f5d8f", "#ffe2c2"), ("lagune", "Lagune", "#0d5563", "#79c3bb"),
          ("crepuscule", "Crépuscule", "#6d3b62", "#e88d74"), ("nuit", "Nuit", "#050a1c", "#4a4a86")]


def footer():
    year = datetime.date.today().year
    ths = "".join(f'<button data-t="{k}" aria-label="{l}" aria-pressed="false" title="{l}"><i style="--a:{a};--b:{b}"></i></button>' for k, l, a, b in THEMES)
    phones = "".join(f'<li><a href="tel:{m["tel_intl"]}">{m["tel"]}</a> <span style="opacity:.6">· {m["nom"].split()[0]}</span></li>' for m in TEAM)
    return f"""</main>
<footer class="site-footer">
  <div class="wrap">
    <div class="ftop">
      <div>
        <a class="logo" href="index.html"><i>{I['logo']}</i>Nevixo</a>
        <p class="ftag">Des sites internet clairs et efficaces pour les commerces et artisans de Normandie. Création à {C['prix']}&nbsp;€.</p>
      </div>
      <div><h4>Le site</h4><ul><li><a href="index.html">Accueil</a></li><li><a href="index.html#offre">L’offre</a></li><li><a href="maquettes.html">Maquettes</a></li><li><a href="index.html#faq">Questions fréquentes</a></li><li><a href="contact.html">Contact &amp; devis</a></li></ul></div>
      <div><h4>Contact</h4><ul>{phones}<li><a href="mailto:{C['email']}">{C['email']}</a></li><li><a href="{C['wa']}" target="_blank" rel="noopener">WhatsApp</a></li><li>{C['cp']} {C['ville']}</li></ul></div>
      <div><h4>Informations légales</h4><div class="admin"><span><b>{C['owner']}</b> — Nevixo</span><span>{C['statut']}</span><span>SIRET : {C['siret']}</span><span>{C['cp']} {C['ville']}, {C['region']}, France</span><span>{C['tva']}</span></div></div>
    </div>
    <div class="fbot">
      <span>© {year} Nevixo — {NOMS}.</span>
      <div class="ths" role="group" aria-label="Ambiance du ciel"><span>Le ciel :</span>{ths}</div>
      <nav aria-label="Liens légaux"><a href="mentions-legales.html">Mentions légales</a><a href="confidentialite.html">Confidentialité</a><a href="cgv.html">CGV</a></nav>
    </div>
  </div>
</footer>
<a class="wa" href="{C['wa']}" target="_blank" rel="noopener" aria-label="Écrire sur WhatsApp">{I['wa']}</a>
<script src="assets/js/main.js" defer></script>
</body>
</html>
"""


def frame(p, eager=False):
    host = p["url"].split("//")[1].rstrip("/")
    loading = 'fetchpriority="high"' if eager else 'loading="lazy"'
    return f"""<div class="frame"><div class="fb"><i></i><i></i><i></i><b>{host}</b></div><picture><source srcset="{p['img_desktop']}" type="image/webp"><img src="{p['img_desktop_fallback']}" alt="{p['alt']}, version ordinateur" width="800" height="500" {loading}></picture></div>"""


FAQ = [
    ("Qu’est-ce qui est compris dans les 300 € ?",
     "Un site vitrine jusqu’à 5 pages, au design sur mesure, adapté au mobile, à la tablette et à l’ordinateur, avec formulaire de contact, bouton d’appel, plan d’accès et référencement local de base. Deux séries de modifications sont prévues avant la mise en ligne. Le détail exact est repris sur votre devis."),
    ("Et les 15 € par mois, c’est pour quoi ?",
     "L’hébergement, le renouvellement du nom de domaine à votre nom, une adresse e-mail professionnelle, les sauvegardes, jusqu’à 30 minutes de petites modifications par mois et l’assistance par téléphone ou WhatsApp. Pour nos 3 premiers clients, la première année est offerte, sans abonnement."),
    ("Je suis engagé combien de temps ?",
     "L’abonnement court sur 12 mois à partir de la mise en ligne. Ensuite, on fait le point : on continue, ou vous arrêtez sans frais avec un mois de préavis. Votre nom de domaine reste à votre nom et nous vous remettons les fichiers du site."),
    ("En combien de temps mon site est-il en ligne ?",
     "Le site est créé en 5 jours ouvrés après notre rendez-vous de lancement, une fois vos contenus reçus. On le valide ensemble, puis nous nous occupons de la mise en ligne."),
    ("Je ne suis pas à l’aise avec l’informatique. C’est un problème ?",
     "Pas du tout, c’est justement notre travail. Vous nous donnez vos informations et vos photos si vous en avez, nous nous occupons de tout le reste."),
    ("Comment se passe le paiement ?",
     "En deux fois, par virement : 150 € à la signature du devis, 150 € à la mise en ligne."),
    ("Et si j’ai besoin de plus qu’un site vitrine ?",
     "Pages supplémentaires, réservation en ligne, boutique… Décrivez-nous votre projet : nous vous préparons un <a href=\"contact.html?objet=devis\">devis gratuit</a> et sans engagement."),
    ("Vous vous déplacez ?",
     f"Oui. Nous sommes basés {C['ville_au']} et nous nous déplaçons en Normandie pour un premier rendez-vous. On peut aussi faire le point par téléphone ou en visio."),
    ("Est-ce que vous me garantissez la première place sur Google ?",
     "Non, et personne ne peut honnêtement le garantir. En revanche, votre site est construit dès le départ pour être bien compris par Google : titres, descriptions, informations locales, vitesse et mobile."),
]


def strip_tags(t):
    import re
    return re.sub(r"<[^>]+>", "", t)


# ================================================================== ACCUEIL
def page_index():
    faq_ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": strip_tags(a)}} for q, a in FAQ]}
    faq = "".join(f'<details><summary>{q}</summary><div class="ans">{a}</div></details>' for q, a in FAQ)
    inc = [
        (I["palette"], "Design sur mesure", "À vos couleurs, pensé pour votre métier : pas un modèle tout fait."),
        (I["phone2"], "Mobile, tablette, ordinateur", "Lisible et rapide sur tous les écrans, là où vos clients vous cherchent."),
        (I["globe"], "Jusqu’à 5 pages", "Accueil, services, à propos, contact et une page au choix."),
        (I["form"], "Formulaire et bouton d’appel", "Vos clients vous écrivent ou vous appellent en un geste."),
        (I["map"], "Plan d’accès", "Pour trouver votre adresse sans chercher."),
        (I["google"], "Référencement local de base", "Titres, descriptions et informations locales pensés pour Google."),
        (I["edit"], "2 séries de modifications", "On ajuste ensemble avant la mise en ligne."),
        (I["hourglass"], "Livré en 5 jours ouvrés", "Après le rendez-vous de lancement, une fois vos contenus reçus."),
    ]
    inc_html = "".join(f'<li><span class="ic">{i}</span><div><strong>{a}</strong><span>{b}</span></div></li>' for i, a, b in inc)
    abo = ["Hébergement sécurisé et sauvegardes", "Nom de domaine renouvelé, à votre nom", "Une adresse e-mail professionnelle",
           "Jusqu’à 30 min de modifications par mois", "Assistance téléphone ou WhatsApp sous 48 h"]
    abo_html = "".join(f"<li>{I['check']}<span>{x}</span></li>" for x in abo)
    lanc = ["Le site complet, prêt à être trouvé", "Domaine, hébergement et e-mail offerts la 1re année", "Aucun abonnement la première année",
            "Au bout d’un an : 15 €/mois ou arrêt sans frais"]
    lanc_html = "".join(f"<li>{I['check']}<span>{x}</span></li>" for x in lanc)
    rail = "".join(f"""<a class="card mq rv" href="{p['url']}" target="_blank" rel="noopener">{frame(p)}<div><span class="chip b">{p['statut']}</span> <span class="chip">{p['secteur']}</span><h3 style="margin-top:12px">{p['nom']}</h3><p class="sub">Voir le site {I['ext']}</p></div></a>""" for p in PROJETS)
    people = "".join(f"""<div class="card rv"><div class="person"><span class="av" aria-hidden="true">{m['init']}</span><div><h3>{m['nom']}</h3><p class="sub">Cofondateur de Nevixo</p><a href="tel:{m['tel_intl']}">{m['tel']}</a></div></div></div>""" for m in TEAM)
    return head(
        "Nevixo — Création de site internet à 300 € pour commerces en Normandie",
        f"Site internet professionnel pour commerces et artisans normands : design sur mesure, mobile, référencement local. Livré en 5 jours ouvrés, création à {C['prix']} €. Basé au Mesnil-Esnard.",
        "index.html", [faq_ld]) + header("index.html", intro=True) + f"""
<section class="hero layer">
  <div class="wrap hero-grid">
    <div class="rv">
      <span class="eyebrow">Création de sites internet · {C['ville']}, Normandie</span>
      <h1>Votre commerce mérite d’être <em>trouvé</em> sur Google.</h1>
      <p class="lead">Nous créons des sites internet professionnels pour les commerces et artisans normands. Livrés en 5 jours ouvrés, <strong>{C['prix']}&nbsp;€ la création</strong>, offerte sans abonnement la première année pour nos {C['places_lancement']} premiers clients.</p>
      <div class="cta">
        <a class="btn w lg" href="#offre">Voir l’offre {I['arrow']}</a>
        <a class="btn o lg" href="contact.html?objet=devis">Demander un devis gratuit</a>
      </div>
      <div class="ticks"><span>{I['clock']}Livré en 5 jours ouvrés</span><span>{I['pin']}Nous nous déplaçons en Normandie</span><span>{I['check']}Prix fixe, annoncé d’avance</span></div>
    </div>
    <div class="card blue hcard rv">
      <div>
        <span class="chip">Offre de lancement</span>
        <h2 style="margin-top:14px">Votre site en ligne en <em>une semaine</em></h2>
        <p>Un rendez-vous, cinq jours de création, et votre commerce a enfin sa vitrine sur Google.</p>
        <div class="price-row"><span class="roll" data-roll="{C['prix']}">{C['prix']}</span><span style="font:600 26px var(--fd);margin-bottom:4px">€</span></div>
        <p class="sub" style="margin:6px 0 0">la création, en deux fois</p>
      </div>
      <div class="dial"><svg viewBox="0 0 220 220" data-dial></svg><div><span class="big" data-roll="5">5</span><span>jours ouvrés<br>pour être en ligne</span></div></div>
    </div>
  </div>
</section>

<div class="sheet">
<section class="sec" id="constat">
  <div class="wrap">
    <div class="head rv"><span class="k">01 — Le constat</span><div><h2>Sans site, vos clients passent <em>à côté</em> de vous.</h2></div></div>
    <div class="gr">
      <div class="card pb c4 rv"><span class="ic">{I['search']}</span><h3>Introuvable sur Google</h3><p>Quelqu’un cherche votre métier dans votre ville : si vous n’apparaissez pas, c’est votre concurrent qu’il appelle.</p></div>
      <div class="card pb c4 rv"><span class="ic">{I['euro']}</span><h3>Des devis d’agence hors de prix</h3><p>Des milliers d’euros pour un site qui ne ressemble pas à votre commerce et que vous ne savez pas faire évoluer.</p></div>
      <div class="card pb c4 rv"><span class="ic">{I['hourglass']}</span><h3>Des mois d’attente</h3><p>Pendant ce temps, les clients qui vous cherchent aujourd’hui ne vous trouvent pas.</p></div>
      <div class="card dark c12 rv">
        <h3>Le parcours d’un client <em>perdu</em>, en quatre étapes.</h3>
        <ol class="path"><li><p>Il entend parler de vous</p></li><li><p>Il vous cherche sur Google</p></li><li><p>Il ne trouve rien, ou tombe sur un concurrent</p></li><li class="lost"><p>Il appelle quelqu’un d’autre</p></li></ol>
        <p class="foot">Un site clair, rapide et bien référencé localement, c’est <strong>la réponse à l’étape 2</strong>. Celle où tout se joue.</p>
      </div>
    </div>
  </div>
</section>

<section class="sec" id="offre">
  <div class="wrap">
    <div class="head rv"><span class="k">02 — L’offre</span><div><h2>Un prix simple, <em>sans surprise.</em></h2><p>Une création à prix fixe, puis un petit abonnement pour que votre site reste en ligne, à jour et suivi.</p></div></div>
    <div class="gr">
      <div class="card blue offer c6 rv">
        <span class="chip">Lancement · {C['places_lancement']} premiers clients</span>
        <h3>Le site, et la première année offerte</h3>
        <div class="price"><span class="roll" data-roll="{C['prix']}">{C['prix']}</span><b>€</b><small>une seule fois</small></div>
        <p class="sub">{C['tva']}</p>
        <ul>{lanc_html}</ul>
        <a class="btn w" href="contact.html?objet=site-300">Réserver une des {C['places_lancement']} places {I['arrow']}</a>
      </div>
      <div class="card offer c6 rv">
        <span class="chip b">À partir du 4e client</span>
        <h3>Le site, puis l’abonnement tout compris</h3>
        <div class="price"><span class="roll" data-roll="{C['prix']}">{C['prix']}</span><b>€</b><small>la création</small></div>
        <p class="plus">+ <span class="roll" data-roll="{C['abo']}">{C['abo']}</span>&nbsp;€ <span style="font:500 16px var(--fd);color:var(--mute)">par mois</span></p>
        <ul>{abo_html}</ul>
        <p class="sub" style="margin-bottom:18px">Engagement de 12 mois à la mise en ligne, puis on fait le point chaque année : vous continuez ou vous arrêtez sans frais.</p>
        <a class="btn k" href="contact.html?objet=site-300">Je veux mon site {I['arrow']}</a>
      </div>
      <div class="card c12 rv"><h3 style="font-size:22px;margin-bottom:6px">Compris dans la création</h3><ul class="inc">{inc_html}</ul></div>
      <div class="card c12 more rv"><p><strong>Paiement en deux fois :</strong> 150 € à la signature, 150 € à la mise en ligne. <strong>Un projet plus large ?</strong> Pages supplémentaires, réservation en ligne, boutique : nous vous préparons un devis gratuit.</p><a class="btn" href="contact.html?objet=devis">Demander un devis gratuit {I['arrow']}</a></div>
    </div>
  </div>
</section>

<section class="sec" id="methode">
  <div class="wrap">
    <div class="head rv"><span class="k">03 — La méthode</span><div><h2>De l’appel à la mise en ligne, <em>sans prise de tête.</em></h2><p>Vous n’avez rien de technique à faire. Nous nous occupons de tout, et nous restons joignables à chaque étape.</p></div></div>
    <div class="card rv">
      <div class="week" aria-label="Une semaine type : le rendez-vous, cinq jours de création, la mise en ligne">
        <span class="go">Jour 0<b>RDV</b></span><span class="on">Jour<b>1</b></span><span class="on">Jour<b>2</b></span><span class="on">Jour<b>3</b></span><span class="on">Jour<b>4</b></span><span class="on">Jour<b>5</b></span><span class="go">Ensuite<b>En ligne</b></span>
      </div>
    </div>
    <ol class="steps">
      <li class="card step rv"><span class="n">01</span><span class="chip b" style="margin-left:10px;vertical-align:super">15 minutes</span><h3>On échange</h3><p>Un appel ou un rendez-vous pour comprendre votre activité, vos clients et ce que vous voulez sur votre site.</p></li>
      <li class="card step rv"><span class="n">02</span><span class="chip b" style="margin-left:10px;vertical-align:super">5 jours ouvrés</span><h3>Nous créons votre site</h3><p>Design, textes, mise en page mobile, référencement local : nous construisons votre site sur mesure.</p></li>
      <li class="card step rv"><span class="n">03</span><span class="chip b" style="margin-left:10px;vertical-align:super">Ensemble</span><h3>Vous validez</h3><p>On parcourt le site ensemble et nous ajustons ce qui doit l’être, en deux séries de modifications.</p></li>
      <li class="card step rv"><span class="n">04</span><span class="chip b" style="margin-left:10px;vertical-align:super">Clé en main</span><h3>Mise en ligne</h3><p>Nom de domaine, hébergement et adresse e-mail pris en charge : votre site est prêt à recevoir vos clients.</p></li>
    </ol>
  </div>
</section>

<section class="sec" id="maquettes">
  <div class="wrap">
    <div class="head rv"><span class="k">04 — Maquettes</span><div><h2>Un aperçu de ce que nous pouvons faire <em>pour vous.</em></h2><p>Chaque site a son propre univers. Ces maquettes sont des établissements fictifs, créés pour montrer notre savoir-faire.</p></div></div>
    <div class="rail" id="rail" tabindex="0" aria-label="Maquettes, faites défiler">{rail}</div>
    <div style="display:flex;flex-wrap:wrap;justify-content:space-between;gap:12px;margin-top:10px"><div class="rail-nav"><button class="rb" data-rail="prev" aria-label="Maquette précédente">{I['left']}</button><button class="rb" data-rail="next" aria-label="Maquette suivante">{I['right']}</button></div><a class="btn k" href="maquettes.html">Toutes les maquettes en détail {I['arrow']}</a></div>
  </div>
</section>

<section class="sec" id="a-propos">
  <div class="wrap">
    <div class="head rv"><span class="k">05 — Qui sommes-nous</span><div><h2>Deux fondateurs, <em>près de chez vous.</em></h2></div></div>
    <div class="gr">
      <div class="c7 rv" style="display:grid;gap:18px;align-content:start">
        <p style="font-size:19px;color:var(--soft)">Nevixo, c’est <strong style="color:var(--ink)">{TEAM[0]['nom']}</strong> et <strong style="color:var(--ink)">{TEAM[1]['nom']}</strong>, deux associés qui ont lancé le projet ensemble, {C['ville_au']}, sur le plateau Est de Rouen. Nous créons des sites pour les professionnels de la région qui veulent être visibles sans y passer des semaines ni y laisser des milliers d’euros.</p>
        <p style="font-size:19px;color:var(--soft)">Vous parlez directement avec ceux qui construisent votre site. Pas de commercial, pas d’intermédiaire : <strong style="color:var(--ink)">les deux fondateurs vous suivent du premier appel jusqu’après la mise en ligne.</strong></p>
        <p class="quote">Un bon site, c’est d’abord un site qui fait sonner votre téléphone.</p>
      </div>
      <div class="c5" style="display:grid;gap:14px;align-content:start">{people}
        <ul class="facts card rv"><li><span>Basés à</span><span>{C['ville']} ({C['cp']})</span></li><li><span>Zone</span><span>Normandie</span></li><li><span>Réponse</span><span>Sous 48 h ouvrées</span></li><li><span>E-mail</span><span>{C['email']}</span></li></ul>
      </div>
    </div>
  </div>
</section>

<section class="sec" id="faq">
  <div class="wrap">
    <div class="head rv"><span class="k">06 — Questions</span><div><h2>Vos questions, <em>nos réponses.</em></h2></div></div>
    <div class="card faq rv" style="max-width:920px">{faq}</div>
  </div>
</section>

<section class="sec">
  <div class="wrap">
    <div class="card blue ctab rv">
      <div><h2>Prêt à être <em>trouvé</em> ?</h2><p>Parlons de votre commerce pendant 15 minutes. Sans engagement, et avec un devis gratuit si votre projet sort de l’offre.</p></div>
      <div class="cta"><a class="btn w lg" href="contact.html">Nous contacter {I['arrow']}</a><a class="btn o lg" href="tel:{C['tel_intl']}">{I['phone']}{C['tel']}</a></div>
    </div>
  </div>
</section>
</div>
""" + footer()


# ================================================================== MAQUETTES
def page_maquettes():
    items = []
    for i, p in enumerate(PROJETS, 1):
        feats = "".join(f"<li>{I['check']}<span>{f}</span></li>" for f in p["features"])
        items.append(f"""
    <article class="card proj rv">
      <div class="devices"><a href="{p['url']}" target="_blank" rel="noopener" aria-label="Voir le site {p['nom']} (nouvel onglet)">{frame(p, eager=(i == 1))}<div class="phone"><img src="{p['img_mobile']}" alt="{p['alt']}, version mobile" width="500" height="1083" loading="lazy"></div></a></div>
      <div>
        <p class="sub">N° {i:02d}</p>
        <div class="tags"><span class="chip b">{p['statut']}</span><span class="chip">{p['secteur']}</span><span class="chip">{p['ville']}</span></div>
        <h2>{p['nom']}</h2>
        <p style="margin-top:12px">{p['resume']}</p>
        <ul class="feats">{feats}</ul>
        <a class="btn k" href="{p['url']}" target="_blank" rel="noopener">Voir le site {I['ext']}</a>
        <p class="fine">{p['note']}</p>
      </div>
    </article>""")
    n = len(PROJETS) + 1
    items.append(f"""
    <div class="card ph rv"><span class="big" aria-hidden="true">{n:02d}</span><div><h3>Prochaine réalisation, en préparation</h3><p>Un nouveau site arrive bientôt sur cette page. Et si c’était le vôtre ?</p></div><a class="btn a" href="contact.html?objet=site-300">Réserver ma place {I['arrow']}</a></div>""")
    return head(
        "Maquettes et réalisations — Nevixo, sites internet en Normandie",
        "Découvrez les maquettes de sites internet créées par Nevixo pour les commerces et artisans de Normandie : garage, épicerie fine, salon de coloration et bientôt le vôtre.",
        "maquettes.html") + header("maquettes.html") + f"""
<section class="phero layer"><div class="wrap rv">
  <span class="eyebrow">Maquettes &amp; réalisations</span>
  <h1>Des sites qui ressemblent <em>à leur commerce.</em></h1>
  <p>Chaque site est pensé pour un métier, une clientèle et un quartier. Voici les maquettes réalisées par Nevixo, et la place réservée à nos prochains clients.</p>
</div></section>
<div class="sheet">
<section class="sec"><div class="wrap plist">{''.join(items)}</div></section>
<section class="sec"><div class="wrap">
  <div class="card blue ctab rv"><div><h2>Votre commerce, <em>ici</em>, le mois prochain ?</h2><p>Un site sur mesure à {C['prix']}&nbsp;€, livré en 5 jours ouvrés après notre rendez-vous.</p></div><div class="cta"><a class="btn w lg" href="contact.html?objet=site-300">Je veux mon site {I['arrow']}</a><a class="btn o lg" href="index.html#offre">Voir l’offre</a></div></div>
</div></section>
</div>
""" + footer()


# ================================================================== CONTACT
def page_contact():
    phones = "".join(f'<a href="tel:{m["tel_intl"]}"><span class="ic">{I["phone"]}</span><span><small>{m["nom"]}</small><strong>{m["tel"]}</strong></span>{I["right"]}</a>' for m in TEAM)
    return head(
        "Contact et devis gratuit — Nevixo, création de sites au Mesnil-Esnard",
        f"Contactez Nevixo ({NOMS}) pour votre site internet à {C['prix']} € ou un devis gratuit : {C['tel']}, {C['email']}. Réponse sous 48 h ouvrées.",
        "contact.html") + header("contact.html") + f"""
<section class="phero layer"><div class="wrap rv">
  <span class="eyebrow">Contact &amp; devis gratuit</span>
  <h1>Parlons de <em>votre</em> commerce.</h1>
  <p>Un message, un appel ou un WhatsApp : nous vous répondons personnellement sous 48 h ouvrées.</p>
</div></section>
<div class="sheet">
<section class="sec"><div class="wrap gr">
  <div class="c5" style="display:grid;gap:14px;align-content:start">
    <div class="card rv"><h2 style="font-size:24px;margin-bottom:14px">Nous joindre</h2>
      <div class="clist">{phones}
        <a href="mailto:{C['email']}"><span class="ic">{I['mail']}</span><span><small>E-mail</small><strong>{C['email']}</strong></span>{I['right']}</a>
        <a href="{C['wa']}" target="_blank" rel="noopener"><span class="ic">{I['chat']}</span><span><small>WhatsApp</small><strong>Écrire sur WhatsApp</strong></span>{I['right']}</a>
        <div><span class="ic">{I['pin']}</span><span><small>Basés à</small><strong>{C['cp']} {C['ville']}</strong></span></div>
        <div><span class="ic">{I['clock']}</span><span><small>Délai de réponse</small><strong>Sous 48 h ouvrées</strong></span></div>
      </div></div>
    <div class="card dark rv"><p><strong>Nous nous déplaçons en Normandie</strong> pour un premier rendez-vous dans votre commerce. Le devis est gratuit et sans engagement.</p></div>
  </div>
  <form class="card c7 rv" id="contact-form" name="contact" method="POST" data-netlify="true" netlify-honeypot="bot-field" novalidate>
    <h2 style="font-size:clamp(26px,3vw,34px)">Écrivez-nous</h2>
    <p class="sub" style="margin-top:6px">Les champs marqués <span style="color:var(--acc)">*</span> sont obligatoires.</p>
    <input type="hidden" name="form-name" value="contact">
    <p class="hp"><label>Ne pas remplir : <input name="bot-field" tabindex="-1" autocomplete="off"></label></p>
    <div class="fields">
      <div class="field"><label for="nom">Prénom et nom <span class="req">*</span></label><input class="fi" id="nom" name="nom" autocomplete="name" required><span class="err">Indiquez votre nom.</span></div>
      <div class="field"><label for="email">E-mail <span class="req">*</span></label><input class="fi" id="email" name="email" type="email" autocomplete="email" required><span class="err">Indiquez un e-mail valide.</span></div>
      <div class="field"><label for="telephone">Téléphone <span class="opt">(facultatif)</span></label><input class="fi" id="telephone" name="telephone" type="tel" autocomplete="tel"></div>
      <div class="field"><label for="commerce">Nom de votre commerce <span class="opt">(facultatif)</span></label><input class="fi" id="commerce" name="commerce" autocomplete="organization"></div>
      <div class="field"><label for="ville">Ville <span class="opt">(facultatif)</span></label><input class="fi" id="ville" name="ville" autocomplete="address-level2"></div>
      <div class="field"><label for="objet">Votre demande <span class="req">*</span></label>
        <select class="fi" id="objet" name="objet" required>
          <option value="site-300">Je veux mon site à {C['prix']} €</option>
          <option value="devis">Demander un devis gratuit</option>
          <option value="question">Poser une question</option>
          <option value="rdv">Prendre rendez-vous</option>
          <option value="autre">Autre</option>
        </select></div>
      <div class="field full"><label for="message">Votre message <span class="req">*</span></label><textarea class="fi" id="message" name="message" placeholder="Parlez-nous de votre activité et de ce que vous attendez de votre site." required></textarea><span class="err">Écrivez quelques mots sur votre projet.</span></div>
      <label class="consent"><input type="checkbox" name="consentement" value="oui" required><span>J’accepte que mes données soient utilisées pour répondre à ma demande, conformément à la <a href="confidentialite.html">politique de confidentialité</a>. <span style="color:var(--acc)">*</span></span></label>
    </div>
    <div class="ffoot"><button class="btn a lg" type="submit">Envoyer mon message {I['arrow']}</button><span class="sub">Vos données ne sont jamais revendues.</span></div>
    <div class="status" id="form-status" role="status" aria-live="polite"></div>
  </form>
</div></section>
</div>
""" + footer()


# ================================================================== LÉGAL
def legal_page(fname, title, desc, h1, sections):
    nav = "".join(f'<a href="#{sid}">{t}</a>' for sid, t, _ in sections)
    body = "".join(f'<h2 id="{sid}">{t}</h2>{html}' for sid, t, html in sections)
    return head(title, desc, fname) + header(fname) + f"""
<section class="phero layer"><div class="wrap rv"><span class="eyebrow">Informations légales</span><h1>{h1}</h1></div></section>
<div class="sheet"><section class="sec"><div class="wrap legal"><nav aria-label="Sommaire">{nav}</nav>
  <div class="card lb">{body}<p class="updated">Dernière mise à jour : {C['maj']}.</p></div>
</div></section></div>
""" + footer()


IDCARD = f"""<dl class="idc">
<dt>Nom commercial</dt><dd>Nevixo</dd>
<dt>Exploitant</dt><dd>{C['owner']}</dd>
<dt>Statut</dt><dd>{C['statut']}</dd>
<dt>SIRET</dt><dd>{C['siret']}</dd>
<dt>Adresse</dt><dd>{C['cp']} {C['ville']}, {C['region']}, France</dd>
<dt>Téléphone</dt><dd><a href="tel:{C['tel_intl']}">{C['tel']}</a></dd>
<dt>E-mail</dt><dd><a href="mailto:{C['email']}">{C['email']}</a></dd>
<dt>TVA</dt><dd>{C['tva']}</dd>
</dl>"""


def page_mentions():
    s = [
        ("editeur", "Éditeur du site", f"<p>Le site est édité par :</p>{IDCARD}"),
        ("publication", "Directeur de la publication", f"<p>{C['owner']}, en sa qualité d’exploitant de Nevixo.</p>"),
        ("hebergeur", "Hébergeur", "<p>Netlify, Inc.<br>101 2nd Street, Suite 575, San Francisco, CA 94105, États-Unis<br>Site : <a href=\"https://www.netlify.com\" target=\"_blank\" rel=\"noopener\">www.netlify.com</a></p>"),
        ("propriete", "Propriété intellectuelle", f"<p>L’ensemble des contenus de ce site (textes, mise en page, illustrations, logo Nevixo) est la propriété de {C['owner']}, sauf mention contraire. Toute reproduction, totale ou partielle, sans autorisation écrite préalable est interdite.</p><p>Les captures d’écran présentées sur la page Maquettes illustrent des sites conçus par Nevixo. Les établissements signalés comme fictifs n’existent pas.</p>"),
        ("donnees", "Données personnelles", "<p>Les informations envoyées via le formulaire de contact sont traitées conformément à notre <a href=\"confidentialite.html\">politique de confidentialité</a>.</p>"),
        ("cookies", "Cookies et stockage local", "<p>Ce site n’utilise aucun cookie publicitaire ni de mesure d’audience. Les polices de caractères sont hébergées directement sur le site. Seules deux préférences techniques peuvent être enregistrées dans votre navigateur : l’ambiance du ciel que vous choisissez et le fait d’avoir déjà vu l’animation d’accueil. Elles ne quittent pas votre appareil.</p>"),
        ("liens", "Liens externes", "<p>Le site peut contenir des liens vers d’autres sites (WhatsApp, maquettes hébergées séparément). Nevixo n’est pas responsable de leur contenu.</p>"),
    ]
    return legal_page("mentions-legales.html", "Mentions légales — Nevixo",
                      "Mentions légales du site Nevixo : éditeur, statut, SIRET, hébergeur et propriété intellectuelle.", "Mentions légales", s)


def page_confidentialite():
    s = [
        ("responsable", "Responsable du traitement", f"<p>{C['owner']} — Nevixo, {C['cp']} {C['ville']}. Contact : <a href=\"mailto:{C['email']}\">{C['email']}</a>.</p>"),
        ("donnees", "Données collectées", "<p>Uniquement les données que vous saisissez dans le formulaire de contact :</p><ul><li>prénom et nom, e-mail (obligatoires) ;</li><li>téléphone, nom du commerce, ville (facultatifs) ;</li><li>l’objet et le contenu de votre message.</li></ul>"),
        ("finalites", "Pourquoi ces données ?", "<p>Pour répondre à votre demande, échanger sur votre projet et, si vous le souhaitez, établir un devis. Elles ne sont jamais revendues ni utilisées pour de la publicité.</p><p>Base légale : votre consentement (case à cocher du formulaire) et les mesures précontractuelles prises à votre demande.</p>"),
        ("destinataires", "Qui y a accès ?", f"<p>Seuls les deux cofondateurs de Nevixo, {NOMS}, ont accès à vos données. Le formulaire est techniquement réceptionné par l’hébergeur du site, Netlify, Inc. (États-Unis), qui agit comme sous-traitant.</p>"),
        ("duree", "Durée de conservation", "<p>Vos données sont conservées le temps nécessaire au traitement de votre demande, puis au maximum 3 ans après notre dernier échange, sauf si une relation commerciale est engagée (les documents comptables sont alors conservés selon les durées légales).</p>"),
        ("droits", "Vos droits", f"<p>Vous disposez d’un droit d’accès, de rectification, d’effacement, de limitation, d’opposition et de portabilité de vos données, ainsi que du droit de retirer votre consentement à tout moment. Pour les exercer, écrivez à <a href=\"mailto:{C['email']}\">{C['email']}</a>.</p><p>Si vous estimez que vos droits ne sont pas respectés, vous pouvez adresser une réclamation à la CNIL : <a href=\"https://www.cnil.fr\" target=\"_blank\" rel=\"noopener\">www.cnil.fr</a>.</p>"),
        ("cookies", "Cookies", "<p>Aucun cookie publicitaire ou de mesure d’audience n’est déposé sur votre appareil. Le choix d’ambiance du ciel est seulement mémorisé dans votre navigateur.</p>"),
    ]
    return legal_page("confidentialite.html", "Politique de confidentialité — Nevixo",
                      "Comment Nevixo collecte et protège les données envoyées via le formulaire de contact : finalités, durée de conservation et droits RGPD.", "Politique de confidentialité", s)


def page_cgv():
    s = [
        ("prestataire", "Prestataire", IDCARD),
        ("objet", "Objet", "<p>Les présentes conditions générales de vente encadrent les prestations de création de sites internet et d’hébergement proposées par Nevixo à des clients professionnels (commerçants, artisans, indépendants, entreprises).</p>"),
        ("creation", "Création du site", f"<p>La création d’un site internet vitrine est proposée au prix fixe de {C['prix']}&nbsp;€. Elle comprend jusqu’à 5 pages (hors mentions légales et politique de confidentialité), un design personnalisé, l’adaptation mobile, tablette et ordinateur, un formulaire de contact, un bouton d’appel, un plan d’accès, le référencement local de base et deux séries de modifications avant la mise en ligne. Le site ne comprend pas de vente en ligne.</p><p>Le contenu précis de la prestation est détaillé sur le devis remis au client. Toute demande dépassant cette offre fait l’objet d’un devis gratuit distinct.</p>"),
        ("abonnement", "Abonnement hébergement et suivi", f"<p>L’abonnement de {C['abo']}&nbsp;€ par mois comprend l’hébergement, le renouvellement du nom de domaine au nom du client, une adresse e-mail professionnelle, les sauvegardes, jusqu’à 30 minutes de petites modifications par mois (non cumulables) et l’assistance par téléphone ou WhatsApp sous 48 heures ouvrées.</p><p>Il est souscrit pour 12 mois à compter de la mise en ligne. À chaque échéance annuelle, le client peut le poursuivre pour 12 mois ou l’arrêter sans frais, avec un préavis d’un mois. À l’arrêt, le nom de domaine reste au nom du client et Nevixo lui remet les fichiers du site.</p>"),
        ("lancement", "Offre de lancement", f"<p>Pour les {C['places_lancement']} premiers clients, le nom de domaine, l’hébergement et l’adresse e-mail sont offerts pendant la première année, sans abonnement. Au terme de cette année, le client choisit de souscrire l’abonnement ou d’arrêter sans frais. Les conditions de l’offre sont reprises sur le devis.</p>"),
        ("prix", "Prix", f"<p>Les prix sont indiqués en euros. {C['tva']}.</p>"),
        ("commande", "Commande", "<p>La commande est ferme à l’acceptation écrite du devis par le client (signature ou accord par e-mail).</p>"),
        ("delais", "Délais", "<p>Le site est livré en 5 jours ouvrés après le rendez-vous de lancement, sous réserve que le client ait transmis les informations et contenus nécessaires (textes, photos, coordonnées). Un retard dans leur transmission décale d’autant la livraison.</p>"),
        ("validation", "Validation et mise en ligne", "<p>Le site est présenté au client avant sa mise en ligne. Les ajustements demandés à cette étape, dans la limite de deux séries de modifications et du périmètre du devis, sont réalisés avant publication.</p>"),
        ("paiement", "Paiement", f"<p>La création est payable par virement en deux fois : 50 % ({C['prix']//2}&nbsp;€) à la signature du devis, 50 % ({C['prix']//2}&nbsp;€) à la mise en ligne. Les modalités de paiement de l’abonnement sont précisées sur le devis. Tout retard de paiement entraîne l’application de pénalités au taux légal ainsi que de l’indemnité forfaitaire pour frais de recouvrement de 40 € prévue par l’article L441-10 du Code de commerce.</p>"),
        ("contenus", "Contenus fournis par le client", "<p>Le client garantit disposer des droits sur les textes, photos et logos qu’il transmet, et reste responsable des informations publiées sur son site.</p>"),
        ("propriete", "Propriété", "<p>Après paiement complet de la création, le client dispose librement de son site et de ses contenus. Nevixo peut citer la réalisation dans ses références, sauf refus écrit du client.</p>"),
        ("droit", "Droit applicable", "<p>Les présentes conditions sont soumises au droit français. En cas de litige, une solution amiable sera recherchée en priorité.</p>"),
    ]
    return legal_page("cgv.html", "Conditions générales de vente — Nevixo",
                      f"Conditions générales de vente de Nevixo : création de site à {C['prix']} €, abonnement de {C['abo']} € par mois, commande, délais, paiement.", "Conditions générales de vente", s)


def page_404():
    return head("Page introuvable — Nevixo", "Cette page n’existe pas ou a été déplacée.", "404.html", noindex=True) + header("") + f"""
<section class="nf layer"><div><div class="code">404</div><h1>Cette page s’est perdue dans la vallée.</h1><p>Elle a peut-être été déplacée. Pas de panique, on vous ramène.</p><a class="btn w lg" href="index.html">Retour à l’accueil {I['arrow']}</a></div></section>
""" + footer()


PAGES = {
    "index.html": page_index, "maquettes.html": page_maquettes, "contact.html": page_contact,
    "mentions-legales.html": page_mentions, "confidentialite.html": page_confidentialite,
    "cgv.html": page_cgv, "404.html": page_404,
}

if __name__ == "__main__":
    for name, fn in PAGES.items():
        with open(os.path.join(OUT, name), "w", encoding="utf-8") as f:
            f.write(fn())
    today = datetime.date.today().isoformat()
    urls = [p for p in PAGES if p != "404.html"]
    with open(os.path.join(OUT, "sitemap.xml"), "w") as f:
        f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n')
        for u in urls:
            loc = C["site_url"] + "/" + ("" if u == "index.html" else u)
            pr = "1.0" if u == "index.html" else ("0.8" if u in ("maquettes.html", "contact.html") else "0.3")
            f.write(f"  <url><loc>{loc}</loc><lastmod>{today}</lastmod><priority>{pr}</priority></url>\n")
        f.write("</urlset>\n")
    with open(os.path.join(OUT, "robots.txt"), "w") as f:
        f.write(f"User-agent: *\nAllow: /\n\nSitemap: {C['site_url']}/sitemap.xml\n")
    print("OK :", ", ".join(PAGES))
