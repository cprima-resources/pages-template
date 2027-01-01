# solarized-orange

What can be read on solarized-orange (#cb4b16), and what cannot. The numbers are calculated while you look at this page.

## The bar

White (#ffffff) text, of any size. This is the header of every page.

```html
<div class="bar"><strong>Short heading</strong><span>Ordinary text</span></div>
<style>.bar { display: flex; flex-wrap: wrap; align-items: baseline; gap: .5rem 1.5rem; padding: .9rem 1.25rem; background: var(--theme-brand); color: var(--theme-on-brand); } .bar strong { font-size: 1.4rem; }</style>
```

## solarized-base3

Only large and bold, in the bar and on labels (#fdf6e3).

```html
<div class="base3-bar"><strong>Large and bold</strong><strong class="label">Label</strong></div>
<style>
  .base3-bar { display: flex; align-items: center; gap: 1.25rem; padding: .9rem 1.25rem; background: var(--solarized-orange); color: var(--solarized-base3); font-size: 1.5rem; }
  .base3-bar .label { padding: 0 .5rem; background: var(--solarized-base3); color: var(--solarized-orange); }
</style>
```

## Measured

Contrast of solarized-orange with white, black and every base tone. From tokens.json.

| With | Value | Contrast | Allowed for |
| --- | --- | --- | --- |

Shown live, with JavaScript: https://cprima-resources.github.io/pages-template/#/solarized-orange
