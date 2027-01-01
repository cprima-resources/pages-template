# Split panel

Two areas with a border that can be moved.

## Side by side

```html
<wa-split-panel position="35">
  <div slot="start" class="half">List</div>
  <div slot="end" class="half">Details</div>
</wa-split-panel>
<style>.half { display: grid; place-items: center; height: 9rem; background: var(--theme-surface); }</style>
```

## One above the other

```html
<wa-split-panel orientation="vertical" style="height: 14rem">
  <div slot="start" class="full">Above</div>
  <div slot="end" class="full">Below</div>
</wa-split-panel>
<style>.full { display: grid; place-items: center; height: 100%; background: var(--theme-surface); }</style>
```

## Resting places and handle

The border likes to stop at a quarter, half and three quarters.

```html
<wa-split-panel snap="25% 50% 75%" style="--divider-width: 1rem">
  <wa-icon slot="divider" name="grip-lines-vertical"></wa-icon>
  <div slot="start" class="snap">Start</div>
  <div slot="end" class="snap">End</div>
</wa-split-panel>
<style>.snap { display: grid; place-items: center; height: 7rem; background: var(--theme-surface); }</style>
```

## Attributes of `<wa-split-panel>`

- `position` (number, standard 50): The current position of the divider from the primary panel's edge as a percentage 0-100.
- `position-in-pixels` (number): The current position of the divider from the primary panel's edge in pixels.
- `orientation` (horizontal | vertical, standard horizontal): Sets the split panel's orientation.
- `disabled` (on / off, standard false): Disables resizing.
- `primary` (start | end): If no primary panel is designated, both panels will resize proportionally when the host element is resized.
- `snap` (text): One or more space-separated values at which the divider should snap.
- `snap-threshold` (number, standard 12): How close the divider must be to a snap point until snapping occurs.

Shown live, with JavaScript: https://cprima-resources.github.io/pages-template/#/split-panel
