# Sidebar tree

A view for VS Code with a filter, a tree, and the details of the chosen entry below it.

Use: `<html data-layout="sidebar-tree"> with <editor-records form="tree">; data as the contract records/1, with a field that names the entry above`

- It follows from the size of the view, never from its place.
- Rows choose; they are no buttons. At most three actions in a row.
- Keep the state: editor-state gives it, view.state takes it back.
- Not when the tree of the editor itself will do.

Files: https://assets.cprima.net/ui/0.1.0-alpha.1/editor-panel.js, https://assets.cprima.net/ui/0.1.0-alpha.1/editor-panel.css, https://assets.cprima.net/ui/0.1.0-alpha.1/editor-records.js, https://assets.cprima.net/ui/0.1.0-alpha.1/filter.js, https://assets.cprima.net/ui/0.1.0-alpha.1/contracts.js, https://assets.cprima.net/ui/0.1.0-alpha.1/view.js, https://assets.cprima.net/ui/0.1.0-alpha.1/util.js

A filter, a tree, and below it the details of what was chosen. For things that stand inside each other.

## In the editor

Choose a step, then another place or width: it stays chosen. The line between tree and details can be moved with the pointer and with the arrow keys.

```html
<editor-frame title="Sidebar tree" src="patterns/sidebar-tree.html" place="side"></editor-frame>
```

## What the size does

- The details stand below the tree. Where there is width but little height, as in the panel, they stand beside it.

- Below 400 pixels of width and 260 of height there is no room for details; Enter opens the entry.

- Lower than 170 pixels, the filter moves into the title row.

- Nothing is moved sideways. Long names end in dots, and the details have them whole.

## When not to use it

- When the tree of the editor itself will do: it is faster, and readers know it. This one is for a tree with a filter for fields, or with details.

- For a list without branches: Sidebar list.

- For a wizard with steps. Short questions belong into the input box of the editor.

## Keys

| Key | What it does |
| --- | --- |
| ↑ ↓ | chooses the entry above or below |
| → | opens an entry, then goes into it |
| ← | closes an entry, then goes to the one above it |
| Home End Page ↑ Page ↓ | the first, the last, a screen further |
| Enter | opens the entry in the editor |
| Tab | goes to the actions of the chosen row, and on |
| Esc | from an action back to the row; in the filter, clears it |

## Use

The view and its data:

```html
<editor-records form="tree" heading="Steps" note="kind"></editor-records>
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

Shown live, with JavaScript: https://cprima-resources.github.io/pages-template/#/sidebar-tree
