# Infographic

Use it for: one question, answered with words and numbers. Not for: many exact values.

Use: `<article class="ui-infographic"> with sections, <p class="ui-big"> and <ui-units value="7" of="10" label="...">`

- Every number also stands in words.
- Name the source.

Files: https://assets.cprima.net/ui/0.1.0-alpha.1/press.js, https://assets.cprima.net/ui/0.1.0-alpha.1/press.css. All of them are part of https://assets.cprima.net/ui/0.1.0-alpha.1/ui.js and ui.css.

Words, numbers and drawings that explain one thing together. Use it for a single question; for many values use a chart or a table.

## Who reads on a phone?

Each part says its number in words, too.

```html
<article class="ui-infographic" id="infographic">
  <h3>Where the plans are read</h3>
  <section><h4>On a phone</h4><ui-units value="7" of="10" label="people read them on a phone"></ui-units></section>
  <section><h4>How long</h4><p class="ui-big">26 s</p><p>pass until the right plan is found.</p></section>
  <section><h4>And on paper</h4><ui-units value="1" of="10" label="person prints them first"></ui-units></section>
  <footer>Source: invented figures</footer>
</article>
```

Shown live, with JavaScript: https://cprima-resources.github.io/pages-template/#/infographic
