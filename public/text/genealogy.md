# Genealogy

Who descends from whom: one origin, its children, and their children.

Use: `<ui-genealogy src="data.json"></ui-genealogy> or element.data = { title, summary, origin: { name, years, note, ended, children } }`

- Each member has one parent.
- What has ended is said in words.

Files: https://assets.cprima.net/ui/0.1.0-alpha.1/artifacts.js, https://assets.cprima.net/ui/0.1.0-alpha.1/newspaper.css. All of them are part of https://assets.cprima.net/ui/0.1.0-alpha.1/ui.js and ui.css.

Who descends from whom: one origin, its children, and their children.

## Ten programs

A line that has ended says so in words.

```html
<ui-genealogy src="fixtures/data/genealogy.json"></ui-genealogy>
```

## Rules

- Each member has one parent. When two lines come together again, use a git graph.

- What has ended is said in words; the dashed line only repeats it.

- More than 60 members are refused with a sentence.

Shown live, with JavaScript: https://cprima-resources.github.io/pages-template/#/genealogy
