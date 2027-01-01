# Resizable panels

Areas whose border can be dragged, also with the arrow keys.

Use: `<wa-split-panel class="ui-split" position-in-pixels="272" primary="start"> with two children, slot="start" and slot="end"`

- Set --min and --max, so no area disappears.
- On a narrow screen the areas stand below each other.

Files: https://assets.cprima.net/ui/0.1.0-alpha.1/layouts.css. All of them are part of https://assets.cprima.net/ui/0.1.0-alpha.1/ui.js and ui.css.

Areas whose border can be dragged, also with the arrow keys. The explorer is built from three of them.

## Two areas

```html
<div style="height: 14rem; border: 1px solid var(--theme-border)">
  <wa-split-panel class="ui-split" position="35" style="--min: 6rem; --max: 70%">
    <div slot="start" style="padding: 1rem">List</div>
    <div slot="end" style="padding: 1rem">Content</div>
  </wa-split-panel>
</div>
```

## Above each other

The lower area keeps its height when the window grows.

```html
<div style="height: 16rem; border: 1px solid var(--theme-border)">
  <wa-split-panel class="ui-split" orientation="vertical" primary="end" position-in-pixels="90" style="--min: 3rem; --max: 60%">
    <div slot="start" style="padding: 1rem">Content</div>
    <div slot="end" style="padding: 1rem">Messages</div>
  </wa-split-panel>
</div>
```

Shown live, with JavaScript: https://cprima-resources.github.io/pages-template/#/resizable-panels
