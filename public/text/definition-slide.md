# Definition slide

Use it for: one term that everybody in the room has to understand in the same way. Not for: many terms; then use the dictionary.

Use: `<ui-definition src="terms.json" term="id">, data as the contract definitions/1 (contracts/definitions.schema.json)`

- Quote word for word, and mark a cut with [...].
- A quotation without its source, its address and the day it was read is refused.
- Own words are called own words.
- One term per slide. What does not fit is refused, never made smaller.
- Text never stands on a picture, only on an area of the ground colour.

Files: https://assets.cprima.net/ui/0.1.0-alpha.1/definition.js, https://assets.cprima.net/ui/0.1.0-alpha.1/frames.js, https://assets.cprima.net/ui/0.1.0-alpha.1/slides.js, https://assets.cprima.net/ui/0.1.0-alpha.1/view.js, https://assets.cprima.net/ui/0.1.0-alpha.1/contracts.js, https://assets.cprima.net/ui/0.1.0-alpha.1/definition.css, https://assets.cprima.net/ui/0.1.0-alpha.1/frames.css, https://assets.cprima.net/ui/0.1.0-alpha.1/slides.css

One term, what it means, and who said so. For a talk in which everybody has to mean the same thing.

A whole deck of them is CI/CD, with quotations and their sources. The examples below are our own words, and the slides say so.

## What the data has to say

- A quotation has an author, a title, an address, the day it was read, and a licence. When the source has no date, the slide says “without a date”.

- Whatever has no source is called “own wording”, in the data and on the slide.

- A picture has a description, a credit and a licence. “focus” says which place of it stays visible.

## A quotation without a source

It is refused, and the message names what is missing.

```html
<ui-definition id="definition-refused" term="x"></ui-definition>
<script type="module">
  import "ui";
  document.getElementById("definition-refused").data = {
    contract: "definitions/1", title: "Example", terms: [{ id: "x", term: "Quality", kind: "quotation", text: "Somebody must have said this." }],
  };
</script>
```

Shown live, with JavaScript: https://cprima-resources.github.io/pages-template/#/definition-slide
