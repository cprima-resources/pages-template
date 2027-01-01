# Footer: technical

Project, resources and information in columns, then owner, licence and version; for engineering tools, demos and explainers.

Use: `<footer data-region="footer"><site-footer></site-footer></footer>; the layout of the page chooses this kind`

- solarized-orange is reserved for the header; a footer has none.
- It repeats no navigation.
- Declare the repository public or private in footer.json of the website; it is never guessed. With private, do not name it.
- Type nothing into the page; change the default with footer.json of the website, or with JSON in the element.
- It is not fixed: below the content on a long page, at the lower edge of the window on a short one.

Files: https://assets.cprima.net/ui/0.1.0-alpha.1/footer.js, https://assets.cprima.net/ui/0.1.0-alpha.1/footer-data.js, https://assets.cprima.net/ui/0.1.0-alpha.1/footer.css. All of them are part of https://assets.cprima.net/ui/0.1.0-alpha.1/ui.js and ui.css.

Where a page comes from, whose it is, which version it is, and whom to ask. For engineering tools, demos and explainers; this website ends with it.

## A public repository

The file of the website declares it public, and the links to it appear.

```html
<site-footer level="3" variant="technical"></site-footer>
```

## A private repository

Declared private and not named: no source, no place to report.

```html
<site-footer level="3" variant="technical"><script type="application/json">
{
  "schemaVersion": 1,
  "repository": {
    "visibility": "private",
    "url": null
  },
  "license": {
    "name": "Apache-2.0",
    "href": "https://www.apache.org/licenses/LICENSE-2.0"
  }
}
</script></site-footer>
```

What is not decided yet is marked with a dashed line, and a release with such a mark fails its check. How a website changes its footer stands on the page Footer.

Shown live, with JavaScript: https://cprima-resources.github.io/pages-template/#/footer-technical
