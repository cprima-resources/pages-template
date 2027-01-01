# Picture with marks

Lays dimming, rectangles and highlights over a picture. They are data; the pixels stay unmarked. Draft.

Use: `<ui-annotated></ui-annotated>, then annotated.show({ src, alt, width, height, annotations }); for a picture that carries its marks in itself: <ui-marked-picture src="picture.png" schema="schema.json">, on a slide with data-steps`

- On a slide the words stand beside the picture and cover nothing.
- A picture without metadata is shown as it is, and the page says so.
- Dimming hides nothing. Private data must be removed from the pixels.
- The mask layer lies below the drawing layer; holes never touch the drawing.
- Every mark with a meaning has a label in words.

Files: https://assets.cprima.net/ui/0.1.0-alpha.1/slide-pictures.js, https://assets.cprima.net/ui/0.1.0-alpha.1/slide-pictures.css, https://assets.cprima.net/ui/0.1.0-alpha.1/annotated.js, https://assets.cprima.net/ui/0.1.0-alpha.1/patterns.css. All of them are part of https://assets.cprima.net/ui/0.1.0-alpha.1/ui.js and ui.css.

Dimming, rectangles and highlights that lie over a picture. They are data; the pixels stay as they are.

## A dialog in focus

Each kind of mark can be switched off.

```html
<ui-annotated id="annotated"></ui-annotated>
<script type="module">
  import "ui";
  document.getElementById("annotated").show({
    src: "fixtures/screenshots/dialog-1.0.0.png", alt: "Made-up dialog: Remove this item?", width: 960, height: 540,
    annotations: [
      { kind: "dim", strength: 0.7, holes: [{ shape: "rounded-rectangle", box: { x: 256, y: 146, width: 448, height: 228 } }] },
      { kind: "highlight", box: { x: 284, y: 172, width: 210, height: 38 }, role: "accent" },
      { kind: "rectangle", box: { x: 550, y: 300, width: 128, height: 46 }, label: "Cannot be undone", role: "danger" },
    ],
  });
</script>
```

Dimming hides nothing. Everyone can switch it off and see what is below. Private data must be removed from the pixels.

## On a slide

These marks are not written in the page: the pictures carry them in themselves, and the page reads them. The words stand beside the picture, where they cover nothing. The last picture carries no marks, and says so. The switch shows the same content as slides.

### What is new in the table

### Before you press the button

### A picture without marks

Shown live, with JavaScript: https://cprima-resources.github.io/pages-template/#/picture-with-marks
