# Code highlighter

Shows code in colours, with a button to copy it.

## HTML

```html
<wa-code-highlighter language="html">
  &lt;label&gt;
    Name &lt;input type="text" name="name"&gt;
  &lt;/label&gt;
</wa-code-highlighter>
```

## Style and script

```html
<wa-code-highlighter language="css">
  .note { color: var(--theme-accent); padding: 1rem; }
</wa-code-highlighter>
<wa-code-highlighter language="js" without-copy>
  const sum = (a, b) => a + b; // adds two numbers
</wa-code-highlighter>
```

## Long lines

They break instead of moving sideways.

```html
<wa-code-highlighter language="js" wrap>
  const sentence = "A long line that would not fit into the frame on a phone or in a narrow column, and therefore goes on below.";
</wa-code-highlighter>
```

## Attributes of `<wa-code-highlighter>`

- `code` (text): The code to display.
- `language` (text): The language of the code, e.g. html, css, js, or python.
- `label` (text): An accessible label for the code region.
- `without-copy` (on / off, standard false): Removes the copy button.
- `without-dedent` (on / off, standard false): Preserves slotted code exactly as written instead of dedenting it, like a <pre> element.
- `wrap` (on / off, standard false): Wraps long lines instead of scrolling horizontally.

Shown live, with JavaScript: https://cprima-resources.github.io/pages-template/#/code-highlighter
