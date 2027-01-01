# Copy button

Copies a text and shows that it worked.

## A fixed text

```html
<span>Order <strong>2027-0142</strong></span>
<wa-copy-button value="2027-0142"></wa-copy-button>
```

## From another element

From its text, or from one of its attributes.

```html
<code id="address-text">https://assets.cprima.net/</code>
<wa-copy-button from="address-text"></wa-copy-button>
<a id="address-link" href="https://assets.cprima.net/">web-assets</a>
<wa-copy-button from="address-link[href]"></wa-copy-button>
```

## Own words and own look

```html
<wa-copy-button value="Hello" copy-label="Copy the greeting" success-label="It is yours now"></wa-copy-button>
<wa-copy-button value="Hello"><wa-button appearance="outlined"><wa-icon slot="start" name="copy"></wa-icon>Copy greeting</wa-button></wa-copy-button>
<wa-copy-button value="Hello" disabled></wa-copy-button>
```

## Attributes of `<wa-copy-button>`

- `value` (text): The text value to copy.
- `from` (text): An id that references an element in the same document from which data will be copied.
- `disabled` (on / off, standard false): Disables the copy button.
- `copy-label` (text): A custom label to use as the accessible name and tooltip text in the default copy state.
- `success-label` (text): A custom label to show in the tooltip after copying.
- `error-label` (text): A custom label to show in the tooltip when a copy error occurs.
- `feedback-duration` (number, standard 1000): The length of time to show feedback before restoring the default trigger.
- `tooltip-placement` (top | right | bottom | left, standard top): The preferred placement of the tooltip.
- `tooltip` (full | copy | none, standard full): Controls the built-in tooltip.

Shown live, with JavaScript: https://cprima-resources.github.io/pages-template/#/copy-button
