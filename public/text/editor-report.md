# Editor report

A text about a whole project in an editor of VS Code, with links back to the code.

Use: `<html data-layout="editor-report"> with <editor-report icon="icon.svg">; data as the contract project/1`

- One sentence, the facts, what was found, then the details.
- Every place in the code is a link with file and line.
- The icon beside the title is the one place for the brand.

Files: https://assets.cprima.net/ui/0.1.0-alpha.1/editor-panel.js, https://assets.cprima.net/ui/0.1.0-alpha.1/editor-panel.css, https://assets.cprima.net/ui/0.1.0-alpha.1/editor-records.js, https://assets.cprima.net/ui/0.1.0-alpha.1/filter.js, https://assets.cprima.net/ui/0.1.0-alpha.1/contracts.js, https://assets.cprima.net/ui/0.1.0-alpha.1/view.js, https://assets.cprima.net/ui/0.1.0-alpha.1/util.js

A text with headings about a whole project: what it is, what was found, and what belongs to it. Every file leads back to the code.

## In the editor

It opens beside the code, as a file does. The icon of the extension stands beside the title, and nowhere else.

```html
<editor-frame title="Editor report" src="patterns/editor-report.html" place="editor"></editor-frame>
```

## What belongs into it

- First one sentence, then the facts, then what was found, and details last.

- Every place in the code is a link with file and line.

- Below 400 pixels of width, long paths break into lines; nothing is moved sideways.

## When not to use it

- For something that changes while it is read. A report is a picture of one moment; say of which.

- For a single message. The editor has notices for that.

## Use

The report and its data:

```html
<editor-report icon="icon.svg"></editor-report>
<script type="module">
  const vscode = acquireVsCodeApi();
  const report = document.querySelector("editor-report");
  report.wait("Reading the project…");
  report.addEventListener("editor-open", ({ detail }) => vscode.postMessage(detail)); // { path, line }
  report.data = project; // contract project/1, contracts/project.schema.json
</script>
```

Shown live, with JavaScript: https://cprima-resources.github.io/pages-template/#/editor-report
