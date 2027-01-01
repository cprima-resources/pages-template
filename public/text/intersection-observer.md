# Intersection observer

Notices when an element comes into view.

## Light up when visible

Scroll inside the frame.

```html
<div id="watch-frame" tabindex="0" role="region" aria-label="Frame to scroll">
  <p>Scroll down.</p>
  <wa-intersection-observer threshold="1" intersect-class="seen">
    <div class="watched">I change my colour.</div>
  </wa-intersection-observer>
  <p>And up again.</p>
</div>
<style>
  #watch-frame { height: 12rem; overflow-y: auto; padding: 1rem; border: 1px solid var(--theme-border); }
  #watch-frame p { margin: 0 0 11rem; }
  .watched { margin-bottom: 11rem; padding: 1.25rem; background: var(--theme-surface); transition: background .5s, color .5s; }
  .watched.seen { background: var(--theme-accent); color: var(--theme-ground); }
</style>
```

## Report it

```html
<wa-intersection-observer id="watch-report"><p style="margin: 0">This line is being watched.</p></wa-intersection-observer>
<output id="watch-state">Not seen yet</output>
<script type="module">
  document.getElementById("watch-report").addEventListener("wa-intersect", (event) => {
    document.getElementById("watch-state").textContent = event.detail.entry.isIntersecting ? "It is in view." : "It is out of view.";
  });
</script>
```

## Attributes of `<wa-intersection-observer>`

- `root` (text): Element ID to define the viewport boundaries for tracked targets.
- `root-margin` (text, standard 0px): Offset space around the root boundary.
- `threshold` (text, standard 0): One or more space-separated values representing visibility percentages that trigger the observer callback.
- `intersect-class` (text): CSS class applied to elements during intersection.
- `once` (on / off, standard false): If enabled, observation ceases after initial intersection.
- `disabled` (on / off, standard false): Deactivates the intersection observer functionality.

Shown live, with JavaScript: https://cprima-resources.github.io/pages-template/#/intersection-observer
