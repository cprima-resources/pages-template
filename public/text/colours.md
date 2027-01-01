# Colours

Eleven names carry every colour of a page; a theme gives them values, and the page uses only the names.

## The names and their present values

They belong to the theme chosen at the top of the page.

## Text colours

Body text, quieter text, and the four colours with a meaning. All are readable on the ground and on the surface.

```html
<p>Ordinary text, <span style="color: var(--theme-quiet)">quieter text</span>, and <span style="color: var(--theme-accent)">accent</span>.</p>
<p>
  <strong style="color: var(--theme-success)">Saved.</strong>
  <strong style="color: var(--theme-warning)">Nearly full.</strong>
  <strong style="color: var(--theme-danger)">Not sent.</strong>
</p>
```

## Areas

Ground, surface and brand, each with its own text colour.

```html
<div style="padding: 1rem; border: 1px solid var(--theme-border); background: var(--theme-ground); color: var(--theme-text)">Ground: the page itself</div>
<div style="padding: 1rem; background: var(--theme-surface); color: var(--theme-text)">Surface: areas that stand out a little</div>
<div style="padding: 1rem; background: var(--theme-brand); color: var(--theme-on-brand)">Brand: the header of a page</div>
```

## The 16 Solarized colours

They are the same in every theme. Use them for drawings and charts, not for text: some are too faint.

Shown live, with JavaScript: https://cprima-resources.github.io/pages-template/#/colours
