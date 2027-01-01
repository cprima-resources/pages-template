# Colour picker

Choose a colour by eye, from samples, or by its value.

## With samples

```html
<wa-color-picker label="Colour of the line" value="#268bd2" swatches="#b58900; #cb4b16; #dc322f; #6c71c4; #268bd2; #2aa198; #859900"></wa-color-picker>
```

## See-through colours and other notations

```html
<wa-color-picker label="With opacity" value="rgba(42, 161, 152, 0.5)" opacity format="rgb"></wa-color-picker>
<wa-color-picker label="As HSL" value="#859900" format="hsl" without-format-toggle></wa-color-picker>
```

## Sizes and states

```html
<wa-color-picker label="Small" size="s" value="#d33682"></wa-color-picker>
<wa-color-picker label="Large" size="l" value="#d33682"></wa-color-picker>
<wa-color-picker label="Switched off" value="#93a1a1" disabled></wa-color-picker>
```

## Attributes of `<wa-color-picker>`

- `value` (text): The default value of the form control.
- `label` (text): The color picker's label.
- `hint` (text): The color picker's hint.
- `format` (hex | rgb | hsl | hsv, standard hex): The format to use.
- `size` (xs | s | m | l | xl, standard m): Determines the size of the color picker's trigger.
- `placement` (top | top-start | top-end | bottom | bottom-start | bottom-end | right | right-start | right-end | left | left-start | left-end, standard bottom-start): The preferred placement of the color picker's popup.
- `without-format-toggle` (on / off, standard false): Removes the button that lets users toggle between format.
- `disabled` (on / off, standard false): Disables the color picker.
- `open` (on / off, standard false): Indicates whether or not the popup is open.
- `opacity` (on / off, standard false): Shows the opacity slider.
- `uppercase` (on / off, standard false): By default, values are lowercase.
- `swatches` (text): One or more predefined color swatches to display as presets in the color picker.
- `required` (on / off, standard false): Makes the color picker a required field.

Shown live, with JavaScript: https://cprima-resources.github.io/pages-template/#/colour-picker
