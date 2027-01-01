# Git graph

Use it for: how a history came to its present state, with branches and merges. Not for: who did how much, or a list of changes for readers.

Use: `<ui-commits src="commits.json" param="commit" filter-param="filter">, data as the contract commits/1 (contracts/commits.schema.json)`

- A branch stays in its lane, and a free lane is used again.
- No line runs through the dot of another commit.
- What does not fit the filter becomes quiet; it is never removed, because the lines would lead nowhere.
- Lanes in solarized-blue, solarized-magenta, solarized-violet and the quiet text colour; never solarized-orange. Branches are named, so nobody needs the colours.

Files: https://assets.cprima.net/ui/0.1.0-alpha.1/commits.js, https://assets.cprima.net/ui/0.1.0-alpha.1/lanes.js, https://assets.cprima.net/ui/0.1.0-alpha.1/commits.css, https://assets.cprima.net/ui/0.1.0-alpha.1/filter.js, https://assets.cprima.net/ui/0.1.0-alpha.1/filter.css, https://assets.cprima.net/ui/0.1.0-alpha.1/view.js, https://assets.cprima.net/ui/0.1.0-alpha.1/contracts.js, https://assets.cprima.net/ui/0.1.0-alpha.1/util.js. All of them are part of https://assets.cprima.net/ui/0.1.0-alpha.1/ui.js and ui.css.

A history of commits with its branches: every branch has a lane, and the lines say what came from where.

## Forty commits

```html
= 20261101, or just a word." layout="stack">
<ui-commits id="history" src="fixtures/data/git-history.json" param="commit" filter-param="commits" max-height="36rem"></ui-commits>
```

## What the signs mean

- A full dot is a commit, an empty one a merge, a square a beginning, and the large ring is the commit that is checked out.

- Round names are branches, dashed ones tags. So nobody needs the colours.

- The branch that is checked out has the first lane. A branch keeps its lane for its whole life; then the lane is free for another.

- A short dashed line downwards: the parent is not in the file.

## Keys

| Key | What it does |
| --- | --- |
| ↑ ↓ | the commit above or below |
| → ← | along the line: to the parent, to a child |
| Home End Page ↑ Page ↓ | the newest, the oldest, a screen further |

## Inside VS Code

The same element, with the colours of the editor. Below 400 pixels of width only the lines and the message are left; the rest stands in the details.

```html
<editor-frame title="Git graph in VS Code" src="patterns/git-graph-view.html" place="panel" without-state></editor-frame>
```

## Data of your own

In the repository, write its history to a file:

git:

```html
git log --all --date-order --decorate=full --numstat --format="%x1e%H%x1f%P%x1f%an%x1f%aI%x1f%D%x1f%B%x1f" > history.txt
```

Then make the data from it with the tool of this website, tools/commits.py. Names of authors go into the file, their addresses do not.

The converter:

```html
python tools/commits.py history.txt "History of mill" > commits.json
```

The file keeps the contract commits/1. Every commit stands above its parents; `--date-order` sees to that. 5000 commits are the most.

Shown live, with JavaScript: https://cprima-resources.github.io/pages-template/#/git-graph
