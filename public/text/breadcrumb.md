# Breadcrumb

The way from the start page to this one.

## Path

```html
<wa-breadcrumb label="You are here">
  <wa-breadcrumb-item href="#/start">Start</wa-breadcrumb-item>
  <wa-breadcrumb-item href="#/all-components">UI elements</wa-breadcrumb-item>
  <wa-breadcrumb-item>Breadcrumb</wa-breadcrumb-item>
</wa-breadcrumb>
```

## Icon and other separator

```html
<wa-breadcrumb label="You are here">
  <wa-icon slot="separator" name="slash"></wa-icon>
  <wa-breadcrumb-item href="#/start"><wa-icon slot="start" name="house"></wa-icon>Start</wa-breadcrumb-item>
  <wa-breadcrumb-item href="#/example-screen">Orders</wa-breadcrumb-item>
  <wa-breadcrumb-item>Order 1042</wa-breadcrumb-item>
</wa-breadcrumb>
```

## Attributes of `<wa-breadcrumb>`

- `label` (text): The label to use for the breadcrumb control.

## Attributes of `<wa-breadcrumb-item>`

- `href` (text): Optional URL to direct the user to when the breadcrumb item is activated.
- `target` (_blank | _parent | _self | _top): Tells the browser where to open the link.
- `rel` (text, standard noreferrer noopener): The rel attribute to use on the link.

Shown live, with JavaScript: https://cprima-resources.github.io/pages-template/#/breadcrumb
