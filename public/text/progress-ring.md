# Progress ring

How far something has come, as a ring.

## Values

```html
<wa-progress-ring value="25" label="A quarter"></wa-progress-ring>
<wa-progress-ring value="60" label="More than half">60 %</wa-progress-ring>
<wa-progress-ring value="100" label="Done" style="--indicator-color: var(--theme-success)"><wa-icon name="check"></wa-icon></wa-progress-ring>
```

## Sizes and widths

```html
<wa-progress-ring value="70" label="Small" style="--size: 4rem; --track-width: 4px; --indicator-width: 4px"></wa-progress-ring>
<wa-progress-ring value="70" label="Large" style="--size: 10rem; --track-width: 8px; --indicator-width: 16px">70 %</wa-progress-ring>
```

## Attributes of `<wa-progress-ring>`

- `value` (number, standard 0): The current progress as a percentage, 0 to 100.
- `label` (text): A custom label for assistive devices.

Shown live, with JavaScript: https://cprima-resources.github.io/pages-template/#/progress-ring
