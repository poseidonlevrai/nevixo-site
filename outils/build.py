#!/usr/bin/env python3
"""Générateur du site statique Nevixo.
Modifier les données ci-dessous (CONFIG, PROJETS) puis relancer :  python3 build.py
Les pages HTML sont écrites dans ../nevixo/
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
    "maj": "4 décembre 2026",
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

# ------------------------------------------------------------------ ICÔNES (style Lucide)
I = {
 "arrow": '<svg class="arrow" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>',
 "ext": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7 17 17 7M8 7h9v9"/></svg>',
 "phone": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1 1 .4 1.9.7 2.8a2 2 0 0 1-.5 2.1L8 9.9a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.8.7a2 2 0 0 1 1.7 2z"/></svg>',
 "mail": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="2" y="4" width="20" height="16" rx="2"/><path d="m22 7-10 6L2 7"/></svg>',
 "pin": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M20 10c0 6-8 12-8 12S4 16 4 10a8 8 0 0 1 16 0z"/><circle cx="12" cy="10" r="3"/></svg>',
 "clock": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="10"/><path d="M12 6v6l4 2"/></svg>',
 "check": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="10"/><path d="m8 12 3 3 5-6"/></svg>',
 "chat": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7.9 20A9 9 0 1 0 4 16.1L2 22z"/></svg>',
 "wa": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M17.5 14.4c-.3-.1-1.8-.9-2-1-.3-.1-.5-.1-.7.1-.2.3-.8 1-.9 1.2-.2.2-.3.2-.6.1-.3-.1-1.2-.5-2.4-1.5-.9-.8-1.5-1.8-1.6-2.1-.2-.3 0-.5.1-.6l.4-.5.3-.5v-.5c0-.1-.7-1.6-.9-2.2-.2-.6-.5-.5-.7-.5h-.6c-.2 0-.5.1-.8.4-.3.3-1 1-1 2.5s1.1 2.9 1.2 3.1c.1.2 2.1 3.2 5.1 4.5.7.3 1.3.5 1.7.6.7.2 1.4.2 1.9.1.6-.1 1.8-.7 2-1.4.2-.7.2-1.3.2-1.4-.1-.1-.3-.2-.6-.3zM12 21.8c-1.8 0-3.5-.5-5-1.4l-.4-.2-3.7 1 1-3.6-.2-.4A9.8 9.8 0 1 1 12 21.8zm8.4-18.2A11.8 11.8 0 0 0 1.7 17.9L0 24l6.3-1.6A11.8 11.8 0 0 0 24 12a11.7 11.7 0 0 0-3.6-8.4z"/></svg>',
 "file": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><path d="M14 2v6h6M9 13h6M9 17h6"/></svg>',
}

NAV = [("index.html", "Accueil"), ("index.html#offre", "L’offre"), ("maquettes.html", "Maquettes"), ("contact.html", "Contact")]


def head(title, desc, path, extra_ld=None, noindex=False):
    url = C["site_url"] + "/" + ("" if path == "index.html" else path)
    ld = {
        "@context": "https://schema.org",
        "@type": "ProfessionalService",
        "@id": C["site_url"] + "/#nevixo",
        "name": "Nevixo",
        "description": "Création de sites internet pour les commerces et artisans locaux en Normandie.",
        "url": C["site_url"] + "/",
        "logo": C["site_url"] + "/assets/img/icon-192.png",
        "image": C["site_url"] + "/assets/img/og-nevixo.jpg",
        "telephone": C["tel_intl"],
        "email": C["email"],
        "founder": [{"@type": "Person", "name": m["nom"], "telephone": m["tel_intl"]} for m in C["team"]],
        "address": {"@type": "PostalAddress", "addressLocality": C["ville"], "postalCode": C["cp"], "addressRegion": C["region"], "addressCountry": "FR"},
        "areaServed": [{"@type": "AdministrativeArea", "name": "Normandie"}, {"@type": "City", "name": "Rouen"}],
        "priceRange": f"{C['prix']} €",
        "makesOffer": {"@type": "Offer", "name": "Site internet vitrine sur mesure", "price": str(C["prix"]), "priceCurrency": "EUR"},
    }
    lds = [ld] + (extra_ld or [])
    ld_html = "\n".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in lds)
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
<meta name="theme-color" content="#F4F3EE">
<meta property="og:type" content="website">
<meta property="og:locale" content="fr_FR">
<meta property="og:site_name" content="Nevixo">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{C['site_url']}/assets/img/og-nevixo.jpg">
<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" type="image/png" sizes="32x32" href="assets/img/favicon-32.png">
<link rel="apple-touch-icon" href="assets/img/apple-touch-icon.png">
<link rel="preload" href="assets/fonts/space-grotesk-latin-600-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="assets/fonts/instrument-sans-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="assets/css/style.css">
{ld_html}
</head>"""


