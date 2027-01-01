# View in VS Code

One program as rows, tree and source, inside VS Code.

Use: `<html data-layout="editor-panel"> with <editor-view>; data as the contract program/1`

- Native before branded: no brand bar, no colour and no typeface of its own, only variables of the editor.
- Rows and lines at the left instead of nested boxes; nothing stands side by side, and no arrows join the steps.
- Selection, filter and folding stay when the view changes.
- Content is never cut; it scrolls.
- A state is a word, and never a colour alone.

Files: https://assets.cprima.net/ui/0.1.0-alpha.1/editor-panel.js, https://assets.cprima.net/ui/0.1.0-alpha.1/editor-panel.css, https://assets.cprima.net/ui/0.1.0-alpha.1/editor-records.js, https://assets.cprima.net/ui/0.1.0-alpha.1/filter.js, https://assets.cprima.net/ui/0.1.0-alpha.1/contracts.js, https://assets.cprima.net/ui/0.1.0-alpha.1/view.js, https://assets.cprima.net/ui/0.1.0-alpha.1/util.js

One program, read in three ways. It looks like a part of the editor, because every colour and typeface comes from the editor.

## Rows, tree, source

Choose a step, then another view: the step stays chosen, and the filter stays as it is. The program is made up.

```html
<window-frame title="A program in the viewer" src="patterns/editor-panel.html" width="700" height="640" choices='{"host": ["light", "dark", "contrast"], "state": ["ready", "loading", "empty", "failed", "broken"]}'></window-frame>
```

## With a filter

What was found is whole. What leads to it is a quiet line, and everything else is gone.

```html
<window-frame title="The viewer with a filter" src="patterns/editor-panel.html" width="420" height="420" given='{"filter": "oak board"}' choices='{"view": ["rows", "tree", "source"], "host": ["light", "dark", "contrast"]}'></window-frame>
```

The report about a whole project is a layout of its own: Editor report.

## Use

A view and its program:

```html
<editor-view></editor-view>
<script type="module">
  const view = document.querySelector("editor-view");
  view.wait("Reading the file…");
  view.data = program; // contract program/1, contracts/program.schema.json
  view.addEventListener("editor-select", ({ detail }) => console.log(detail.id, detail.from, detail.to));
  view.addEventListener("editor-open", ({ detail }) => console.log(detail.path));
</script>
```

## Keys

| Key | What it does |
| --- | --- |
| ↑ ↓ | the step above or below |
| → | opens a step, then goes into it |
| ← | closes a step, then goes to the one above |
| Home End | the first and the last step |
| Enter | opens the file that a step calls |

## Rules

- A step is a row, never a box in a box. What belongs to it stands below it, behind a line.

- A colour is chosen for what it means. Purple is the edge of another file, and a state is always a word, too.

- Content is never cut off. Only the folder in the band at the top may end in dots; its tooltip has the rest.

- What is chosen is always visible: the steps above it open by themselves.

Shown live, with JavaScript: https://cprima-resources.github.io/pages-template/#/view-in-vs-code
