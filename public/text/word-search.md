# Word search

Use it for: learning how words are written. Not for: testing knowledge.

Use: `<ui-word-search src="data.json"> with letters and words`

- Every word stands there exactly once.

Files: https://assets.cprima.net/ui/0.1.0-alpha.1/games.js, https://assets.cprima.net/ui/0.1.0-alpha.1/puzzles.js, https://assets.cprima.net/ui/0.1.0-alpha.1/press.css. All of them are part of https://assets.cprima.net/ui/0.1.0-alpha.1/ui.js and ui.css.

Words hidden among letters. Choose the first and the last letter of a word, by pointing or with the arrow keys and Enter.

## Eight things

Found words are marked in the letters and in the list.

```html
<ui-word-search src="fixtures/games/word-search.json" id="letters"></ui-word-search>
```

Shown live, with JavaScript: https://cprima-resources.github.io/pages-template/#/word-search
