# Fact box

Use it for: a few facts beside a story. Not for: the story itself.

Use: `<aside class="ui-fact-box"> with a heading and a <dl>`

- Only what the reader needs beside the story.

Files: https://assets.cprima.net/ui/0.1.0-alpha.1/press.css. All of them are part of https://assets.cprima.net/ui/0.1.0-alpha.1/ui.js and ui.css.

The few facts a reader needs beside a story, in a box of their own. Not for what the story itself has to say.

## In short

Names at the left, facts at the right.

```html
<aside class="ui-fact-box" id="facts" aria-labelledby="facts-title">
  <h3 id="facts-title">The workshop in short</h3>
  <dl><dt>Began</dt><dd>2012, in one room</dd><dt>People</dt><dd>116 members, two paid</dd><dt>Tools</dt><dd>248 to lend, from a level to a ladder</dd><dt>Open</dt><dd>Monday to Friday</dd></dl>
</aside>
```

Shown live, with JavaScript: https://cprima-resources.github.io/pages-template/#/fact-box
