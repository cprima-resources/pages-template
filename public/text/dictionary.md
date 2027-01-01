# Dictionary

Use it for: terms that people have to look up. Not for: running text that explains one thing.

Use: `<ui-dictionary src="data.json">, data as the contract dictionary/1 (contracts/dictionary.schema.json)`

- Every term has one definition.
- Related terms have to exist.

Files: https://assets.cprima.net/ui/0.1.0-alpha.1/views.js, https://assets.cprima.net/ui/0.1.0-alpha.1/view.js, https://assets.cprima.net/ui/0.1.0-alpha.1/contracts.js, https://assets.cprima.net/ui/0.1.0-alpha.1/views.css. All of them are part of https://assets.cprima.net/ui/0.1.0-alpha.1/ui.js and ui.css.

Terms by letter, with their meaning and with what belongs to them.

## Words of this demo

The search also finds other names of a term. “See also” leads to the term, even when a filter hides it.

```html
<ui-dictionary id="dictionary" src="fixtures/data/dictionary.json"></ui-dictionary>
```

## The same data as the slides

These terms and their sources are the data of the slides about CI/CD.

```html
<ui-dictionary id="dictionary-ci-cd" src="fixtures/data/ci-cd.json"></ui-dictionary>
```

Shown live, with JavaScript: https://cprima-resources.github.io/pages-template/#/dictionary
