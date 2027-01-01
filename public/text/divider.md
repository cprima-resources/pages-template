# Divider

A line between two parts.

## Lying, with and without words

```html
<p>Sign in with a code</p>
<wa-divider>or</wa-divider>
<p>with a password</p>
<wa-divider></wa-divider>
<p>Help</p>
```

## Upright

```html
<div style="display: flex; align-items: center; height: 2rem">
  Edit <wa-divider orientation="vertical"></wa-divider> Copy <wa-divider orientation="vertical"></wa-divider> Delete
</div>
```

## Width and colour

```html
<wa-divider style="--width: 4px; --color: var(--theme-accent)"></wa-divider>
<wa-divider label-placement="start">At the start</wa-divider>
```

## Attributes of `<wa-divider>`

- `orientation` (horizontal | vertical, standard horizontal): Sets the divider's orientation.
- `label-placement` (start | center | end, standard center): Where the label sits along the divider.

Shown live, with JavaScript: https://cprima-resources.github.io/pages-template/#/divider
