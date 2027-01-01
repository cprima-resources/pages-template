# Figures

A picture with a description for those who cannot see it, and a caption for everyone.

## Figure with caption

```html
<figure style="max-width: 28rem; margin: 0">
  <img class="picture" src="images/hills.svg" width="800" height="450" alt="Green hills under a yellow sun">
  <figcaption>Hills in the morning</figcaption>
</figure>
```

## Side by side

The pictures share the row and shrink on a phone.

```html
<div class="wa-grid" style="--min-column-size: 9rem">
  <img class="picture" src="images/hills.svg" width="800" height="450" alt="Green hills in the morning">
  <img class="picture" src="images/sea.svg" width="800" height="450" alt="The sea in the evening">
  <img class="picture" src="images/night.svg" width="800" height="450" alt="Mountains at night">
</div>
```

Shown live, with JavaScript: https://cprima-resources.github.io/pages-template/#/figures