def header(active):
    links = "".join(
        f'<a href="{h}"{" aria-current=\"page\"" if h == active else ""}>{t}</a>' for h, t in NAV
    )
    return f"""<body>
<a class="skip" href="#contenu">Aller au contenu</a>
<header class="site-header">
  <div class="wrap nav">
    <a class="brand" href="index.html" aria-label="Nevixo — accueil"><img src="assets/img/icon-192.png" alt="" width="32" height="32">Nevixo</a>
    <nav class="nav-links" id="nav-links" aria-label="Navigation principale">{links}</nav>
    <div class="nav-cta">
      <a class="nav-tel" href="tel:{C['tel_intl']}">{I['phone']}{C['tel']}</a>
      <a class="btn btn-ink" href="contact.html">Nous contacter</a>
      <button class="burger" aria-label="Ouvrir le menu" aria-expanded="false" aria-controls="nav-links"><span></span></button>
    </div>
  </div>
</header>
<main id="contenu">"""


def footer():
    year = datetime.date.today().year
    return f"""</main>
<footer class="site-footer">
  <div class="wrap">
    <div class="footer-top">
      <div>
        <a class="brand" href="index.html"><img src="assets/img/icon-192.png" alt="" width="32" height="32" loading="lazy">Nevixo</a>
        <p class="footer-tag">Des sites internet clairs et efficaces pour les commerces et artisans de Normandie. Un seul tarif : {C['prix']}&nbsp;€.</p>
      </div>
      <div>
        <h4>Le site</h4>
        <ul><li><a href="index.html">Accueil</a></li><li><a href="index.html#offre">L’offre à {C['prix']}&nbsp;€</a></li><li><a href="maquettes.html">Maquettes</a></li><li><a href="index.html#faq">Questions fréquentes</a></li><li><a href="contact.html">Contact &amp; devis</a></li></ul>
      </div>
      <div>
        <h4>Contact</h4>
        <ul>{"".join(f'<li><a href="tel:{m["tel_intl"]}">{m["tel"]}</a> <span style="opacity:.6">· {m["nom"].split()[0]}</span></li>' for m in C["team"])}<li><a href="mailto:{C['email']}">{C['email']}</a></li><li><a href="{C['wa']}" target="_blank" rel="noopener">WhatsApp</a></li><li>{C['cp']} {C['ville']}</li></ul>
      </div>
      <div>
        <h4>Informations légales</h4>
        <div class="admin">
          <span><b>{C['owner']}</b> — Nevixo</span>
          <span>{C['statut']}</span>
          <span>SIRET : {C['siret']}</span>
          <span>{C['cp']} {C['ville']}, {C['region']}, France</span>
          <span>{C['tva']}</span>
        </div>
      </div>
    </div>
    <div class="footer-bottom">
      <span>© {year} Nevixo — {C['owner']}. Tous droits réservés.</span>
      <nav aria-label="Liens légaux"><a href="mentions-legales.html">Mentions légales</a><a href="confidentialite.html">Confidentialité</a><a href="cgv.html">CGV</a></nav>
    </div>
  </div>
</footer>
<a class="wa" href="{C['wa']}" target="_blank" rel="noopener" aria-label="Écrire sur WhatsApp">{I['wa']}</a>
<script src="assets/js/main.js" defer></script>
</body>
</html>
"""


def devices(p, eager=False):
    loading = 'fetchpriority="high"' if eager else 'loading="lazy"'
    host = p["url"].split("//")[1].rstrip("/")
    return f"""<div class="browser"><div class="browser-bar"><i></i><i></i><i></i><b>{host}</b></div>
      <picture><source srcset="{p['img_desktop']}" type="image/webp"><img src="{p['img_desktop_fallback']}" alt="{p['alt']}, version ordinateur" width="800" height="500" {loading}></picture></div>
    <div class="phone"><img src="{p['img_mobile']}" alt="{p['alt']}, version mobile" width="500" height="1083" loading="lazy"></div>"""


FAQ = [
    ("Qu’est-ce qui est compris dans les 300 € ?",
     f"Le design sur mesure, l’adaptation mobile, tablette et ordinateur, le formulaire de contact, le plan d’accès Google Maps, le référencement local de base, le nom de domaine et l’hébergement, et la mise en ligne. Le détail exact est repris sur votre devis avant de commencer."),
    ("En combien de temps mon site est-il en ligne ?",
     "Le site est créé en 5 jours ouvrés après notre rendez-vous. On le valide ensemble, puis nous nous occupons de la mise en ligne."),
    ("Je ne suis pas à l’aise avec l’informatique. C’est un problème ?",
     "Pas du tout, c’est justement notre travail. Vous nous donnez vos informations et vos photos si vous en avez, nous nous occupons de tout le reste."),
    ("Et si j’ai besoin de plus qu’un site vitrine ?",
     "Pages supplémentaires, réservation en ligne, boutique… Décrivez-nous votre projet : nous vous préparons un <a href=\"contact.html?objet=devis\">devis gratuit</a> et sans engagement."),
    ("Vous vous déplacez ?",
     f"Oui. Nous sommes basés {C['ville_au']} et nous nous déplaçons en Normandie pour un premier rendez-vous. On peut aussi faire le point par téléphone ou en visio."),
    ("Est-ce que vous me garantissez la première place sur Google ?",
     "Non, et personne ne peut honnêtement le garantir. En revanche, votre site est construit dès le départ pour être bien compris par Google : titres, descriptions, informations locales, vitesse et mobile."),
]


