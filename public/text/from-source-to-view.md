# From source to view

A list of packages does not need another layout because it comes from npm and not from NuGet. So four things are kept apart.

## The four parts

- Source: a registry, an issue tracker, a file. It answers in its own form.
- Adapter: turns one kind of answer into data that keeps a contract. It runs when a website is published, not in the browser of a visitor.
- Contract: says what the data has to look like, as a JSON Schema.
- View: draws data that keeps the contract. It does not know the source.

## Which source feeds which view

| Source | Contract | Views | State |
| --- | --- | --- | --- |
| NuGet, npm, PyPI | catalog/1, graph/1 | Packages, Dependencies | adapters work on recorded, made-up answers |
| GitHub issues and pull requests | timeline/1 | Entries, Timeline | adapter works on a made-up answer |
| git changes | comparison/1 | Changes | adapter works on a made-up answer |
| Moodle courses and quizzes | graph/1, assessment/1 | Assessment | contract and view only; no adapter yet |
| XAML and C# analysis | code/1 | Code explorer | contract and view only; the example was read by Python’s own parser |
| Pseudocode | trace/1 | Step by step | no adapter needed |
| Glossary | dictionary/1 | Dictionary | no adapter needed |

## One view, three sources

Three answers in three forms went through three adapters. What reaches the page has one form.

```html
<div class="ui-view-bar" id="sources-choice">
  <label class="ui-field"><span>Source</span><select><option value="nuget">NuGet</option><option value="npm">npm</option><option value="pypi">PyPI</option></select></label>
</div>
<ui-catalog id="any-source" src="fixtures/data/packages-nuget.json"></ui-catalog>
<script type="module">
  import "ui";
  const view = document.getElementById("any-source");
  document.querySelector("#sources-choice select").addEventListener("change", async ({ target }) => {
    view.data = await (await fetch(`fixtures/data/packages-${target.value}.json`)).json();
  });
</script>
```

## Data that breaks its contract

The message names the place. An empty view would look like a result.

```html
<ui-catalog id="catalog-wrong"></ui-catalog>
<script type="module">
  import "ui";
  document.getElementById("catalog-wrong").data = {
    contract: "catalog/1", title: "Packages", source: "a file",
    packages: [{ id: "a", name: "A", summary: "", license: null, authors: [], tags: [], downloads: null, releases: [{ version: "1.0.0", date: "yesterday", dependencies: [] }] }],
  };
</script>
```

Shown live, with JavaScript: https://cprima-resources.github.io/pages-template/#/from-source-to-view
