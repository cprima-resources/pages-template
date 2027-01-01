# Picture metadata

Reads what a PNG says about itself, recalculates the checksum of its pixels, and refuses damaged files. Draft.

Use: `<ui-artifact src="picture.png"></ui-artifact>; readArtifact(blob, { schemas }) for scripts`

- Text from a file is shown as text, never as HTML.
- A file of the visitor stays in the browser.

Files: https://assets.cprima.net/ui/0.1.0-alpha.1/artifact.js, https://assets.cprima.net/ui/0.1.0-alpha.1/patterns.css. All of them are part of https://assets.cprima.net/ui/0.1.0-alpha.1/ui.js and ui.css.

Reads what a PNG says about itself, and calculates the checksum of its pixels again. The format is a draft. The page with screenshots uses it.

## A picture that matches

The schema of a version is given by the page.

```html
<ui-artifact id="artifact-good"></ui-artifact>
<script type="module">
  import "ui";
  const folder = "fixtures/screenshots/";
  const reader = document.getElementById("artifact-good");
  reader.schemas = { "0.1.1-draft": await (await fetch(`${folder}artifact-metadata-0.1.1-draft.schema.json`)).json() };
  await reader.load(`${folder}form-1.0.0.png`);
</script>
```

## A picture that is refused

Without the schema its version is not known. Damaged files and metadata above 1 MiB are refused too.

```html
<ui-artifact src="fixtures/screenshots/form-1.0.0.png"></ui-artifact>
```

Shown live, with JavaScript: https://cprima-resources.github.io/pages-template/#/picture-metadata
