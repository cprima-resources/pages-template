# Resize observer

Notices when an element changes its size.

## Drag the corner

```html
<wa-resize-observer id="watch-size"><div class="resizable"><output id="size-text">Size</output></div></wa-resize-observer>
<style>.resizable { display: grid; place-items: center; width: 14rem; max-width: 100%; height: 7rem; resize: both; overflow: auto; border: 2px solid var(--theme-accent); background: var(--theme-surface); }</style>
<script type="module">
  const box = document.querySelector(".resizable");
  const write = () => { document.getElementById("size-text").textContent = `${box.clientWidth} by ${box.clientHeight}`; };
  document.getElementById("watch-size").addEventListener("wa-resize", write);
  write();
</script>
```

## Change the layout

The cards stand side by side only when there is room.

```html
<wa-slider id="room" label="Width" min="40" max="100" value="100"></wa-slider>
<wa-resize-observer id="watch-room"><div id="cards"><div>First</div><div>Second</div></div></wa-resize-observer>
<style>
  #cards { display: grid; gap: .5rem; }
  #cards.wide { grid-template-columns: 1fr 1fr; }
  #cards div { padding: 1rem; background: var(--theme-surface); border: 1px solid var(--theme-border); }
</style>
<script type="module">
  const cards = document.getElementById("cards");
  document.getElementById("room").addEventListener("input", (event) => { cards.style.width = `${event.target.value}%`; });
  const arrange = () => cards.classList.toggle("wide", cards.clientWidth > 400);
  document.getElementById("watch-room").addEventListener("wa-resize", arrange);
  arrange();
</script>
```

## Attributes of `<wa-resize-observer>`

- `disabled` (on / off, standard false): Disables the observer.

Shown live, with JavaScript: https://cprima-resources.github.io/pages-template/#/resize-observer
