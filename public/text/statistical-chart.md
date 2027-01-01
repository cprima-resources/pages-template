# Statistical chart

Use it for: change, comparison, or how two things belong together. Not for: fewer than three values.

Use: `<ui-plot src="data.json"> with kind line, bar or scatter, x, y and series`

- The axis of values begins at zero.
- A missing value is null and becomes a gap.
- At most three series.

Files: https://assets.cprima.net/ui/0.1.0-alpha.1/press.js, https://assets.cprima.net/ui/0.1.0-alpha.1/press.css. All of them are part of https://assets.cprima.net/ui/0.1.0-alpha.1/ui.js and ui.css.

Lines for what changes, bars for what is compared, points for how two things belong together. Each has labels, axes and a source.

## Lines

A missing year is a gap, not a zero. The lines differ by dashes and signs, not only by colour.

```html
<ui-plot src="fixtures/articles/plot-line.json" id="plot-line"></ui-plot>
```

## Bars

The axis begins at zero.

```html
<ui-plot src="fixtures/articles/plot-bar.json" id="plot-bar"></ui-plot>
```

## Points

Every point has a name.

```html
<ui-plot src="fixtures/articles/plot-scatter.json" id="plot-scatter"></ui-plot>
```

## Long names

Names that do not fit get numbers, and a list below says them.

```html
<ui-plot id="plot-long"></ui-plot>
<script type="module">
  import "ui";
  document.getElementById("plot-long").data = {
    kind: "bar", title: "Where things are found", summary: "Nearly everything is under something else.", source: "invented figures", x: { label: "Place" }, y: { label: "Things" },
    series: [{ label: "Things", points: [{ x: "Under the workbench by the door", y: 41 }, { x: "On the shelf where it belongs", y: 3 }, { x: "In the box that nobody opens", y: 27 }, { x: "Not found at all until today", y: null }] }],
  };
</script>
```

Shown live, with JavaScript: https://cprima-resources.github.io/pages-template/#/statistical-chart
