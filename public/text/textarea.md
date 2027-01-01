# Textarea

Text over several lines.

## Label and hint

```html
<wa-textarea label="Message" hint="We answer within a day." placeholder="What is it about?" rows="3"></wa-textarea>
```

## Counting and growing

It grows with the text and says how much room is left.

```html
<wa-textarea label="Short description" maxlength="120" with-count resize="auto" rows="2" value="A chair with a new seat."></wa-textarea>
```

## Looks and states

```html
<wa-textarea label="Filled" appearance="filled" rows="2" value="Without a frame"></wa-textarea>
<wa-textarea label="Switched off" rows="2" value="Not available" disabled></wa-textarea>
```

## Attributes of `<wa-textarea>`

- `value` (text): The default value of the form control.
- `size` (xs | s | m | l | xl, standard m): The textarea's size.
- `appearance` (filled | outlined | filled-outlined, standard outlined): The textarea's visual appearance.
- `label` (text): The textarea's label.
- `hint` (text): The textarea's hint.
- `placeholder` (text): Placeholder text to show as a hint when the input is empty.
- `rows` (number, standard 4): The number of rows to display by default.
- `resize` (none | vertical | horizontal | both | auto, standard vertical): Controls how the textarea can be resized.
- `disabled` (on / off, standard false): Disables the textarea.
- `readonly` (on / off, standard false): Makes the textarea readonly.
- `required` (on / off, standard false): Makes the textarea a required field.
- `minlength` (number): The minimum length of input that will be considered valid.
- `maxlength` (number): The maximum length of input that will be considered valid.
- `autocapitalize` (off | none | on | sentences | words | characters): Controls whether and how text input is automatically capitalized as it is entered by the user.
- `autocorrect` (on / off): Indicates whether the browser's autocorrect feature is on or off.
- `autocomplete` (text): Specifies what permission the browser has to provide assistance in filling out form field values.
- `autofocus` (on / off): Indicates that the input should receive focus on page load.
- `enterkeyhint` (enter | done | go | next | previous | search | send): Used to customize the label or icon of the Enter key on virtual keyboards.
- `spellcheck` (on / off, standard true): Enables spell checking on the textarea.
- `inputmode` (none | text | decimal | numeric | tel | search | email | url): Tells the browser what type of data will be entered by the user, allowing it to display the appropriate virtual keyboard on supportive devices.
- `with-count` (on / off, standard false): Shows a character count below the textarea.

Shown live, with JavaScript: https://cprima-resources.github.io/pages-template/#/textarea
