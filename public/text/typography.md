# Typography

Linux Libertine for text, Linux Biolinum for headings and controls, Noto Sans Mono for code.

## The typefaces

Linux LibertineLong text. Italic, bold, bold italic.Käse, Öl, Übung, Straße. 0123456789

Linux BiolinumHeadings, controls, tables. Italic, bold.Käse, Öl, Übung, Straße. 0123456789

Noto Sans Mono`const place = "drawer 4"; // 0O 1lI`

ՍՈՆԱArmenian letters are in none of the three. They come from Sylfaen, Noto Serif Armenian, or what the device has.

The files come from assets.cprima.net, with their licences beside them.

## Headings

One first-level heading per page, then without leaving a level out.

```html
<div class="headings">
  <strong class="wa-heading-3xl">Largest heading</strong>
  <strong class="wa-heading-2xl">Heading of a page</strong>
  <strong class="wa-heading-xl">Heading of a section</strong>
  <strong class="wa-heading-l">Heading of a part</strong>
  <strong class="wa-heading-m">Small heading</strong>
</div>
<style>.headings strong { display: block; margin-bottom: .75rem; }</style>
```

## Text

Running text is Linux Libertine; captions are for remarks.

```html
<p class="ui-lead">Large body text introduces a page and says in one sentence what it is about.</p>
<p>Ordinary body text is for everything that is really read. Keep lines below about 75 characters.</p>
<p class="wa-body-s">Small body text suits side remarks.</p>
<p class="wa-caption-m">A caption is quieter and goes below pictures and fields.</p>
```

## Inside a line

Each of these has a meaning, not only a look.

```html
<p>
  <strong>Important</strong>, <em>stressed</em>, <mark>marked</mark>, <del>removed</del> and <ins>added</ins>,
  <small>small print</small>, <abbr title="for example">e.g.</abbr>, H<sub>2</sub>O, 20 m<sup>2</sup>,
  press <kbd>Ctrl</kbd> + <kbd>S</kbd>, and a <a href="#/typography">link</a>.
</p>
```

Shown live, with JavaScript: https://cprima-resources.github.io/pages-template/#/typography
