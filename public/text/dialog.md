# Dialog

Asks for something before the page goes on.

## Question

Buttons can open and close it without a script.

```html
<wa-button variant="danger" data-dialog="open delete-dialog">Delete the draft</wa-button>
<wa-dialog id="delete-dialog" label="Delete the draft?">
  It cannot be brought back.
  <wa-button slot="footer" appearance="outlined" data-dialog="close">Keep</wa-button>
  <wa-button slot="footer" variant="danger" data-dialog="close">Delete</wa-button>
</wa-dialog>
```

## Width, and closing by a click beside it

```html
<wa-button data-dialog="open wide-dialog">Show the picture</wa-button>
<wa-dialog id="wide-dialog" label="Hills" light-dismiss style="--width: 50rem">
  <img class="picture" src="images/hills.svg" width="800" height="450" alt="Green hills in the morning">
</wa-dialog>
```

## Form

The first field has the focus at once.

```html
<wa-button id="name-open">Change the name</wa-button>
<output id="name-shown">Workshop</output>
<wa-dialog id="name-dialog" label="Change the name">
  <form id="name-form"><wa-input name="name" label="New name" value="Workshop" autofocus required></wa-input></form>
  <wa-button slot="footer" type="submit" form="name-form" variant="brand">Save</wa-button>
</wa-dialog>
<script type="module">
  const dialog = document.getElementById("name-dialog");
  document.getElementById("name-open").addEventListener("click", () => { dialog.open = true; });
  document.getElementById("name-form").addEventListener("submit", (event) => {
    event.preventDefault();
    document.getElementById("name-shown").textContent = new FormData(event.target).get("name");
    dialog.open = false;
  });
</script>
```

## Attributes of `<wa-dialog>`

- `open` (on / off, standard false): Indicates whether or not the dialog is open.
- `label` (text): The dialog's label as displayed in the header.
- `without-header` (on / off, standard false): Disables the header.
- `light-dismiss` (on / off, standard false): When enabled, the dialog will be closed when the user clicks outside of it.

Shown live, with JavaScript: https://cprima-resources.github.io/pages-template/#/dialog
