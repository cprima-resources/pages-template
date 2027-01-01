# Slider

A value, or a span between two values, on a scale.

## One value

```html
<wa-slider label="Volume" hint="0 is silent." min="0" max="100" value="40" with-tooltip></wa-slider>
```

## A span

```html
<wa-slider label="Price" range min="0" max="100" min-value="20" max-value="70" with-tooltip></wa-slider>
```

## Marks and words

```html
<wa-slider label="Speed" min="0" max="4" value="2" with-markers>
  <span slot="reference">Slow</span>
  <span slot="reference">Medium</span>
  <span slot="reference">Fast</span>
</wa-slider>
```

## Upright, and states

```html
<wa-slider label="Height" orientation="vertical" value="60" style="width: 5rem"></wa-slider>
<wa-slider label="Switched off" value="30" disabled style="flex: 1 1 10rem"></wa-slider>
```

## Attributes of `<wa-slider>`

- `label` (text): The slider's label.
- `hint` (text): The slider hint.
- `min-value` (number, standard 0): The minimum value of a range selection.
- `max-value` (number, standard 50): The maximum value of a range selection.
- `value` (number): The default value of the form control.
- `range` (on / off, standard false): Converts the slider to a range slider with two thumbs.
- `disabled` (on / off, standard false): Disables the slider.
- `readonly` (on / off, standard false): Makes the slider a read-only field.
- `orientation` (horizontal | vertical, standard horizontal): The orientation of the slider.
- `size` (xs | s | m | l | xl, standard m): The slider's size.
- `indicator-offset` (number): The starting value from which to draw the slider's fill, which is based on its current value.
- `min` (number, standard 0): The minimum value allowed.
- `max` (number, standard 100): The maximum value allowed.
- `step` (number, standard 1): The granularity the value must adhere to when incrementing and decrementing.
- `autofocus` (on / off): Tells the browser to focus the slider when the page loads or a dialog is shown.
- `tooltip-distance` (number, standard 8): The distance of the tooltip from the slider's thumb.
- `tooltip-placement` (top | right | bottom | left, standard top): The placement of the tooltip in reference to the slider's thumb.
- `with-markers` (on / off, standard false): Draws markers at each step along the slider.
- `with-tooltip` (on / off, standard false): Draws a tooltip above the thumb when the control has focus or is dragged.

Shown live, with JavaScript: https://cprima-resources.github.io/pages-template/#/slider
