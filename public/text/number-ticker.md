# Number ticker

A number that rolls to its value when it comes into view.

## Up, down and again

```html
<strong style="font-size: 2.5rem"><wa-number-ticker id="ticker-up" value="1250" lang="en"></wa-number-ticker></strong>
<strong style="font-size: 2.5rem"><wa-number-ticker id="ticker-down" start-value="100" value="12" lang="en"></wa-number-ticker></strong>
<wa-button id="ticker-again" appearance="outlined">Again</wa-button>
<script type="module">
  document.getElementById("ticker-again").addEventListener("click", () => {
    for (const id of ["ticker-up", "ticker-down"]) document.getElementById(id).restart();
  });
</script>
```

## Money and share

```html
<strong style="font-size: 2rem"><wa-number-ticker value="7420" type="currency" currency="EUR" maximum-fraction-digits="0" lang="en"></wa-number-ticker></strong>
<strong style="font-size: 2rem"><wa-number-ticker value="0.74" type="percent" duration="3000" lang="en"></wa-number-ticker></strong>
```

## Attributes of `<wa-number-ticker>`

- `value` (number, standard 0): The number to count to.
- `start-value` (number, standard 0): The number to count from on the first run and when restart() is called.
- `duration` (number, standard 2000): The longest a count can take, in milliseconds.
- `delay` (number, standard 0): The number of milliseconds to wait before counting from the start value.
- `easing` (text): The easing function to use for counting.
- `eager` (on / off, standard false): Starts counting right away instead of waiting until the ticker scrolls into view.
- `type` (currency | decimal | percent, standard decimal): The formatting style to use.
- `without-grouping` (on / off, standard false): Turns off grouping separators.
- `currency` (text, standard USD): The ISO 4217 currency code to use when formatting.
- `currency-display` (symbol | narrowSymbol | code | name, standard symbol): How to display the currency.
- `minimum-integer-digits` (number): The minimum number of integer digits to use.
- `minimum-fraction-digits` (number): The minimum number of fraction digits to use.
- `maximum-fraction-digits` (number): The maximum number of fraction digits to use.
- `minimum-significant-digits` (number): The minimum number of significant digits to use.
- `maximum-significant-digits` (number): The maximum number of significant digits to use.

Shown live, with JavaScript: https://cprima-resources.github.io/pages-template/#/number-ticker
