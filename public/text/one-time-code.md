# One-time code

A short code from a message, one field per sign.

## Six digits

```html
<wa-otp-input label="Code" hint="It is in the message we sent you." autocomplete="off"></wa-otp-input>
```

## Letters, groups and length

```html
<wa-otp-input label="Key" type="alphanumeric" case="upper" length="6" format="###-###" value="AB12CD" autocomplete="off"></wa-otp-input>
<wa-otp-input label="Four digits, hidden" length="4" value="1234" mask autocomplete="off"></wa-otp-input>
```

## Looks and states

```html
<wa-otp-input label="Filled" appearance="filled" length="4" value="12" autocomplete="off"></wa-otp-input>
<wa-otp-input label="Switched off" length="4" value="1234" disabled autocomplete="off"></wa-otp-input>
```

## Attributes of `<wa-otp-input>`

- `value` (text): The default value.
- `length` (number, standard 6): Number of character segments to display.
- `appearance` (outlined | filled | filled-outlined | contained, standard outlined): Visual appearance of the segments.
- `type` (numeric | alpha | alphanumeric, standard numeric): Allowed character class.
- `mask` (on / off, standard false): When true, entered characters are displayed as --mask-char instead of their real value.
- `case` (preserve | upper | lower, standard preserve): Case transformation applied to entered characters.
- `size` (xs | s | m | l | xl, standard m): The size of each segment.
- `label` (text): A label shown above the segments.
- `hint` (text): Hint text shown below the segments.
- `format` (text): Segment format string using # as a segment placeholder and any other character as a literal separator.
- `autocomplete` (text, standard one-time-code): The autocomplete attribute forwarded to the underlying input.
- `required` (on / off, standard false): Makes the field required.
- `readonly` (on / off, standard false): Makes the field readonly — the value displays but cannot be edited by the user.
- `autosubmit` (on / off, standard false): When true, the form is submitted automatically once all segments are filled.
- `autofocus` (on / off, standard false): Automatically focuses the field when the page loads.
- `with-mask` (on / off, standard false): When true, empty segments show --mask-char as a hint instead of appearing blank, similar to how a password field communicates its expected length before anything is typed.
- `disabled` (on / off, standard false): Disables the form control.

Shown live, with JavaScript: https://cprima-resources.github.io/pages-template/#/one-time-code
