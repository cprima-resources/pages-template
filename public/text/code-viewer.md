# Code viewer

Code in colours, with a button that copies it.

Use: `<ui-code label="..."><script type="text/plain">...</script></ui-code>, or the property code`

- Long lines wrap; nothing is hidden at the side.
- Give it a label that says what the code is.

Files: https://assets.cprima.net/ui/0.1.0-alpha.1/code.js, https://assets.cprima.net/ui/0.1.0-alpha.1/patterns.css. All of them are part of https://assets.cprima.net/ui/0.1.0-alpha.1/ui.js and ui.css.

Code in colours, with a button that copies it. All code on this website is shown with it.

## Code written in the page

Inside a script of the type text/plain nothing has to be escaped.

```html
<ui-code label="A button"><script type="text/plain">
  <!-- The main action -->
  <wa-button variant="brand">Save</wa-button>
</script></ui-code>
```

## Code from a script

```html
<ui-code id="code-set" label="A colour name"></ui-code>
<script type="module">
  import "ui";
  document.getElementById("code-set").code = "/* The name, not the value */\ncolor: var(--theme-text);";
</script>
```

Shown live, with JavaScript: https://cprima-resources.github.io/pages-template/#/code-viewer
