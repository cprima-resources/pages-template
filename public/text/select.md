# Select

One or several entries from a list that opens.

## One entry

```html
<wa-select label="Wood" value="oak" hint="Ask for other kinds.">
  <wa-option value="oak">Oak</wa-option>
  <wa-option value="beech">Beech</wa-option>
  <wa-option value="walnut">Walnut</wa-option>
  <wa-option value="ebony" disabled>Ebony, sold out</wa-option>
</wa-select>
```

## Several entries

```html
<wa-select label="Days" multiple with-clear placeholder="Choose days">
  <wa-option value="mo" selected>Monday</wa-option>
  <wa-option value="we" selected>Wednesday</wa-option>
  <wa-option value="fr">Friday</wa-option>
</wa-select>
```

## Groups and icons

```html
<wa-select label="Send by" value="truck">
  <small>Quick</small>
  <wa-option value="bicycle"><wa-icon slot="start" name="bicycle"></wa-icon>Bicycle</wa-option>
  <wa-divider></wa-divider>
  <small>Heavy</small>
  <wa-option value="truck"><wa-icon slot="start" name="truck"></wa-icon>Truck</wa-option>
</wa-select>
```

## Sizes and states

```html
<wa-select label="Small" size="s" placeholder="Choose"><wa-option value="a">First</wa-option><wa-option value="b">Second</wa-option></wa-select>
<wa-select label="Switched off" value="a" disabled><wa-option value="a">First</wa-option></wa-select>
```

## Attributes of `<wa-select>`

- `value` (text): The select's value.
- `size` (xs | s | m | l | xl, standard m): The select's size.
- `placeholder` (text): Placeholder text to show as a hint when the select is empty.
- `multiple` (on / off, standard false): Allows more than one option to be selected.
- `max-options-visible` (number, standard 3): The maximum number of selected options to show when multiple is true.
- `disabled` (on / off, standard false): Disables the select control.
- `with-clear` (on / off, standard false): Adds a clear button when the select is not empty.
- `open` (on / off, standard false): Indicates whether or not the select is open.
- `appearance` (filled | outlined | filled-outlined, standard outlined): The select's visual appearance.
- `pill` (on / off, standard false): Draws a pill-style select with rounded edges.
- `label` (text): The select's label.
- `placement` (top | bottom, standard bottom): The preferred placement of the select's menu.
- `hint` (text): The select's hint.
- `required` (on / off, standard false): The select's required attribute.

## Attributes of `<wa-option>`

- `value` (text): The option's value.
- `disabled` (on / off, standard false): Draws the option in a disabled state, preventing selection.
- `selected` (on / off, standard false): Selects an option initially.
- `label` (text): The option’s plain text label.

Shown live, with JavaScript: https://cprima-resources.github.io/pages-template/#/select
