# Band for the state

Says above the header that a website is an alpha version, and how to contribute.

Use: `band: { text, link, href } in window.site, for every page; or <p class="ui-stage"> as the first element of the body`

- One line, one link.
- Take it away when it is no longer true.

Files: https://assets.cprima.net/ui/0.1.0-alpha.1/brand.css. All of them are part of https://assets.cprima.net/ui/0.1.0-alpha.1/ui.js and ui.css.

Says above the bar that a website is not finished, and how to help. This website has one.

## Alpha version

The colours are the quiet text colour and the background colour of the theme, exchanged.

```html
<div>
  <p class="ui-stage"><i class="fa-solid fa-flask" aria-hidden="true"></i>Alpha version. <a href="#/band-for-the-state">How to contribute</a></p>
  <div class="bar-example"><span class="ui-logo"><i class="fa-solid fa-shapes" aria-hidden="true"></i></span><strong>A website with a round sign</strong></div>
</div>
<style>.bar-example { display: flex; align-items: center; gap: .5rem; padding: .75rem 1.25rem; background: var(--theme-brand); color: var(--theme-on-brand); font-family: var(--ui-font-control); font-size: var(--ui-text-l); }</style>
```

## Topics that are not written yet

They stand in the navigation without a link, in the quiet text colour.

```html
<ui-tree id="soon-tree" style="max-width: 20rem"></ui-tree>
<script type="module">
  import "ui";
  document.getElementById("soon-tree").items = [
    { title: "Places", items: [{ title: "Drawers", href: "#/band-for-the-state" }, { title: "Shelves", soon: true }] },
    { title: "Labels", soon: true },
  ];
</script>
```

Shown live, with JavaScript: https://cprima-resources.github.io/pages-template/#/band-for-the-state
