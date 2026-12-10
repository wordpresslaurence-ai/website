# Lacabane.Yoga — blocs Kadence de la page d'accueil

Contenu du dossier :

| Fichier | Rôle |
| --- | --- |
| `accueil-complet.html` | Toute la page d'accueil en blocs, à coller en une fois |
| `blocs/01-…html` à `blocs/10-…html` | La même page, section par section |
| `lacabane-kadence.css` | CSS complémentaire (CSS additionnel du Personnaliseur) |
| `build.py` | Générateur : modifier un texte ici, relancer `python3 build.py`, recoller la section |

Principe : la mise en page utilise les blocs Kadence **Row Layout** et **Section**.
Les contenus utilisent les blocs natifs WordPress (Titre, Paragraphe, Image, Boutons, Liste, Détails),
stylés par la palette et les polices globales de Kadence. Les blocs natifs ont été vérifiés
avec le validateur de WordPress : 0 bloc invalide.

---

## Étape 1 — Installer

1. Thème **Kadence** (Apparence > Thèmes) et extension **Kadence Blocks** (Extensions > Ajouter).
2. Optionnel : **Kadence Blocks Pro** n'est pas nécessaire pour cette page.

## Étape 2 — Réglages globaux (Apparence > Personnaliser)

### Couleurs > Palette globale

| Kadence | Rôle | Couleur |
| --- | --- | --- |
| Palette 1 | Accent : boutons, liens | `#3E4778` |
| Palette 2 | Accent alternatif : survol, sur-titres | `#9A5064` |
| Palette 3 | Titres | `#262A3F` |
| Palette 4 | Texte | `#3E4257` |
| Palette 5 | Texte secondaire | `#5F6278` |
| Palette 6 | Bordures | `#DCD6E4` |
| Palette 7 | Fond lavande (sections alternées) | `#ECE8F4` |
| Palette 8 | Fond du site | `#FBF6EF` |
| Palette 9 | Blanc (cartes) | `#FFFFFF` |

Puis **Couleurs > Arrière-plan du site** = Palette 8 et **Arrière-plan du contenu** = Palette 8.

### Typographie

- **Police de base** : Manrope, 400, 16,5 px, interligne 1,6, couleur Palette 4.
- **H1 et H2** : Italiana, 400, couleur Palette 3 (les capitales et les tailles sont gérées par le CSS).
- **H3** : Manrope, 600, 21 px.
- **Boutons** : Manrope 600.

### Général > Mise en page

- Largeur du contenu : **1240 px**.

### Boutons (Général > Boutons)

- Fond Palette 1, texte blanc ; survol : fond Palette 2.
- Rayon des bordures : 999 px.

### En-tête (Header Builder)

- Rangée principale : à gauche **Logo** (texte « Lacabane.Yoga » en Italiana, ou le logo fourni) ; à droite **Navigation principale** puis **Bouton**.
- Menu principal : Le studio & Lucil (`/studio-lucil/`), Cours & tarifs (`/cours-tarifs/`), Retraites & ateliers (`/retraites-ateliers/`), Contact & accès (`/contact-acces/`).
- Bouton : « Réserver », lien `https://www.momoyoga.com/lacabaneyoga/page`.
- En-tête collant (sticky) : activé, fond Palette 8.
- Mobile : logo + bouton menu ; garder le bouton « Réserver » visible.

### Pied de page (Footer Builder)

- Fond `#23263A`, texte `#D8DCD2`, liens au survol `#F2C2C0`.
- Rangée du milieu, 4 colonnes :
  1. Texte : « Lacabane.Yoga » + « Un studio au cœur de la nature à Uccle, où le yoga devient un moment suspendu. Et des retraites au bord de la mer. »
  2. Texte « Le studio » : 60 rue du Roseau, 1180 Uccle, Bruxelles · +32 471 88 61 28 · reservation.lacabane.yoga@gmail.com
  3. Menu « Pages » (le menu principal).
  4. Réseaux sociaux : Instagram `https://www.instagram.com/lacabane.yoga/`, Facebook `https://www.facebook.com/people/LacabaneYoga/61565094081539/` ; lien « Planning Momoyoga ».
