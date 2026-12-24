"""mPDF, document « Présentation » (FR | EN)."""
from socle_pdf import *

d = Doc("presentation", ("Présentation", "Overview"), "cover-presentation.jpg")
d.cover(("Lire un PDF, remplir un modèle et réorganiser ses pages sur Mac, avec une fenêtre qui prend la forme de la page.",
         "Read a PDF, fill in a template and rearrange its pages on Mac, in a window shaped like the page."))
d.toc()

# 1
d.opener("1", ("Pourquoi mPDF", "Why mPDF"),
         ("La plupart du temps, on ouvre un PDF pour le lire, parfois pour le remplir. mPDF met la lecture d'abord et garde les outils hors de vue.",
          "Most of the time you open a PDF to read it, sometimes to fill it in. mPDF puts reading first and keeps the tools out of sight."),
         "why.jpg", ("Présentation", "Overview"))

d.add("<style>.shot img { display: block; }</style>" + title(("Présentation", "Overview"), ("Ce que fait mPDF", "What mPDF does")) +
      cards([("Une liseuse", "La page remplit la fenêtre bord à bord. La barre d'outils descend quand le pointeur touche le haut.",
              "A reader first", "The page fills the window edge to edge. The toolbar slides down when the pointer reaches the top."),
             ("Remplir un modèle", "Texte, coches, croix, images, formes, flèches, dessin à main levée, notes et surlignage. Les champs de formulaire se remplissent aussi.",
              "Filling in templates", "Text, check marks, crosses, images, shapes, arrows, freehand drawing, notes and highlights. Form fields can be filled in too."),
             ("Les pages", "Glissez un PDF ou une image entre deux miniatures. Réordonnez, dupliquez, pivotez, supprimez ou ajoutez une page vierge.",
              "Pages", "Drag a PDF or an image between two thumbnails. Reorder, duplicate, rotate, delete or add a blank page."),
             ("Export et impression", "Une image par page en PNG, JPG ou GIF, de 72 à 300 dpi, et l'impression habituelle de macOS.",
              "Export and printing", "One image per page as PNG, JPG or GIF, from 72 to 300 dpi, plus the usual macOS printing.")]),
      ("Présentation", "Overview"))

d.add(title(("La fenêtre", "The window"), ("La page, puis les outils", "The page, then the tools")) +
      shot_side("fenetre", "<p>La barre d'outils est affichée en haut. Elle regroupe le panneau des pages, les outils, l'affichage, la recherche et les notes.</p><p>Une fois rangée, il ne reste que la page.</p>",
                "<p>The toolbar is shown at the top. It holds the pages panel, the tools, display options, search and notes.</p><p>Once it slides away, only the page is left.</p>", width="64mm"),
      ("Présentation", "Overview"))

# 2
d.opener("2", ("Comment ça marche", "How it works"),
         ("Ouvrir, lire, compléter, enregistrer.", "Open, read, fill in, save."),
         "how.jpg", ("Fonctionnement", "How it works"), right=True)

d.add(title(("Fonctionnement", "How it works"), ("En quatre étapes", "In four steps")) +
      steps([("<b>Ouvrir un PDF.</b> Avec <kbd>⌘O</kbd>, le menu des fichiers récents ou depuis le Finder. La fenêtre prend le format de la première page.",
              "<b>Open a PDF.</b> With <kbd>⌘O</kbd>, the recent files menu or from Finder. The window takes the shape of the first page."),
             ("<b>Lire.</b> La molette ou le trackpad tourne les pages. La page et le zoom sont mémorisés pour la prochaine ouverture.",
              "<b>Read.</b> The mouse wheel or trackpad turns the pages. Page and zoom are remembered for next time."),
             ("<b>Compléter.</b> Faites descendre la barre, choisissez un outil et cliquez sur la page. Ce que vous ajoutez se déplace, se redimensionne et s'annule.",
              "<b>Fill in.</b> Bring down the toolbar, pick a tool and click on the page. What you add can be moved, resized and undone."),
             ("<b>Enregistrer.</b> <kbd>⌘S</kbd> ou <kbd>⇧⌘S</kbd> pour garder l'original à part. Les images posées sont alors figées dans la page.",
              "<b>Save.</b> <kbd>⌘S</kbd>, or <kbd>⇧⌘S</kbd> to keep the original apart. Placed images are then merged into the page.")]) +
      note(("La gomme blanche masque une zone sans supprimer le texte qui est dessous. Pour un document confidentiel, ne vous en servez pas comme d'un caviardage.",
            "The white-out covers an area but does not delete the text underneath. Do not rely on it to redact a confidential document.")),
      ("Fonctionnement", "How it works"))

# 3
d.chapter("3", ("En bref", "At a glance"))
d.add(title(("En bref", "At a glance"), ("Fiche technique", "Facts")) +
      table((["Sujet", "Détail"], ["Topic", "Detail"]),
            [(["Version", "1.1.12, licence MIT"], ["Version", "1.1.12, MIT license"]),
             (["Système", "macOS 14 ou plus, Apple Silicon ou Intel"], ["System", "macOS 14 or later, Apple Silicon or Intel"]),
             (["Langues", "français, anglais, espagnol, italien"], ["Languages", "French, English, Spanish, Italian"]),
             (["Moteur", "PDFKit ; détourage des images par Apple Vision, sur le Mac"], ["Engine", "PDFKit; image cut-out by Apple Vision, on the Mac"]),
             (["Mises à jour", "releases GitHub, signature Developer ID vérifiée"], ["Updates", "GitHub releases, Developer ID signature checked"])]) +
      note(("mPDF s'inspire de Skim, sans lien avec ses auteurs.", "mPDF is inspired by Skim and is not affiliated with its authors.")),
      ("En bref", "At a glance"))

d.chapter("4", ("Licence et soutien", "License and support"))
d.add(title(("Licence et soutien", "License and support"), ("Libre et gratuit", "Free and open source")) +
      identity("mPDF fait partie du DESKTOP MAC TOOLKIT.", "mPDF is part of the DESKTOP MAC TOOLKIT.") +
      text("mPDF est publié sous <b>licence MIT</b>, en l'état et sans garantie. Il se télécharge sur <b>github.com/starbudweiser/mPDF</b>, signé et notarisé.",
           "mPDF is released under the <b>MIT license</b>, as is and without warranty. Download it, signed and notarized, from <b>github.com/starbudweiser/mPDF</b>.", tags=True) +
      note(("<b>♥ Soutenir le projet</b> : c'est facultatif et sans contrepartie. github.com/sponsors/starbudweiser",
            "<b>♥ Support the project</b>: optional, with no reward expected. github.com/sponsors/starbudweiser")),
      ("Licence", "License"))
