# Width switcher

The visitor chooses how wide the content is: narrow, standard, wide or full. The same on every page.

Use: `<script src=".../width.js"></script> in the head after theme.js; the shell adds <width-switcher> by itself`

- No page sets a maximum width for its content; layouts use --ui-width.
- Running text stays below --ui-read in every width.

Files: https://assets.cprima.net/ui/0.1.0-alpha.1/width.js, https://assets.cprima.net/ui/0.1.0-alpha.1/shell.js, https://assets.cprima.net/ui/0.1.0-alpha.1/tokens.css. All of them are part of https://assets.cprima.net/ui/0.1.0-alpha.1/ui.js and ui.css.

You decide how wide a page is. The choice stands beside the theme, and holds for every page of the website.

## The switcher

The shell adds it to the bar by itself. On a narrow screen, where every width is the same, it is hidden.

```html
<width-switcher></width-switcher>
<button type="button" class="ui-button" id="width-reset">Back to standard</button>
<script type="module">document.getElementById("width-reset").addEventListener("click", () => widths.reset());</script>
```

## The widths

Running text keeps a line length that can be read. Tables, galleries and code use the space.

| Name | Token | Value |
| --- | --- | --- |

Shown live, with JavaScript: https://cprima-resources.github.io/pages-template/#/width-switcher