# ================================================================== ACCUEIL
def page_index():
    p = PROJETS[0]
    faq_ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a.replace('<a href="contact.html?objet=devis">', '').replace('</a>', '')}} for q, a in FAQ]}
    faq_html = "".join(f'<details><summary>{q}<span class="plus" aria-hidden="true"></span></summary><div class="answer">{a}</div></details>' for q, a in FAQ)
    trades = "".join(f"<span>{t}</span>" for t in ["Boulangeries", "Restaurants", "Salons de coiffure", "Garages", "Artisans du bâtiment", "Fleuristes", "Instituts de beauté", "Commerces de proximité"] * 2)
    inc = [
        ("Design sur mesure", "À vos couleurs, pensé pour votre métier — pas un modèle tout fait."),
        ("Mobile, tablette et ordinateur", "Lisible et rapide sur tous les écrans, là où vos clients vous cherchent."),
        ("Formulaire de contact", "Vos clients vous écrivent directement depuis le site."),
        ("Plan d’accès Google Maps", "Pour trouver votre adresse en un geste."),
        ("Référencement local de base", "Titres, descriptions et informations locales optimisés pour Google."),
        ("Nom de domaine et hébergement", "Votre adresse web et la mise en ligne, gérées pour vous."),
        ("Livré en 5 jours ouvrés", "Après notre rendez-vous, puis validé ensemble avant la mise en ligne."),
    ]
    inc_html = "".join(f"<li>{I['check']}<div><strong>{a}</strong><span>{b}</span></div></li>" for a, b in inc)
    return head(
        "Nevixo — Création de site internet à 300 € pour commerces en Normandie",
        f"Site internet professionnel pour commerces et artisans normands : design sur mesure, mobile, référencement local. Livré en 5 jours ouvrés, un seul tarif de {C['prix']}&nbsp;€. Basé au Mesnil-Esnard.",
        "index.html", [faq_ld]) + header("index.html") + f"""
<section class="hero">
  <div class="wrap hero-grid">
    <div>
      <span class="eyebrow">Création de sites internet · {C['ville']}, Normandie</span>
      <h1>Votre commerce mérite d’être <span class="accent">trouvé</span> sur Google.</h1>
      <p class="hero-lead">Nous créons des sites internet professionnels pour les commerces et artisans normands. Livré en 5 jours ouvrés, <strong>un seul tarif : {C['prix']}&nbsp;€</strong>.</p>
      <div class="hero-actions">
        <a class="btn btn-primary" href="#offre">Voir l’offre à {C['prix']}&nbsp;€ {I['arrow']}</a>
        <a class="btn btn-ghost" href="contact.html?objet=devis">Demander un devis gratuit</a>
      </div>
      <div class="hero-meta">
        <span>{I['clock']}Livré en 5 jours ouvrés</span>
        <span>{I['pin']}Nous nous déplaçons en Normandie</span>
        <span>{I['check']}Prix fixe, annoncé d’avance</span>
      </div>
    </div>
    <div class="hero-visual" aria-label="Exemple de site réalisé par Nevixo">
      {devices(p, eager=True)}
      <div class="price-tag"><small>Le site</small><strong>{C['prix']}&nbsp;€</strong></div>
    </div>
  </div>
</section>

<div class="trades" aria-hidden="true"><div class="trades-track">{trades}</div></div>

<section class="section" id="constat">
  <div class="wrap">
    <div class="section-head reveal">
      <span class="sec-num">01 — Le constat</span>
      <div><h2>Sans site, vos clients passent <span class="accent">à côté</span> de vous.</h2></div>
    </div>
    <div class="problems">
      <div class="problem reveal"><span class="n">01</span><h3>Introuvable sur Google</h3><p>Quelqu’un cherche votre métier dans votre ville : si vous n’apparaissez pas, c’est votre concurrent qu’il appelle.</p></div>
      <div class="problem reveal"><span class="n">02</span><h3>Des devis d’agence hors de prix</h3><p>Des milliers d’euros pour un site qui ne ressemble pas à votre commerce et que vous ne savez pas faire évoluer.</p></div>
      <div class="problem reveal"><span class="n">03</span><h3>Des mois d’attente</h3><p>Pendant ce temps, les clients qui vous cherchent aujourd’hui ne vous trouvent pas.</p></div>
    </div>
    <div class="journey reveal">
      <h3>Le parcours d’un client <span class="accent">perdu</span>, en quatre étapes.</h3>
      <ol class="steps-line">
        <li><p>Il entend parler de vous</p></li>
        <li><p>Il vous cherche sur Google</p></li>
        <li><p>Il ne trouve rien — ou tombe sur un concurrent</p></li>
        <li class="lost"><p>Il appelle quelqu’un d’autre</p></li>
      </ol>
      <p class="journey-foot">Un site clair, rapide et bien référencé localement, c’est <strong>la réponse à l’étape 2</strong>. Celle où tout se joue.</p>
    </div>
  </div>
</section>

<section class="section offer-sec" id="offre">
  <div class="wrap">
    <div class="section-head reveal">
      <span class="sec-num">02 — L’offre</span>
      <div><h2>Une seule offre. <span class="accent">Tout compris.</span></h2><p>Pas de formules à comparer, pas d’options cachées : un site professionnel complet, à un prix fixe.</p></div>
    </div>
    <div class="ticket reveal">
      <span class="ticket-notch t" aria-hidden="true"></span><span class="ticket-notch b" aria-hidden="true"></span>
      <div class="ticket-left">
        <span class="eyebrow">Offre Nevixo</span>
        <h3>Votre site internet professionnel</h3>
        <div class="price" aria-label="{C['prix']} euros"><span class="amount">{C['prix']}</span><span class="cur">€</span></div>
        <p class="price-note">Prix fixe · {C['tva']}</p>
        <div class="spacer"></div>
        <a class="btn btn-light" href="contact.html?objet=site-300">Je veux mon site {I['arrow']}</a>
      </div>
      <div class="ticket-right">
        <h4>Ce qui est inclus</h4>
        <ul class="includes">{inc_html}</ul>
      </div>
    </div>
    <div class="offer-more reveal">
      <p><strong>Un projet plus large ?</strong> Pages supplémentaires, réservation en ligne, boutique… Nous vous préparons un devis gratuit et sans engagement.</p>
      <a class="btn btn-ghost" href="contact.html?objet=devis">Demander un devis gratuit {I['arrow']}</a>
    </div>
  </div>
</section>

<section class="section" id="methode">
  <div class="wrap">
    <div class="section-head reveal">
      <span class="sec-num">03 — La méthode</span>
      <div><h2>De l’appel à la mise en ligne, <span class="accent">sans prise de tête.</span></h2><p>Vous n’avez rien de technique à faire. Nous nous occupons de tout, et nous restons joignables à chaque étape.</p></div>
    </div>
    <ol class="method">
      <li class="reveal"><span class="num">01</span><span class="when">15 minutes</span><h3>On échange</h3><p>Un appel ou un rendez-vous pour comprendre votre activité, vos clients et ce que vous voulez sur votre site.</p></li>
      <li class="reveal"><span class="num">02</span><span class="when">5 jours ouvrés</span><h3>Nous créons votre site</h3><p>Design, textes, mise en page mobile, référencement local : nous construisons votre site sur mesure.</p></li>
      <li class="reveal"><span class="num">03</span><span class="when">Ensemble</span><h3>Vous validez</h3><p>On parcourt le site ensemble et nous ajustons ce qui doit l’être avant la mise en ligne.</p></li>
      <li class="reveal"><span class="num">04</span><span class="when">Clé en main</span><h3>Mise en ligne</h3><p>Nom de domaine et hébergement pris en charge : votre site est en ligne, prêt à recevoir vos clients.</p></li>
    </ol>
  </div>
</section>

<section class="section offer-sec" id="maquettes">
  <div class="wrap">
    <div class="section-head reveal">
      <span class="sec-num">04 — Maquettes</span>
      <div><h2>Un aperçu de ce que nous pouvons faire <span class="accent">pour vous.</span></h2></div>
    </div>
    <article class="project reveal">
      <a class="project-media" href="{p['url']}" target="_blank" rel="noopener" aria-label="Voir la maquette {p['nom']} (nouvel onglet)">{devices(p)}</a>
      <div>
        <span class="tags"><span class="tag blue">{p['statut']}</span><span class="tag">{p['secteur']}</span><span class="tag">{p['ville']}</span></span>
        <h3>{p['nom']}</h3>
        <p style="margin-top:14px">{p['resume']}</p>
        <div class="project-actions" style="margin-top:26px">
          <a class="btn btn-ink" href="{p['url']}" target="_blank" rel="noopener">Voir le site {I['ext']}</a>
          <a class="btn btn-ghost" href="maquettes.html">Toutes les maquettes</a>
        </div>
      </div>
    </article>
  </div>
</section>

<section class="section" id="a-propos">
  <div class="wrap about">
    <aside class="about-card reveal">
      <span class="sec-num" style="color:rgba(255,255,255,.55)">Les cofondateurs</span>
      <div class="people">{"".join(f'<div class="person"><div class="mono" aria-hidden="true">{m["init"]}</div><div><h3>{m["nom"]}</h3><p>Cofondateur de Nevixo</p><a href="tel:{m["tel_intl"]}">{m["tel"]}</a></div></div>' for m in C["team"])}</div>
      <ul>
        <li><span>Basés à</span><span>{C['ville']} ({C['cp']})</span></li>
        <li><span>Zone</span><span>Normandie</span></li>
        <li><span>Réponse</span><span>Sous 48 h ouvrées</span></li>
        <li><span>Email</span><span>{C['email']}</span></li>
      </ul>
    </aside>
    <div class="about-text reveal">
      <span class="sec-num">05 — Qui sommes-nous</span>
      <h2 style="margin-top:14px">Deux fondateurs, <span class="accent">près de chez vous.</span></h2>
      <p>Nevixo, c’est <strong>Thomas Le Corre</strong> et <strong>Raphael Prins</strong>, deux associés qui ont lancé le projet ensemble, {C['ville_au']}, sur le plateau Est de Rouen. Nous créons des sites pour les professionnels de la région qui veulent être visibles sans y passer des semaines ni y laisser des milliers d’euros.</p>
      <p>Vous parlez directement avec ceux qui construisent votre site. Pas de commercial, pas d’intermédiaire : <strong>les deux fondateurs vous suivent du premier appel jusqu’après la mise en ligne.</strong></p>
      <p class="quote-line">Un bon site, c’est d’abord un site qui fait sonner votre téléphone.</p>
    </div>
  </div>
</section>

<section class="section offer-sec" id="faq">
  <div class="wrap">
    <div class="section-head reveal">
      <span class="sec-num">06 — Questions</span>
      <div><h2>Vos questions, <span class="accent">nos réponses.</span></h2></div>
    </div>
    <div class="faq reveal">{faq_html}</div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="cta-band reveal">
      <div>
        <h2>Prêt à être <span class="accent">trouvé</span> ?</h2>
        <p>Parlons de votre commerce pendant 15 minutes. Sans engagement, et avec un devis gratuit si votre projet sort de l’offre à {C['prix']}&nbsp;€.</p>
      </div>
      <div class="cta-actions">
        <a class="btn btn-light" href="contact.html">Nous contacter {I['arrow']}</a>
        <a class="btn btn-ghost" href="tel:{C['tel_intl']}">{I['phone']}{C['tel']}</a>
      </div>
    </div>
  </div>
</section>
""" + footer()


