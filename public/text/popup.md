# Popup

Keeps one element beside another. Tooltip, popover and dropdown are built on it.

## Place

Choose where the small area goes.

```html
<div class="popup-place">
  <wa-popup id="my-popup" placement="top" distance="8" arrow active>
    <span slot="anchor" class="anchor">Anchor</span>
    <div class="floating">Popup</div>
  </wa-popup>
</div>
<wa-radio-group id="my-popup-place" label="Place" value="top" orientation="horizontal">
  <wa-radio value="top" appearance="button">Above</wa-radio>
  <wa-radio value="right" appearance="button">Right</wa-radio>
  <wa-radio value="bottom" appearance="button">Below</wa-radio>
  <wa-radio value="left" appearance="button">Left</wa-radio>
</wa-radio-group>
<style>
  .popup-place { display: grid; place-items: center; height: 12rem; }
  .anchor { display: inline-block; padding: 1rem 1.5rem; border: 2px dashed var(--theme-border); }
  .floating { padding: .5rem .75rem; background: var(--theme-accent); color: var(--theme-ground); }
  .popup-place wa-popup { --arrow-color: var(--theme-accent); }
</style>
<script type="module">
  document.getElementById("my-popup-place").addEventListener("change", (event) => {
    document.getElementById("my-popup").placement = event.target.value;
  });
</script>
```

## Show and hide

```html
<wa-popup id="switched-popup" placement="right" distance="12">
  <wa-switch slot="anchor" id="popup-switch">Show it</wa-switch>
  <div class="hint">Here I am</div>
</wa-popup>
<style>.hint { padding: .4rem .7rem; background: var(--theme-surface); border: 1px solid var(--theme-border); }</style>
<script type="module">
  document.getElementById("popup-switch").addEventListener("change", (event) => {
    document.getElementById("switched-popup").active = event.target.checked;
  });
</script>
```

## Attributes of `<wa-popup>`

- `anchor` (text): The element the popup will be anchored to.
- `active` (on / off, standard false): Activates the positioning logic and shows the popup.
- `placement` (top | top-start | top-end | bottom | bottom-start | bottom-end | right | right-start | right-end | left | left-start | left-end, standard top): The preferred placement of the popup.
- `boundary` (viewport | scroll, standard viewport): The bounding box to use for flipping, shifting, and auto-sizing.
- `distance` (number, standard 0): The distance in pixels from which to offset the panel away from its anchor.
- `skidding` (number, standard 0): The distance in pixels from which to offset the panel along its anchor.
- `arrow` (on / off, standard false): Attaches an arrow to the popup.
- `arrow-placement` (start | end | center | anchor, standard anchor): The placement of the arrow.
- `arrow-padding` (number, standard 10): The amount of padding between the arrow and the edges of the popup.
- `flip` (on / off, standard false): When set, placement of the popup will flip to the opposite site to keep it in view.
- `flip-fallback-placements` (text): If the preferred placement doesn't fit, popup will be tested in these fallback placements until one fits.
- `flip-fallback-strategy` (best-fit | initial, standard best-fit): When neither the preferred placement nor the fallback placements fit, this value will be used to determine whether the popup should be positioned using the best available fit based on available space or as it was initially preferred.
- `flipBoundary` (text): The flip boundary describes clipping element(s) that overflow will be checked relative to when flipping.
- `flip-padding` (number, standard 0): The amount of padding, in pixels, to exceed before the flip behavior will occur.
- `shift` (on / off, standard false): Moves the popup along the axis to keep it in view when clipped.
- `shiftBoundary` (text): The shift boundary describes clipping element(s) that overflow will be checked relative to when shifting.
- `shift-padding` (number, standard 0): The amount of padding, in pixels, to exceed before the shift behavior will occur.
- `auto-size` (horizontal | vertical | both): When set, this will cause the popup to automatically resize itself to prevent it from overflowing.
- `sync` (width | height | both): Syncs the popup's width or height to that of the anchor element.
- `autoSizeBoundary` (text): The auto-size boundary describes clipping element(s) that overflow will be checked relative to when resizing.
- `auto-size-padding` (number, standard 0): The amount of padding, in pixels, to exceed before the auto-size behavior will occur.
- `hover-bridge` (on / off, standard false): When a gap exists between the anchor and the popup element, this option will add a "hover bridge" that fills the gap using an invisible element.

Shown live, with JavaScript: https://cprima-resources.github.io/pages-template/#/popup
