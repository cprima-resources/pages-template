# Footer: minimal

One line, for redirects and the pages behind a QR code.

Use: `<site-footer variant="minimal">; the layout minimal chooses it by itself`

- solarized-orange is reserved for the header; a footer has none.
- It repeats no navigation.
- Declare the repository public or private in footer.json of the website; it is never guessed. With private, do not name it.
- Type nothing into the page; change the default with footer.json of the website, or with JSON in the element.

Files: https://assets.cprima.net/ui/0.1.0-alpha.1/footer.js, https://assets.cprima.net/ui/0.1.0-alpha.1/footer-data.js, https://assets.cprima.net/ui/0.1.0-alpha.1/footer.css. All of them are part of https://assets.cprima.net/ui/0.1.0-alpha.1/ui.js and ui.css.

One line, for pages that only send people on: redirects, and the pages behind a QR code.

## One line

Whose it is, the licence, the version, and whom to ask.

```html
<site-footer level="3" variant="minimal"></site-footer>
```

## For a private repository

No link to the source.

```html
<site-footer level="3" variant="minimal"><script type="application/json">
{
  "schemaVersion": 1,
  "repository": {
    "visibility": "private",
    "url": null
  }
}
</script></site-footer>
```

Open the minimal page that ends with it

Shown live, with JavaScript: https://cprima-resources.github.io/pages-template/#/footer-minimal
