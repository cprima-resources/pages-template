# Application shell

Header, sidebar, main, outline and footer of a page. On a narrow screen the sidebar opens from a menu button.

Use: `<html data-layout="documentation"> and data-region on <header>, <nav>, <main>, <aside>, <footer>`

- Use the elements header, nav, main, aside and footer; data-region does not replace them.
- Put a link with the class ui-skip first in the body.
- White (#ffffff) text on the brand colour; solarized-base3 (#fdf6e3) only for large or bold text.

Files: https://assets.cprima.net/ui/0.1.0-alpha.1/shell.js, https://assets.cprima.net/ui/0.1.0-alpha.1/layouts.css. All of them are part of https://assets.cprima.net/ui/0.1.0-alpha.1/ui.js and ui.css.

Header, sidebar, main, outline and footer. This website stands in it; make the window narrow to see the menu button.

## On a wide screen

A whole page in a frame, made smaller.

```html
<wa-zoomable-frame src="patterns/documentation.html" zoom="0.5" title="The application shell" style="aspect-ratio: 16 / 9"></wa-zoomable-frame>
```

## On a phone

The sidebar opens from the menu button. Escape and choosing an entry close it.

```html
<iframe src="patterns/documentation.html" title="The application shell on a phone" style="width: 100%; max-width: 22rem; height: 32rem; border: 1px solid var(--theme-border)"></iframe>
```

The parts of the shell:

```html
<html data-layout="documentation">
<body>
  <a class="ui-skip" href="#main">Skip to the content</a>
  <site-header></site-header><noscript><a href="index.html">Name</a></noscript>
  <nav data-region="sidebar" aria-label="All pages">...</nav>
  <main id="main" data-region="main">...</main>
  <aside data-region="aside" aria-label="Outline">...</aside>
  <footer data-region="footer"><site-footer></site-footer></footer>
</body>
</html>
```

Shown live, with JavaScript: https://cprima-resources.github.io/pages-template/#/application-shell
