# Native windows

Says which of the two panel layouts applies inside another program.

Use: `data-layout="studio-panel" inside UiPath Studio, data-layout="editor-panel" inside VS Code`

- The host decides, not the taste.
- Neither has a header or a footer of a website, a theme switcher, a width switcher, or the typefaces of the brand.
- Load the stylesheet and the script of the layout and nothing else; an extension carries copies.

Two layouts for panels that live inside another program. One carries the brand, the other one deliberately does not.

## The same width, two hosts

Left a panel in UiPath Studio, right a view in VS Code. Choose a width, or pull a frame at its lower right corner.

```html
<div class="window-pair">
  <window-frame title="Panel in UiPath Studio, in a small window" src="patterns/studio-panel.html" width="300" height="560" choices='{"scheme": ["light", "dark", "contrast", "contrast-light"]}'></window-frame>
  <window-frame title="View in VS Code, in a small window" src="patterns/editor-panel.html" width="300" height="560" choices='{"host": ["light", "dark", "contrast"]}'></window-frame>
</div>
```

## Which one applies

The host decides, not the taste. A panel in UiPath Studio is a tool of its own beside the work: it has a name, a state and a version, and the reader has to know whose it is. A view in VS Code shows the reader’s own file in the editor’s own tab: everything that looks different from the editor would only be in the way.

| What | Panel in UiPath Studio | View in VS Code |
| --- | --- | --- |
| Layout | studio-panel | editor-panel |
| Brand | one bar at the top in solarized-orange | none |
| Colours | its own four schemes, because the program only says whether it is light, dark or high contrast | only the variables of the editor; no value of its own |
| Typefaces | the one of the system, like the program around it | the two the reader has set in the editor |
| Size of the text | 13 pixels, nothing below 12 | the size set in the editor; expressions and captions 12 pixels |
| Structure | one column; lines between the parts | rows, with a line at the left for what belongs together |
| Long content | breaks into the next line | runs on to the right and scrolls, as code does |
| State, version | in the status line | the editor has its own places for both |
| Questions, notices | in the panel | by the editor itself |

## What does not apply to either

- They have no header and no footer of a website: the window of the program has a title already, and a panel leads nowhere.

- They have no switcher for theme or width. The program decides both.

- They do not use the typefaces of the brand, because text in a panel stands directly beside text of the program.

- They load one stylesheet and one script, and nothing else. An extension carries copies of both and works without a network.

## Ribbon and dialog in UiPath Studio

These two are not web pages: the program draws them itself. So there is no element for them here, only the values to set.

| Part | Value | Why |
| --- | --- | --- |
| Ground | solarized-orange | the bar that shows whose it is, as in the panel |
| Text and signs | white | 4.61 to 1; solarized-base3 reaches only 4.27 to 1, which is too little for small text |
| Chosen tab | white line, 3 pixels | not by colour alone |
| What cannot be used now | white, with the sign crossed out or a word | a paler colour on solarized-orange cannot be read |

| Part | Light | Dark |
| --- | --- | --- |
| Ground | solarized-base3 | solarized-base03 |
| Text | solarized-base02 | solarized-base2 |
| Main button | ground solarized-orange, text white; the other buttons have only a border |
| Size of the text | 13 pixels, captions 12, nothing below; one large value may have 32 |
| Distances | 24 pixels at the edge, 12 between groups, 8 between buttons |
| Buttons | at least 80 by 32 pixels, at the lower right, each with a word |

Shown live, with JavaScript: https://cprima-resources.github.io/pages-template/#/native-windows
