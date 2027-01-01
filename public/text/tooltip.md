# Tooltip

A short explanation when the pointer or the keyboard reaches an element.

## Places

```html
<wa-button id="tip-top" appearance="outlined">Above</wa-button>
<wa-button id="tip-right" appearance="outlined">Right</wa-button>
<wa-button id="tip-bottom" appearance="outlined">Below</wa-button>
<wa-tooltip for="tip-top">Above the button</wa-tooltip>
<wa-tooltip for="tip-right" placement="right">To the right</wa-tooltip>
<wa-tooltip for="tip-bottom" placement="bottom">Below the button</wa-tooltip>
```

## On an icon

The icon still needs a label of its own.

```html
<wa-button id="tip-print" appearance="plain"><wa-icon name="print" label="Print"></wa-icon></wa-button>
<wa-tooltip for="tip-print">Print this page</wa-tooltip>
```

## On a click

Opens and closes with a click instead.

```html
<wa-button id="tip-click">What is this?</wa-button>
<wa-tooltip for="tip-click" trigger="click" without-arrow>It stays until the next click.</wa-tooltip>
```

## Attributes of `<wa-tooltip>`

- `placement` (top | top-start | top-end | right | right-start | right-end | bottom | bottom-start | bottom-end | left | left-start | left-end, standard top): The preferred placement of the tooltip.
- `disabled` (on / off, standard false): Disables the tooltip so it won't show when triggered.
- `distance` (number, standard 8): The distance in pixels from which to offset the tooltip away from its target.
- `open` (on / off, standard false): Indicates whether or not the tooltip is open.
- `skidding` (number, standard 0): The distance in pixels from which to offset the tooltip along its target.
- `show-delay` (number, standard 150): The amount of time to wait before showing the tooltip when the user mouses in.
- `hide-delay` (number, standard 0): The amount of time to wait before hiding the tooltip when the user mouses out.
- `trigger` (text, standard hover focus): Controls how the tooltip is activated.
- `without-arrow` (on / off, standard false): Removes the arrow from the tooltip.
- `for` (text): The id of the element the tooltip is attached to.

Shown live, with JavaScript: https://cprima-resources.github.io/pages-template/#/tooltip
