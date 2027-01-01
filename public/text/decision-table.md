# Decision table

Use it for: rules that were written in another program and saved as a DMN file. Not for: working out a result.

Use: `<ui-decision src="decision.dmn">, with choose for a file of the visitor, or decision="id" for a single table`

- The way a rule is chosen is said in words, above the table.
- Conditions and expressions are shown as the file has them; nothing is calculated.
- A wide table scrolls by itself, not the page.

Files: https://assets.cprima.net/ui/0.1.0-alpha.1/decision.js, https://assets.cprima.net/ui/0.1.0-alpha.1/process-diagram.js, https://assets.cprima.net/ui/0.1.0-alpha.1/diagram.js, https://assets.cprima.net/ui/0.1.0-alpha.1/charts.js, https://assets.cprima.net/ui/0.1.0-alpha.1/diagram.css. All of them are part of https://assets.cprima.net/ui/0.1.0-alpha.1/ui.js and ui.css.

Shows rules that were written in another program and saved as a file of the kind DMN. The tables are real tables, and the way a rule is chosen is said in words. Nothing is worked out here.

## One decision

Each line of the table is a rule: when the conditions fit, then the result counts.

```html
<ui-decision id="deposit" src="fixtures/diagrams/deposit-small.dmn"></ui-decision>
```

## Several decisions that need each other

Choose a decision in the picture to go to its rules.

```html
<ui-decision id="price" src="fixtures/diagrams/price-everything.dmn"></ui-decision>
```

## A file of yours

The file is read in this browser and sent nowhere. At most 5 MB.

```html
<ui-decision id="own" choose></ui-decision>
```

## On a slide

A slide shows one table of a file.

### How much is the deposit?

Shown live, with JavaScript: https://cprima-resources.github.io/pages-template/#/decision-table
