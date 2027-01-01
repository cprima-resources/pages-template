# Certificate

What was tried, by whom, when, and for what it does not hold.

Use: `<article class="ui-certificate"> with a heading, a <dl> and <p class="ui-certificate-limit">`

- The limits stand on the certificate itself.
- No seal and no signature that looks real.

Files: https://assets.cprima.net/ui/0.1.0-alpha.1/newspaper.css. All of them are part of https://assets.cprima.net/ui/0.1.0-alpha.1/ui.js and ui.css.

What was tried, by whom, when, and for what it does not hold.

## A test that was passed

The limits stand on the certificate itself, not in small print elsewhere.

```html
<article class="ui-certificate" aria-labelledby="certificate-one">
  <p class="ui-certificate-kind">Certificate of a test</p>
  <h3 id="certificate-one">stock-reader 1.3.0</h3>
  <p>read all 241 made-up files of the test set without a wrong line.</p>
  <dl>
    <div><dt>Tried on</dt><dd><time datetime="2026-12-04">4 December 2026</time></dd></div>
    <div><dt>Tried by</dt><dd>Tansy Quill</dd></div>
    <div><dt>Holds for</dt><dd>version 1.3.0 only</dd></div>
    <div><dt>Number</dt><dd><code>T-2026-118</code></dd></div>
  </dl>
  <p class="ui-certificate-limit"><strong>Not tried:</strong> files over 2 GB, and text that is written from right to left.</p>
</article>
```

## Rules

- Say for which version it holds, and what was not tried.

- No seal and no signature that looks real. This is a record, and no proof.

- Results with findings belong into Where it was tried.

Shown live, with JavaScript: https://cprima-resources.github.io/pages-template/#/certificate
