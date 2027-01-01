# Dependency graph

Use it for: what needs what. Not for: more than 60 things; then it shows the table.

Use: `<ui-graph src="data.json">, data as the contract graph/1 (contracts/graph.schema.json)`

- A circle is said in words.

Files: https://assets.cprima.net/ui/0.1.0-alpha.1/views.js, https://assets.cprima.net/ui/0.1.0-alpha.1/view.js, https://assets.cprima.net/ui/0.1.0-alpha.1/contracts.js, https://assets.cprima.net/ui/0.1.0-alpha.1/views.css. All of them are part of https://assets.cprima.net/ui/0.1.0-alpha.1/ui.js and ui.css.

What needs what, from left to right. Names that are too long keep their end, because it tells more than the beginning.

## What one package needs

Made from the catalogue by graphOf(). Choose a part to see its lines.

```html
<ui-graph id="graph"></ui-graph>
<script type="module">
  import { graphOf } from "ui";
  const catalog = await (await fetch("fixtures/data/packages-nuget.json")).json();
  // the package with the most parts that can still be read
  const graphs = catalog.packages.map(({ id }) => graphOf(catalog, id)).filter(({ nodes }) => nodes.length <= 18);
  document.getElementById("graph").data = graphs.sort((a, b) => b.nodes.length - a.nodes.length)[0];
</script>
```

## A circle

Three things that need each other. It is said in words, and the line that closes the circle is dashed.

```html
<ui-graph id="graph-circle"></ui-graph>
<script type="module">
  import "ui";
  document.getElementById("graph-circle").data = {
    contract: "graph/1", title: "Who waits for whom", nodes: [{ id: "a", label: "Chair" }, { id: "b", label: "Table" }, { id: "c", label: "Room" }],
    edges: [{ from: "a", to: "b" }, { from: "b", to: "c" }, { from: "c", to: "a" }],
  };
</script>
```

Shown live, with JavaScript: https://cprima-resources.github.io/pages-template/#/dependency-graph