# ================================================================== MAQUETTES
def page_maquettes():
    items = []
    for i, p in enumerate(PROJETS, 1):
        feats = "".join(f"<li>{f}</li>" for f in p["features"])
        items.append(f"""
    <article class="project reveal">
      <a class="project-media" href="{p['url']}" target="_blank" rel="noopener" aria-label="Voir le site {p['nom']} (nouvel onglet)">{devices(p, eager=(i == 1))}</a>
      <div>
        <span class="project-index">N° {i:02d}</span>
        <span class="tags"><span class="tag blue">{p['statut']}</span><span class="tag">{p['secteur']}</span><span class="tag">{p['ville']}</span></span>
        <h2 style="font-size:clamp(30px,3.6vw,44px)">{p['nom']}</h2>
        <p style="margin-top:14px;color:var(--ink-2)">{p['resume']}</p>
        <ul class="feats" style="margin:20px 0 28px;display:grid;gap:10px">{feats}</ul>
        <div class="project-actions"><a class="btn btn-ink" href="{p['url']}" target="_blank" rel="noopener">Voir le site {I['ext']}</a></div>
        <p class="fine">{p['note']}</p>
      </div>
    </article>""")
    n = len(PROJETS) + 1
    items.append(f"""
    <div class="placeholder reveal">
      <span class="big" aria-hidden="true">{n:02d}</span>
      <div><h3>Prochaine réalisation — en préparation</h3><p>Un nouveau site arrive bientôt sur cette page. Et si c’était le vôtre ?</p></div>
      <a class="btn btn-primary" href="contact.html?objet=site-300">Réserver ma place {I['arrow']}</a>
    </div>""")
    return head(
        "Maquettes et réalisations — Nevixo, sites internet en Normandie",
        "Découvrez les maquettes et sites internet réalisés par Nevixo pour les commerces et artisans de Normandie : site de démonstration et bientôt le vôtre.",
        "maquettes.html") + header("maquettes.html") + f"""
<section class="page-hero">
  <div class="wrap">
    <span class="eyebrow">Maquettes &amp; réalisations</span>
    <h1>Des sites qui ressemblent <span class="accent">à leur commerce.</span></h1>
    <p>Chaque site est pensé pour un métier, une clientèle et un quartier. Voici les maquettes réalisées par Nevixo — et la place réservée à nos prochains clients.</p>
  </div>
</section>
<section class="section">
  <div class="wrap project-list">{''.join(items)}
  </div>
</section>
<section class="section" style="padding-top:0">
  <div class="wrap">
    <div class="cta-band reveal">
      <div><h2>Votre commerce, <span class="accent">ici</span>, le mois prochain ?</h2><p>Un site sur mesure à {C['prix']}&nbsp;€, livré en 5 jours ouvrés après notre rendez-vous.</p></div>
      <div class="cta-actions"><a class="btn btn-light" href="contact.html?objet=site-300">Je veux mon site {I['arrow']}</a><a class="btn btn-ghost" href="index.html#offre">Voir le détail de l’offre</a></div>
    </div>
  </div>
</section>
""" + footer()


