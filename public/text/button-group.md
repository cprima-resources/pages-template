# Button group

Joins buttons that belong together.

## In a row

```html
<wa-button-group label="Alignment">
  <wa-button appearance="outlined"><wa-icon name="align-left" label="Left"></wa-icon></wa-button>
  <wa-button appearance="outlined"><wa-icon name="align-center" label="Centre"></wa-icon></wa-button>
  <wa-button appearance="outlined"><wa-icon name="align-right" label="Right"></wa-icon></wa-button>
</wa-button-group>
```

## One above the other

```html
<wa-button-group label="Move" orientation="vertical">
  <wa-button><wa-icon slot="start" name="arrow-up"></wa-icon>Up</wa-button>
  <wa-button><wa-icon slot="start" name="arrow-down"></wa-icon>Down</wa-button>
</wa-button-group>
```

## Button with more choices

The usual action, and the rarer ones behind the arrow.

```html
<wa-button-group label="Save">
  <wa-button variant="brand">Save</wa-button>
  <wa-dropdown placement="bottom-end">
    <wa-button slot="trigger" variant="brand"><wa-icon name="chevron-down" label="More ways to save"></wa-icon></wa-button>
    <wa-dropdown-item>Save a copy</wa-dropdown-item>
    <wa-dropdown-item>Save as a template</wa-dropdown-item>
  </wa-dropdown>
</wa-button-group>
```

## Attributes of `<wa-button-group>`

- `label` (text): A label to use for the button group.
- `orientation` (horizontal | vertical, standard horizontal): The button group's orientation.

Shown live, with JavaScript: https://cprima-resources.github.io/pages-template/#/button-group
