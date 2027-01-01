# Progress and meter

How far something has come, and how full something is.

## Progress

Without a value the bar says only that something is happening.

```html
<label>Copying files <progress value="65" max="100">65 %</progress></label>
<label>Waiting for the answer <progress></progress></label>
```

## Meter

For a measured value. The browser changes the colour when it gets too high.

```html
<label>Disk, half full <meter min="0" max="100" high="80" optimum="20" value="50">50 %</meter></label>
<label>Disk, nearly full <meter min="0" max="100" high="80" optimum="20" value="93">93 %</meter></label>
```

Shown live, with JavaScript: https://cprima-resources.github.io/pages-template/#/progress-and-meter
