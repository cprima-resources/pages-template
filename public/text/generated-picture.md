# Generated picture

Eight kinds of drawings from a word; the same word gives the same picture.

Use: `<ui-art kind="engraving" seed="word" ratio="3/2" alt="..."></ui-art>`

- A picture that means something has a description; without one it counts as decoration.

Files: https://assets.cprima.net/ui/0.1.0-alpha.1/art.js, https://assets.cprima.net/ui/0.1.0-alpha.1/newspaper.css. All of them are part of https://assets.cprima.net/ui/0.1.0-alpha.1/ui.js and ui.css.

A picture from a word: the same word always draws the same picture. The colours come from the theme.

## Eight kinds

They stand in for photographs, and need no file.

```html
<div class="ui-gallery" id="art-kinds">
  <figure><ui-art kind="engraving" seed="one" ratio="4/3" alt="A sun over ruled hills"></ui-art><figcaption>Sun and hills</figcaption></figure>
  <figure><ui-art kind="flow" seed="one" ratio="4/3" alt="Strands that turn slowly"></ui-art><figcaption>Flow field</figcaption></figure>
  <figure><ui-art kind="tiles" seed="one" ratio="4/3" alt="Bands of quarter circles"></ui-art><figcaption>Quarter-circle tiles</figcaption></figure>
  <figure><ui-art kind="circles" seed="one" ratio="4/3" alt="Circles of many sizes, close together"></ui-art><figcaption>Packed circles</figcaption></figure>
  <figure><ui-art kind="trees" seed="one" ratio="4/3" alt="A bare tree"></ui-art><figcaption>Trees</figcaption></figure>
  <figure><ui-art kind="contours" seed="one" ratio="4/3" alt="Contour lines of hills"></ui-art><figcaption>Contour lines</figcaption></figure>
  <figure><ui-art kind="pieces" seed="one" ratio="4/3" alt="A sheet cut into pieces"></ui-art><figcaption>Cut sheet</figcaption></figure>
  <figure><ui-art kind="seeds" seed="one" ratio="4/3" alt="Dots that grow from the middle outwards"></ui-art><figcaption>Seed head</figcaption></figure>
</div>
```

## Your own word

Type something: the picture follows.

```html
<label>Word <input type="text" id="art-seed" value="sona" maxlength="40"></label>
<ui-art kind="contours" seed="sona" ratio="5/2" alt="Contour lines made from your word" id="art-own"></ui-art>
<script>
  document.getElementById("art-seed").addEventListener("input", (event) => document.getElementById("art-own").setAttribute("seed", event.target.value));
</script>
```

Shown live, with JavaScript: https://cprima-resources.github.io/pages-template/#/generated-picture
