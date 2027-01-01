# Process

Steps in their order, with ways back.

Use: `<ui-process src="data.json"></ui-process> or element.data = { title, summary, steps, arrows }`

- Every way back says its reason.

Files: https://assets.cprima.net/ui/0.1.0-alpha.1/charts.js, https://assets.cprima.net/ui/0.1.0-alpha.1/newspaper.css. All of them are part of https://assets.cprima.net/ui/0.1.0-alpha.1/ui.js and ui.css.

Steps in their order, and the way back. In a small place they stand below each other.

## How a text is published

The last step is filled. A way back runs beside the steps, with its reason.

```html
<ui-process src="fixtures/articles/chart-steps.json" id="process"></ui-process>
```

## Two ways back

Each way has its own line.

```html
<ui-process id="process-edge"></ui-process>
<script type="module">
  import "ui";
  document.getElementById("process-edge").data = {
    title: "How a chair is repaired", summary: "Glue that does not hold, and paint that runs, each lead back one or two steps.",
    steps: [{ id: "look", label: "Look" }, { id: "glue", label: "Glue" }, { id: "paint", label: "Paint" }, { id: "return", label: "Give back" }],
    arrows: [{ from: "paint", to: "look", label: "the glue does not hold" }, { from: "return", to: "paint", label: "the paint runs" }],
  };
</script>
```

Shown live, with JavaScript: https://cprima-resources.github.io/pages-template/#/process
