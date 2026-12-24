"""mPDF, document « Guide d'utilisation » (FR | EN)."""
from socle_pdf import *

FIX = "<style>.side .shot img, .shot img { display: block; }</style>"

d = Doc("guide", ("Guide d'utilisation", "User guide"), "cover-guide.jpg")
d.cover(("Lire, annoter, remplir un modèle, organiser les pages, enregistrer et exporter.",
         "Reading, annotating, filling in templates, organising pages, saving and exporting."))
d.toc()

# 1
S1 = ("Démarrer", "Start")
d.opener("1", ("Prise en main", "Getting started"),
         ("Installer mPDF, ouvrir un document et trouver les outils.", "Install mPDF, open a document and find the tools."),
         "read.jpg", S1)

d.add(FIX + title(S1, ("Installer et ouvrir", "Install and open")) +
      steps([("Téléchargez le fichier <code>.zip</code> depuis les Releases du dépôt, décompressez-le et placez <code>mPDF.app</code> dans Applications.",
              "Download the <code>.zip</code> file from the repository's Releases, unzip it and move <code>mPDF.app</code> to Applications."),
             ("Lancez mPDF : sans document, le sélecteur de fichiers s'ouvre. <kbd>⌘O</kbd> l'ouvre aussi.",
              "Launch mPDF: with no document, the file picker opens. <kbd>⌘O</kbd> opens it too."),
             ("Un PDF protégé demande son mot de passe, avec trois essais.",
              "A protected PDF asks for its password, with three attempts.")]) +
      note(("mPDF demande macOS 14 ou plus, sur Apple Silicon ou Intel. La langue suit celle du Mac : français, anglais, espagnol ou italien.",
            "mPDF needs macOS 14 or later, on Apple Silicon or Intel. The language follows your Mac: French, English, Spanish or Italian.")) +
      note(("Fermer la dernière fenêtre quitte l'application.", "Closing the last window quits the app.")),
      S1)

d.add(title(S1, ("La fenêtre liseuse", "The reader window")) +
      shot_side("lecture", "<p>La fenêtre prend le format de la page, sans bord. Le nom du fichier et le numéro de page apparaissent un instant en bas.</p><p>La barre d'outils descend dans trois cas :</p><ul><li>le pointeur touche le haut de la fenêtre ;</li><li>vous balayez vers le bas sur la première page ;</li><li>vous appuyez sur <kbd>⌥⌘T</kbd>.</li></ul>",
                "<p>The window takes the shape of the page, with no border. The file name and page number appear briefly at the bottom.</p><p>The toolbar slides down when:</p><ul><li>the pointer reaches the top of the window;</li><li>you swipe down on the first page;</li><li>you press <kbd>⌥⌘T</kbd>.</li></ul>", width="62mm"),
      S1)

FR_BAR = [11.9, 19.8, 27.6, 33.1, 38.8, 46, 52.2, 58, 63.3, 72.9, 85, 96.1]
EN_BAR = [11.9, 19, 25.8, 30.9, 36.2, 43.4, 49.6, 55.4, 60.8, 73.5, 85, 96.1]
LEG_FR, LEG_EN = legend([("Pages : miniatures et sommaire.", "Pages: thumbnails and outline."),
           ("Sélection : déplacer et redimensionner les ajouts.", "Select: move and resize what you added."),
           ("Texte : écrire sur la page.", "Text: type on the page."),
           ("Gomme : masquer une zone en blanc.", "Eraser: white out an area."),
           ("Image : poser une image.", "Image: place a picture."),
           ("Coche : une coche verte d'un clic.", "Check: a green tick in one click."),
           ("Surligner du texte.", "Highlight text."),
           ("Stylo : dessiner à main levée.", "Pen: draw freehand."),
           ("Formes : les autres outils.", "Shapes: the other tools."),
           ("Affichage : zoom, modes de page, côté du panneau.", "Display: zoom, page modes, panel side."),
           ("Recherche dans le document.", "Search the document."),
           ("Notes : la liste des annotations.", "Notes: the list of annotations.")])
def bar(lang, xs):
    return marked(lang_file("barre", lang), [(x, 118) for x in xs])
d.add(title(S1, ("La barre d'outils", "The toolbar")) +
      bi2(bar("fr", FR_BAR) + '<div style="margin-top:26px">' + LEG_FR + "</div>", bar("en", EN_BAR) + '<div style="margin-top:26px">' + LEG_EN + "</div>") +
      note(("Quand la fenêtre est étroite, les boutons les moins importants se retirent. Tous les outils restent dans le menu Outils.",
            "In a narrow window, the less important buttons drop out. Every tool stays in the Tools menu.")),
      S1)

