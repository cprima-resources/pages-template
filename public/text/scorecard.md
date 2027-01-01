# Scorecard

A few numbers that stand for themselves.

Use: `<ui-scores src="data.json"></ui-scores> or element.data = { title, summary, scores }`

- Each number says what it counts.

Files: https://assets.cprima.net/ui/0.1.0-alpha.1/charts.js, https://assets.cprima.net/ui/0.1.0-alpha.1/newspaper.css. All of them are part of https://assets.cprima.net/ui/0.1.0-alpha.1/ui.js and ui.css.

A few numbers that stand for themselves. Each says what it counts.

## Four numbers

Zero is a result. What is missing is called missing.

```html
<ui-scores src="fixtures/articles/chart-scores.json" id="scores"></ui-scores>
```

## One number, a very large one

Long numbers break the line before they leave their place.

```html
<ui-scores id="scores-edge"></ui-scores>
<script type="module">
  import "ui";
  document.getElementById("scores-edge").data = {
    title: "Grains of salt", summary: "More than anybody wants to count.", source: "invented figure",
    scores: [{ value: 7500000000000000, label: "grains in one mine" }],
  };
</script>
```

Shown live, with JavaScript: https://cprima-resources.github.io/pages-template/#/scorecard
