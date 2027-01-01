# Tag input

Several short entries in one field; Enter or a comma ends each of them.

## Entries

```html
<wa-tag-input label="Keywords" value="oak, chair, repair" hint="Separate them with a comma." with-clear></wa-tag-input>
```

## Limited number

```html
<wa-tag-input label="At most three" max-tags="3" value="one, two" placeholder="Add one"></wa-tag-input>
```

## Looks and states

```html
<wa-tag-input label="Filled, round" appearance="filled" pill value="light, dark"></wa-tag-input>
<wa-tag-input label="Switched off" value="fixed" disabled></wa-tag-input>
```

## Attributes of `<wa-tag-input>`

- `value` (text): The default value of the form control as a delimiter-separated string.
- `delimiter` (text, standard ,): The characters that turn typed text into a tag.
- `max-tags` (number): The maximum number of tags that can be added.
- `min-tags` (number): The minimum number of tags required for the control to be valid.
- `allow-duplicates` (on / off, standard false): Allows the same tag to be added more than once.
- `with-clear` (on / off, standard false): Adds a clear button that removes all tags.
- `placeholder` (text): Placeholder text to show in the text box.
- `label` (text): The tag input's label.
- `hint` (text): The tag input's hint.
- `size` (xs | s | m | l | xl, standard m): The tag input's size.
- `appearance` (filled | outlined | filled-outlined, standard outlined): The tag input's visual appearance.
- `pill` (on / off, standard false): Draws a pill-style tag input, and pill-style tags, with rounded edges.
- `readonly` (on / off, standard false): Makes the tag input readonly.
- `required` (on / off, standard false): Makes the tag input a required field, so at least one tag must be added.
- `autocapitalize` (off | none | on | sentences | words | characters): Controls whether and how text input is automatically capitalized as it is entered by the user.
- `autocorrect` (on / off): Indicates whether the browser's autocorrect feature is on or off.
- `autocomplete` (text): Specifies what permission the browser has to provide assistance in filling out form field values.
- `enterkeyhint` (enter | done | go | next | previous | search | send): Used to customize the label or icon of the Enter key on virtual keyboards.
- `spellcheck` (on / off, standard true): Enables spell checking on the text box.
- `inputmode` (none | text | decimal | numeric | tel | search | email | url): Tells the browser what type of data will be entered by the user, allowing it to display the appropriate virtual keyboard on supportive devices.
- `disabled` (on / off, standard false): Disables the form control.

Shown live, with JavaScript: https://cprima-resources.github.io/pages-template/#/tag-input
