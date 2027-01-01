# Photo essay

Use it for: a story told in pictures, in order. Not for: pictures to choose from.

Use: `<ol class="ui-photo-essay"> with <li class="ui-wide">, <li class="ui-half"> or <li>, each with a photograph`

- The order is part of the story.
- It is not the gallery.

Files: https://assets.cprima.net/ui/0.1.0-alpha.1/press.css. All of them are part of https://assets.cprima.net/ui/0.1.0-alpha.1/ui.js and ui.css.

Several pictures that tell one story, in an order that is numbered. Large and small ones change; it is not a gallery to choose from.

## A day in the yard

Wide, half and third. On a phone they stand below each other.

```html
<ol class="ui-photo-essay" id="essay">
  <li class="ui-wide"><figure class="ui-photo" style="--ratio: 16/7"><ui-art kind="engraving" seed="dawn" ratio="16/7" alt="A sun over ruled hills"></ui-art><figcaption><span>Early, before anybody is there.</span> <small>Picture: drawn by a script</small></figcaption></figure></li>
  <li class="ui-half"><figure class="ui-photo" style="--ratio: 4/3"><ui-art kind="trees" seed="gate" ratio="4/3" alt="A bare tree"></ui-art><figcaption><span>The tree at the gate.</span> <small>Picture: drawn by a script</small></figcaption></figure></li>
  <li class="ui-half"><figure class="ui-photo" style="--ratio: 4/3"><ui-art kind="contours" seed="floor" ratio="4/3" alt="Lines like grain in wood"></ui-art><figcaption><span>The grain of the first board.</span> <small>Picture: drawn by a script</small></figcaption></figure></li>
  <li><figure class="ui-photo" style="--ratio: 1/1"><ui-art kind="circles" seed="chips" ratio="1/1" alt="Circles of many sizes"></ui-art><figcaption><span>Chips on the floor.</span> <small>Picture: drawn by a script</small></figcaption></figure></li>
  <li><figure class="ui-photo" style="--ratio: 1/1"><ui-art kind="pieces" seed="cuts" ratio="1/1" alt="A sheet cut into pieces"></ui-art><figcaption><span>What is left over.</span> <small>Picture: drawn by a script</small></figcaption></figure></li>
  <li><figure class="ui-photo" style="--ratio: 1/1"><ui-art kind="tiles" seed="floor2" ratio="1/1" alt="Bands of quarter circles"></ui-art><figcaption><span>The tiles at the door.</span> <small>Picture: drawn by a script</small></figcaption></figure></li>
</ol>
```

Shown live, with JavaScript: https://cprima-resources.github.io/pages-template/#/photo-essay
