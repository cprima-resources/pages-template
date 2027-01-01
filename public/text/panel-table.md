# Panel table

A view for VS Code with a filter, a dense table, and the details to its right.

Use: `<html data-layout="panel-table"> with <editor-records form="table" columns="...">; data as the contract records/1`

- Below 400 pixels the table becomes a list with two lines.
- At 77 pixels of height the filter and the rows are left.
- Nothing that must always be seen: the panel is often closed.

Files: https://assets.cprima.net/ui/0.1.0-alpha.1/editor-panel.js, https://assets.cprima.net/ui/0.1.0-alpha.1/editor-panel.css, https://assets.cprima.net/ui/0.1.0-alpha.1/editor-records.js, https://assets.cprima.net/ui/0.1.0-alpha.1/filter.js, https://assets.cprima.net/ui/0.1.0-alpha.1/contracts.js, https://assets.cprima.net/ui/0.1.0-alpha.1/view.js, https://assets.cprima.net/ui/0.1.0-alpha.1/util.js

A filter, a dense table, and to its right the details. For many entries with the same fields.

## In the editor

A click on the head of a column sorts. Make it narrow: the table becomes a list with two lines.

```html
<editor-frame title="Panel table" src="patterns/panel-table.html" place="panel"></editor-frame>
```

## What the size does

- Below 560 pixels the details stand below the table, or go when there is no height for them; Enter opens the entry.

- Below 400 pixels of width the columns go: the first field is the first line, the others follow in the second.

- At 77 pixels, the lowest a panel can be, the filter and the rows are left.

## When not to use it

- When the list of problems of the editor will do.

- For something that must always be seen: the panel is often closed.

- For things inside each other: Sidebar tree.

## Keys

| Key | What it does |
| --- | --- |
| ↑ ↓ | chooses the entry above or below |
| Home End Page ↑ Page ↓ | the first, the last, a screen further |
| Enter | opens the entry in the editor |
| Tab | goes to the actions of the chosen row, and on |
| Esc | from an action back to the row; in the filter, clears it |

## Use

The view and its data:

```html
<editor-records form="table" heading="Problems" columns="name severity rule path line"></editor-records>
<script type="module">
  const vscode = acquireVsCodeApi();
  const view = document.querySelector("editor-records");
  view.actions = { row: [{ id: "copy", label: "Copy the name", icon: "copy" }], more: [{ id: "report", label: "Write a report" }] };
  view.state = vscode.getState(); // a hidden view loses its content, and gets it back here
  view.addEventListener("editor-state", ({ detail }) => vscode.setState(detail.state));
  view.addEventListener("editor-open", ({ detail }) => vscode.postMessage(detail));
  view.data = entries; // contract records/1, contracts/records.schema.json
</script>
```

Shown live, with JavaScript: https://cprima-resources.github.io/pages-template/#/panel-table