# ================================================================== CONTACT
def page_contact():
    return head(
        "Contact et devis gratuit — Nevixo, création de sites au Mesnil-Esnard",
        f"Contactez Nevixo (Thomas Le Corre et Raphael Prins) pour votre site internet à {C['prix']}&nbsp;€ ou un devis gratuit : {C['tel']}, {C['email']}. Réponse sous 48 h ouvrées. Le Mesnil-Esnard, Normandie.",
        "contact.html") + header("contact.html") + f"""
<section class="page-hero">
  <div class="wrap">
    <span class="eyebrow">Contact &amp; devis gratuit</span>
    <h1>Parlons de <span class="accent">votre</span> commerce.</h1>
    <p>Un message, un appel ou un WhatsApp : nous vous répondons personnellement sous 48 h ouvrées.</p>
  </div>
</section>
<section class="section" style="padding-top:clamp(40px,6vw,72px)">
  <div class="wrap contact-grid">
    <div>
      <div class="contact-cards">
{"".join(f'        <a class="c-card" href="tel:{m["tel_intl"]}"><span class="ic">{I["phone"]}</span><span><small>{m["nom"]}</small><strong>{m["tel"]}</strong></span></a>' for m in C["team"])}
        <a class="c-card" href="mailto:{C['email']}"><span class="ic">{I['mail']}</span><span><small>Email</small><strong>{C['email']}</strong></span></a>
        <a class="c-card" href="{C['wa']}" target="_blank" rel="noopener"><span class="ic">{I['chat']}</span><span><small>WhatsApp</small><strong>Écrire sur WhatsApp</strong></span></a>
        <div class="c-card"><span class="ic">{I['pin']}</span><span><small>Basés à</small><strong>{C['cp']} {C['ville']}</strong></span></div>
        <div class="c-card"><span class="ic">{I['clock']}</span><span><small>Délai de réponse</small><strong>Sous 48 h ouvrées</strong></span></div>
      </div>
      <p class="c-note"><strong>Nous nous déplaçons en Normandie</strong> pour un premier rendez-vous dans votre commerce. Le devis est gratuit et sans engagement.</p>
    </div>

    <form class="form" id="contact-form" name="contact" method="POST" data-netlify="true" netlify-honeypot="bot-field" novalidate>
      <h2>Écrivez-nous</h2>
      <p>Les champs marqués <span style="color:var(--blue)">*</span> sont obligatoires.</p>
      <input type="hidden" name="form-name" value="contact">
      <p class="hp"><label>Ne pas remplir : <input name="bot-field" tabindex="-1" autocomplete="off"></label></p>
      <div class="fields">
        <div class="field"><label for="nom">Prénom et nom <span class="req">*</span></label><input id="nom" name="nom" autocomplete="name" required><span class="err">Indiquez votre nom.</span></div>
        <div class="field"><label for="email">Email <span class="req">*</span></label><input id="email" name="email" type="email" autocomplete="email" required><span class="err">Indiquez un email valide.</span></div>
        <div class="field"><label for="telephone">Téléphone <span class="opt">(facultatif)</span></label><input id="telephone" name="telephone" type="tel" autocomplete="tel"></div>
        <div class="field"><label for="commerce">Nom de votre commerce <span class="opt">(facultatif)</span></label><input id="commerce" name="commerce" autocomplete="organization"></div>
        <div class="field"><label for="ville">Ville <span class="opt">(facultatif)</span></label><input id="ville" name="ville" autocomplete="address-level2"></div>
        <div class="field"><label for="objet">Votre demande <span class="req">*</span></label>
          <select id="objet" name="objet" required>
            <option value="site-300">Je veux mon site à {C['prix']}&nbsp;€</option>
            <option value="devis">Demander un devis gratuit</option>
            <option value="question">Poser une question</option>
            <option value="rdv">Prendre rendez-vous</option>
            <option value="autre">Autre</option>
          </select></div>
        <div class="field full"><label for="message">Votre message <span class="req">*</span></label><textarea id="message" name="message" placeholder="Parlez-nous de votre activité et de ce que vous attendez de votre site." required></textarea><span class="err">Écrivez quelques mots sur votre projet.</span></div>
        <label class="consent"><input type="checkbox" name="consentement" value="oui" required><span>J’accepte que mes données soient utilisées pour répondre à ma demande, conformément à la <a href="confidentialite.html">politique de confidentialité</a>. <span style="color:var(--blue)">*</span></span></label>
      </div>
      <div class="form-foot">
        <button class="btn btn-primary" type="submit">Envoyer mon message {I['arrow']}</button>
        <small>Vos données ne sont jamais revendues.</small>
      </div>
      <div class="form-status" id="form-status" role="status" aria-live="polite"></div>
    </form>
  </div>
</section>
""" + footer()


