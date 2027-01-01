# Footer

The end of every page: one default for all websites, which a website and a page change only where they differ.

Use: `<footer data-region="footer"><site-footer></site-footer></footer>, and footer: "footer.json" in the site object of the header`

- Left out means inherited, a value replaces, null removes, a new id adds.
- Groups and links are named by id, never by their place.
- Repository and licence stand in the file of the website; the default never claims them.
- Who removes contact, Impressum or privacy gives the reason in "reasons".
- Write the finished footer into the pages when publishing: node tools/footer.mjs.

Files: https://assets.cprima.net/ui/0.1.0-alpha.1/footer.js, https://assets.cprima.net/ui/0.1.0-alpha.1/footer-data.js, https://assets.cprima.net/ui/0.1.0-alpha.1/footer.css. All of them are part of https://assets.cprima.net/ui/0.1.0-alpha.1/ui.js and ui.css.

Every website ends with the same footer without typing it. A website changes only what is different, and a single page may change it again.

## Default, change, result

The default of all websites, the file of this website, and what both make together.

```html
<div class="ui-footer-files">
  <section><h3>Default</h3><p><a id="footer-default-link">footer.json</a> of web-assets</p><ui-code id="footer-default" label="Default"></ui-code></section>
  <section><h3>Change</h3><p><a href="footer.json">footer.json</a> of this website</p><ui-code id="footer-change" label="Change"></ui-code></section>
  <section><h3>Result</h3><p>what the page shows</p><site-footer variant="technical" level="4" id="footer-result"></site-footer></section>
</div>
<script type="module">
  import "ui";
  const central = `${assets.address}/site/footer.json`;
  document.getElementById("footer-default-link").href = central;
  for (const [id, address] of [["footer-default", central], ["footer-change", "footer.json"]]) {
    const answer = await fetch(address);
    document.getElementById(id).code = answer.ok ? await answer.text() : `It cannot be read: answer ${answer.status}`;
  }
</script>
```

## What a change can say

Each group and each link has an id. A change names the id, and nothing else counts: not the place, and not the label. The examples below are changes of a single page; the file of a website says the same.

## Inherit

Nothing is said, so everything stays.

```html
<site-footer level="3" variant="technical"></site-footer>
```

## Replace

One link gets another label, and the contact gets an address. Both keep their place, and what is not named stays.

```html
<site-footer level="3" variant="technical"><script type="application/json">
{
  "schemaVersion": 1,
  "groups": {
    "resources": {
      "links": {
        "assets": {
          "label": "Themes and icons"
        }
      }
    },
    "information": {
      "links": {
        "contact": {
          "href": "https://example.org/contact"
        }
      }
    }
  }
}
</script></site-footer>
```

## Remove

null takes away a link, or a whole group.

```html
<site-footer level="3" variant="technical"><script type="application/json">
{
  "schemaVersion": 1,
  "groups": {
    "project": null,
    "resources": {
      "links": {
        "llms": null,
        "tokens": null
      }
    }
  }
}
</script></site-footer>
```

## Add, and put in order

An id that is not there yet adds something; it needs a label. “order” names what comes first, and the rest follows.

```html
<site-footer level="3" variant="technical"><script type="application/json">
{
  "schemaVersion": 1,
  "order": [
    "workshop",
    "information"
  ],
  "groups": {
    "workshop": {
      "label": "Workshop",
      "links": {
        "hours": {
          "label": "Opening hours",
          "href": "https://example.org/hours"
        }
      }
    },
    "resources": {
      "order": [
        "tokens"
      ]
    }
  }
}
</script></site-footer>
```

## Remove something required

Contact, Impressum and privacy may be removed, but the check before a release then asks for the reason. Here it is given.

```html
<site-footer level="3" variant="technical"><script type="application/json">
{
  "schemaVersion": 1,
  "groups": {
    "information": {
      "links": {
        "contact": null
      }
    }
  },
  "reasons": {
    "information.contact": "The Impressum names the address for questions."
  }
}
</script></site-footer>
```

## What happens with mistakes

- An unknown field, a wrong kind of value, an address that is not https, or an id to remove that is not there: the inherited value stays, the console of the browser says what is wrong, and the check of the website fails.

- When the default or the file of the website cannot be read, the footer that was written into the page when it was published stays.

- The default says nothing about repository and licence, because each website has its own. A website that does not say them fails its check.

## Files

- footer.schema.json: what the default has to look like

- footer-override.schema.json: what a change can look like; an editor that knows JSON Schema helps while typing

Shown live, with JavaScript: https://cprima-resources.github.io/pages-template/#/footer
