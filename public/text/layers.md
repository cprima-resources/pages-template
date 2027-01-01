# Layers

Layers on top of each other, such as the years of an archive, each as thick as its number.

Use: `<ui-strata src="data.json"></ui-strata> or element.data = { title, summary, layers, omitted }`

- The thickness is the number; labels stand beside the layers, never on them.
- What is left out is said in words.

Files: https://assets.cprima.net/ui/0.1.0-alpha.1/records.js, https://assets.cprima.net/ui/0.1.0-alpha.1/newspaper.css. All of them are part of https://assets.cprima.net/ui/0.1.0-alpha.1/ui.js and ui.css.

What was added in which year, like layers in the ground. The newest lies on top.

## What lies in the archive

The thickness is the number. A year without anything keeps its label.

```html
<ui-strata src="fixtures/articles/chart-layers.json" id="strata"></ui-strata>
```

## One large layer and many thin ones

The labels keep their distance, and thin lines lead to them.

```html
<ui-strata id="strata-edge"></ui-strata>
<script type="module">
  import "ui";
  document.getElementById("strata-edge").data = {
    title: "Letters kept", summary: "Nearly all of them came in one year.", source: "invented figures",
    layers: [{ label: "2026", value: 3 }, { label: "2025", value: 2 }, { label: "2024", value: 4 }, { label: "2023", value: 950 }, { label: "2022", value: null }, { label: "2021", value: 1 }],
  };
</script>
```

Shown live, with JavaScript: https://cprima-resources.github.io/pages-template/#/layers
