# Card

Keeps together what belongs to one thing.

## Picture, text and actions

```html
<wa-card style="max-width: 20rem">
  <img slot="media" src="images/hills.svg" width="800" height="450" alt="Green hills in the morning">
  <strong>A day in the hills</strong><br>
  Six hours on foot, with a rest at the lake.
  <wa-button slot="footer" variant="brand">Join</wa-button>
  <wa-rating slot="footer-actions" label="Rating" value="4" readonly></wa-rating>
</wa-card>
```

## Header

```html
<wa-card style="max-width: 20rem">
  <strong slot="header">Order 1042</strong>
  <wa-button slot="header-actions" appearance="plain"><wa-icon name="ellipsis" label="More"></wa-icon></wa-button>
  Chair, new seat. Ready on Friday.
</wa-card>
```

## Looks

```html
<wa-card appearance="outlined">Outlined</wa-card>
<wa-card appearance="filled">Filled</wa-card>
<wa-card appearance="filled-outlined">Filled, outlined</wa-card>
<wa-card appearance="accent">Accent</wa-card>
<wa-card appearance="plain">Plain</wa-card>
```

## Lying

```html
<wa-card orientation="horizontal">
  <img slot="media" src="images/sea.svg" width="800" height="450" alt="The sea in the evening" style="width: 9rem; height: 100%; object-fit: cover">
  <div><strong>At the sea</strong><br>The picture stands beside the text.</div>
</wa-card>
```

## Attributes of `<wa-card>`

- `appearance` (accent | filled | outlined | filled-outlined | plain, standard outlined): The card's visual appearance.
- `orientation` (horizontal | vertical, standard vertical): The card's orientation.

Shown live, with JavaScript: https://cprima-resources.github.io/pages-template/#/card
