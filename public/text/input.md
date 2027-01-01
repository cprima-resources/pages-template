# Input

One line of text, in all its kinds.

## Label, hint and icons

```html
<wa-input label="Name" hint="As it is written on the door bell." placeholder="First and last name"></wa-input>
<wa-input label="E-mail" type="email" placeholder="name@example.org"><wa-icon slot="start" name="envelope"></wa-icon></wa-input>
```

## Kinds

```html
<wa-input label="Search" type="search" value="oak" with-clear></wa-input>
<wa-input label="Password" type="password" value="not a real one" password-toggle autocomplete="off"></wa-input>
<wa-input label="Date" type="date" value="2027-03-01"></wa-input>
```

## Sizes and looks

```html
<wa-input label="Small" size="s" value="Outlined" appearance="outlined"></wa-input>
<wa-input label="Medium" size="m" value="Filled" appearance="filled"></wa-input>
<wa-input label="Large, round ends" size="l" value="Filled and outlined" appearance="filled-outlined" pill></wa-input>
```

## States

```html
<wa-input label="Only to read" value="Order 1042" readonly></wa-input>
<wa-input label="Switched off" value="Not available" disabled></wa-input>
<form id="input-form">
  <wa-input label="Postcode" name="postcode" pattern="[0-9]{5}" hint="Five digits" required></wa-input>
  <wa-button type="submit" style="margin-top: 1rem">Check</wa-button>
  <output></output>
</form>
<script type="module">
  const form = document.getElementById("input-form");
  form.addEventListener("submit", (event) => {
    event.preventDefault();
    form.querySelector("output").textContent = ` ${new FormData(form).get("postcode")} fits.`;
  });
</script>
```

## Attributes of `<wa-input>`

- `type` (date | datetime-local | email | number | password | search | tel | text | time | url, standard text): The type of input.
- `value` (text): The default value of the form control.
- `size` (xs | s | m | l | xl, standard m): The input's size.
- `appearance` (filled | outlined | filled-outlined, standard outlined): The input's visual appearance.
- `pill` (on / off, standard false): Draws a pill-style input with rounded edges.
- `label` (text): The input's label.
- `hint` (text): The input's hint.
- `with-clear` (on / off, standard false): Adds a clear button when the input is not empty.
- `placeholder` (text): Placeholder text to show as a hint when the input is empty.
- `readonly` (on / off, standard false): Makes the input readonly.
- `password-toggle` (on / off, standard false): Adds a button to toggle the password's visibility.
- `password-visible` (on / off, standard false): Determines whether or not the password is currently visible.
- `without-spin-buttons` (on / off, standard false): Hides the browser's built-in increment/decrement spin buttons for number inputs.
- `required` (on / off, standard false): Makes the input a required field.
- `pattern` (text): A regular expression pattern to validate input against.
- `minlength` (number): The minimum length of input that will be considered valid.
- `maxlength` (number): The maximum length of input that will be considered valid.
- `min` (number): The input's minimum value.
- `max` (number): The input's maximum value.
- `step` (any): Specifies the granularity that the value must adhere to, or the special value any which means no stepping is implied, allowing any numeric value.
- `autocapitalize` (off | none | on | sentences | words | characters): Controls whether and how text input is automatically capitalized as it is entered by the user.
- `autocorrect` (on / off): Indicates whether the browser's autocorrect feature is on or off.
- `autocomplete` (text): Specifies what permission the browser has to provide assistance in filling out form field values.
- `autofocus` (on / off): Indicates that the input should receive focus on page load.
- `enterkeyhint` (enter | done | go | next | previous | search | send): Used to customize the label or icon of the Enter key on virtual keyboards.
- `spellcheck` (on / off, standard true): Enables spell checking on the input.
- `inputmode` (none | text | decimal | numeric | tel | search | email | url): Tells the browser what type of data will be entered by the user, allowing it to display the appropriate virtual keyboard on supportive devices.
- `disabled` (on / off, standard false): Disables the form control.

Shown live, with JavaScript: https://cprima-resources.github.io/pages-template/#/input
