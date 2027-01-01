# Search

Filters a navigation tree while typing. Enter opens the first entry left.

Use: `<ui-search for="id-of-the-tree" label="Find an element"></ui-search>; event ui-search with { query }`

- Every word must occur, in any order.
- Say how many entries are left.

Files: https://assets.cprima.net/ui/0.1.0-alpha.1/search.js, https://assets.cprima.net/ui/0.1.0-alpha.1/patterns.css. All of them are part of https://assets.cprima.net/ui/0.1.0-alpha.1/ui.js and ui.css.

Filters a navigation tree while typing. Enter opens the first entry that is left.

## Search in a tree

Try “oak”. Every word must occur, in any order.

```html
<div style="max-width: 18rem">
  <ui-search for="search-tree" label="Find wood"></ui-search>
  <ui-tree id="search-tree"></ui-tree>
</div>
<script type="module">
  import "ui";
  document.getElementById("search-tree").items = [
    { title: "Hard", items: [{ title: "Oak", href: "#/search" }, { title: "Ash", href: "#/search" }] },
    { title: "Soft", items: [{ title: "Spruce", href: "#/search" }, { title: "Pine", href: "#/search" }] },
  ];
</script>
```

## A search of its own

Without a tree it only tells what was typed; the page does the rest.

```html
<div style="max-width: 18rem"><ui-search id="search-own" label="Find a word"></ui-search></div>
<script type="module">
  import "ui";
  const search = document.getElementById("search-own");
  const words = ["chair", "table", "shelf", "frame"];
  search.addEventListener("ui-search", ({ detail }) => {
    const found = words.filter((word) => word.includes(detail.query.toLowerCase()));
    search.say(found.length ? `Fits: ${found.join(", ")}` : "No word fits");
  });
</script>
```

Shown live, with JavaScript: https://cprima-resources.github.io/pages-template/#/search
