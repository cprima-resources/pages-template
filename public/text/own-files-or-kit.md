# Own files or kit

A website with a paid edition names its own address; what does not load is replaced by the free files.

Use: `data-ui-icons, data-ui-icons-kit, data-ui-components or data-ui-components-kit on <html>`

- No paid files and no kit code in a public repository.
- Never rely on an icon that the free files do not have without checking data-ui-sources.

Files: https://assets.cprima.net/ui/0.1.0-alpha.1/sources.js. All of them are part of https://assets.cprima.net/ui/0.1.0-alpha.1/ui.js and ui.css.

A website with a paid edition of the icons or components names its own address. What does not load is replaced by the free files.

## In this page

Loaded now: `

## Own files

The folder of the icons contains `css` and `svgs`; the folder of the components is the one named `dist-cdn`.

Own files:

```html
<html data-ui-icons="/own/icons" data-ui-components="/own/components">
```

## Own kit

Own kit:

```html
<html data-ui-icons-kit="https://example.com/icons.js" data-ui-components-kit="https://example.com/components.js">
```

For icons inside components there is also `data-fa-kit-code`.

Paid files and kit codes do not belong in a public repository. This was tested with stand-ins only, not with a paid edition.

Shown live, with JavaScript: https://cprima-resources.github.io/pages-template/#/own-files-or-kit
