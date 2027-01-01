# Relative time

Says how long ago or how far ahead something is.

## Past and future

```html
<span>The first day of 2027: <wa-relative-time date="2027-01-01T00:00:00" lang="en"></wa-relative-time></span>
<span>The year 2050 begins <wa-relative-time date="2050-01-01T00:00:00" lang="en"></wa-relative-time></span>
```

## Short, and with words

Words such as “yesterday” where the language has them.

```html
<span>Short: <wa-relative-time id="time-short" format="short" lang="en"></wa-relative-time></span>
<span>With words: <wa-relative-time id="time-words" numeric="auto" lang="en"></wa-relative-time></span>
<span>Keeps counting: <wa-relative-time id="time-sync" sync lang="en"></wa-relative-time></span>
<script type="module">
  const ago = (hours) => new Date(Date.now() - hours * 3600000).toISOString();
  document.getElementById("time-short").setAttribute("date", ago(3));
  document.getElementById("time-words").setAttribute("date", ago(24));
  document.getElementById("time-sync").setAttribute("date", ago(0));
</script>
```

## Attributes of `<wa-relative-time>`

- `date` (text, standard new Date()): The date from which to calculate time from.
- `format` (long | short | narrow, standard long): The formatting style to use.
- `numeric` (always | auto, standard auto): When auto, values such as "yesterday" and "tomorrow" will be shown when possible.
- `sync` (on / off, standard false): Keep the displayed value up to date as time passes.

Shown live, with JavaScript: https://cprima-resources.github.io/pages-template/#/relative-time
