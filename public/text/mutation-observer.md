# Mutation observer

Notices when the elements inside it change.

## A changed attribute

```html
<wa-mutation-observer id="watch-attribute" attr="variant">
  <wa-button id="changing" variant="brand">Change my colour</wa-button>
</wa-mutation-observer>
<output id="watch-variant">The variant is brand</output>
<script type="module">
  const button = document.getElementById("changing");
  const variants = ["brand", "success", "warning", "danger"];
  button.addEventListener("click", () =>
    button.setAttribute("variant", variants[(variants.indexOf(button.getAttribute("variant")) + 1) % variants.length]));
  document.getElementById("watch-attribute").addEventListener("wa-mutation", () => {
    document.getElementById("watch-variant").textContent = `The variant is ${button.getAttribute("variant")}`;
  });
</script>
```

## Added elements

```html
<wa-button id="add-item" appearance="outlined">Add</wa-button>
<wa-mutation-observer id="watch-items" child-list><div id="items" class="wa-cluster"><wa-tag>1</wa-tag></div></wa-mutation-observer>
<output id="item-count">1 element</output>
<script type="module">
  const items = document.getElementById("items");
  document.getElementById("add-item").addEventListener("click", () => {
    const tag = document.createElement("wa-tag");
    tag.textContent = items.children.length + 1;
    items.append(tag);
  });
  document.getElementById("watch-items").addEventListener("wa-mutation", () => {
    document.getElementById("item-count").textContent = `${items.children.length} elements`;
  });
</script>
```

## Attributes of `<wa-mutation-observer>`

- `attr` (text): Watches for changes to attributes.
- `attr-old-value` (on / off, standard false): Indicates whether or not the attribute's previous value should be recorded when monitoring changes.
- `char-data` (on / off, standard false): Watches for changes to the character data contained within the node.
- `char-data-old-value` (on / off, standard false): Indicates whether or not the previous value of the node's text should be recorded.
- `child-list` (on / off, standard false): Watches for the addition or removal of new child nodes.
- `disabled` (on / off, standard false): Disables the observer.

Shown live, with JavaScript: https://cprima-resources.github.io/pages-template/#/mutation-observer
