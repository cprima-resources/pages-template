# Number input

A number, typed or changed step by step.

## Limits and steps

```html
<wa-number-input label="People" value="2" min="1" max="8" hint="1 to 8"></wa-number-input>
<wa-number-input label="Weight" value="1.5" min="0" step="0.5"><span slot="end">kg</span></wa-number-input>
```

## Without buttons, and states

```html
<wa-number-input label="Year" value="2027" without-steppers></wa-number-input>
<wa-number-input label="Switched off" value="5" disabled></wa-number-input>
```

## Sizes

```html
<wa-number-input label="Small" size="s" value="1"></wa-number-input>
<wa-number-input label="Large" size="l" value="1" appearance="filled"></wa-number-input>
```

## Attributes of `<wa-number-input>`

- `value` (text): The default value of the form control.
- `size` (xs | s | m | l | xl, standard m): The input's size.
- `appearance` (filled | outlined | filled-outlined, standard outlined): The input's visual appearance.
- `pill` (on / off, standard false): Draws a pill-style input with rounded edges.
- `label` (text): The input's label.
- `hint` (text): The input's hint.
- `placeholder` (text): Placeholder text to show as a hint when the input is empty.
- `readonly` (on / off, standard false): Makes the input readonly.
- `required` (on / off, standard false): Makes the input a required field.
- `min` (number): The input's minimum value.
- `max` (number): The input's maximum value.
- `step` (any, standard 1): Specifies the granularity that the value must adhere to, or the special value any which means no stepping is implied, allowing any numeric value.
- `without-steppers` (on / off, standard false): Hides the increment/decrement stepper buttons.
- `autocomplete` (text): Specifies what permission the browser has to provide assistance in filling out form field values.
- `autofocus` (on / off): Indicates that the input should receive focus on page load.
- `enterkeyhint` (enter | done | go | next | previous | search | send): Used to customize the label or icon of the Enter key on virtual keyboards.
- `inputmode` (numeric | decimal, standard numeric): Tells the browser what type of data will be entered by the user, allowing it to display the appropriate virtual keyboard on supportive devices.
- `disabled` (on / off, standard false): Disables the form control.

Shown live, with JavaScript: https://cprima-resources.github.io/pages-template/#/number-input
