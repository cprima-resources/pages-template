# Checkbox group

Checkboxes with a common label.

## One below the other

```html
<wa-checkbox-group label="Tools" hint="Choose as many as you like.">
  <wa-checkbox name="saw" checked>Saw</wa-checkbox>
  <wa-checkbox name="plane">Plane</wa-checkbox>
  <wa-checkbox name="drill">Drill</wa-checkbox>
</wa-checkbox-group>
```

## Side by side

```html
<wa-checkbox-group label="Days" orientation="horizontal">
  <wa-checkbox name="sat">Saturday</wa-checkbox>
  <wa-checkbox name="sun" checked>Sunday</wa-checkbox>
</wa-checkbox-group>
```

## Sizes

```html
<wa-checkbox-group label="Small" size="s">
  <wa-checkbox>First</wa-checkbox>
  <wa-checkbox>Second</wa-checkbox>
</wa-checkbox-group>
<wa-checkbox-group label="Large" size="l">
  <wa-checkbox>First</wa-checkbox>
  <wa-checkbox>Second</wa-checkbox>
</wa-checkbox-group>
```

## Attributes of `<wa-checkbox-group>`

- `label` (text): The checkbox group's label.
- `hint` (text): The checkbox group's hint.
- `orientation` (horizontal | vertical, standard vertical): The orientation in which to show grouped checkboxes.
- `size` (xs | s | m | l | xl): The group's size.
- `required` (on / off, standard false): Indicates that at least one option should be selected.

Shown live, with JavaScript: https://cprima-resources.github.io/pages-template/#/checkbox-group
