# Details and dialog

Fold something away, or ask a question on top of the page, without a component.

## Details

```html
<details open>
  <summary>How long does it take?</summary>
  <p>About three working days.</p>
</details>
<details>
  <summary>What does it cost?</summary>
  <p>Nothing, if it is repaired within a year.</p>
</details>
```

## Dialog

Escape closes it, and the page behind it cannot be used meanwhile.

```html
<button type="button" id="native-open" class="wa-brand">Ask me</button>
<output id="native-answer">No answer yet</output>
<dialog id="native-dialog" aria-labelledby="native-question">
  <form method="dialog">
    <h3 id="native-question" style="margin-top: 0">Delete the draft?</h3>
    <p>It cannot be brought back.</p>
    <button value="Kept" class="wa-neutral wa-outlined">Keep</button>
    <button value="Deleted" class="wa-danger">Delete</button>
  </form>
</dialog>
<script type="module">
  const dialog = document.getElementById("native-dialog");
  document.getElementById("native-open").addEventListener("click", () => dialog.showModal());
  dialog.addEventListener("submit", (event) => {
    event.preventDefault();
    dialog.close(event.submitter.value);
  });
  dialog.addEventListener("close", () => {
    document.getElementById("native-answer").textContent = dialog.returnValue || "No answer";
  });
</script>
```

Shown live, with JavaScript: https://cprima-resources.github.io/pages-template/#/details-and-dialog