# ================================================================== LÉGAL
def legal_page(fname, title, desc, h1, sections):
    nav = "".join(f'<a href="#{sid}">{t}</a>' for sid, t, _ in sections)
    body = "".join(f'<h2 id="{sid}">{t}</h2>{html}' for sid, t, html in sections)
    return head(title, desc, fname) + header(fname) + f"""
<section class="page-hero"><div class="wrap"><span class="eyebrow">Informations légales</span><h1>{h1}</h1></div></section>
<section class="section" style="padding-top:clamp(40px,6vw,72px)">
  <div class="wrap legal"><nav aria-label="Sommaire">{nav}</nav>
    <div class="legal-body">{body}<p class="updated">Dernière mise à jour : {C['maj']}.</p></div>
  </div>
</section>
""" + footer()


IDCARD = f"""<dl class="idcard">
<dt>Nom commercial</dt><dd>Nevixo</dd>
<dt>Exploitant</dt><dd>{C['owner']}</dd>
<dt>Statut</dt><dd>{C['statut']}</dd>
<dt>SIRET</dt><dd>{C['siret']}</dd>
<dt>Adresse</dt><dd>{C['cp']} {C['ville']}, {C['region']}, France</dd>
<dt>Téléphone</dt><dd><a href="tel:{C['tel_intl']}">{C['tel']}</a></dd>
<dt>Email</dt><dd><a href="mailto:{C['email']}">{C['email']}</a></dd>
<dt>TVA</dt><dd>{C['tva']}</dd>
</dl>"""


