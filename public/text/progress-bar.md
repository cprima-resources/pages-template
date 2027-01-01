# Progress bar

How far something has come, as a bar.

## Values

```html
<wa-progress-bar value="25" label="Copying"></wa-progress-bar>
<wa-progress-bar value="60" label="Checking">60 %</wa-progress-bar>
<wa-progress-bar indeterminate label="Waiting"></wa-progress-bar>
```

## Colours and height

```html
<wa-progress-bar value="90" label="Done" style="--indicator-color: var(--theme-success)"></wa-progress-bar>
<wa-progress-bar value="40" label="Thin" style="--track-height: 6px"></wa-progress-bar>
```

## Moving

```html
<wa-progress-bar id="moving-bar" value="0" label="Progress">0 %</wa-progress-bar>
<div><wa-button id="moving-start" size="s">Start</wa-button></div>
<script type="module">
  const bar = document.getElementById("moving-bar");
  let timer;
  document.getElementById("moving-start").addEventListener("click", () => {
    clearInterval(timer);
    bar.value = 0;
    timer = setInterval(() => {
      bar.value += 5;
      bar.textContent = `${bar.value} %`;
      if (bar.value >= 100) clearInterval(timer);
    }, 120);
  });
</script>
```

## Attributes of `<wa-progress-bar>`

- `value` (number, standard 0): The current progress as a percentage, 0 to 100.
- `indeterminate` (on / off, standard false): When true, percentage is ignored, the label is hidden, and the progress bar is drawn in an indeterminate state.
- `label` (text): A custom label for assistive devices.

Shown live, with JavaScript: https://cprima-resources.github.io/pages-template/#/progress-bar
