# Time input

A time of day, typed or chosen from a list.

## Clock with 24 or 12 hours

```html
<wa-time-input label="Begin" value="14:30" hour-format="24"><wa-icon slot="start" name="clock"></wa-icon></wa-time-input>
<wa-time-input label="Begin, 12 hours" value="14:30" hour-format="12"></wa-time-input>
```

## Limits and quick choice

```html
<wa-time-input label="Appointment" min="09:00" max="17:00" step="900" value="10:15" hour-format="24" hint="Every quarter of an hour, 9:00 to 17:00" with-clear with-now></wa-time-input>
```

## Sizes and states

```html
<wa-time-input label="Small" size="s" value="08:00" hour-format="24"></wa-time-input>
<wa-time-input label="Switched off" value="08:00" hour-format="24" disabled></wa-time-input>
```

## Attributes of `<wa-time-input>`

- `value` (text): The default value of the form control.
- `disabled` (on / off, standard false): Disables the time picker.
- `required` (on / off, standard false): Makes the time picker required for form submission.
- `readonly` (on / off, standard false): Makes the input non-editable.
- `size` (xs | s | m | l | xl, standard m): The time picker's size.
- `appearance` (filled | outlined | filled-outlined, standard outlined): The time picker's visual appearance.
- `pill` (on / off, standard false): Draws a pill-style time picker with rounded edges.
- `label` (text): The time picker's label.
- `hint` (text): The time picker's hint.
- `autocomplete` (text): Forwarded to the hidden form input to enable browser autofill (on/off/custom tokens).
- `with-clear` (on / off, standard false): Shows a clear button when the time picker has a value.
- `with-now` (on / off, standard false): Renders a "Now" button in the popup footer.
- `min` (text): The earliest selectable time in wire format.
- `max` (text): The latest selectable time in wire format.
- `step` (any, standard 60): The granularity, in seconds, matching HTML <input type="time">.
- `hour-format` (text, standard auto): Whether the UI uses a 12-hour or 24-hour clock.
- `open` (on / off, standard false): Whether the popup is open.
- `placement` (text, standard bottom-start): Preferred popup placement.
- `distance` (number, standard 0): Distance in pixels between the popup and the input.

Shown live, with JavaScript: https://cprima-resources.github.io/pages-template/#/time-input
