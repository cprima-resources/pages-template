# Switch

Turns something on or off at once.

## States

```html
<wa-switch>Off</wa-switch>
<wa-switch checked>On</wa-switch>
<wa-switch disabled>Switched off</wa-switch>
```

## Sizes and hint

```html
<wa-switch size="s">Small</wa-switch>
<wa-switch size="m" hint="Uses a little more power.">Keep the connection</wa-switch>
<wa-switch size="l">Large</wa-switch>
```

## With an effect

```html
<wa-switch id="lamp-switch">Light</wa-switch>
<wa-icon id="lamp" name="lightbulb" variant="regular" label="Lamp" style="font-size: 2rem"></wa-icon>
<script type="module">
  const lamp = document.getElementById("lamp");
  document.getElementById("lamp-switch").addEventListener("change", (event) => {
    lamp.variant = event.target.checked ? "solid" : "regular";
    lamp.style.color = event.target.checked ? "var(--theme-warning)" : "";
  });
</script>
```

## Attributes of `<wa-switch>`

- `value` (text): The value of the switch, submitted as a name/value pair with form data.
- `size` (xs | s | m | l | xl, standard m): The switch's size.
- `disabled` (on / off, standard false): Disables the switch.
- `checked` (on / off): The default value of the form control.
- `required` (on / off, standard false): Makes the switch a required field.
- `hint` (text): The switch's hint.

Shown live, with JavaScript: https://cprima-resources.github.io/pages-template/#/switch