def page_mentions():
    s = [
        ("editeur", "Éditeur du site", f"<p>Le site est édité par :</p>{IDCARD}"),
        ("publication", "Directeur de la publication", f"<p>{C['owner']}, en sa qualité d’exploitant de Nevixo.</p>"),
        ("hebergeur", "Hébergeur", "<p>Netlify, Inc.<br>101 2nd Street, Suite 575, San Francisco, CA 94105, États-Unis<br>Site : <a href=\"https://www.netlify.com\" target=\"_blank\" rel=\"noopener\">www.netlify.com</a></p>"),
        ("propriete", "Propriété intellectuelle", f"<p>L’ensemble des contenus de ce site (textes, mise en page, logo Nevixo, éléments graphiques) est la propriété de {C['owner']}, sauf mention contraire. Toute reproduction, totale ou partielle, sans autorisation écrite préalable est interdite.</p><p>Les captures d’écran présentées sur la page Maquettes illustrent des sites conçus par Nevixo. Les établissements signalés comme fictifs n’existent pas.</p>"),
        ("donnees", "Données personnelles", "<p>Les informations envoyées via le formulaire de contact sont traitées conformément à notre <a href=\"confidentialite.html\">politique de confidentialité</a>.</p>"),
        ("cookies", "Cookies", "<p>Ce site n’utilise aucun cookie publicitaire ni de mesure d’audience. Les polices de caractères sont hébergées directement sur le site : aucune donnée n’est transmise à un service tiers lors de votre visite. Aucun bandeau de consentement n’est donc nécessaire.</p>"),
        ("liens", "Liens externes", "<p>Le site peut contenir des liens vers d’autres sites (WhatsApp, maquettes hébergées séparément). Nevixo n’est pas responsable de leur contenu.</p>"),
    ]
    return legal_page("mentions-legales.html", "Mentions légales — Nevixo",
                      "Mentions légales du site Nevixo : éditeur, statut, SIRET, hébergeur et propriété intellectuelle.",
                      "Mentions légales", s)


