# Badge

A small mark for a state or a number.

## Meanings

```html
<wa-badge variant="brand">New</wa-badge>
<wa-badge variant="neutral">Draft</wa-badge>
<wa-badge variant="success">Done</wa-badge>
<wa-badge variant="warning">Late</wa-badge>
<wa-badge variant="danger">Failed</wa-badge>
```

## Looks

```html
<wa-badge appearance="accent">Accent</wa-badge>
<wa-badge appearance="filled">Filled</wa-badge>
<wa-badge appearance="filled-outlined">Filled, outlined</wa-badge>
<wa-badge appearance="outlined">Outlined</wa-badge>
<wa-badge pill>Round</wa-badge>
```

## Attention and place

Movement only for what really cannot wait.

```html
<wa-badge variant="danger" pill attention="pulse">3</wa-badge>
<wa-badge variant="warning" pill attention="bounce">!</wa-badge>
<wa-button appearance="outlined">Messages <wa-badge slot="end" variant="danger" pill>12</wa-badge></wa-button>
<wa-badge variant="success"><wa-icon slot="start" name="check"></wa-icon>Checked</wa-badge>
```

## Attributes of `<wa-badge>`

- `variant` (brand | neutral | success | warning | danger, standard brand): The badge's theme variant.
- `appearance` (accent | filled | outlined | filled-outlined, standard accent): The badge's visual appearance.
- `pill` (on / off, standard false): Draws a pill-style badge with rounded edges.
- `attention` (none | pulse | bounce, standard none): Adds an animation to draw attention to the badge.

Shown live, with JavaScript: https://cprima-resources.github.io/pages-template/#/badge
