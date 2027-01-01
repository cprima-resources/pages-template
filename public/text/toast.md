# Toast

A short message at the edge of the window that leaves by itself.

## Show a message

```html
<wa-button id="toast-success" variant="success">It worked</wa-button>
<wa-button id="toast-danger" variant="danger">It failed</wa-button>
<wa-toast id="my-toast" placement="bottom-end"></wa-toast>
<script type="module">
  const toast = document.getElementById("my-toast");
  document.getElementById("toast-success").addEventListener("click", () =>
    toast.create("The file was saved.", { variant: "success", icon: "circle-check" }));
  document.getElementById("toast-danger").addEventListener("click", () =>
    toast.create("The file was not saved.", { variant: "danger", icon: "circle-xmark", duration: 10000 }));
</script>
```

## Look of a message

Single messages, here put into the page so that they stay.

```html
<wa-toast-item variant="success" duration="0"><wa-icon slot="icon" name="circle-check"></wa-icon>The file was saved.</wa-toast-item>
<wa-toast-item variant="warning" duration="0"><wa-icon slot="icon" name="triangle-exclamation"></wa-icon><strong>Nearly full</strong><br>Delete files you do not need.</wa-toast-item>
```

## Attributes of `<wa-toast>`

- `placement` (top-start | top-center | top-end | bottom-start | bottom-center | bottom-end, standard top-end): The placement of the toast stack on the screen.

## Attributes of `<wa-toast-item>`

- `variant` (brand | success | warning | danger | neutral, standard neutral): The toast item's variant.
- `size` (xs | s | m | l | xl, standard m): The toast item's size.
- `duration` (number, standard 5000): The length of time in milliseconds before the toast item is automatically dismissed.

Shown live, with JavaScript: https://cprima-resources.github.io/pages-template/#/toast
