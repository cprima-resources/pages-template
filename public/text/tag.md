# Tag

A keyword or a chosen filter, which can be taken away again.

## Meanings

```html
<wa-tag variant="brand">Brand</wa-tag>
<wa-tag variant="neutral">Neutral</wa-tag>
<wa-tag variant="success">Success</wa-tag>
<wa-tag variant="warning">Warning</wa-tag>
<wa-tag variant="danger">Danger</wa-tag>
```

## Sizes and looks

```html
<wa-tag size="s">Small</wa-tag>
<wa-tag size="m" appearance="outlined">Outlined</wa-tag>
<wa-tag size="l" appearance="accent" variant="brand" pill>Large, round</wa-tag>
```

## Remove

```html
<div id="filters" class="wa-cluster">
  <wa-tag with-remove>Oak</wa-tag>
  <wa-tag with-remove>Under 100 €</wa-tag>
  <wa-tag with-remove>In stock</wa-tag>
</div>
<script type="module">
  document.getElementById("filters").addEventListener("wa-remove", (event) => event.target.remove());
</script>
```

## Attributes of `<wa-tag>`

- `variant` (brand | neutral | success | warning | danger, standard neutral): The tag's theme variant.
- `appearance` (accent | filled | outlined | filled-outlined, standard filled-outlined): The tag's visual appearance.
- `size` (xs | s | m | l | xl, standard m): The tag's size.
- `pill` (on / off, standard false): Draws a pill-style tag with rounded edges.
- `with-remove` (on / off, standard false): Makes the tag removable and shows a remove button.

Shown live, with JavaScript: https://cprima-resources.github.io/pages-template/#/tag
