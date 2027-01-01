# Notifications

A short message in the corner.

Use: `import { notify } from ".../notify.js"; notify("The file was saved.", { kind: "success" })`

- Errors stay until they are closed.
- Nothing that exists only there: it disappears.

Files: https://assets.cprima.net/ui/0.1.0-alpha.1/notify.js. All of them are part of https://assets.cprima.net/ui/0.1.0-alpha.1/ui.js and ui.css.

A short message in the corner. Errors stay until they are closed.

## Kinds

```html
<button type="button" class="ui-button" data-kind="info">Note</button>
<button type="button" class="ui-button" data-kind="success">It worked</button>
<button type="button" class="ui-button" data-kind="warning">Take care</button>
<button type="button" class="ui-button" data-kind="error">It failed</button>
<script type="module">
  import { notify } from "ui";
  const texts = { info: "A new version is ready.", success: "The order was saved.", warning: "The disk is nearly full.", error: "The order was not saved." };
  for (const button of document.querySelectorAll("[data-kind]")) {
    button.addEventListener("click", () => notify(texts[button.dataset.kind], { kind: button.dataset.kind }));
  }
</script>
```

## A time of its own

In milliseconds; 0 keeps the message until it is closed.

```html
<button type="button" class="ui-button" id="notify-long">Ten seconds</button>
<script type="module">
  import { notify } from "ui";
  document.getElementById("notify-long").addEventListener("click", () => notify("This stays for ten seconds.", { duration: 10000 }));
</script>
```

Shown live, with JavaScript: https://cprima-resources.github.io/pages-template/#/notifications
