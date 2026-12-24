# mPDF : guide utilisateur

Version 1.1.12 · macOS 14 ou plus (Apple Silicon ou Intel) · DESKTOP MAC TOOLKIT

mPDF est un lecteur et éditeur PDF pour macOS. La page remplit la fenêtre et les outils restent cachés jusqu'à ce que vous les appeliez. L'application est disponible en français, anglais, espagnol et italien, selon la langue du Mac.

## Installer et ouvrir

1. Téléchargez le `.zip` depuis les [Releases](https://github.com/starbudweiser/mPDF/releases/latest), décompressez-le et placez `mPDF.app` dans Applications.
2. Lancez mPDF. Sans document, le sélecteur de fichiers s'ouvre ; `⌘O` l'ouvre aussi.
3. Un PDF protégé demande son mot de passe (trois essais).

Fermer la dernière fenêtre quitte l'application.

## La fenêtre

![Fenêtre de mPDF avec la barre d'outils](img/fenetre-fr.png)

La barre d'outils descend quand le pointeur touche le haut de la fenêtre, quand vous balayez vers le bas sur la première page, ou avec `⌥⌘T`. Elle contient : Pages, Sélection, Texte, Gomme, Image, Coche, Surligner, Stylo, Formes, Affichage, Rechercher et Notes. Dans une fenêtre étroite, certains boutons se retirent ; tous les outils restent dans le menu Outils.

## Lire

| Action | Commande |
| --- | --- |
| Page suivante, précédente | `⌥⌘]` `⌥⌘[`, molette ou trackpad |
| Première, dernière page | Origine, Fin |
| Aller à la page | `⌥⌘G` |
| Retour, avance | `⌘[` `⌘]` |
| Rechercher, résultat suivant, précédent | `⌘F`, `⌘G`, `⇧⌘G` |
| Zoomer, dézoomer, taille réelle | `⌘+`, `⌘−`, `⌘0` |
| Ajuster à la largeur, à la page | `⌘9`, `⌘8` |
| Pivoter la page | `⌘L`, `⌘R` |
| Plein écran, présentation | `⌃⌘F`, `⌥⌘P` |

Le menu Affichage propose une page, le défilement continu, deux pages et deux pages en continu. La recherche ignore les majuscules et les accents. La dernière page lue et le zoom sont mémorisés.

En présentation, les flèches, la barre d'espace ou un clic font avancer, le clic droit fait reculer et `esc` quitte.

## Panneau des pages

![Panneau des pages](img/pages-fr.png)

`⌃⌘S` ouvre le panneau, avec les onglets Pages (miniatures) et Sommaire (signets du document). Le menu Présentation permet de le placer à gauche ou à droite.

## Annoter et remplir

![Barre de format de l'outil Texte](img/texte-fr.png)

Les champs de formulaire d'un PDF se remplissent directement. Sur un modèle sans champs, utilisez les outils :

| Outil | Raccourci | Usage |
| --- | --- | --- |
| Sélection | `⌃⌘1` | déplacer, redimensionner, `⌫` pour supprimer |
| Main | `⌃⌘2` | faire glisser la page |
| Surligner, souligner, barrer | `⌃⌘3` à `⌃⌘5` | sélectionner du texte avec l'outil actif |
| Note | `⌃⌘6` | cliquer puis saisir |
| Texte | `⌃⌘7` | cliquer et taper ; `⌘↩` ou `esc` valide |
| Stylo | `⌃⌘8` | dessin à main levée |
| Rectangle | `⌃⌘9` | tracer en faisant glisser |
| Ellipse, flèche, gomme blanche, coche, croix | menu Outils | tracer ou cliquer |

La barre de format règle la police, la taille, le gras, l'italique et la couleur. Un double-clic sur un texte le rouvre. Un surlignage ne se déplace pas. `⌘Z` annule, `⇧⌘Z` rétablit.

### Notes

![Panneau des notes](img/notes-fr.png)

`⌥⌘N` liste les annotations. Un clic mène à la page, un double-clic modifie le texte, `⌫` supprime.

### Gomme blanche

Tracez une zone, puis double-cliquez dessus pour y écrire ou y placer une image. Attention : la gomme masque le texte mais ne le supprime pas du fichier. Ne vous en servez pas pour caviarder un document confidentiel.

### Images

Insérez une image avec `⇧⌘I` ou par glisser-déposer. Sélectionnez-la et choisissez « Détourer » pour enlever son fond (calcul fait sur le Mac) ; « Image d'origine » la rétablit. Les Réglages permettent de détourer automatiquement les images importées.

## Organiser les pages

- Faites glisser une miniature pour la déplacer.
- Déposez des PDF ou des images entre deux miniatures pour les insérer.
- Déposez un PDF sur la page pour l'insérer avant ou après ; une image peut aussi être posée sur la page.
- Le clic droit sur une miniature insère un fichier, ajoute une page vierge, duplique, pivote ou supprime.

Raccourcis : insérer des pages depuis un fichier `⌥⌘O`, page vierge `⇧⌘N`, dupliquer `⇧⌘D`, supprimer `⌘⌫`. Un document garde toujours au moins une page.

## Enregistrer, exporter, imprimer

- `⌘S` enregistre, `⇧⌘S` enregistre sous un autre nom. Les images posées sont alors fusionnées avec la page et l'historique d'annulation est vidé.
- `⇧⌘E` exporte en PNG, JPG ou GIF, à 72, 144, 216 ou 300 dpi, toutes les pages ou la page courante. Plusieurs pages donnent des fichiers numérotés.
- `⌘P` imprime.

## Réglages et mises à jour

Les Réglages (`⌘,`) contiennent l'installation automatique des mises à jour, le détourage automatique et la recherche manuelle. mPDF consulte chaque jour les releases GitHub et vérifie la signature avant d'installer.

## Licence

Licence MIT, © 2026 Starbudweiser, fourni en l'état et sans garantie. Inspiré de Skim, sans lien avec ses auteurs. Soutien facultatif : [GitHub Sponsors](https://github.com/sponsors/starbudweiser).
