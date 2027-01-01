# Filter checkboxes

Groups of values to tick, with the number of entries for each.

Use: `<ui-filters></ui-filters>, then filters.facets = [{ key, title, values: [{ value, title, count }] }]; event ui-filter with { chosen }`

- Inside a group one of the ticked values is enough; every group with ticks must fit.
- Always offer a way to clear them.

Files: https://assets.cprima.net/ui/0.1.0-alpha.1/search.js, https://assets.cprima.net/ui/0.1.0-alpha.1/patterns.css. All of them are part of https://assets.cprima.net/ui/0.1.0-alpha.1/ui.js and ui.css.

Groups of values to tick, with the number of entries for each.

## Filter a list

Inside a group one value is enough; every group with ticks must fit.

```html
<div class="filter-example">
  <ui-filters id="filter-orders"></ui-filters>
  <ul id="filter-list"></ul>
</div>
<style>.filter-example { display: grid; grid-template-columns: repeat(auto-fit, minmax(min(12rem, 100%), 1fr)); gap: 1.5rem; }</style>
<script type="module">
  import { matches } from "ui";
  const orders = [
    { title: "Chair, new seat", state: "Open", wood: "Oak" }, { title: "Table, new varnish", state: "Late", wood: "Oak" },
    { title: "Bookshelf, 2 m", state: "Open", wood: "Ash" }, { title: "Picture frame", state: "Done", wood: "Ash" },
  ];
  const filters = document.getElementById("filter-orders");
  const list = document.getElementById("filter-list");
  const values = (key) => [...new Set(orders.map((order) => order[key]))].map((value) =>
    ({ value, title: value, count: orders.filter((order) => order[key] === value).length }));
  const show = () => list.replaceChildren(...orders.filter((order) => matches(order.title, order, "", filters.chosen))
    .map((order) => Object.assign(document.createElement("li"), { textContent: order.title })));
  filters.facets = [{ key: "state", title: "State", values: values("state") }, { key: "wood", title: "Wood", values: values("wood") }];
  filters.addEventListener("ui-filter", show);
  show();
</script>
```

## With a tick at the start

The button to clear the filters appears as soon as there is one.

```html
<ui-filters id="filter-set"></ui-filters>
<script type="module">
  import "ui";
  const filters = document.getElementById("filter-set");
  filters.facets = [{ key: "size", title: "Size", values: [{ value: "s", title: "Small", count: 4 }, { value: "l", title: "Large", count: 2 }] }];
  filters.querySelector("input").click();
</script>
```

Shown live, with JavaScript: https://cprima-resources.github.io/pages-template/#/filter-checkboxes
