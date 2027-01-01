# Topology map

Zones, what stands in them, and what is connected with what.

Use: `<ui-topology src="data.json"></ui-topology> or element.data = { title, summary, zones, links }`

- Every link says what goes there.
- The state is a kind of line and a word, never only a colour.

Files: https://assets.cprima.net/ui/0.1.0-alpha.1/artifacts.js, https://assets.cprima.net/ui/0.1.0-alpha.1/newspaper.css. All of them are part of https://assets.cprima.net/ui/0.1.0-alpha.1/ui.js and ui.css.

What stands where, and what is connected with what.

## Three zones

The kind of line says the state, and the table below says it in words.

```html
<ui-topology src="fixtures/data/topology.json"></ui-topology>
```

## Wrong data

A link to something that is in no zone.

```html
<ui-topology id="topology-wrong"></ui-topology>
<script type="module">
  import "ui";
  document.getElementById("topology-wrong").data = {"title": "A map", "summary": "One link leads nowhere.", "zones": [{"id": "a", "label": "Here", "nodes": [{"id": "x", "label": "Box"}]}], "links": [{"from": "x", "to": "y", "label": "letters"}]};
</script>
```

## Rules

- A zone is a place or a responsibility, never decoration.

- Every link says what goes there. “Connected” is not enough.

- For what needs what, use the dependency graph.

Shown live, with JavaScript: https://cprima-resources.github.io/pages-template/#/topology-map
