# Radio group

Exactly one of a few entries, all of them visible.

## One below the other

```html
<wa-radio-group label="Delivery" value="post" hint="Collecting is free of charge.">
  <wa-radio value="post">By post</wa-radio>
  <wa-radio value="collect">I collect it</wa-radio>
  <wa-radio value="courier" disabled>Courier, not today</wa-radio>
</wa-radio-group>
```

## As buttons

```html
<wa-radio-group label="Time" value="week" orientation="horizontal">
  <wa-radio value="day" appearance="button">Day</wa-radio>
  <wa-radio value="week" appearance="button">Week</wa-radio>
  <wa-radio value="month" appearance="button">Month</wa-radio>
</wa-radio-group>
```

## Sizes

```html
<wa-radio-group label="Small" size="s" value="1" orientation="horizontal"><wa-radio value="1">One</wa-radio><wa-radio value="2">Two</wa-radio></wa-radio-group>
<wa-radio-group label="Large" size="l" value="2" orientation="horizontal"><wa-radio value="1">One</wa-radio><wa-radio value="2">Two</wa-radio></wa-radio-group>
```

## Attributes of `<wa-radio-group>`

- `label` (text): The radio group's label.
- `hint` (text): The radio groups's hint.
- `disabled` (on / off, standard false): Disables the radio group and all child radios.
- `orientation` (horizontal | vertical, standard vertical): The orientation in which to show radio items.
- `value` (text): The default value of the form control.
- `size` (xs | s | m | l | xl): The radio group's size.
- `required` (on / off, standard false): Ensures a child radio is checked before allowing the containing form to submit.

## Attributes of `<wa-radio>`

- `value` (text): The radio's value.
- `appearance` (default | button, standard default): The radio's visual appearance.
- `size` (xs | s | m | l | xl): The radio's size.
- `disabled` (on / off, standard false): Disables the radio.

Shown live, with JavaScript: https://cprima-resources.github.io/pages-template/#/radio-group
