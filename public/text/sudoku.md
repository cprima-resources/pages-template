# Sudoku

Use it for: numbers and time. Not for: calculating.

Use: `<ui-sudoku src="data.json"> with puzzle: 81 signs, a dot for an empty cell`

- Refused unless there is exactly one solution.

Files: https://assets.cprima.net/ui/0.1.0-alpha.1/games.js, https://assets.cprima.net/ui/0.1.0-alpha.1/puzzles.js, https://assets.cprima.net/ui/0.1.0-alpha.1/press.css. All of them are part of https://assets.cprima.net/ui/0.1.0-alpha.1/ui.js and ui.css.

Nine by nine cells. A sudoku with more than one solution is refused.

## One solution

Given numbers are bold, your own are not.

```html
<ui-sudoku src="fixtures/games/sudoku.json" id="sudoku-first"></ui-sudoku>
```

## Not enough numbers

This one has many solutions, so it is none.

```html
<ui-sudoku id="sudoku-wrong"></ui-sudoku>
<script type="module">
  import "ui";
  document.getElementById("sudoku-wrong").data = { title: "Nearly empty", summary: "One number is not enough.", puzzle: "1" + ".".repeat(80) };
</script>
```

Shown live, with JavaScript: https://cprima-resources.github.io/pages-template/#/sudoku
