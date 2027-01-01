# Statement and lines

A sentence that carries the page, headings with a dash or a line, and a command to copy.

Use: `<p class="ui-statement">, <h2 class="ui-dash">, <h2 class="ui-ruled">, <pre class="ui-command"><code>`

- A statement is large and bold; ordinary text never has the brand colour.
- One kind of line per page.

Files: https://assets.cprima.net/ui/0.1.0-alpha.1/brand.css. All of them are part of https://assets.cprima.net/ui/0.1.0-alpha.1/ui.js and ui.css.

A sentence that carries the page, and lines in the brand colour that lead the eye.

## Statement

Large and bold, because solarized-orange on solarized-base3 reaches only 4.272 to 1.

```html
<p class="ui-statement">Keep it tidy. Keep it findable.</p>
```

## Headings

A short dash above, or a line below.

```html
<h3 class="ui-dash">The labels</h3>
<p>Every drawer has one.</p>
<h3 class="ui-ruled">The places</h3>
<p>Each place has a letter and a number.</p>
```

## Command

Something to type or copy.

```html
<pre class="ui-command" tabindex="0"><code>tidy list --place "drawer 4"</code></pre>
```

Shown live, with JavaScript: https://cprima-resources.github.io/pages-template/#/statement-and-lines
