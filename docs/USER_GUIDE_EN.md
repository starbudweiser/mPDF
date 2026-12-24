# mPDF: user guide

Version 1.1.12 · macOS 14 or later (Apple Silicon or Intel) · DESKTOP MAC TOOLKIT

mPDF is a PDF reader and editor for macOS. The page fills the window and the tools stay hidden until you call for them. The app comes in French, English, Spanish and Italian, following your Mac's language.

## Install and open

1. Download the `.zip` from [Releases](https://github.com/starbudweiser/mPDF/releases/latest), unzip it and move `mPDF.app` to Applications.
2. Launch mPDF. With no document, the file picker opens; `⌘O` opens it too.
3. A protected PDF asks for its password (three attempts).

Closing the last window quits the app.

## The window

![mPDF window with the toolbar](img/fenetre-en.png)

The toolbar slides down when the pointer reaches the top of the window, when you swipe down on the first page, or with `⌥⌘T`. It holds Pages, Select, Text, Eraser, Image, Check, Highlight, Pen, Shapes, Display, Search and Notes. In a narrow window some buttons drop out; every tool stays in the Tools menu.

## Reading

| Action | Command |
| --- | --- |
| Next, previous page | `⌥⌘]` `⌥⌘[`, wheel or trackpad |
| First, last page | Home, End |
| Go to page | `⌥⌘G` |
| Back, forward | `⌘[` `⌘]` |
| Find, next, previous | `⌘F`, `⌘G`, `⇧⌘G` |
| Zoom in, out, actual size | `⌘+`, `⌘−`, `⌘0` |
| Fit width, fit page | `⌘9`, `⌘8` |
| Rotate page | `⌘L`, `⌘R` |
| Full screen, presentation | `⌃⌘F`, `⌥⌘P` |

The View menu offers single page, continuous scroll, two pages and two pages continuous. Search ignores case and accents. The last page read and the zoom are remembered.

In presentation mode the arrows, space or a click move forward, right-click goes back and `esc` leaves.

## Pages panel

![Pages panel](img/pages-en.png)

`⌃⌘S` opens the panel, with a Pages tab (thumbnails) and an Outline tab (the document's bookmarks). The View menu puts it on the left or the right.

## Annotating and filling in

![Text tool format bar](img/texte-en.png)

PDF form fields can be filled in directly. On a template without fields, use the tools:

| Tool | Shortcut | Use |
| --- | --- | --- |
| Select | `⌃⌘1` | move, resize, `⌫` to delete |
| Hand | `⌃⌘2` | drag the page |
| Highlight, underline, strike | `⌃⌘3` to `⌃⌘5` | select text while the tool is active |
| Note | `⌃⌘6` | click, then type |
| Text | `⌃⌘7` | click and type; `⌘↩` or `esc` confirms |
| Pen | `⌃⌘8` | freehand drawing |
| Rectangle | `⌃⌘9` | drag to draw |
| Ellipse, arrow, white-out, check, cross | Tools menu | drag or click |

The format bar sets font, size, bold, italic and colour. Double-click a text to edit it again. A highlight cannot be moved. `⌘Z` undoes, `⇧⌘Z` redoes.

### Notes

![Notes panel](img/notes-en.png)

`⌥⌘N` lists the annotations. Click to jump to the page, double-click to edit, `⌫` to delete.

### White-out

Draw an area, then double-click it to type or place a picture there. The white-out hides the text but does not remove it from the file, so do not use it to redact a confidential document.

### Images

Insert a picture with `⇧⌘I` or drag and drop. Select it and choose "Cut out" to remove its background (processed on your Mac); "Original" brings it back. Settings can cut out every imported picture.

## Organising pages

- Drag a thumbnail to move it.
- Drop PDFs or images between two thumbnails to insert them.
- Drop a PDF on the page to insert it before or after; an image can also be placed on the page.
- Right-click a thumbnail to insert a file, add a blank page, duplicate, rotate or delete.

Shortcuts: insert pages from a file `⌥⌘O`, blank page `⇧⌘N`, duplicate `⇧⌘D`, delete `⌘⌫`. A document always keeps at least one page.

## Saving, exporting, printing

- `⌘S` saves, `⇧⌘S` saves under another name. Placed images are then merged into the page and the undo history is cleared.
- `⇧⌘E` exports to PNG, JPG or GIF at 72, 144, 216 or 300 dpi, all pages or the current one. Several pages give numbered files.
- `⌘P` prints.

## Settings and updates

Settings (`⌘,`) hold automatic update installation, automatic image cut-out and a manual check. mPDF looks at the GitHub releases every day and checks the signature before installing.

## License

MIT license, © 2026 Starbudweiser, provided as is and without warranty. Inspired by Skim, not affiliated with its authors. Optional support: [GitHub Sponsors](https://github.com/sponsors/starbudweiser).
