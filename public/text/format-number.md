# Format number

Writes a number the way the reader's language does.

## Languages

```html
<span>English: <wa-format-number value="1234567.891" lang="en"></wa-format-number></span>
<span>German: <wa-format-number value="1234567.891" lang="de"></wa-format-number></span>
<span>French: <wa-format-number value="1234567.891" lang="fr"></wa-format-number></span>
```

## Money and share

```html
<span><wa-format-number type="currency" currency="EUR" value="1299.5" lang="de"></wa-format-number></span>
<span><wa-format-number type="currency" currency="CHF" value="1299.5" currency-display="code" lang="en"></wa-format-number></span>
<span><wa-format-number type="percent" value="0.375" maximum-fraction-digits="1" lang="en"></wa-format-number></span>
```

## Attributes of `<wa-format-number>`

- `value` (number, standard 0): The number to format.
- `type` (currency | decimal | percent, standard decimal): The formatting style to use.
- `without-grouping` (on / off, standard false): Turns off grouping separators.
- `currency` (text, standard USD): The ISO 4217 currency code to use when formatting.
- `currency-display` (symbol | narrowSymbol | code | name, standard symbol): How to display the currency.
- `minimum-integer-digits` (number): The minimum number of integer digits to use.
- `minimum-fraction-digits` (number): The minimum number of fraction digits to use.
- `maximum-fraction-digits` (number): The maximum number of fraction digits to use.
- `minimum-significant-digits` (number): The minimum number of significant digits to use.
- `maximum-significant-digits` (number): The maximum number of significant digits to use,.

Shown live, with JavaScript: https://cprima-resources.github.io/pages-template/#/format-number
