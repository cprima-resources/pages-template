# Themes

Solarized light, Solarized dark, a website's own themes, and "automatic", which follows the device.

## Switcher

One element. Two of them on a page stay in step: this one also changes the one at the top.

```html
<theme-switcher label="Theme of this website"></theme-switcher>
```

## Themes side by side

A theme can also hold for a part of a page.

```html
<div class="wa-grid wa-gap-m" style="--min-column-size: 11rem">
  <div class="sample" data-theme="solarized-light"><strong>Solarized light</strong><p>Text, <span>accent</span></p></div>
  <div class="sample" data-theme="solarized-dark"><strong>Solarized dark</strong><p>Text, <span>accent</span></p></div>
  <div class="sample" data-theme="own"><strong>This website's own</strong><p>Text, <span>accent</span></p></div>
</div>
<style>
  .sample { padding: 1rem; border: 1px solid var(--theme-border); border-top: .75rem solid var(--theme-brand); background: var(--theme-ground); color: var(--theme-text); }
  .sample p { margin: .5rem 0 0; }
  .sample span { color: var(--theme-accent); font-weight: 600; }
</style>
```

## Add a theme of your own

First its values, in a stylesheet of the website. Leave no name out. Text needs a contrast of at least 4.5 to 1 on the ground and on the surface.

Values of a theme:

```html
[data-theme="mine"] {
  color-scheme: light;
  --theme-ground: #ffffff;
  --theme-surface: #f0f2f4;
  --theme-border: #9aa5ae;
  --theme-text: #1b2227;
  --theme-quiet: #55616a;
  --theme-accent: #7a2e8f;
  --theme-success: #256b34;
  --theme-warning: #7a5600;
  --theme-danger: #a92a22;
  --theme-brand: #7a2e8f;
  --theme-on-brand: #ffffff;
}
```

Then its name for the list, directly after the line that loads `theme.js`.

Name of a theme:

```html
<script>themes.add({ id: "mine", label: "My theme", scheme: "light" });</script>
```

## Change what "automatic" chooses

It takes one theme for light and one for dark devices.

Themes for automatic:

```html
<script>themes.automatic({ light: "mine", dark: "solarized-dark" });</script>
```

## React to a change

Needed only for what does not use the names, for instance a drawing made by a script.

Reacting to a change:

```html
<script>
  document.addEventListener("theme-change", (event) => console.log(event.detail.theme));
</script>
```

Shown live, with JavaScript: https://cprima-resources.github.io/pages-template/#/themes