# 2
S2 = ("Lire", "Read")
d.opener("2", ("Lire", "Reading"),
         ("Tourner les pages, zoomer, chercher et présenter.", "Turn pages, zoom, search and present."),
         "why.jpg", S2, right=True)

d.add(title(S2, ("Naviguer et chercher", "Navigate and search")) +
      table((["Action", "Commande"], ["Action", "Command"]),
            [(["Page suivante, précédente", "<kbd>⌥⌘]</kbd> <kbd>⌥⌘[</kbd>, molette ou trackpad"], ["Next, previous page", "<kbd>⌥⌘]</kbd> <kbd>⌥⌘[</kbd>, wheel or trackpad"]),
             (["Première, dernière page", "touches Origine et Fin"], ["First, last page", "Home and End keys"]),
             (["Aller à la page", "<kbd>⌥⌘G</kbd>"], ["Go to page", "<kbd>⌥⌘G</kbd>"]),
             (["Retour, avance", "<kbd>⌘[</kbd> <kbd>⌘]</kbd>"], ["Back, forward", "<kbd>⌘[</kbd> <kbd>⌘]</kbd>"]),
             (["Rechercher", "<kbd>⌘F</kbd>, puis <kbd>⌘G</kbd> et <kbd>⇧⌘G</kbd>"], ["Find", "<kbd>⌘F</kbd>, then <kbd>⌘G</kbd> and <kbd>⇧⌘G</kbd>"]),
             (["Zoom", "<kbd>⌘+</kbd> <kbd>⌘−</kbd>"], ["Zoom", "<kbd>⌘+</kbd> <kbd>⌘−</kbd>"]),
             (["Taille réelle", "<kbd>⌘0</kbd>"], ["Actual size", "<kbd>⌘0</kbd>"]),
             (["Largeur, page entière", "<kbd>⌘9</kbd> <kbd>⌘8</kbd>"], ["Fit width, fit page", "<kbd>⌘9</kbd> <kbd>⌘8</kbd>"]),
             (["Pivoter la page", "<kbd>⌘L</kbd> <kbd>⌘R</kbd>"], ["Rotate the page", "<kbd>⌘L</kbd> <kbd>⌘R</kbd>"])]) +
      bullets([("Quatre modes d'affichage : une page, défilement continu, deux pages, deux pages en continu.", "Four display modes: single page, continuous, two pages, two pages continuous."),
               ("La recherche ignore majuscules et accents et surligne les résultats en jaune.", "Search ignores case and accents and highlights the matches in yellow."),
               ("La dernière page lue et le zoom sont retrouvés à l'ouverture suivante.", "The last page read and the zoom come back the next time you open the file.")]),
      S2)

d.add(title(S2, ("Panneau des pages et présentation", "Pages panel and presentation")) +
      shot_side("pages", "<p><kbd>⌃⌘S</kbd> fait glisser le panneau par-dessus la page. L'onglet <b>Pages</b> montre les miniatures, l'onglet <b>Sommaire</b> les signets du document.</p><p>Un clic mène à la page. Le panneau peut se placer à droite (menu Présentation).</p><h3>Plein écran</h3><p><kbd>⌃⌘F</kbd> pour la fenêtre en plein écran. <kbd>⌥⌘P</kbd> lance la présentation : flèches, espace ou clic pour avancer, clic droit pour reculer, <kbd>esc</kbd> pour quitter.</p>",
                "<p><kbd>⌃⌘S</kbd> slides the panel over the page. The <b>Pages</b> tab shows thumbnails, the <b>Outline</b> tab the document's bookmarks.</p><p>Click to jump to a page. The panel can sit on the right (View menu).</p><h3>Full screen</h3><p><kbd>⌃⌘F</kbd> for a full-screen window. <kbd>⌥⌘P</kbd> starts the presentation: arrows, space or click to advance, right-click to go back, <kbd>esc</kbd> to leave.</p>", width="60mm"),
      S2)

# 3
S3 = ("Annoter", "Annotate")
d.opener("3", ("Annoter et remplir", "Annotating and filling in"),
         ("Compléter un modèle, même sans champs de formulaire.", "Complete a template, with or without form fields."),
         "fill.jpg", S3)

