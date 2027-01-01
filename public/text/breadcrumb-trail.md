# Breadcrumb trail

The way to this page.

Use: `<ui-breadcrumbs></ui-breadcrumbs>, then breadcrumbs.items = [{ title, href }, { title }]`

- The last entry is the page itself and not a link.

Files: https://assets.cprima.net/ui/0.1.0-alpha.1/breadcrumbs.js, https://assets.cprima.net/ui/0.1.0-alpha.1/patterns.css. All of them are part of https://assets.cprima.net/ui/0.1.0-alpha.1/ui.js and ui.css.

The way to this page. The last entry is the page itself.

## Three steps

```html
<ui-breadcrumbs id="crumbs-three"></ui-breadcrumbs>
<script type="module">
  import "ui";
  document.getElementById("crumbs-three").items = [
    { title: "Workshop", href: "#/breadcrumb-trail" }, { title: "Orders", href: "#/breadcrumb-trail" }, { title: "Order 1042" },
  ];
</script>
```

## A step without a page

Leave out the address.

```html
<ui-breadcrumbs id="crumbs-plain" label="Place of this chapter"></ui-breadcrumbs>
<script type="module">
  import "ui";
  document.getElementById("crumbs-plain").items = [{ title: "Manual", href: "#/breadcrumb-trail" }, { title: "Wood" }, { title: "Cleaning" }];
</script>
```

Shown live, with JavaScript: https://cprima-resources.github.io/pages-template/#/breadcrumb-trail
