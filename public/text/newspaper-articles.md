# Newspaper articles

Front page, section fronts and articles: nameplate, folio line, lead story, side column, columns, pull quote, notice.

Use: `<html data-layout="newspaper">, then startNewspaper({ issue: "issue.json" })`

- One dominant story; everything else is clearly smaller.
- Several columns only where a whole column can be seen at once; on a phone one column in reading order.
- The text says its language; filler is marked as Latin.

Files: https://assets.cprima.net/ui/0.1.0-alpha.1/newspaper.js, https://assets.cprima.net/ui/0.1.0-alpha.1/newspaper.css. All of them are part of https://assets.cprima.net/ui/0.1.0-alpha.1/ui.js and ui.css.

A newspaper for trying the typefaces with long texts. Every article is a small file of its own; to put a real one in its place, change the file.

## Front page

One dominant story, a column beside it, smaller stories below.

```html
<wa-zoomable-frame src="patterns/newspaper.html" zoom="0.5" title="The front page" style="aspect-ratio: 4 / 3"></wa-zoomable-frame>
```

## An article on a phone

One column, in reading order.

```html
<iframe src="patterns/newspaper.html#/article/opinion" title="An article on a phone" style="width: 100%; max-width: 22rem; height: 36rem; border: 1px solid var(--theme-border)"></iframe>
```

An article:

```html
{
  "id": "lead", "lang": "en",
  "kicker": "Town", "headline": "The bridge opens", "deck": "One sentence more.", "author": "Name",
  "picture": { "src": "bridge.jpg", "width": 1600, "height": 900, "alt": "The bridge in the morning", "caption": "What is to be seen." },
  "body": [
    "A paragraph.",
    { "quote": "A sentence from the text." },
    { "heading": "Part two" },
    { "notice": { "title": "In short", "text": "A few words." } },
    { "chart": { "element": "ui-bars", "src": "visits.json" } }
  ]
}
```

The sample texts are Latin filler. A script writes them from fixed seeds, and they say that they are Latin, so that a screen reader and the hyphenation treat them rightly. Search engines are asked to leave them out. Several columns stand only where a whole column can be seen at once, so nobody has to scroll up to read on. Printed, the article has three columns and no navigation.

Shown live, with JavaScript: https://cprima-resources.github.io/pages-template/#/newspaper-articles
