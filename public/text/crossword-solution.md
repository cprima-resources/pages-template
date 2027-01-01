# Crossword solution

Use it for: checking the puzzle. Not for: the same page as the puzzle.

Use: `<ui-crossword src="data.json" solution>`

- The same file as the puzzle, so that the shapes agree.

Files: https://assets.cprima.net/ui/0.1.0-alpha.1/games.js, https://assets.cprima.net/ui/0.1.0-alpha.1/puzzles.js, https://assets.cprima.net/ui/0.1.0-alpha.1/press.css. All of them are part of https://assets.cprima.net/ui/0.1.0-alpha.1/ui.js and ui.css.

The filled grid, in exactly the shape of the puzzle. It comes from the same file.

## The solution

For the next issue, or the end of the page.

```html
<ui-crossword src="fixtures/games/crossword.json" id="cross-solution" solution></ui-crossword>
```

Shown live, with JavaScript: https://cprima-resources.github.io/pages-template/#/crossword-solution
