# Public notice

Use it for: an announcement that has to be complete. Not for: persuading.

Use: `<section class="ui-public-notice"> with a heading, text, points and <footer>`

- Who announces it, and from when to when.

Files: https://assets.cprima.net/ui/0.1.0-alpha.1/press.css. All of them are part of https://assets.cprima.net/ui/0.1.0-alpha.1/ui.js and ui.css.

A formal announcement: dense, complete, and with the day from which it counts.

## With numbered points

Who announces, what, and until when.

```html
<section class="ui-public-notice" id="notice" aria-labelledby="notice-title">
  <h3 id="notice-title">Notice of a closed yard</h3>
  <p>The yard behind the workshop is closed from <time datetime="2027-02-01">1 February 2027</time> to <time datetime="2027-02-12">12 February 2027</time> while the ground is made level.</p>
  <ol><li>Tools can be returned at the front door during this time.</li><li>Wood that is stored in the yard has to be fetched before the first day.</li><li>Objections can be sent in writing until <time datetime="2027-01-20">20 January 2027</time>.</li></ol>
  <footer>The invented council of an invented town, 4 January 2027</footer>
</section>
```

Shown live, with JavaScript: https://cprima-resources.github.io/pages-template/#/public-notice