- Rangée du bas : © 2026 Lacabane.Yoga · Mentions légales · Confidentialité · Conditions de réservation.

### CSS additionnel

Coller tout le contenu de `lacabane-kadence.css`.

## Étape 3 — Téléverser les images

Médias > Ajouter. Les blocs pointent vers `/wp-content/uploads/lacabane/…`.
Le plus simple : après avoir collé la page, cliquer sur chaque image puis **Remplacer** et choisir le fichier dans la médiathèque.

| Fichier (dossier `lacabane-yoga/images/`) | Section |
| --- | --- |
| `studio-dessin.jpg` | Accueil, image de fond (réglage « Arrière-plan » du Row Layout) |
| `seance-dessin.jpg` | Le lieu + carte « Les cours » |
| `retraite-longere.jpg` | Carte « Les retraites » |
| `studio-dessin-large.jpg` | Carte du mercredi |
| `pratique-fenetre.jpg` | Portrait de Lucil |
| `bretagne-golfe.jpg` | Section retraite (prévoir une version plus grande, l'actuelle fait 716 px) |

## Étape 4 — Créer la page d'accueil

1. Pages > Ajouter : titre « Accueil ».
2. Dans le panneau de droite, **Réglages de page Kadence** : mise en page **Pleine largeur**, titre **masqué**, style de contenu **Sans boîte (unboxed)**, pas de barre latérale.
3. Menu ⋮ en haut à droite > **Éditeur de code** (ou Ctrl+Maj+Alt+M).
4. Coller le contenu de `accueil-complet.html`, puis revenir à l'**Éditeur visuel**.
5. Si un bloc Kadence affiche « Ce bloc contient un contenu inattendu ou invalide », cliquer sur **Tenter une récupération**. Les blocs Kadence n'ont pas pu être testés hors WordPress.
6. Réglages > Lecture : « Une page statique », page d'accueil = Accueil.

Pour avancer section par section : coller seulement un fichier de `blocs/`.

## Étape 5 — Finitions dans l'éditeur

- **Accueil (1)** : sélectionner le Row Layout > Arrière-plan : vérifier que l'image `studio-dessin.jpg` est bien appliquée (sinon la choisir), taille « Couvrir », position 60 % / 55 %.
- **Retraite (7)** : remplacer le paragraphe en pointillés « À AJOUTER… » par un bloc **Formulaire** Kadence : Prénom, E-mail, Retraite concernée (liste), Message (facultatif) ; bouton « Être informé de la prochaine retraite » ; envoi à reservation.lacabane.yoga@gmail.com.
- **Ateliers (3)** : la carte reste masquée tant qu'aucun atelier n'est programmé (bloc > Avancé > masquer, ou supprimer la Section).
- **FAQ (9)** : compléter « Quel cours choisir pour une première séance ? » et les règles d'annulation.

## Correspondance maquette → blocs

| Section | Row Layout | Contenu |
| --- | --- | --- |
| 01 Accueil | 1 colonne, image de fond, classe `lcb-hero` | Section `lcb-card` : sur-titre, H1, texte, 2 boutons, infos |
| 02 Le lieu | 2 colonnes égales | Texte + bouton / image |
| 03 Trois façons | titre + 3 colonnes, fond lavande | 3 Sections blanches `lcb-white` |
| 04 Cours de la semaine | titre + 2 colonnes + boutons | Sections `lcb-day` (Lundi, Mercredi) |
| 05 Tarifs | titre + 5 colonnes + bandeau 2 colonnes | Sections `lcb-price` |
| 06 Lucil | 2 colonnes | Image en arche / citation, texte, parcours, lieux, bouton |
| 07 Retraite | 2 colonnes pleine largeur, fond Palette 1 | Photo / texte + formulaire |
| 08 Préparer sa venue | titre + 2 × 3 colonnes + boutons | 6 infos pratiques |
| 09 FAQ | 2 colonnes (1/3 – 2/3), fond lavande | 6 blocs Détails |
| 10 Appel final | 2 colonnes (2/3 – 1/3) | Titre, texte / 2 boutons |
