# Popover

A small area beside a button, which may hold buttons and fields of its own.

## Places

```html
<wa-button id="pop-below">Below</wa-button>
<wa-popover for="pop-below" placement="bottom">Opens below the button.</wa-popover>
<wa-button id="pop-right">Right</wa-button>
<wa-popover for="pop-right" placement="right">Opens to the right, if there is room.</wa-popover>
```

## With a field

A button inside can close it.

```html
<wa-button id="pop-form" appearance="outlined"><wa-icon slot="start" name="comment"></wa-icon>Remark</wa-button>
<wa-popover for="pop-form" style="--max-width: 20rem">
  <div class="wa-stack">
    <wa-textarea label="Your remark" rows="2"></wa-textarea>
    <wa-button size="s" variant="brand" data-popover="close">Done</wa-button>
  </div>
</wa-popover>
```

## Attributes of `<wa-popover>`

- `placement` (top | top-start | top-end | right | right-start | right-end | bottom | bottom-start | bottom-end | left | left-start | left-end, standard top): The preferred placement of the popover.
- `open` (on / off, standard false): Shows or hides the popover.
- `distance` (number, standard 8): The distance in pixels from which to offset the popover away from its target.
- `skidding` (number, standard 0): The distance in pixels from which to offset the popover along its target.
- `for` (text): The ID of the popover's anchor element.
- `without-arrow` (on / off, standard false): Removes the arrow from the popover.

Shown live, with JavaScript: https://cprima-resources.github.io/pages-template/#/popover
