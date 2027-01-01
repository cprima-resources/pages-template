# Slide deck

A deck of slides with the themes of the website, speaker notes and printing. Uses the self-hosted Reveal.js.

Use: `<html data-layout="presentation">, <main data-region="main" class="reveal"><div class="slides"><section id="start">...</section></div></main>, then startSlides()`

- Every slide has an id; it is its address.
- Headings have a line in the brand colour. Only the title slide and section slides are filled with it, with white (#ffffff) text.
- One thought per slide.

Files: https://assets.cprima.net/ui/0.1.0-alpha.1/slides.js, https://assets.cprima.net/ui/0.1.0-alpha.1/slides.css

A deck with the themes of the website, an address for every slide, speaker notes and printing. It uses a copy of Reveal.js that web-assets serves itself.

## A whole deck

Click into it, then use the arrow keys.

```html
<iframe src="patterns/presentation.html" title="Example deck" style="width: 100%; aspect-ratio: 16 / 9.8; border: 1px solid var(--theme-border)"></iframe>
```

## One slide of it

The address names the slide.

```html
<iframe src="patterns/presentation.html#/table" title="One slide" style="width: 100%; aspect-ratio: 16 / 9.8; border: 1px solid var(--theme-border)"></iframe>
```

A deck:

```html
<html data-layout="presentation">
<body>
  <main data-region="main" class="reveal"><div class="slides">
    <section id="title" class="ui-slide-title"><h1>Title</h1></section>
    <section id="first"><h2>One thought</h2><p>...</p><aside class="notes">For the speaker</aside></section>
  </div></main>
  <footer data-region="footer" class="ui-slide-bar"><span>Title</span><theme-switcher></theme-switcher></footer>
  <script type="module">
    import { startSlides } from "https://assets.cprima.net/ui/0.1.0-alpha.1/ui.js";
    startSlides();
  </script>
</body>
</html>
```

Keys: arrows move, S opens the notes, Esc the overview. To print or save as PDF, add `?print-pdf` before the `#` of the address and print the page.

Shown live, with JavaScript: https://cprima-resources.github.io/pages-template/#/slide-deck
