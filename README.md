# Site vitrine Nevixo

Site statique (HTML / CSS / JS, aucune dépendance), prêt pour Netlify.

```
site/      → le site publié (pages, assets, sitemap, robots)
outils/    → build.py : génère les pages HTML de site/
netlify.toml
```

## Modifier le site
Les textes, coordonnées et maquettes sont centralisés dans `outils/build.py` :
- `CONFIG` : prix, téléphone, email, SIRET, adresse, URL du site…
- `PROJETS` : liste des sites affichés sur la page Maquettes.

Puis : `cd outils && python3 build.py`

## Ajouter une maquette
1. Mettre une capture ordinateur (800×500, .webp + .jpg) et une capture mobile (500×1083, .webp) dans `site/assets/img/`.
2. Ajouter un bloc dans `PROJETS` (copier celui du Fournil Ambroise).
3. Relancer `python3 build.py`. L'emplacement « Prochaine réalisation » se décale tout seul.

## Mettre en ligne (Netlify)
Glisser le dossier `Nevixo-site` sur app.netlify.com/drop, ou connecter un dépôt Git.
Le formulaire de contact utilise Netlify Forms : activer « Form detection » dans le tableau de bord
Netlify, puis ajouter une notification email vers nevixo.web@gmail.com.

## À compléter avant la mise en ligne
- `site_url` dans `CONFIG` (vrai nom de domaine) → met à jour canonical, sitemap, Open Graph.
- SIRET dès réception.
- Relire les CGV (nombre de pages inclus, durée domaine/hébergement, modalités de paiement).
