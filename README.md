# Portfolio de Louna Clouet

Portfolio en une page de **Louna Clouet**, étudiante en BTS Communication : un univers rose, animé au défilement, adapté à l'ordinateur et au téléphone.

## Sommaire

- [Contenu du site](#contenu-du-site)
- [Voir le site](#voir-le-site)
- [Structure du dépôt](#structure-du-dépôt)
- [Modifier le site](#modifier-le-site)
- [Mettre en ligne](#mettre-en-ligne-avec-github-pages)
- [Technique](#technique)
- [À compléter](#à-compléter)
- [Crédits](#crédits)

## Contenu du site

| Section | Ce qu'on y voit |
|---|---|
| Accueil | « Portfolio » dans un viseur photo ; au défilement, un trait serpente puis forme les initiales **CL**, et « Clouet Louna » remplace « Portfolio » |
| À propos | Défilement horizontal : qui je suis, mon parcours, mes passions, mes qualités, mes objectifs |
| Formations | Frise : Bac pro ASSP, BTS Communication, formation télépilotage de drone ; un bouton « Voir mes stages » par formation |
| Compétences | Un téléphone avec les applications et leurs noms |
| Projets | SDIS 08, stratégie de communication (Com Monge), CV vidéo, carte de vœux ; « Voir le détail » ouvre la page du projet |
| Contact | Formulaire d'e-mail, LinkedIn, Instagram, crédits |

Un menu apparaît à partir de « À propos » et surligne la section en cours.

## Voir le site

Ouvrir `index.html` dans un navigateur. Le fichier est autonome : images, polices, styles et scripts sont inclus.

## Structure du dépôt

```
.
├── index.html          Site généré (ne pas modifier à la main)
├── build.py            Génère index.html
├── src/
│   └── template.html   Source : HTML, CSS, JavaScript
├── assets/             Images (PNG, JPG)
└── fonts/              Polices au format WOFF2
```

## Modifier le site

Prérequis : Python 3, sans bibliothèque à installer.

1. Modifier `src/template.html`.
2. Régénérer le site :
   ```bash
   python3 build.py
   ```
3. Ouvrir `index.html` pour vérifier, puis valider et envoyer les fichiers.

### Ajouter une photo

1. Copier l'image en **PNG** dans `assets/`, par exemple `assets/voile.png`.
2. Dans `src/template.html`, à la ligne `const PHOTOS=`, écrire `voile:"{{voile}}"`.
3. Lancer `python3 build.py`.

| Clé | Emplacement |
|---|---|
| `voile`, `auto`, `biathlon`, `cuisine`, `lecture` | Cartes des passions |
| `p1` à `p6` | Pellicules de l'accueil |
| `commonge`, `sdis`, `voeux`, `cv` | Visuels des projets |
| `aff1` à `aff4` | Frise des affiches SDIS |

Le visuel de la carte SDIS 08 est `assets/logosdis.jpg`.

La vidéo du CV est `cv.mp4`, à garder à côté de `index.html` (affiche : `assets/cvposter.jpg`).

La page Carte de vœux utilise `assets/voeux1.jpg` (croquis) et `voeux2.jpg` (moodboard).

Les photos des passions sont `assets/passion_voile.jpg`, `passion_auto.jpg` et `passion_cuisine.jpg`.

Les pages du dossier Com Monge sont les fichiers `assets/monge1.jpg` à `monge6.jpg`.

Compresser les grandes photos avant de les ajouter : elles sont intégrées dans `index.html` et l'alourdissent.

### Remplir les stages

Dans `src/template.html`, chaque formation a sa fenêtre : `<dialog id="stages-assp">` et `<dialog id="stages-bts">`. Chaque stage est une carte `<article class="stage">`. Copier une carte pour en ajouter une, la supprimer pour en retirer, puis lancer `python3 build.py`.

### Détail des projets

Dans `src/template.html`, chaque projet a sa page : `<article id="projet-commonge">`, `projet-sdis`, `projet-voeux`, `projet-cv`. Elle remplace le portfolio à l'écran et possède sa propre adresse (`#projet-sdis`). Y remplir la date, le contexte, le rôle et le résultat, puis lancer `python3 build.py`.

### Modifier les textes

- **Textes des sections** : directement dans le HTML de `src/template.html`.
- **Projets** : liste `const PROJETS` pour les titres. La date et la description sont dans le modèle juste en dessous, commun aux quatre projets ; ajouter des champs à la liste pour les différencier.
- **Adresse de réception des e-mails** : `const DEST`, ainsi que l'adresse affichée dans le formulaire (`<dialog id="courriel">`).

## Formulaire de contact

La carte « E-mail » ouvre un formulaire (nom, objet, message). Le site n'envoie rien lui-même : il prépare le message dans la messagerie du visiteur ou dans Gmail, et le visiteur clique sur « Envoyer ».

> Gmail peut être bloqué quand le site est affiché dans un cadre (aperçu intégré). Il faut alors ouvrir la page directement dans le navigateur.

## Mettre en ligne avec GitHub Pages

1. Avec l'offre gratuite de GitHub, rendre le dépôt public (**Settings → General**). Un dépôt privé demande une offre payante.
2. Ouvrir **Settings → Pages**.
3. Source : **Deploy from a branch**, branche **main**, dossier **/ (root)**, puis **Save**.
4. Le site sera disponible à l'adresse `https://jmulliez.github.io/portfolio-louna/`.

Chaque envoi sur `main` met ensuite le site à jour. Le site publié est visible par tout le monde, y compris la photo, le parcours et l'adresse e-mail.

## Technique

- HTML, CSS et JavaScript, sans bibliothèque ni framework.
- Animations pilotées par le défilement (`requestAnimationFrame`, sections fixées en `position: sticky`).
- Initiales dessinées en SVG et révélées par des masques.
- Prise en compte du réglage « réduire les animations ».
- Polices : Simonetta, Sniglet, Quicksand.

## À compléter

- [ ] Photos des cinq passions et photos 1 à 6
- [ ] Portrait en meilleure résolution
- [ ] Objectifs
- [ ] Stages de chaque formation
- [ ] Dates, descriptions et visuels des projets, CV vidéo
- [ ] Liens LinkedIn et Instagram
- [ ] Adresse e-mail de Louna (les messages arrivent pour l'instant chez Joseph)
- [ ] Remplacer les logos TikTok et LinkedIn, qui portent un filigrane
- [ ] Vérifier la mention « moins de 250 g » sur l'attestation de télépilotage

## Crédits

| | |
|---|---|
| **Louna Clouet** | Conception et design · étudiante en BTS Communication |
| **Joseph Mulliez** | Développement web · élève ingénieur en informatique et électronique |

© 2026 Louna Clouet · Joseph Mulliez. Les logos des applications appartiennent à leurs propriétaires respectifs.
