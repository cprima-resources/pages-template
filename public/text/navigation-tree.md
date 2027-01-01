# Navigation tree

Links in groups that fold, over any number of levels.

Use: `<ui-tree></ui-tree>, then tree.items = [{ title, items: [{ title, href, words, count }] }] and tree.current = href`

- Set the current entry; its groups open by themselves.
- Put it into a nav element with a label.

Files: https://assets.cprima.net/ui/0.1.0-alpha.1/tree.js, https://assets.cprima.net/ui/0.1.0-alpha.1/patterns.css. All of them are part of https://assets.cprima.net/ui/0.1.0-alpha.1/ui.js and ui.css.

Links in groups that fold, over any number of levels. The sidebar of this website is one.

## Groups and numbers

The current entry is marked, and the groups around it are open.

```html
<ui-tree id="tree-example" style="max-width: 18rem"></ui-tree>
<script type="module">
  import "ui";
  const tree = document.getElementById("tree-example");
  tree.items = [
    { title: "All orders", href: "#/navigation-tree", count: 12 },
    { title: "By state", items: [
      { title: "Open", href: "#/navigation-tree/open", count: 7 },
      { title: "Done", href: "#/navigation-tree/done", count: 5 },
    ] },
  ];
  tree.current = "#/navigation-tree/open";
</script>
```

## Folded at the start

A group with the setting closed.

```html
<ui-tree id="tree-closed" style="max-width: 18rem"></ui-tree>
<script type="module">
  import "ui";
  document.getElementById("tree-closed").items = [
    { title: "Archive", closed: true, items: [
      { title: "2026", items: [{ title: "December", href: "#/navigation-tree" }] },
    ] },
    { title: "Settings", href: "#/navigation-tree" },
  ];
</script>
```

Shown live, with JavaScript: https://cprima-resources.github.io/pages-template/#/navigation-tree
