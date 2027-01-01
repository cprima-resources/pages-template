# Button

Starts an action, or leads somewhere when it has an address.

## Meanings

```html
<wa-button variant="brand">Save</wa-button>
<wa-button variant="neutral">Close</wa-button>
<wa-button variant="success">Accept</wa-button>
<wa-button variant="warning">Pause</wa-button>
<wa-button variant="danger">Delete</wa-button>
```

## Weights

One strong button per screen; the others step back.

```html
<wa-button variant="brand" appearance="accent">Accent</wa-button>
<wa-button variant="brand" appearance="filled">Filled</wa-button>
<wa-button variant="brand" appearance="filled-outlined">Filled, outlined</wa-button>
<wa-button variant="brand" appearance="outlined">Outlined</wa-button>
<wa-button variant="brand" appearance="plain">Plain</wa-button>
```

## Sizes

```html
<wa-button size="xs">Extra small</wa-button>
<wa-button size="s">Small</wa-button>
<wa-button size="m">Medium</wa-button>
<wa-button size="l">Large</wa-button>
<wa-button size="xl">Extra large</wa-button>
```

## Icons, links and round ends

```html
<wa-button variant="brand"><wa-icon slot="start" name="plus"></wa-icon>Add</wa-button>
<wa-button href="#/button-group" appearance="outlined">Button group<wa-icon slot="end" name="arrow-right"></wa-icon></wa-button>
<wa-button variant="success" pill>Round ends</wa-button>
<wa-button appearance="outlined"><wa-icon name="gear" label="Settings"></wa-icon></wa-button>
```

## States

While it is loading it cannot be pressed a second time.

```html
<wa-button disabled>Not available</wa-button>
<wa-button variant="brand" id="slow-button">Send</wa-button>
<script type="module">
  const button = document.getElementById("slow-button");
  button.addEventListener("click", () => {
    button.loading = true;
    setTimeout(() => { button.loading = false; }, 2000);
  });
</script>
```

## Attributes of `<wa-button>`

- `variant` (neutral | brand | success | warning | danger, standard neutral): The button's theme variant.
- `appearance` (accent | filled | outlined | filled-outlined | plain, standard accent): The button's visual appearance.
- `size` (xs | s | m | l | xl, standard m): The button's size.
- `with-caret` (on / off, standard false): Draws the button with a caret.
- `disabled` (on / off, standard false): Disables the button.
- `loading` (on / off, standard false): Draws the button in a loading state.
- `pill` (on / off, standard false): Draws a pill-style button with rounded edges.
- `type` (button | submit | reset, standard button): The type of button.
- `value` (text): The value of the button, submitted as a pair with the button's name as part of the form data, but only when this button is the submitter.
- `href` (text): When set, the underlying button will be rendered as an <a> with this href instead of a <button>.
- `target` (_blank | _parent | _self | _top): Tells the browser where to open the link.
- `rel` (text): When using href, this attribute will map to the underlying link's rel attribute.
- `download` (text): Tells the browser to download the linked file as this filename.
- `formaction` (text): Used to override the form owner's action attribute.
- `formenctype` (application/x-www-form-urlencoded | multipart/form-data | text/plain): Used to override the form owner's enctype attribute.
- `formmethod` (post | get): Used to override the form owner's method attribute.
- `formnovalidate` (on / off): Used to override the form owner's novalidate attribute.
- `formtarget` (_self | _blank | _parent | _top): Used to override the form owner's target attribute.

Shown live, with JavaScript: https://cprima-resources.github.io/pages-template/#/button
