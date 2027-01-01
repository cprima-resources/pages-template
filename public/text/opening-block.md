# Opening block

Begins a page: a block between two lines in the brand colour, or a block filled with it.

Use: `<div class="ui-opening"> or <div class="ui-title-block"> with a heading, a sentence and perhaps links`

- Once per page, at the top.

Files: https://assets.cprima.net/ui/0.1.0-alpha.1/brand.css. All of them are part of https://assets.cprima.net/ui/0.1.0-alpha.1/ui.js and ui.css.

How a page begins: a block between two lines in the brand colour, or a block filled with it.

## Between two lines

For a website with one subject.

```html
<div class="ui-opening">
  <h2>Order in the workshop</h2>
  <p>Every tool has one place, and the place has a name.</p>
</div>
```

## Filled, with a line below

For documentation. The line is solarized-yellow (#b58900); the text is white (#ffffff).

```html
<div class="ui-title-block">
  <h2>Workshop manual</h2>
  <p>How the list of tools is kept</p>
  <ul><li><a href="#/opening-block">Home</a></li><li><a href="#/opening-block">Places</a></li><li><a href="#/opening-block">Labels</a></li></ul>
</div>
```

Shown live, with JavaScript: https://cprima-resources.github.io/pages-template/#/opening-block
