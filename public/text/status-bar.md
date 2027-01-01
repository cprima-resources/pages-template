# Status bar

A line of short facts about what is on screen.

Use: `<ui-status live></ui-status>, then status.set("records", "12 of 40 records")`

- Facts only, no actions.
- Use live on one status bar at most.

Files: https://assets.cprima.net/ui/0.1.0-alpha.1/status.js, https://assets.cprima.net/ui/0.1.0-alpha.1/patterns.css. All of them are part of https://assets.cprima.net/ui/0.1.0-alpha.1/ui.js and ui.css.

A line of short facts about what is on screen.

## Facts with names

```html
<ui-status id="status-example"></ui-status>
<script type="module">
  import "ui";
  const status = document.getElementById("status-example");
  status.set("records", "12 of 40 orders");
  status.set("state", "Saved");
</script>
```

## Change one

A fact is replaced by its name; an empty text removes it.

```html
<button type="button" class="ui-button" id="status-count">Count</button>
<ui-status id="status-changing" live></ui-status>
<script type="module">
  import "ui";
  let count = 0;
  const status = document.getElementById("status-changing");
  status.set("count", "Not counted yet");
  document.getElementById("status-count").addEventListener("click", () => status.set("count", `Counted to ${++count}`));
</script>
```

Shown live, with JavaScript: https://cprima-resources.github.io/pages-template/#/status-bar
