# Market report

Many values with their course, and one of them large.

Use: `<ui-market src="data.json"></ui-market> or element.data = { title, summary, unit, times, rows, large }`

- A missing value is a gap and never zero.
- More and less have a sign and an arrow, not a colour.

Files: https://assets.cprima.net/ui/0.1.0-alpha.1/artifacts.js, https://assets.cprima.net/ui/0.1.0-alpha.1/newspaper.css. All of them are part of https://assets.cprima.net/ui/0.1.0-alpha.1/ui.js and ui.css.

Many values that change, each with its course, and one of them large.

## Five packages in one week

A missing value leaves a gap in the line, and is no zero.

```html
<ui-market src="fixtures/data/market.json"></ui-market>
```

## Rules

- Each small line has a scale of its own: it shows the course, not the size. The numbers show the size.

- More and less are said with a sign and an arrow, and not with a colour: more is not always better.

- The large chart names its lowest and its highest value.

Shown live, with JavaScript: https://cprima-resources.github.io/pages-template/#/market-report
