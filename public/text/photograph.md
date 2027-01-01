# Photograph

Use it for: one moment that shows more than a sentence. Not for: decoration.

Use: `<figure class="ui-photo" style="--ratio: 3 / 2"> with a picture and <figcaption><span>caption</span> <small>credit</small>`

- Always a caption and a credit.

Files: https://assets.cprima.net/ui/0.1.0-alpha.1/press.css. All of them are part of https://assets.cprima.net/ui/0.1.0-alpha.1/ui.js and ui.css.

A picture, what it shows, and who made it. The proportions are fixed, so that nothing moves while it loads.

## Three to two

Caption at the left, credit at the right.

```html
<figure class="ui-photo" style="--ratio: 3/2"><ui-art kind="contours" seed="hill" ratio="3/2" alt="Contour lines of a hill"></ui-art><figcaption><span>The hill behind the workshop, seen from above.</span> <small>Picture: drawn by a script</small></figcaption></figure>
```

## Another shape

The proportions stand in --ratio.

```html
<figure class="ui-photo" style="--ratio: 21 / 9"><ui-art kind="trees" seed="row" ratio="21/9" alt="Bare trees in a row"></ui-art><figcaption><span>Trees at the edge of the yard.</span> <small>Picture: drawn by a script</small></figcaption></figure>
```

Shown live, with JavaScript: https://cprima-resources.github.io/pages-template/#/photograph