def page_confidentialite():
    s = [
        ("responsable", "Responsable du traitement", f"<p>{C['owner']} — Nevixo, {C['cp']} {C['ville']}. Contact : <a href=\"mailto:{C['email']}\">{C['email']}</a>.</p>"),
        ("donnees", "Données collectées", "<p>Uniquement les données que vous saisissez dans le formulaire de contact :</p><ul><li>prénom et nom, email (obligatoires) ;</li><li>téléphone, nom du commerce, ville (facultatifs) ;</li><li>l’objet et le contenu de votre message.</li></ul>"),
        ("finalites", "Pourquoi ces données ?", "<p>Pour répondre à votre demande, échanger sur votre projet et, si vous le souhaitez, établir un devis. Elles ne sont jamais revendues ni utilisées pour de la publicité.</p><p>Base légale : votre consentement (case à cocher du formulaire) et les mesures précontractuelles prises à votre demande.</p>"),
        ("destinataires", "Qui y a accès ?", f"<p>Seuls les deux cofondateurs de Nevixo, Thomas Le Corre et Raphael Prins, ont accès à vos données. Le formulaire est techniquement réceptionné par l’hébergeur du site, Netlify, Inc. (États-Unis), qui agit comme sous-traitant.</p>"),
        ("duree", "Durée de conservation", "<p>Vos données sont conservées le temps nécessaire au traitement de votre demande, puis au maximum 3 ans après notre dernier échange, sauf si une relation commerciale est engagée (les documents comptables sont alors conservés selon les durées légales).</p>"),
        ("droits", "Vos droits", f"<p>Vous disposez d’un droit d’accès, de rectification, d’effacement, de limitation, d’opposition et de portabilité de vos données, ainsi que du droit de retirer votre consentement à tout moment. Pour les exercer, écrivez à <a href=\"mailto:{C['email']}\">{C['email']}</a>.</p><p>Si vous estimez que vos droits ne sont pas respectés, vous pouvez adresser une réclamation à la CNIL : <a href=\"https://www.cnil.fr\" target=\"_blank\" rel=\"noopener\">www.cnil.fr</a>.</p>"),
        ("cookies", "Cookies", "<p>Aucun cookie publicitaire ou de mesure d’audience n’est déposé sur votre appareil.</p>"),
    ]
    return legal_page("confidentialite.html", "Politique de confidentialité — Nevixo",
                      "Comment Nevixo collecte et protège les données envoyées via le formulaire de contact : finalités, durée de conservation et droits RGPD.",
                      "Politique de confidentialité", s)


def page_cgv():
    s = [
        ("prestataire", "Prestataire", IDCARD),
        ("objet", "Objet", "<p>Les présentes conditions générales de vente encadrent les prestations de création de sites internet proposées par Nevixo à des clients professionnels (commerçants, artisans, indépendants, entreprises).</p>"),
        ("offre", "L’offre", f"<p>L’offre Nevixo comprend la création d’un site internet vitrine sur mesure au prix fixe de {C['prix']}&nbsp;€ : design personnalisé, adaptation mobile, tablette et ordinateur, formulaire de contact, plan d’accès Google Maps, référencement local de base, nom de domaine, hébergement et mise en ligne.</p><p>Le contenu précis de la prestation (nombre de pages, durée de l’hébergement et du nom de domaine, contenus fournis) est détaillé sur le devis remis au client. Toute demande dépassant cette offre fait l’objet d’un devis gratuit distinct.</p>"),
        ("prix", "Prix", f"<p>Les prix sont indiqués en euros. {C['tva']}.</p>"),
        ("commande", "Commande", "<p>La commande est ferme à l’acceptation écrite du devis par le client (signature ou accord par email).</p>"),
        ("delais", "Délais", "<p>Le site est livré en 5 jours ouvrés après le rendez-vous de lancement, sous réserve que le client ait transmis les informations et contenus nécessaires (textes, photos, coordonnées). Un retard dans leur transmission décale d’autant la livraison.</p>"),
        ("validation", "Validation et mise en ligne", "<p>Le site est présenté au client avant sa mise en ligne. Les ajustements demandés à cette étape et compris dans le périmètre du devis sont réalisés avant publication.</p>"),
        ("paiement", "Paiement", "<p>Les modalités et échéances de paiement sont précisées sur le devis. Tout retard de paiement entraîne l’application de pénalités au taux légal ainsi que de l’indemnité forfaitaire pour frais de recouvrement de 40 € prévue par l’article L441-10 du Code de commerce.</p>"),
        ("contenus", "Contenus fournis par le client", "<p>Le client garantit disposer des droits sur les textes, photos et logos qu’il transmet, et reste responsable des informations publiées sur son site.</p>"),
        ("propriete", "Propriété", "<p>Après paiement complet, le client dispose librement de son site et de ses contenus. Nevixo peut citer la réalisation dans ses références, sauf refus écrit du client.</p>"),
        ("droit", "Droit applicable", "<p>Les présentes conditions sont soumises au droit français. En cas de litige, une solution amiable sera recherchée en priorité.</p>"),
    ]
    return legal_page("cgv.html", "Conditions générales de vente — Nevixo",
                      f"Conditions générales de vente de Nevixo : offre de site internet à {C['prix']}&nbsp;€, commande, délais, paiement et propriété.",
                      "Conditions générales de vente", s)


def page_404():
    return head("Page introuvable — Nevixo", "Cette page n’existe pas ou a été déplacée.", "404.html", noindex=True) + header("") + f"""
<section class="wrap nf"><div><div class="code">404</div><h1>Cette page est introuvable.</h1><p>Elle a peut-être été déplacée. Pas de panique, on vous ramène.</p><a class="btn btn-primary" href="index.html">Retour à l’accueil {I['arrow']}</a></div></section>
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
