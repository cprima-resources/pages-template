# Sidebar list

A view for VS Code with a filter, the number of entries, and two lines for each.

Use: `<html data-layout="sidebar-list"> with <editor-records form="list">; data as the contract records/1`

- The first line is the name, the second says where.
- Not for problems in files when the list of the editor will do.

Files: https://assets.cprima.net/ui/0.1.0-alpha.1/editor-panel.js, https://assets.cprima.net/ui/0.1.0-alpha.1/editor-panel.css, https://assets.cprima.net/ui/0.1.0-alpha.1/editor-records.js, https://assets.cprima.net/ui/0.1.0-alpha.1/filter.js, https://assets.cprima.net/ui/0.1.0-alpha.1/contracts.js, https://assets.cprima.net/ui/0.1.0-alpha.1/view.js, https://assets.cprima.net/ui/0.1.0-alpha.1/util.js

A filter, the number of entries, and two lines for each. For entries that are all of one kind.

## In the editor

Type severity == error, or just a word. The first line is the name, the second says where.

```html
<editor-frame title="Sidebar list" src="patterns/sidebar-list.html" place="side"></editor-frame>
```

## What the size does

- It looks the same in every width; there is only more room for the second line.

- Lower than 170 pixels, the filter moves into the title row.

## When not to use it

- For problems in files: the editor has its own list for them, and it marks the lines, too.

- When entries have to be compared by their fields: Panel table.

- For settings or a log. The editor has places for both.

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
<editor-records form="list" heading="Problems" note="path"></editor-records>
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

Shown live, with JavaScript: https://cprima-resources.github.io/pages-template/#/sidebar-list
