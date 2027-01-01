# Carousel

Several pictures or cards in one place, one after the other.

## Arrows and dots

```html
<wa-carousel navigation pagination loop label="Landscapes">
  <wa-carousel-item><img src="images/hills.svg" width="800" height="450" alt="Green hills in the morning"></wa-carousel-item>
  <wa-carousel-item><img src="images/sea.svg" width="800" height="450" alt="The sea in the evening"></wa-carousel-item>
  <wa-carousel-item><img src="images/night.svg" width="800" height="450" alt="Mountains at night"></wa-carousel-item>
</wa-carousel>
```

## Several at once

Can also be pulled with the mouse.

```html
<wa-carousel navigation slides-per-page="2" slides-per-move="1" mouse-dragging label="Days" style="--aspect-ratio: 4 / 1; --slide-gap: 1rem">
  <wa-carousel-item class="slide">Monday</wa-carousel-item>
  <wa-carousel-item class="slide">Tuesday</wa-carousel-item>
  <wa-carousel-item class="slide">Wednesday</wa-carousel-item>
  <wa-carousel-item class="slide">Thursday</wa-carousel-item>
</wa-carousel>
<style>.slide { background: var(--theme-surface); font-size: 1.25rem; }</style>
```

## Attributes of `<wa-carousel>`

- `loop` (on / off, standard false): When set, allows the user to navigate the carousel in the same direction indefinitely.
- `navigation` (on / off, standard false): When set, show the carousel's navigation.
- `pagination` (on / off, standard false): When set, show the carousel's pagination indicators.
- `autoplay` (on / off, standard false): When set, the slides will scroll automatically when the user is not interacting with them.
- `autoplay-interval` (number, standard 3000): Specifies the amount of time, in milliseconds, between each automatic scroll.
- `slides-per-page` (number, standard 1): Specifies how many slides should be shown at a given time.
- `slides-per-move` (number, standard 1): Specifies the number of slides the carousel will advance when scrolling, useful when specifying a slides-per-page greater than one.
- `orientation` (horizontal | vertical, standard horizontal): Specifies the orientation in which the carousel will lay out.
- `mouse-dragging` (on / off, standard false): When set, it is possible to scroll through the slides by dragging them with the mouse.

## Attributes of `<wa-carousel-item>`

It has none of its own.

Shown live, with JavaScript: https://cprima-resources.github.io/pages-template/#/carousel
