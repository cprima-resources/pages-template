# Counter

Counts down to a moment, or up from one.

## Until a date

```html
<wa-counter date="2050-01-01T00:00:00" label="Until 2050" lang="en"></wa-counter>
```

## For a while

The duration is in milliseconds: this one runs for two minutes.

```html
<wa-counter duration="120000" largest-unit="minutes" label="Two minutes" lang="en"><span slot="finished">The tea is ready.</span></wa-counter>
```

## Short, without words

```html
<wa-counter date="2027-01-01T00:00:00" direction="up" without-labels delimiter=":" largest-unit="days" label="Since the beginning of 2027" lang="en"></wa-counter>
```

## Attributes of `<wa-counter>`

- `date` (text): The date to count down to, or up from.
- `duration` (number): The number of milliseconds to count down from, starting when the counter is added to the page.
- `direction` (down | up, standard down): The direction to count.
- `label` (text): A label that describes the counter to assistive devices.
- `largest-unit` (text, standard days): The largest unit to show.
- `smallest-unit` (text, standard seconds): The smallest unit to show.
- `format` (long | short | narrow, standard long): The formatting style of the unit labels.
- `without-labels` (on / off, standard false): Hides the unit labels.
- `delimiter` (text): Text to show between units, such as :.
- `paused` (on / off, standard false): Pauses the counter.

Shown live, with JavaScript: https://cprima-resources.github.io/pages-template/#/counter
