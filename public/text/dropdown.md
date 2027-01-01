# Dropdown

A menu that opens from a button.

## Menu

```html
<wa-dropdown id="file-menu">
  <wa-button slot="trigger" with-caret>File</wa-button>
  <wa-dropdown-item value="open"><wa-icon slot="icon" name="folder-open"></wa-icon>Open<span slot="details">Ctrl+O</span></wa-dropdown-item>
  <wa-dropdown-item value="copy"><wa-icon slot="icon" name="copy"></wa-icon>Copy<span slot="details">Ctrl+C</span></wa-dropdown-item>
  <wa-divider></wa-divider>
  <wa-dropdown-item value="delete" variant="danger"><wa-icon slot="icon" name="trash"></wa-icon>Delete</wa-dropdown-item>
</wa-dropdown>
<output id="file-chosen">Nothing chosen yet</output>
<script type="module">
  document.getElementById("file-menu").addEventListener("wa-select", (event) => {
    document.getElementById("file-chosen").textContent = `Chosen: ${event.detail.item.value}`;
  });
</script>
```

## Entries to switch on and off

```html
<wa-dropdown>
  <wa-button slot="trigger" with-caret appearance="outlined">View</wa-button>
  <wa-dropdown-item type="checkbox" checked>Ruler</wa-dropdown-item>
  <wa-dropdown-item type="checkbox">Grid</wa-dropdown-item>
  <wa-dropdown-item type="checkbox" disabled>Guides</wa-dropdown-item>
</wa-dropdown>
```

## Menu inside a menu

```html
<wa-dropdown>
  <wa-button slot="trigger" with-caret appearance="filled">Export</wa-button>
  <wa-dropdown-item>As text</wa-dropdown-item>
  <wa-dropdown-item>As a picture
    <wa-dropdown-item slot="submenu" value="small">Small</wa-dropdown-item>
    <wa-dropdown-item slot="submenu" value="large">Large</wa-dropdown-item>
  </wa-dropdown-item>
</wa-dropdown>
```

## Attributes of `<wa-dropdown>`

- `open` (on / off, standard false): Opens or closes the dropdown.
- `size` (xs | s | m | l | xl, standard m): The dropdown's size.
- `placement` (top | top-start | top-end | bottom | bottom-start | bottom-end | right | right-start | right-end | left | left-start | left-end, standard bottom-start): The placement of the dropdown menu in reference to the trigger.
- `distance` (number, standard 0): The distance of the dropdown menu from its trigger.
- `skidding` (number, standard 0): The offset of the dropdown menu along its trigger.

## Attributes of `<wa-dropdown-item>`

- `variant` (danger | default, standard default): The type of menu item to render.
- `value` (text): An optional value for the menu item.
- `type` (normal | checkbox, standard normal): Set to checkbox to make the item a checkbox.
- `checked` (on / off, standard false): Set to true to check the dropdown item.
- `disabled` (on / off, standard false): Disables the dropdown item.
- `submenuOpen` (on / off, standard false): Whether the submenu is currently open.
- `href` (text): When set, selecting the item will navigate to this URL.
- `target` (_blank | _parent | _self | _top): Tells the browser where to open the link.
- `rel` (text): When using href, this attribute will map to the underlying link's rel attribute.
- `download` (text): Tells the browser to download the linked file as this filename.

Shown live, with JavaScript: https://cprima-resources.github.io/pages-template/#/dropdown
