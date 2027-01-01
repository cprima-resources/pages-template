# Tree

Things inside other things, to open and to choose.

## Folders

```html
<wa-tree>
  <wa-tree-item expanded>Workshop
    <wa-tree-item expanded>Orders
      <wa-tree-item selected>Chair</wa-tree-item>
      <wa-tree-item>Table</wa-tree-item>
    </wa-tree-item>
    <wa-tree-item>Bills
      <wa-tree-item>2026</wa-tree-item>
      <wa-tree-item>2027</wa-tree-item>
    </wa-tree-item>
  </wa-tree-item>
</wa-tree>
```

## Choose several

```html
<wa-tree selection="multiple">
  <wa-tree-item expanded>Wood
    <wa-tree-item selected>Oak</wa-tree-item>
    <wa-tree-item>Beech</wa-tree-item>
  </wa-tree-item>
  <wa-tree-item disabled>Metal</wa-tree-item>
</wa-tree>
```

## Icons and lines

```html
<wa-tree style="--indent-guide-width: 1px; --indent-guide-color: var(--theme-border)">
  <wa-tree-item expanded><wa-icon name="folder-open"></wa-icon>&nbsp;Pictures
    <wa-tree-item><wa-icon name="image"></wa-icon>&nbsp;Hills</wa-tree-item>
    <wa-tree-item><wa-icon name="image"></wa-icon>&nbsp;Sea</wa-tree-item>
  </wa-tree-item>
</wa-tree>
```

## Attributes of `<wa-tree>`

- `selection` (single | multiple | leaf | leaf-multiple, standard single): The selection behavior of the tree.

## Attributes of `<wa-tree-item>`

- `expanded` (on / off, standard false): Expands the tree item.
- `selected` (on / off, standard false): Draws the tree item in a selected state.
- `disabled` (on / off, standard false): Disables the tree item.
- `lazy` (on / off, standard false): Enables lazy loading behavior.

Shown live, with JavaScript: https://cprima-resources.github.io/pages-template/#/tree
