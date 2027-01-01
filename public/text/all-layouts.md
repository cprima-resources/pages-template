# All layouts

A layout has a permanent name. A page says which one it follows, and stylesheets, scripts and tests can rely on it.

## Use one

The names in a page:

```html
<html data-layout="webpage">
  <body>
    <header data-region="header">...</header>
    <main data-region="main">...</main>
    <footer data-region="footer"><site-footer></site-footer></footer>
  </body>
</html>
```

Shown live, with JavaScript: https://cprima-resources.github.io/pages-template/#/all-layouts
