# Choices

Choose several things, one of a few, or a place on a scale.

## Checkboxes

Any number of them.

```html
<label><input type="checkbox" checked> Bread</label>
<label><input type="checkbox"> Milk</label>
<label><input type="checkbox" disabled> Sold out</label>
```

## Radio buttons

Exactly one; the same name makes them a group.

```html
<label><input type="radio" name="native-size" checked> Small</label>
<label><input type="radio" name="native-size"> Medium</label>
<label><input type="radio" name="native-size"> Large</label>
```

## Scale and colour

```html
<label>Volume <input type="range" min="0" max="10" value="6"></label>
<label>Colour <input type="color" value="#268bd2"></label>
```

Shown live, with JavaScript: https://cprima-resources.github.io/pages-template/#/choices
