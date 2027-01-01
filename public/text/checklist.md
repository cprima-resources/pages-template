# Checklist

A card to work through: one asks and one answers, or read it, do it, tick it.

Use: `<ui-checklist src="data.json"></ui-checklist> or element.data = { title, summary, mode, items }`

- A card of the kind read-do says when it is to be used.
- Ticks are not kept.

Files: https://assets.cprima.net/ui/0.1.0-alpha.1/records.js, https://assets.cprima.net/ui/0.1.0-alpha.1/newspaper.css. All of them are part of https://assets.cprima.net/ui/0.1.0-alpha.1/ui.js and ui.css.

Two kinds of cards: one person asks and another answers, or one person reads, does and ticks.

## Ask and answer

For checks that two people make together.

```html
<ui-checklist src="fixtures/articles/chart-check-answer.json" id="check-answer"></ui-checklist>
```

## Read and do

For something that happens rarely. The card says when to use it; the ticks are not kept.

```html
<ui-checklist src="fixtures/articles/chart-check-do.json" id="check-do"></ui-checklist>
```

Shown live, with JavaScript: https://cprima-resources.github.io/pages-template/#/checklist
