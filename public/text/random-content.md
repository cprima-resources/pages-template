# Random content

Shows one or some of several contents, by chance or in turn.

## One of several

Another one each time the page is opened.

```html
<wa-random-content id="tip-of-day">
  <wa-callout>Oil the hinges once a year.</wa-callout>
  <wa-callout>Keep wood away from the radiator.</wa-callout>
  <wa-callout>Store glue without frost.</wa-callout>
</wa-random-content>
<div><wa-button id="tip-next" size="s" appearance="outlined">Another one</wa-button></div>
<script type="module">
  document.getElementById("tip-next").addEventListener("click", () => document.getElementById("tip-of-day").randomize());
</script>
```

## In turn

Every three seconds, with a soft change.

```html
<wa-random-content mode="sequence" autoplay autoplay-interval="3000" animation="fade-up">
  <p>Measure</p>
  <p>Mark</p>
  <p>Saw</p>
</wa-random-content>
```

## Attributes of `<wa-random-content>`

- `items` (number, standard 1): Number of children to show simultaneously.
- `mode` (random | unique | sequence, standard unique): Selection strategy: unique (default), random, or sequence.
- `autoplay` (on / off, standard false): Rotate the content automatically.
- `autoplay-interval` (number, standard 3000): Autoplay cadence in milliseconds.
- `animation` (none | fade | fade-up | fade-down | fade-left | fade-right, standard none): Entrance animation for newly shown children.

Shown live, with JavaScript: https://cprima-resources.github.io/pages-template/#/random-content
