# Drawer

An area that slides in from the side. From the component library.

Use: `<wa-drawer label="...">...</wa-drawer>, then drawer.open = true`

- It needs a label and a way to close it.

Slides in from an edge, for filters, menus or further details.

## Places

```html
<wa-button data-drawer="open drawer-end">From the end</wa-button>
<wa-button data-drawer="open drawer-start">From the start</wa-button>
<wa-button data-drawer="open drawer-bottom">From below</wa-button>
<wa-drawer id="drawer-end" label="Details">Order 1042, chair with a new seat.<wa-button slot="footer" variant="brand" data-drawer="close">Close</wa-button></wa-drawer>
<wa-drawer id="drawer-start" label="Menu" placement="start" light-dismiss>A click beside it closes this one.</wa-drawer>
<wa-drawer id="drawer-bottom" label="Sharing" placement="bottom">It is as wide as the window.</wa-drawer>
```

## Filter

Wider than usual, with fields.

```html
<wa-button data-drawer="open drawer-filter" appearance="outlined"><wa-icon slot="start" name="filter"></wa-icon>Filter</wa-button>
<wa-drawer id="drawer-filter" label="Filter" style="--size: min(30rem, 90vw)">
  <wa-checkbox-group label="Wood"><wa-checkbox checked>Oak</wa-checkbox><wa-checkbox>Beech</wa-checkbox></wa-checkbox-group>
  <wa-button slot="footer" variant="brand" data-drawer="close">Show</wa-button>
</wa-drawer>
```

## Attributes of `<wa-drawer>`

- `open` (on / off, standard false): Indicates whether or not the drawer is open.
- `label` (text): The drawer's label as displayed in the header.
- `placement` (top | end | bottom | start, standard end): The direction from which the drawer will open.
- `without-header` (on / off, standard false): Disables the header.
- `light-dismiss` (on / off, standard false): When enabled, the drawer will be closed when the user clicks outside of it.

Shown live, with JavaScript: https://cprima-resources.github.io/pages-template/#/drawer
