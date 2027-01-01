# Header

The same header on every page: name, links, search, width, theme.

Use: `window.site says once what stands in it; <site-header></site-header> in every page`

- Every page of a website shows the same header. Slides and minimal pages have none.
- Where a choice has no effect, the switcher stays in its place and says why.

Files: https://assets.cprima.net/ui/0.1.0-alpha.1/header.js, https://assets.cprima.net/ui/0.1.0-alpha.1/shell.js, https://assets.cprima.net/ui/0.1.0-alpha.1/layouts.css. All of them are part of https://assets.cprima.net/ui/0.1.0-alpha.1/ui.js and ui.css.

One header for all pages of a website. What stands in it is written once; every page has the same.

## On a page to read

Name, links, search, width and theme, always in this order.

```html
<iframe src="patterns/webpage.html" title="The header on a page to read" style="width: 100%; height: 12rem; border: 1px solid var(--theme-border)"></iframe>
```

## On a tool

The workbench always fills the window. The width switcher stays in its place and says so.

```html
<iframe src="patterns/workbench.html" title="The header on the workbench" style="width: 100%; height: 12rem; border: 1px solid var(--theme-border)"></iframe>
```

Once for the website, in the head of every page:

```html
<script>
  window.site = {
    root: new URL(".", document.currentScript.src).href,
    name: "Name", icon: "shapes", home: "index.html",
    links: { Home: "index.html", Articles: "articles.html" },
    band: { icon: "flask", text: "Alpha version.", link: "Report something", href: "contact.html" },
    search: "site.js",
  };
</script>
```

Slides and minimal pages have no header. Without JavaScript a link to the start page stands in its place.

Shown live, with JavaScript: https://cprima-resources.github.io/pages-template/#/header
