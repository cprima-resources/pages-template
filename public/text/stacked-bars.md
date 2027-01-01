# Stacked bars

How a whole changes, and its parts with it. Up to four parts.

Use: `<ui-bars src="data.json"></ui-bars> or element.data = { title, summary, series, rows }`

- Title, one sentence that says what is to be seen, and the data as a table.
- Parts differ by pattern, not only by colour.
- null is a missing value and is shown as missing; zero is zero.

Files: https://assets.cprima.net/ui/0.1.0-alpha.1/charts.js, https://assets.cprima.net/ui/0.1.0-alpha.1/newspaper.css. All of them are part of https://assets.cprima.net/ui/0.1.0-alpha.1/ui.js and ui.css.

How a whole changes, and its parts with it. Each part has a pattern of its own, so that the bars can be read without their colours.

## Visits per month

The arrow keys, pointing and touching say the values of a bar. In a small place the bars lie.

```html
<ui-bars src="fixtures/articles/chart-visits.json" id="bars"></ui-bars>
```

## Difficult data

A missing value is a question mark, and zero is zero. They are not the same.

```html
<ui-bars id="bars-edge"></ui-bars>
<script type="module">
  import "ui";
  document.getElementById("bars-edge").data = {
    title: "Seeds sown", summary: "One bed is empty, and one was not counted.", source: "invented figures",
    series: [{ id: "spring", label: "Spring" }, { id: "summer", label: "Summer" }, { id: "autumn", label: "Autumn" }, { id: "winter", label: "Winter" }],
    rows: [
      { label: "Bed 1", values: { spring: 1200, summer: 900, autumn: 400, winter: 250 } },
      { label: "Bed 2", values: { spring: 0, summer: 0, autumn: 0, winter: 0 } },
      { label: "Bed 3", values: { spring: 700, summer: null, autumn: 300, winter: 20 } },
      { label: "The long bed behind the old greenhouse", values: { spring: 2, summer: 1500, autumn: 1, winter: 0 } },
    ],
  };
</script>
```

## Wrong data

A chart that cannot be drawn says why.

```html
<ui-bars id="bars-wrong"></ui-bars>
<script type="module">
  import "ui";
  document.getElementById("bars-wrong").data = {
    title: "Visits", summary: "This cannot be drawn.", series: [{ id: "all", label: "All" }],
    rows: [{ label: "January", values: { all: "many" } }],
  };
</script>
```

Shown live, with JavaScript: https://cprima-resources.github.io/pages-template/#/stacked-bars
