# Gallery

Many small pictures of equal size with captions, several in a row.

Use: `<div class="ui-gallery"> with <figure><img><figcaption>; put class="ui-gallery" on a <wa-lightbox> to open them large`

- At least four pictures; fewer are figures in the text.
- Every picture has a description in alt and a caption that can be seen.

Files: https://assets.cprima.net/ui/0.1.0-alpha.1/patterns.css. All of them are part of https://assets.cprima.net/ui/0.1.0-alpha.1/ui.js and ui.css.

Many small pictures of equal size. Choose one, and it opens large.

## Twelve pictures

Several in a row, two on a phone. A script drew them with fixed numbers, so it always draws the same.

```html
<wa-lightbox loop with-thumbnails label="Twelve drawings" class="ui-gallery" id="gallery">
  <wa-lightbox-item src="images/drawing-01.svg" alt="Circles, drawing 1" caption="Circles, light"><figure><img src="images/drawing-01.svg" width="800" height="600" alt="Circles, drawing 1"><figcaption>Circles, light</figcaption></figure></wa-lightbox-item>
  <wa-lightbox-item src="images/drawing-02.svg" alt="Waves, drawing 2" caption="Waves, light"><figure><img src="images/drawing-02.svg" width="800" height="600" alt="Waves, drawing 2"><figcaption>Waves, light</figcaption></figure></wa-lightbox-item>
  <wa-lightbox-item src="images/drawing-03.svg" alt="Quarter circles, drawing 3" caption="Quarter circles, light"><figure><img src="images/drawing-03.svg" width="800" height="600" alt="Quarter circles, drawing 3"><figcaption>Quarter circles, light</figcaption></figure></wa-lightbox-item>
  <wa-lightbox-item src="images/drawing-04.svg" alt="Strips, drawing 4" caption="Strips, light"><figure><img src="images/drawing-04.svg" width="800" height="600" alt="Strips, drawing 4"><figcaption>Strips, light</figcaption></figure></wa-lightbox-item>
  <wa-lightbox-item src="images/drawing-05.svg" alt="Rings, drawing 5" caption="Rings, light"><figure><img src="images/drawing-05.svg" width="800" height="600" alt="Rings, drawing 5"><figcaption>Rings, light</figcaption></figure></wa-lightbox-item>
  <wa-lightbox-item src="images/drawing-06.svg" alt="Rays, drawing 6" caption="Rays, light"><figure><img src="images/drawing-06.svg" width="800" height="600" alt="Rays, drawing 6"><figcaption>Rays, light</figcaption></figure></wa-lightbox-item>
  <wa-lightbox-item src="images/drawing-07.svg" alt="Circles, drawing 7" caption="Circles, dark"><figure><img src="images/drawing-07.svg" width="800" height="600" alt="Circles, drawing 7"><figcaption>Circles, dark</figcaption></figure></wa-lightbox-item>
  <wa-lightbox-item src="images/drawing-08.svg" alt="Waves, drawing 8" caption="Waves, dark"><figure><img src="images/drawing-08.svg" width="800" height="600" alt="Waves, drawing 8"><figcaption>Waves, dark</figcaption></figure></wa-lightbox-item>
  <wa-lightbox-item src="images/drawing-09.svg" alt="Quarter circles, drawing 9" caption="Quarter circles, dark"><figure><img src="images/drawing-09.svg" width="800" height="600" alt="Quarter circles, drawing 9"><figcaption>Quarter circles, dark</figcaption></figure></wa-lightbox-item>
  <wa-lightbox-item src="images/drawing-10.svg" alt="Strips, drawing 10" caption="Strips, dark"><figure><img src="images/drawing-10.svg" width="800" height="600" alt="Strips, drawing 10"><figcaption>Strips, dark</figcaption></figure></wa-lightbox-item>
  <wa-lightbox-item src="images/drawing-11.svg" alt="Rings, drawing 11" caption="Rings, dark"><figure><img src="images/drawing-11.svg" width="800" height="600" alt="Rings, drawing 11"><figcaption>Rings, dark</figcaption></figure></wa-lightbox-item>
  <wa-lightbox-item src="images/drawing-12.svg" alt="Rays, drawing 12" caption="Rays, dark"><figure><img src="images/drawing-12.svg" width="800" height="600" alt="Rays, drawing 12"><figcaption>Rays, dark</figcaption></figure></wa-lightbox-item>
</wa-lightbox>
```

Shown live, with JavaScript: https://cprima-resources.github.io/pages-template/#/gallery
