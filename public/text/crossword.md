# Crossword

Use it for: words and time. Not for: teaching facts.

Use: `<ui-crossword src="data.json"> with words: answer, clue, row, col, direction`

- Every run of letters has to be one of the words; otherwise nothing is drawn.

Files: https://assets.cprima.net/ui/0.1.0-alpha.1/games.js, https://assets.cprima.net/ui/0.1.0-alpha.1/puzzles.js, https://assets.cprima.net/ui/0.1.0-alpha.1/press.css. All of them are part of https://assets.cprima.net/ui/0.1.0-alpha.1/ui.js and ui.css.

Words that cross, with clues across and down. The arrow keys go from cell to cell; a clue leads to its first cell.

## In the workshop

Check says how many cells are wrong, and crosses them out.

```html
<ui-crossword src="fixtures/games/crossword.json" id="cross"></ui-crossword>
```

## Words that do not fit

Where two words need different letters, nothing is drawn.

```html
<ui-crossword id="cross-wrong"></ui-crossword>
<script type="module">
  import "ui";
  document.getElementById("cross-wrong").data = {
    title: "Two words", summary: "They cross in a cell that cannot hold both letters.",
    words: [{ answer: "CAT", clue: "It purrs", row: 0, col: 0, direction: "across" }, { answer: "DOG", clue: "It barks", row: 0, col: 0, direction: "down" }],
  };
</script>
```

Shown live, with JavaScript: https://cprima-resources.github.io/pages-template/#/crossword
