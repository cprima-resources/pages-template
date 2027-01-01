# Comparison

Use it for: before and after, when the same place looks different. Not for: two pictures that show different things; put them side by side.

Use: `<ui-two-pictures before="Before" after="After"> with two <img> that have a width and a height; on a slide with data-steps`

- Both pictures have the same shape.
- Name both sides; the names are always visible.
- While the border has the focus, the arrow keys move it and do not turn the slide.

Files: https://assets.cprima.net/ui/0.1.0-alpha.1/slide-pictures.js, https://assets.cprima.net/ui/0.1.0-alpha.1/slide-parts.js, https://assets.cprima.net/ui/0.1.0-alpha.1/slide-pictures.css. All of them are part of https://assets.cprima.net/ui/0.1.0-alpha.1/ui.js and ui.css.

Two pictures on top of each other, with a border to move: before and after.

## Before and after

```html
<wa-comparison>
  <img slot="before" class="grey" src="images/hills.svg" width="800" height="450" alt="Hills without colour">
  <img slot="after" src="images/hills.svg" width="800" height="450" alt="Hills in colour">
</wa-comparison>
<style>.grey { filter: grayscale(1); }</style>
```

## Another start

The border begins at a quarter.

```html
<wa-comparison position="25">
  <img slot="before" src="images/sea.svg" width="800" height="450" alt="The sea in the evening">
  <img slot="after" src="images/night.svg" width="800" height="450" alt="Mountains at night">
</wa-comparison>
```

## On a slide

Both sides have their names, and the arrow keys move the border as long as it has the focus; then they turn the slides again. The switch shows the same content as a slide.

### The same hills, with and without colour

## Attributes of `<wa-comparison>`

- `position` (number, standard 50): The position of the divider as a percentage.

Shown live, with JavaScript: https://cprima-resources.github.io/pages-template/#/comparison
