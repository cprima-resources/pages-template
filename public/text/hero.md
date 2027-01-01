# Hero

The start of a product page: what it is, for whom, and one main action.

Use: `<section class="ui-hero"><div><h1>...</h1><p>...</p></div><img ...></section>`

- One main action; a second one is a plain link.

Files: https://assets.cprima.net/ui/0.1.0-alpha.1/marketing.css. All of them are part of https://assets.cprima.net/ui/0.1.0-alpha.1/ui.js and ui.css.

The first thing on a product page: what it is, for whom, and one main action.

## With a picture

```html
<section class="ui-hero">
  <div>
    <h2>Know where everything is</h2>
    <p>Tidy Shelf is a list of the things in your workshop, and of the place where each one belongs.</p>
    <div class="ui-hero-actions"><wa-button variant="brand" size="l">Try it</wa-button><a href="#/price-tiers">See the prices</a></div>
  </div>
  <img src="images/hills.svg" width="800" height="450" alt="Green hills in the morning">
</section>
```

## Words only

```html
<section class="ui-hero"><div>
  <h2>One list for the whole workshop</h2>
  <p>Write a thing down once, and find it every time.</p>
  <wa-button variant="brand" size="l">Try it</wa-button>
</div></section>
```

Shown live, with JavaScript: https://cprima-resources.github.io/pages-template/#/hero
