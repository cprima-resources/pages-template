# Format bytes

Turns a number of bytes into a size people can read.

## Sizes

```html
<span><wa-format-bytes value="12" lang="en"></wa-format-bytes></span>
<span><wa-format-bytes value="24800" lang="en"></wa-format-bytes></span>
<span><wa-format-bytes value="3400000" lang="en"></wa-format-bytes></span>
<span><wa-format-bytes value="5200000000" lang="en"></wa-format-bytes></span>
```

## Words and bits

```html
<span><wa-format-bytes value="3400000" display="long" lang="en"></wa-format-bytes></span>
<span><wa-format-bytes value="100000000" unit="bit" lang="en"></wa-format-bytes> per second</span>
```

## Attributes of `<wa-format-bytes>`

- `value` (number, standard 0): The number to format in bytes.
- `unit` (byte | bit, standard byte): The type of unit to display.
- `display` (long | short | narrow, standard short): Determines how to display the result, e.g. "100 bytes", "100 b", or "100b".

Shown live, with JavaScript: https://cprima-resources.github.io/pages-template/#/format-bytes
