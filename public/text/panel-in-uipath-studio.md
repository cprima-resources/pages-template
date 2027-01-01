# Panel in UiPath Studio

A narrow panel inside UiPath Studio, with the bar of the brand, a failed read, messages and a status line.

Use: `<html data-layout="studio-panel" data-scheme="light"> with <studio-panel heading="..." version="..." supports="..."> as the only thing in the body`

- White text on solarized-orange; solarized-base3 only for large bold text.
- Only a failed read has the strip; a partly read one is a result.
- Version and supported versions are never cut.
- One column; text breaks and is never cut, except in the bar and the status line, where a tooltip has the rest.
- Text has 13 pixels, nothing fewer than 12, and buttons at least 24.

Files: https://assets.cprima.net/ui/0.1.0-alpha.1/studio-panel.js, https://assets.cprima.net/ui/0.1.0-alpha.1/studio-panel.css, https://assets.cprima.net/ui/0.1.0-alpha.1/util.js

A narrow column as high as the window: bar, content, messages, status line. Only the middle scrolls.

## A list of findings

The findings are made up. “Read again” at the top right reads them anew, and the cross beside it stops that.

```html
<window-frame title="Panel with findings" src="patterns/studio-panel.html" width="420" height="640" choices='{"state": ["idle", "loading", "unknown", "empty", "failed", "partly", "messages"], "scheme": ["light", "dark", "contrast", "contrast-light"]}'></window-frame>
```

## A read that failed

Only a failed read has the strip below the bar. “Retry” is there when trying again can help.

```html
<window-frame title="Panel after a failed read" src="patterns/studio-panel.html" width="300" height="420" given='{"state": "failed"}' choices='{"scheme": ["light", "dark", "contrast", "contrast-light"]}'></window-frame>
```

## Messages

They stand between content and status line, take at most 30 % of the height, and go away one by one.

```html
<window-frame title="Panel with three messages" src="patterns/studio-panel.html" width="420" height="560" given='{"state": "messages"}' choices='{"scheme": ["light", "dark", "contrast", "contrast-light"]}'></window-frame>
```

## What the page sets

A panel and its state:

```html
<studio-panel heading="Findings" version="1.4.0" supports="2025.10, 2026.4">
  <div data-panel="content">...</div>
  <button type="button" data-panel="action" data-action="export">Export</button>
</studio-panel>
<script type="module">
  const panel = document.querySelector("studio-panel");
  panel.summary = "12 errors, 142 findings";
  panel.read = { state: "reading", what: "files", done: 14, all: 35, cancel: true };
  panel.messages = [{ id: "version", title: "Version 1.5 is there", text: "It reads large projects faster." }];
  panel.addEventListener("panel-action", ({ detail }) => console.log(detail.action)); // cancel, reload, retry, diagnostics, export
  panel.addEventListener("panel-dismiss", ({ detail }) => console.log(detail.id));
</script>
```

## States

- Reading: the status line says how far it is. Without a known total there is no percentage.

- Partly read: a result, not a failure. The status line says what is missing; there is no strip.

- Failed: the strip stays until a read works.

- Empty: one quiet sentence.

White on solarized-orange reaches 4.61 to 1. solarized-base3 reaches 4.27 to 1, which is enough for large bold text only, so the bar is white.

Shown live, with JavaScript: https://cprima-resources.github.io/pages-template/#/panel-in-uipath-studio
