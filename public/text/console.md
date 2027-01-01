# Console

Collects messages with time and kind.

Use: `<ui-console label="Messages"></ui-console>, then console.write("error", "..."); kinds: output, info, warning, error`

- The kind is a word as well as a colour.
- It keeps the last 500 entries.

Files: https://assets.cprima.net/ui/0.1.0-alpha.1/console.js, https://assets.cprima.net/ui/0.1.0-alpha.1/patterns.css. All of them are part of https://assets.cprima.net/ui/0.1.0-alpha.1/ui.js and ui.css.

Collects messages with time and kind. They can be filtered and emptied.

## Four kinds

```html
<div style="height: 12rem; border: 1px solid var(--theme-border)"><ui-console id="console-example"></ui-console></div>
<script type="module">
  import "ui";
  const log = document.getElementById("console-example");
  log.write("output", "3 files read");
  log.write("info", "The newest is from today");
  log.write("warning", "One file is empty");
  log.write("error", "One file could not be read");
</script>
```

## Write while it runs

```html
<button type="button" class="ui-button" id="console-step">Next step</button>
<div style="height: 10rem; border: 1px solid var(--theme-border)"><ui-console id="console-steps" label="Steps"></ui-console></div>
<script type="module">
  import "ui";
  let step = 0;
  document.getElementById("console-step").addEventListener("click", () =>
    document.getElementById("console-steps").write("output", `Step ${++step} is done`));
</script>
```

Shown live, with JavaScript: https://cprima-resources.github.io/pages-template/#/console
