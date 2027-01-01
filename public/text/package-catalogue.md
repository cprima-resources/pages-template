# Package catalogue

Use it for: many things with versions, licences and tags. Not for: fewer than ten things.

Use: `<ui-catalog src="data.json">, data as the contract catalog/1 (contracts/catalog.schema.json)`

- The view does not know the source; an adapter of adapters.js makes the data.
- What is not known is called so, and never zero.

Files: https://assets.cprima.net/ui/0.1.0-alpha.1/views.js, https://assets.cprima.net/ui/0.1.0-alpha.1/view.js, https://assets.cprima.net/ui/0.1.0-alpha.1/filter.js, https://assets.cprima.net/ui/0.1.0-alpha.1/contracts.js, https://assets.cprima.net/ui/0.1.0-alpha.1/views.css, https://assets.cprima.net/ui/0.1.0-alpha.1/filter.css. All of them are part of https://assets.cprima.net/ui/0.1.0-alpha.1/ui.js and ui.css.

Packages with a filter expression and an order; each one with its versions, what it needs, and what needs it.

## A hundred and ten packages

The fourth one has a very long name, another one has no description, no licence and no tags.

```html
<ui-catalog id="catalog" src="fixtures/data/packages-pypi.json" param="packages"></ui-catalog>
```

## One package

The attribute “package” opens one at once.

```html
<ui-catalog id="catalog-one" src="fixtures/data/packages-npm.json" package="@mill/joineryandtimbermeasurementconversionutilities-extendedcompatibilitylayerforolderworkshops"></ui-catalog>
```

Shown live, with JavaScript: https://cprima-resources.github.io/pages-template/#/package-catalogue
