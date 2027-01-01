# Include

Puts the content of another file into the page.

## A file

The same file can be used on many pages and is loaded once.

```html
<wa-include src="examples/note.html"></wa-include>
```

## Say when it is there

```html
<wa-include id="my-include" src="examples/note.html"></wa-include>
<output id="my-include-state">Loading</output>
<script type="module">
  const include = document.getElementById("my-include");
  const ready = () => { document.getElementById("my-include-state").textContent = "The file is there."; };
  include.addEventListener("wa-load", ready);
  if (include.querySelector("*")) ready();
</script>
```

## Attributes of `<wa-include>`

- `src` (text): The location of the content to include.
- `mode` (cors | no-cors | same-origin, standard cors): The fetch mode to use.
- `allow-scripts` (on / off, standard false): Allows included scripts to be executed.
- `without-fragment` (on / off, standard false): Includes the whole fetched file and ignores the hash in src.

Shown live, with JavaScript: https://cprima-resources.github.io/pages-template/#/include
