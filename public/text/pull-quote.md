# Pull quote

Use it for: one strong sentence from the text. Not for: words that are not in the text.

Use: `<div class="ui-pulled"> with paragraphs and <aside aria-hidden="true">`

- The sentence has to stand in the text, too.

Files: https://assets.cprima.net/ui/0.1.0-alpha.1/press.css. All of them are part of https://assets.cprima.net/ui/0.1.0-alpha.1/ui.js and ui.css.

One sentence of the text, set large, for readers who only look at the page. It stands in the text as well, so screen readers pass it by.

## Inside running text

It breaks the column, never a sentence.

```html
<div class="ui-pulled" id="pulled">
  <p>The first chair came back after eleven years. It had been repaired twice by others, once with a screw that was too long and once with good intentions.</p>
  <aside aria-hidden="true"><p>“Nobody had asked the chair.”</p></aside>
  <p>We took it apart. Nobody had asked the chair, and the joints said it clearly: the wood was sound, the glue was not. It took an afternoon, and most of that was waiting.</p>
  <p>It went home on a Friday. So far it has not come back.</p>
</div>
```

In a whole article: the signed opinion.

Shown live, with JavaScript: https://cprima-resources.github.io/pages-template/#/pull-quote
