# Transcript

Who said what, and when.

Use: `<ol class="ui-transcript"><li><p><time>03:17</time> <strong>Name</strong></p><p>...</p></li></ol>; data-kind is machine or gap`

- What was left out is marked as a gap.
- A program is called a program.

Files: https://assets.cprima.net/ui/0.1.0-alpha.1/newspaper.css. All of them are part of https://assets.cprima.net/ui/0.1.0-alpha.1/ui.js and ui.css.

Who said what, and when.

## Fourteen minutes at night

People, a program, and a time of which nothing is known.

```html
<ol class="ui-transcript" aria-label="Talk in the workshop">
  <li><p><time>03:17</time> <strong>Orrin Vale</strong></p><p>The labels have stopped. The printer says nothing.</p></li>
  <li><p><time>03:19</time> <strong>Linnet Marsh</strong></p><p>The server still sends. I see forty labels waiting.</p></li>
  <li data-kind="machine"><p><time>03:20</time> <strong>File server</strong> <small>program</small></p><p><code>queue: 40 waiting, last answer 03:11</code></p></li>
  <li data-kind="gap"><p><time>03:20</time> to <time>03:31</time>: nothing was written down.</p></li>
  <li><p><time>03:31</time> <strong>Orrin Vale</strong></p><p>The cable was loose. It prints again.</p></li>
</ol>
```

## Rules

- Words stay as they were said. What was left out is marked as a gap.

- A program is called a program.

- For times and distances, use the incident timeline.

Shown live, with JavaScript: https://cprima-resources.github.io/pages-template/#/transcript
