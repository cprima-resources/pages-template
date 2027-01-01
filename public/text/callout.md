# Callout

A note inside the page that should not be missed.

## Meanings

```html
<wa-callout variant="brand"><wa-icon slot="icon" name="circle-info"></wa-icon><strong>Good to know</strong><br>The workshop is closed on Monday.</wa-callout>
<wa-callout variant="success"><wa-icon slot="icon" name="circle-check"></wa-icon>Your order has arrived.</wa-callout>
<wa-callout variant="warning"><wa-icon slot="icon" name="triangle-exclamation"></wa-icon>The varnish needs a day to dry.</wa-callout>
<wa-callout variant="danger"><wa-icon slot="icon" name="circle-xmark"></wa-icon>The payment did not go through.</wa-callout>
<wa-callout variant="neutral"><wa-icon slot="icon" name="comment"></wa-icon>A remark without weight.</wa-callout>
```

## Looks

```html
<wa-callout appearance="accent">Accent</wa-callout>
<wa-callout appearance="filled">Filled</wa-callout>
<wa-callout appearance="outlined">Outlined</wa-callout>
<wa-callout appearance="plain">Plain</wa-callout>
```

## Sizes

```html
<wa-callout size="s">Small</wa-callout>
<wa-callout size="l">Large</wa-callout>
```

## Attributes of `<wa-callout>`

- `variant` (brand | neutral | success | warning | danger, standard brand): The callout's theme variant.
- `appearance` (accent | filled | outlined | plain | filled-outlined): The callout's visual appearance.
- `size` (xs | s | m | l | xl, standard m): The callout's size.

Shown live, with JavaScript: https://cprima-resources.github.io/pages-template/#/callout
