# Footer: extended

Words about the product, then the technical footer; for marketing and product websites.

Use: `<site-footer variant="extended">, and "note" for the words; the layouts landing and pricing choose it by themselves`

- solarized-orange is reserved for the header; a footer has none.
- It repeats no navigation.
- Declare the repository public or private in footer.json of the website; it is never guessed. With private, do not name it.
- Type nothing into the page; change the default with footer.json of the website, or with JSON in the element.

Files: https://assets.cprima.net/ui/0.1.0-alpha.1/footer.js, https://assets.cprima.net/ui/0.1.0-alpha.1/footer-data.js, https://assets.cprima.net/ui/0.1.0-alpha.1/footer.css. All of them are part of https://assets.cprima.net/ui/0.1.0-alpha.1/ui.js and ui.css.

For marketing and product websites: a few words about the product, then the technical footer.

## With words about the product

The words are the note.

```html
<site-footer level="3" variant="extended"><script type="application/json">
{
  "schemaVersion": 1,
  "note": "Tidy is an invented product. Nothing can be bought here."
}
</script></site-footer>
```

## For a private repository

The words stay, and the group “Project” is gone.

```html
<site-footer level="3" variant="extended"><script type="application/json">
{
  "schemaVersion": 1,
  "note": "Tidy is an invented product.",
  "repository": {
    "visibility": "private",
    "url": null
  }
}
</script></site-footer>
```

Open the landing page that ends with it

Shown live, with JavaScript: https://cprima-resources.github.io/pages-template/#/footer-extended
