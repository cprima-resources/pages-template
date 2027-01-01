# Lightbox

Small pictures that open large, with arrows to the next one.

## Gallery

Choose a picture.

```html
<wa-lightbox loop with-thumbnails label="Drawings" class="ui-gallery">
  <wa-lightbox-item src="images/drawing-01.svg" alt="Circles, drawing 1" caption="Circles, light"><figure><img src="images/drawing-01.svg" width="800" height="600" alt="Circles, drawing 1"><figcaption>Circles, light</figcaption></figure></wa-lightbox-item>
  <wa-lightbox-item src="images/drawing-02.svg" alt="Waves, drawing 2" caption="Waves, light"><figure><img src="images/drawing-02.svg" width="800" height="600" alt="Waves, drawing 2"><figcaption>Waves, light</figcaption></figure></wa-lightbox-item>
  <wa-lightbox-item src="images/drawing-03.svg" alt="Quarter circles, drawing 3" caption="Quarter circles, light"><figure><img src="images/drawing-03.svg" width="800" height="600" alt="Quarter circles, drawing 3"><figcaption>Quarter circles, light</figcaption></figure></wa-lightbox-item>
  <wa-lightbox-item src="images/drawing-04.svg" alt="Strips, drawing 4" caption="Strips, light"><figure><img src="images/drawing-04.svg" width="800" height="600" alt="Strips, drawing 4"><figcaption>Strips, light</figcaption></figure></wa-lightbox-item>
  <wa-lightbox-item src="images/drawing-05.svg" alt="Rings, drawing 5" caption="Rings, light"><figure><img src="images/drawing-05.svg" width="800" height="600" alt="Rings, drawing 5"><figcaption>Rings, light</figcaption></figure></wa-lightbox-item>
  <wa-lightbox-item src="images/drawing-06.svg" alt="Rays, drawing 6" caption="Rays, light"><figure><img src="images/drawing-06.svg" width="800" height="600" alt="Rays, drawing 6"><figcaption>Rays, light</figcaption></figure></wa-lightbox-item>
  <wa-lightbox-item src="images/drawing-07.svg" alt="Circles, drawing 7" caption="Circles, dark"><figure><img src="images/drawing-07.svg" width="800" height="600" alt="Circles, drawing 7"><figcaption>Circles, dark</figcaption></figure></wa-lightbox-item>
  <wa-lightbox-item src="images/drawing-08.svg" alt="Waves, drawing 8" caption="Waves, dark"><figure><img src="images/drawing-08.svg" width="800" height="600" alt="Waves, drawing 8"><figcaption>Waves, dark</figcaption></figure></wa-lightbox-item>
</wa-lightbox>
```

## One picture

Without arrows and counter.

```html
<wa-lightbox without-navigation without-counter label="Sea">
  <wa-lightbox-item src="images/sea.svg" alt="The sea in the evening"><img src="images/sea.svg" width="240" height="135" alt="The sea in the evening"></wa-lightbox-item>
</wa-lightbox>
```

## Attributes of `<wa-lightbox>`

- `open` (on / off, standard false): Indicates whether or not the lightbox is open.
- `index` (number, standard 0): The zero-based index of the current item.
- `label` (text): A label that describes the lightbox to assistive devices, e.g. "Vacation photos".
- `loop` (on / off, standard false): Wraps around when navigating past the first or last item with the buttons or the keyboard.
- `with-thumbnails` (on / off, standard false): Shows a strip of thumbnails for jumping between items.
- `without-navigation` (on / off, standard false): Hides the previous and next buttons.
- `without-counter` (on / off, standard false): Hides the counter that shows the current item's position.
- `without-zoom` (on / off, standard false): Disables zooming and removes the zoom button.

## Attributes of `<wa-lightbox-item>`

- `type` (image | video, standard image): The kind of media the item shows in the lightbox.
- `src` (text): The URL of the full-size image or video.
- `srcset` (text): A set of image sources for the full-size image, in the same format as the <img> srcset attribute.
- `sizes` (text): The sizes to use with srcset.
- `alt` (text): Alternative text for the full-size media.
- `caption` (text): A plain text caption to show with the item in the lightbox.
- `thumbnail` (text): The URL of a thumbnail to use in the lightbox's thumbnail strip and as a placeholder while the full-size media loads.
- `width` (number): The intrinsic width of the full-size media in pixels.
- `height` (number): The intrinsic height of the full-size media in pixels.

Shown live, with JavaScript: https://cprima-resources.github.io/pages-template/#/lightbox
