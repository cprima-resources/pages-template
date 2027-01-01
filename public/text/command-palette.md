# Command palette

Finds a page or a command by typing. Ctrl+K opens it.

Use: `<ui-palette></ui-palette>, then palette.commands = [{ title, group, href }, { title, run }]; a button with data-ui-palette opens it`

- One per page.
- Everything in it can also be reached without it.

Files: https://assets.cprima.net/ui/0.1.0-alpha.1/palette.js, https://assets.cprima.net/ui/0.1.0-alpha.1/patterns.css. All of them are part of https://assets.cprima.net/ui/0.1.0-alpha.1/ui.js and ui.css.

Finds a page or a command by typing. Ctrl+K opens it, on this website too.

## Open it

Every button with data-ui-palette opens the palette of the page.

```html
<button type="button" class="ui-button" data-ui-palette><i class="fa-solid fa-magnifying-glass" aria-hidden="true"></i> Search</button>
```

## Pages and commands

An entry leads to an address or runs something. This one sets the commands of a palette that is not shown.

```html
<p id="palette-said">Two entries are ready.</p>
<script type="module">
  import "ui";
  const palette = document.createElement("ui-palette");
  palette.commands = [
    { title: "Orders", group: "Page", href: "#/command-palette" },
    { title: "Print", group: "Command", run: () => print() },
  ];
  document.getElementById("palette-said").textContent = `${palette.commands.length} entries: ${palette.commands.map((entry) => entry.title).join(", ")}`;
</script>
```

Shown live, with JavaScript: https://cprima-resources.github.io/pages-template/#/command-palette
