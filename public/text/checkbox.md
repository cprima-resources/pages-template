# Checkbox

One thing that is so or not so.

## States

```html
<wa-checkbox>Empty</wa-checkbox>
<wa-checkbox checked>Ticked</wa-checkbox>
<wa-checkbox indeterminate>Partly</wa-checkbox>
<wa-checkbox disabled>Switched off</wa-checkbox>
```

## Hint and sizes

```html
<wa-checkbox size="s" hint="At most once a month.">Send me news</wa-checkbox>
<wa-checkbox size="m">Medium</wa-checkbox>
<wa-checkbox size="l">Large</wa-checkbox>
```

## Required

The form can only be sent with the tick.

```html
<form id="checkbox-form" class="wa-cluster">
  <wa-checkbox name="rules" required>I have read the rules</wa-checkbox>
  <wa-button type="submit" variant="brand">Continue</wa-button>
  <output></output>
</form>
<script type="module">
  document.getElementById("checkbox-form").addEventListener("submit", (event) => {
    event.preventDefault();
    event.target.querySelector("output").textContent = "Thank you.";
  });
</script>
```

## Attributes of `<wa-checkbox>`

- `value` (text): The value of the checkbox, submitted as a name/value pair with form data.
- `size` (xs | s | m | l | xl, standard m): The checkbox's size.
- `disabled` (on / off, standard false): Disables the checkbox.
- `indeterminate` (on / off, standard false): Draws the checkbox in an indeterminate state.
- `checked` (on / off): The default value of the form control.
- `required` (on / off, standard false): Makes the checkbox a required field.
- `hint` (text): The checkbox's hint.

Shown live, with JavaScript: https://cprima-resources.github.io/pages-template/#/checkbox
