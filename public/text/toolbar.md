# Toolbar

Joins actions: one stop for the Tab key, and the arrow keys move inside.

Use: `<ui-toolbar label="..."><button type="button" class="ui-button">...</button></ui-toolbar>`

- Give it a label.
- An icon alone needs an aria-label.

Files: https://assets.cprima.net/ui/0.1.0-alpha.1/toolbar.js, https://assets.cprima.net/ui/0.1.0-alpha.1/patterns.css. All of them are part of https://assets.cprima.net/ui/0.1.0-alpha.1/ui.js and ui.css.

Joins actions: one stop for the Tab key, and the arrow keys move inside.

## Buttons

```html
<ui-toolbar label="Text" id="toolbar-example">
  <button type="button" class="ui-button"><i class="fa-solid fa-bold" aria-hidden="true"></i> Bold</button>
  <button type="button" class="ui-button"><i class="fa-solid fa-italic" aria-hidden="true"></i> Italic</button>
  <button type="button" class="ui-button" disabled>Paste</button>
  <button type="button" class="ui-button" aria-label="Print"><i class="fa-solid fa-print" aria-hidden="true"></i></button>
</ui-toolbar>
```

## With a choice and a gap

The choice keeps a stop of its own, because it needs the arrow keys.

```html
<ui-toolbar label="Orders">
  <label>Sort by <select><option>Date</option><option>Name</option></select></label>
  <span class="ui-gap"></span>
  <button type="button" class="ui-button">New order</button>
</ui-toolbar>
```

Shown live, with JavaScript: https://cprima-resources.github.io/pages-template/#/toolbar
