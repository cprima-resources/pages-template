# Sources and terms

Numbered sources with the day they were read, and a glossary.

Use: `<ol class="ui-citations"> and <dl class="ui-glossary">`

- A source has a title, who wrote it, its address and the day it was read.
- A term is explained in everyday words.

Files: https://assets.cprima.net/ui/0.1.0-alpha.1/brand.css. All of them are part of https://assets.cprima.net/ui/0.1.0-alpha.1/ui.js and ui.css.

Where something comes from, and what the words mean.

## Sources

With the day each was read.

```html
<ol class="ui-citations">
  <li><strong>Solarized</strong><small>Ethan Schoonover</small><a href="https://ethanschoonover.com/solarized/">ethanschoonover.com/solarized</a></li>
  <li><strong>Web Content Accessibility Guidelines (WCAG) 2.2</strong><small>World Wide Web Consortium</small><a href="https://www.w3.org/TR/WCAG22/">w3.org/TR/WCAG22</a></li>
  <li><strong>A made-up book about drawers</strong><small>Example entry, 2026. Read on 1 January 2027.</small></li>
</ol>
```

## Glossary

One term, one explanation.

```html
<dl class="ui-glossary">
  <dt>Place</dt><dd>Where a thing belongs, such as “drawer 4”.</dd>
  <dt>Label</dt><dd>The name on a place.<small>See also: place</small></dd>
  <dt>List</dt><dd>All things with their places.</dd>
</dl>
```

Shown live, with JavaScript: https://cprima-resources.github.io/pages-template/#/sources-and-terms
