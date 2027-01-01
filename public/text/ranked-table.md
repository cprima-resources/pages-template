# Ranked table

Rows sorted by one column, the largest first.

Use: `<ui-rank src="data.json"></ui-rank> or element.data = { title, summary, by, columns, rows }`

- Equal values share their place; a missing value has none.

Files: https://assets.cprima.net/ui/0.1.0-alpha.1/charts.js, https://assets.cprima.net/ui/0.1.0-alpha.1/newspaper.css. All of them are part of https://assets.cprima.net/ui/0.1.0-alpha.1/ui.js and ui.css.

The largest first. It is a table, and stays one: it can be read, copied and heard.

## Tools lent out

Equal values share their place. A missing value has no place and stands last.

```html
<ui-rank src="fixtures/articles/chart-tools.json" id="rank"></ui-rank>
```

## One row

The smallest list.

```html
<ui-rank id="rank-edge"></ui-rank>
<script type="module">
  import "ui";
  document.getElementById("rank-edge").data = {
    title: "Boats", summary: "There is only one.", by: "trips", columns: [{ id: "trips", label: "Trips" }],
    rows: [{ label: "The blue one", values: { trips: 0 } }],
  };
</script>
```

Shown live, with JavaScript: https://cprima-resources.github.io/pages-template/#/ranked-table
