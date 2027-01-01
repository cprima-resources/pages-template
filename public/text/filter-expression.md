# Filter expression

Use it for: many records with known fields, when people look for combinations. Not for: a few entries, or when words alone are enough; then use ui-search.

Use: `<ui-filter-box id="box" src="records.json" param="filter"> and <ui-filter-table for="box">, data as the contract records/1 (contracts/records.schema.json)`

- Say which fields exist, and with which operators.
- A wrong expression is explained, and the last right result stays.
- Give examples to click, one for each ability.
- The expression stands in the address, so that it can be linked; use one name per page.

Files: https://assets.cprima.net/ui/0.1.0-alpha.1/filter.js, https://assets.cprima.net/ui/0.1.0-alpha.1/view.js, https://assets.cprima.net/ui/0.1.0-alpha.1/contracts.js, https://assets.cprima.net/ui/0.1.0-alpha.1/filter.css, https://assets.cprima.net/ui/0.1.0-alpha.1/views.css. All of them are part of https://assets.cprima.net/ui/0.1.0-alpha.1/ui.js and ui.css.

One line in the display-filter style instead of a dozen lists: name a field, an operator and a value, and join as many as you need.

## Sixty components

Type, or choose an example. The address keeps the filter, so it can be sent to somebody. Esc clears it. The records are made up.

```html
<ui-filter-box id="components" src="fixtures/data/components.json" param="filter"></ui-filter-box>
<ui-filter-table for="components"></ui-filter-table>
```

## The file

It names the fields and holds the records; the page needs nothing else. “number” compares as a number, “list” has several values, and “objects” has entries with fields of their own.

```html
<ui-code id="components-file" label="components.json"></ui-code>
<script type="module">
  import "ui";
  const answer = await fetch("fixtures/data/components.json");
  document.getElementById("components-file").code = answer.ok ? await answer.text() : `It cannot be read: answer ${answer.status}`;
</script>
```

## In a script

With records that the page has already:

```html
<ui-filter-box id="box"></ui-filter-box>
<script type="module">
  import "ui";
  const box = document.getElementById("box");
  box.addEventListener("ui-filtered", ({ detail }) => console.log(detail.value, detail.error, detail.records));
  box.data = {
    contract: "records/1", title: "Boards",
    fields: [{ name: "wood", label: "Wood", type: "text" }, { name: "length", label: "Length in cm", type: "number" }],
    records: [{ wood: "oak", length: 240 }, { wood: "beech", length: null }],
  };
  box.value = "length >= 200";
</script>
```

## Good to know

- While a filter is wrong, the message says why, and the table keeps the result of the last right one.

- `!=` is the exact opposite of `==`: a component without tags also fits `tag != windows`.

- A value that is missing is no zero. It is neither smaller nor larger than any number.

- `annotation[name == owner && value ~ finance]` asks for one annotation with both. That another one was reviewed by finance does not count.

- The language is the package `@cpmf/filter` 0.1.1-alpha.1, licence Apache-2.0, served unchanged by web-assets.

Shown live, with JavaScript: https://cprima-resources.github.io/pages-template/#/filter-expression
