# Footer: attribution

The name of the work, owner, licence and version in one line; for slides.

Use: `<footer data-region="footer" class="ui-slide-bar"><site-footer>, and "note" for the name of the work; the layout presentation chooses this kind`

- solarized-orange is reserved for the header; a footer has none.
- It repeats no navigation.
- Declare the repository public or private in footer.json of the website; it is never guessed. With private, do not name it.
- Type nothing into the page; change the default with footer.json of the website, or with JSON in the element.

Files: https://assets.cprima.net/ui/0.1.0-alpha.1/footer.js, https://assets.cprima.net/ui/0.1.0-alpha.1/footer-data.js, https://assets.cprima.net/ui/0.1.0-alpha.1/footer.css. All of them are part of https://assets.cprima.net/ui/0.1.0-alpha.1/ui.js and ui.css.

For slides and other works that are shown elsewhere: the name of the work, whose it is, and the licence.

## Name of the work

On slides, the number of the slide stands beside it.

```html
<site-footer level="3" variant="attribution"><script type="application/json">
{
  "schemaVersion": 1,
  "note": "Slides that can be read"
}
</script></site-footer>
```

## With another owner

A work of somebody else names its owner.

```html
<site-footer level="3" variant="attribution"><script type="application/json">
{
  "schemaVersion": 1,
  "note": "A guest talk",
  "identity": {
    "name": "Mill and Partners",
    "url": "https://example.org/"
  },
  "repository": {
    "visibility": "private",
    "url": null
  }
}
</script></site-footer>
```

Open the slides that end with it

Shown live, with JavaScript: https://cprima-resources.github.io/pages-template/#/footer-attribution
