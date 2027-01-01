# Code explorer

Use it for: reading a program and what was found in it. Not for: a few lines of code; use ui-code.

Use: `<ui-code-explorer src="data.json">, data as the contract code/1 (contracts/code.schema.json)`

- Every finding says its severity as a word.

Files: https://assets.cprima.net/ui/0.1.0-alpha.1/views.js, https://assets.cprima.net/ui/0.1.0-alpha.1/view.js, https://assets.cprima.net/ui/0.1.0-alpha.1/contracts.js, https://assets.cprima.net/ui/0.1.0-alpha.1/views.css. All of them are part of https://assets.cprima.net/ui/0.1.0-alpha.1/ui.js and ui.css.

The text of a file, the parts it consists of, and what was found in it.

## Three files

Choose a part, and its lines are marked. Findings are named in words, not only by a line below the text.

```html
<ui-code-explorer id="explorer" src="fixtures/data/code.json"></ui-code-explorer>
```

Shown live, with JavaScript: https://cprima-resources.github.io/pages-template/#/code-explorer
