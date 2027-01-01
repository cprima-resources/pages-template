# Diagram

Use it for: parts that work together. Not for: steps in an order.

Use: `<ui-diagram src="data.json"> with parts on a grid (col, row) and links`

- Connections run in a row or a column, and never through another part.

Files: https://assets.cprima.net/ui/0.1.0-alpha.1/press.js, https://assets.cprima.net/ui/0.1.0-alpha.1/press.css. All of them are part of https://assets.cprima.net/ui/0.1.0-alpha.1/ui.js and ui.css.

Parts and how they are connected. For steps in an order use the process; this is for things that work at the same time.

## How a loan is kept

Each part says what it is connected with. In a small place the picture can be moved sideways.

```html
<ui-diagram src="fixtures/articles/diagram.json" id="diagram"></ui-diagram>
```

## A connection that cannot be drawn clearly

Lines never run through a third part; such data is refused.

```html
<ui-diagram id="diagram-wrong"></ui-diagram>
<script type="module">
  import "ui";
  document.getElementById("diagram-wrong").data = {
    title: "Three in a row", summary: "The first and the third cannot be connected directly.",
    parts: [{ id: "a", label: "First", col: 0, row: 0 }, { id: "b", label: "Second", col: 1, row: 0 }, { id: "c", label: "Third", col: 2, row: 0 }], links: [{ from: "a", to: "c" }],
  };
</script>
```

Shown live, with JavaScript: https://cprima-resources.github.io/pages-template/#/diagram