d.add(title(S3, ("Écrire du texte", "Typing text")) +
      shot_side("texte", "<p>Choisissez <b>Texte</b>, cliquez sur la page et tapez. <kbd>⌘↩</kbd>, <kbd>esc</kbd> ou un clic ailleurs valide la saisie.</p><p>La barre de format règle la police, la taille, le gras, l'italique et la couleur. Elle apparaît aussi quand un texte est sélectionné.</p><p>Un double-clic sur un texte permet de le modifier.</p><p>Si le PDF contient des champs de formulaire, cliquez dedans et tapez.</p>",
                "<p>Pick <b>Text</b>, click on the page and type. <kbd>⌘↩</kbd>, <kbd>esc</kbd> or a click elsewhere confirms.</p><p>The format bar sets font, size, bold, italic and colour. It also appears when a text is selected.</p><p>Double-click a text to edit it.</p><p>If the PDF has form fields, click in them and type.</p>", width="60mm"),
      S3)

d.add(title(S3, ("Les outils", "The tools")) +
      table((["Outil", "Usage"], ["Tool", "Use"]),
            [(["Sélection <kbd>⌃⌘1</kbd>", "déplacer, redimensionner, <kbd>⌫</kbd> pour supprimer"], ["Select <kbd>⌃⌘1</kbd>", "move, resize, <kbd>⌫</kbd> to delete"]),
             (["Main <kbd>⌃⌘2</kbd>", "faire glisser la page"], ["Hand <kbd>⌃⌘2</kbd>", "drag the page around"]),
             (["Surligner, souligner, barrer <kbd>⌃⌘3</kbd> à <kbd>5</kbd>", "sélectionner le texte avec l'outil actif"], ["Highlight, underline, strike <kbd>⌃⌘3</kbd> to <kbd>5</kbd>", "select text while the tool is active"]),
             (["Note <kbd>⌃⌘6</kbd>", "cliquer, puis saisir le texte"], ["Note <kbd>⌃⌘6</kbd>", "click, then type the note"]),
             (["Stylo <kbd>⌃⌘8</kbd>", "dessiner à main levée"], ["Pen <kbd>⌃⌘8</kbd>", "draw freehand"]),
             (["Rectangle <kbd>⌃⌘9</kbd>, ellipse, flèche", "tracer en faisant glisser"], ["Rectangle <kbd>⌃⌘9</kbd>, ellipse, arrow", "drag to draw"]),
             (["Coche, croix", "un clic pose le signe"], ["Check, cross", "one click places the mark"])]) +
      bullets([("<kbd>esc</kbd> désélectionne, puis revient à l'outil Sélection.", "<kbd>esc</kbd> deselects, then returns to the Select tool."),
               ("<kbd>⌘Z</kbd> annule, <kbd>⇧⌘Z</kbd> rétablit.", "<kbd>⌘Z</kbd> undoes, <kbd>⇧⌘Z</kbd> redoes."),
               ("Un surlignage ne se déplace pas : supprimez-le et recommencez.", "A highlight cannot be moved: delete it and do it again.")]),
      S3)

d.add(title(S3, ("Notes, gomme et images", "Notes, white-out and images")) +
      shot_side("notes", "<p><kbd>⌥⌘N</kbd> ouvre la liste des annotations. Un clic mène à la page, un double-clic modifie le texte, <kbd>⌫</kbd> supprime.</p><h3>Gomme blanche</h3><p>Tracez une zone, puis double-cliquez dessus pour y écrire ou y placer une image. Le texte masqué reste dans le fichier.</p><h3>Images</h3><p><kbd>⇧⌘I</kbd> ou un glisser-déposer. Sélectionnez l'image et choisissez <b>Détourer</b> pour enlever son fond. <b>Image d'origine</b> le remet. Les Réglages permettent de détourer chaque image importée.</p>",
                "<p><kbd>⌥⌘N</kbd> opens the list of annotations. Click to jump to the page, double-click to edit, <kbd>⌫</kbd> to delete.</p><h3>White-out</h3><p>Draw an area, then double-click it to type or place a picture there. The hidden text stays in the file.</p><h3>Images</h3><p><kbd>⇧⌘I</kbd> or drag and drop. Select the picture and choose <b>Cut out</b> to remove its background. <b>Original</b> brings it back. Settings can cut out every imported picture.</p>", width="54mm"),
      S3)

# 4
S4 = ("Organiser", "Organise")
d.opener("4", ("Organiser les pages", "Organising pages"),
         ("Ajouter, déplacer et retirer des pages.", "Add, move and remove pages."),
         "pages.jpg", S4, right=True)

