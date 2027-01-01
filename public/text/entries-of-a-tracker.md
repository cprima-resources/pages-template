# Entries of a tracker

Use it for: entries with a state, by day or by state. Not for: a story with three events; use the timeline.

Use: `<ui-tracker src="data.json">, data as the contract timeline/1 (contracts/timeline.schema.json)`

- Timeline and board show the same entries.

Files: https://assets.cprima.net/ui/0.1.0-alpha.1/views.js, https://assets.cprima.net/ui/0.1.0-alpha.1/view.js, https://assets.cprima.net/ui/0.1.0-alpha.1/filter.js, https://assets.cprima.net/ui/0.1.0-alpha.1/contracts.js, https://assets.cprima.net/ui/0.1.0-alpha.1/views.css, https://assets.cprima.net/ui/0.1.0-alpha.1/filter.css. All of them are part of https://assets.cprima.net/ui/0.1.0-alpha.1/ui.js and ui.css.

Issues and pull requests with a filter expression, as a timeline or as a board.

## A hundred and eighty entries

Thirty at a time; the board shows fifteen of each state.

```html
<ui-tracker id="tracker" src="fixtures/data/issues.json" param="entries"></ui-tracker>
```

Shown live, with JavaScript: https://cprima-resources.github.io/pages-template/#/entries-of-a-tracker
