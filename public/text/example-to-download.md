# Example to download

An example with its files in several versions, what is inside, and where it was tried with which result.

Use: `<section class="ui-solution">, made from data of the contract solution/1 (contracts/solution.schema.json); <ui-parts label="..."> around the sections gives each a tab`

- Order: summary, pictures, facts, deliverables, what is inside, where it was tried, how to use it, read more.
- Version, size, day and SHA-256 for every file, measured by a tool and never typed.
- One version is marked as the newest.
- A result names the environment, the day, and passed, failed or error in words; a finding says low, medium or high.
- It works without scripts.

Files: https://assets.cprima.net/ui/0.1.0-alpha.1/brand.css, https://assets.cprima.net/ui/0.1.0-alpha.1/parts.js, https://assets.cprima.net/ui/0.1.0-alpha.1/contracts.js. All of them are part of https://assets.cprima.net/ui/0.1.0-alpha.1/ui.js and ui.css.

An example with its files, what is inside, and where it was tried. Everything here is made up.

## Files, parts and results

Two versions side by side, one tab for each part, and where it was tried. Results stand there as words, not only as colours. Without scripts all parts stand below each other.

```html
<!-- made by tools/solution.py -->
<section class="ui-solution">
  <h3>List with two places</h3>
  <p>Shows how a thing moves from one drawer to another, and why two lists have to change together.</p>
  <div class="ui-solution-pictures">
    <a href="fixtures/screenshots/table-2.0.0.png"><img src="fixtures/screenshots/table-2.0.0.png" width="960" height="600" alt="The list after the move: the plane stands in drawer B." loading="lazy"></a>
    <a href="fixtures/screenshots/form-1.0.0.png"><img src="fixtures/screenshots/form-1.0.0.png" width="960" height="500" alt="The form in which a thing gets another drawer." loading="lazy"></a>
  </div>
  <dl class="ui-solution-facts">
    <div><dt>Example program</dt><dd>1.0, 1.1</dd></div>
    <div><dt>Any text editor</dt><dd>every version</dd></div>
    <div><dt>Included</dt><dd>Text: 1, Data: 3</dd></div>
    <div><dt>Last change</dt><dd><time datetime="2026-12-03">3 December 2026</time></dd></div>
    <div><dt>Licence</dt><dd>Apache-2.0</dd></div>
  </dl>
  <h4>Deliverables</h4>
  <ul class="ui-files">
    <li>
      <i class="fa-solid fa-paperclip" aria-hidden="true"></i>
      <span><strong>two-places-1.1.0.zip</strong> <wa-badge variant="success">Newest</wa-badge><br>Version 1.1.0, <time datetime="2026-12-03">3 December 2026</time>, 1.0 KB. Says what the result has to be.</span>
      <a href="fixtures/downloads/two-places-1.1.0.zip" download aria-label="Download two-places-1.1.0.zip">Download</a>
      <small>SHA-256 <code>eefd8c0395cbd02f80c894ffa1dec4fee459a8009940bfedaab3f69f3b660764</code></small>
    </li>
    <li>
      <i class="fa-solid fa-paperclip" aria-hidden="true"></i>
      <span><strong>two-places-1.0.0.zip</strong><br>Version 1.0.0, <time datetime="2026-11-12">12 November 2026</time>, 709 bytes. The first version.</span>
      <a href="fixtures/downloads/two-places-1.0.0.zip" download aria-label="Download two-places-1.0.0.zip">Download</a>
      <small>SHA-256 <code>6045004e41a57d48f3b382948dccd3defae531a8a482421a2197de2fa3ef8ecc</code></small>
    </li>
  </ul>
  <h4>What is inside?</h4>
  <ui-parts label="What is inside?">
  <section>
  <h5>Drawers</h5>
  <p>What lies in which drawer. The order is the order in which the things were put in.</p>
  <div class="ui-table ui-table-fit" tabindex="0" role="region" aria-label="Drawers: goes in"><table>
    <caption>Drawers: goes in</caption>
    <thead><tr><th scope="col">Name</th><th scope="col">Type</th><th scope="col">If not given</th><th scope="col">What it is</th></tr></thead>
    <tbody>
      <tr><th scope="row"><code>drawer</code></th><td>text</td><td><code>A</code></td><td>The drawer the thing comes from.</td></tr>
      <tr><th scope="row"><code>thing</code></th><td>text</td><td>needed</td><td>The name of the thing.</td></tr>
    </tbody>
  </table></div>
  <div class="ui-table ui-table-fit" tabindex="0" role="region" aria-label="Drawers: comes out"><table>
    <caption>Drawers: comes out</caption>
    <thead><tr><th scope="col">Name</th><th scope="col">Type</th><th scope="col">What it is</th></tr></thead>
    <tbody>
      <tr><th scope="row"><code>drawers</code></th><td>list</td><td>All drawers, after the move.</td></tr>
    </tbody>
  </table></div>
  </section>
  <section>
  <h5>Things</h5>
  <p>Which thing belongs into which drawer. This list answers the question people really ask.</p>
  <div class="ui-solution-pictures">
    <a href="fixtures/screenshots/dialog-1.0.0.png"><img src="fixtures/screenshots/dialog-1.0.0.png" width="960" height="540" alt="The question before a thing is moved." loading="lazy"></a>
  </div>
  <div class="ui-table ui-table-fit" tabindex="0" role="region" aria-label="Things: goes in"><table>
    <caption>Things: goes in</caption>
    <thead><tr><th scope="col">Name</th><th scope="col">Type</th><th scope="col">If not given</th><th scope="col">What it is</th></tr></thead>
    <tbody>
      <tr><th scope="row"><code>thing</code></th><td>text</td><td>needed</td><td>The name of the thing.</td></tr>
      <tr><th scope="row"><code>to</code></th><td>text</td><td><code>B</code></td><td>The drawer it goes to.</td></tr>
    </tbody>
  </table></div>
  <div class="ui-table ui-table-fit" tabindex="0" role="region" aria-label="Things: comes out"><table>
    <caption>Things: comes out</caption>
    <thead><tr><th scope="col">Name</th><th scope="col">Type</th><th scope="col">What it is</th></tr></thead>
    <tbody>
      <tr><th scope="row"><code>things</code></th><td>list</td><td>All things with their drawers, after the move.</td></tr>
    </tbody>
  </table></div>
  </section>
  <section>
  <h5>Expected result</h5>
  <p>Both lists as they have to be. Compare them with yours.</p>
  </section>
  </ui-parts>
  <h4>Where it was tried</h4>
  <ul class="ui-observations">
    <li>
      <p><wa-badge variant="success">Passed</wa-badge> <strong>On a desktop</strong>, <time datetime="2026-12-04">4 December 2026</time></p>
      <p>Example program 1.1, desktop, version 1.1.0 of the files. Both lists agree after the move.</p>
      <ul>
        <li><strong>Low:</strong> The drawers are not sorted by name.</li>
      </ul>
    </li>
    <li>
      <p><wa-badge variant="danger">Failed</wa-badge> <strong>On a phone</strong>, <time datetime="2026-12-05">5 December 2026</time></p>
      <p>Example program 1.1, phone, version 1.1.0 of the files. The thing was moved in one list only.</p>
      <ul>
        <li><strong>High:</strong> The plane lies in two drawers.</li>
        <li><strong>Medium:</strong> No message says that something went wrong.</li>
      </ul>
    </li>
    <li>
      <p><wa-badge variant="warning">Error</wa-badge> <strong>With an old program</strong>, <time datetime="2026-11-13">13 November 2026</time></p>
      <p>Example program 1.0, desktop, version 1.0.0 of the files. The program stopped while it read the files.</p>
      <ul>
        <li><strong>High:</strong> An empty line at the end is not understood.</li>
      </ul>
    </li>
  </ul>
  <h4>How to use it</h4>
  <ol>
    <li>Download the newest version and unpack it into a folder of its own.</li>
    <li>Read read-me.txt first.</li>
    <li>Move the plane, and compare with expected.json.</li>
  </ol>
  <h4>Read more</h4>
  <ul>
    <li><a href="index.html#/dictionary">Dictionary</a>: The words that are used here.</li>
    <li><a href="index.html#/from-source-to-view">From source to view</a>: Why data is checked before it is shown.</li>
  </ul>
</section>
<!-- end of what tools/solution.py made -->
```

## The data behind it

The block is made from one JSON file, which keeps the contract solution/1. The tool tools/solution.py measures the real files, so size and SHA-256 are never typed by hand. What is not known is left out together with its heading.

Shown live, with JavaScript: https://cprima-resources.github.io/pages-template/#/example-to-download