d.add(title(S4, ("Dans le panneau et sur la page", "In the panel and on the page")) +
      bullets([("Faites glisser une miniature pour la déplacer.", "Drag a thumbnail to move it."),
               ("Déposez des PDF ou des images entre deux miniatures pour les insérer à cet endroit.", "Drop PDFs or images between two thumbnails to insert them there."),
               ("Déposez un PDF sur la page : un menu propose de l'insérer avant ou après.", "Drop a PDF on the page: a menu offers to insert it before or after."),
               ("Déposez une image sur la page : la poser à cet endroit, ou en faire une nouvelle page.", "Drop an image on the page: place it there, or turn it into a new page."),
               ("Le clic droit sur une miniature propose d'insérer un fichier, d'ajouter une page vierge, de dupliquer, pivoter ou supprimer.", "Right-click a thumbnail to insert a file, add a blank page, duplicate, rotate or delete.")]) +
      table((["Menu Pages", "Raccourci"], ["Pages menu", "Shortcut"]),
            [(["Insérer une image", "<kbd>⇧⌘I</kbd>"], ["Insert image", "<kbd>⇧⌘I</kbd>"]),
             (["Insérer des pages depuis un fichier", "<kbd>⌥⌘O</kbd>"], ["Insert pages from a file", "<kbd>⌥⌘O</kbd>"]),
             (["Page vierge", "<kbd>⇧⌘N</kbd>"], ["Blank page", "<kbd>⇧⌘N</kbd>"]),
             (["Dupliquer la page", "<kbd>⇧⌘D</kbd>"], ["Duplicate page", "<kbd>⇧⌘D</kbd>"]),
             (["Supprimer la page", "<kbd>⌘⌫</kbd>"], ["Delete page", "<kbd>⌘⌫</kbd>"])]) +
      note(("Ces opérations s'annulent avec <kbd>⌘Z</kbd>. Un document garde toujours au moins une page.",
            "These operations can be undone with <kbd>⌘Z</kbd>. A document always keeps at least one page.")),
      S4)

# 5
S5 = ("Enregistrer", "Save")
d.opener("5", ("Enregistrer et exporter", "Saving and exporting"),
         ("Garder le résultat, en PDF, en images ou sur papier.", "Keep the result as a PDF, as images or on paper."),
         "export.jpg", S5)

d.add(title(S5, ("PDF, images, impression", "PDF, images, printing")) +
      steps([("<b>Enregistrer</b> : <kbd>⌘S</kbd>, ou <kbd>⇧⌘S</kbd> pour un nouveau fichier. mPDF demande confirmation si vous fermez sans enregistrer.",
              "<b>Save</b>: <kbd>⌘S</kbd>, or <kbd>⇧⌘S</kbd> for a new file. mPDF asks before closing with unsaved changes."),
             ("<b>Exporter en images</b> : <kbd>⇧⌘E</kbd>. PNG, JPG ou GIF, à 72, 144, 216 ou 300 dpi, toutes les pages ou la page courante. Plusieurs pages donnent des fichiers numérotés.",
              "<b>Export as images</b>: <kbd>⇧⌘E</kbd>. PNG, JPG or GIF, at 72, 144, 216 or 300 dpi, all pages or the current one. Several pages give numbered files."),
             ("<b>Imprimer</b> : <kbd>⌘P</kbd>.", "<b>Print</b>: <kbd>⌘P</kbd>.")]) +
      note(("À l'enregistrement, les images posées sont fusionnées avec la page et l'historique d'annulation est vidé. Enregistrez sous un autre nom pour garder l'original.",
            "Saving merges placed images into the page and clears the undo history. Save under another name to keep the original.")) +
      h3(("Réglages et mises à jour", "Settings and updates")) +
      text("Les Réglages (<kbd>⌘,</kbd>) contiennent l'installation automatique des mises à jour, le détourage automatique des images et la recherche manuelle. mPDF regarde chaque jour les releases GitHub et vérifie la signature avant d'installer.",
           "Settings (<kbd>⌘,</kbd>) hold automatic update installation, automatic image cut-out and a manual check. mPDF looks at the GitHub releases every day and checks the signature before installing."),
      S5)

d.chapter("6", ("Licence et soutien", "License and support"))
d.add(title(("Licence et soutien", "License and support"), ("Libre et gratuit", "Free and open source")) +
      identity("mPDF fait partie du DESKTOP MAC TOOLKIT.", "mPDF is part of the DESKTOP MAC TOOLKIT.") +
      text("mPDF est publié sous <b>licence MIT</b>, en l'état et sans garantie. Code source : <b>github.com/starbudweiser/mPDF</b>. « À propos de mPDF » se trouve dans le menu de l'application.",
           "mPDF is released under the <b>MIT license</b>, as is and without warranty. Source code: <b>github.com/starbudweiser/mPDF</b>. “About mPDF” is in the app menu.", tags=True) +
      note(("<b>♥ Soutenir le projet</b> : c'est facultatif et sans contrepartie. github.com/sponsors/starbudweiser",
            "<b>♥ Support the project</b>: optional, with no reward expected. github.com/sponsors/starbudweiser")),
      ("Licence", "License"))
