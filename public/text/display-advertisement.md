# Display advertisement

Use it for: one paid message. Not for: news.

Use: `<section class="ui-display-ad" aria-label="Advertisement"> with <p class="ui-ad-mark">`

- It always says "Advertisement".

Files: https://assets.cprima.net/ui/0.1.0-alpha.1/press.css. All of them are part of https://assets.cprima.net/ui/0.1.0-alpha.1/ui.js and ui.css.

A designed advertisement in a frame of fixed size. It is always called an advertisement.

## In a frame

One thing, one sentence, one address.

```html
<section class="ui-display-ad" id="display-ad" aria-label="Advertisement">
  <p class="ui-ad-mark">Advertisement</p>
  <h3>Chairs that forgive</h3>
  <p>Lean back. They have been sat on before.</p>
  <p><a href="mailto:chairs@example.com">chairs@example.com</a></p>
</section>
```

Shown live, with JavaScript: https://cprima-resources.github.io/pages-template/#/display-advertisement
