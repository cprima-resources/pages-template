# Page

The frame of a whole website: header, navigation, content and footer, also on a phone.

## A whole page, made smaller

It fills a window of its own, so it is shown here in a frame. The code of the page is below.

```html
<wa-zoomable-frame src="examples/page.html" zoom="0.5" title="Example of a page" style="aspect-ratio: 4 / 3"></wa-zoomable-frame>
```

## The same page on a phone

When there is little room the navigation moves behind a button.

```html
<iframe src="examples/page.html" title="Example of a page on a phone" style="width: 100%; max-width: 22rem; height: 28rem; border: 1px solid var(--theme-border)"></iframe>
```

## The code of the page

Code of the page:

```html
<wa-page mobile-breakpoint="700">
  <header slot="header">
    <wa-button data-toggle-nav appearance="plain"><wa-icon name="bars" label="Menu"></wa-icon></wa-button>
    <strong>Workshop</strong>
  </header>
  <nav slot="navigation" aria-label="Main">
    <a href="#orders">Orders</a>
    <a href="#customers">Customers</a>
  </nav>
  <main>
    <h1>Orders</h1>
  </main>
  <footer slot="footer"><site-footer variant="minimal"></site-footer></footer>
</wa-page>
```

The frame of this website is the application shell of web-assets.

## Attributes of `<wa-page>`

- `nonce` (text): Sets a nonce for the injected <style> tag used for handling media queries.
- `nav-open` (on / off, standard false): Whether or not the navigation drawer is open.
- `mobile-breakpoint` (text, standard 768px): At what page width to hide the "navigation" slot and collapse into a hamburger button.
- `disable-sticky` (text): A space-separated list of regions that should not stick as the page scrolls, in any order.
- `navigation-placement` (start | end, standard start): Where to place the navigation when in the mobile viewport.
- `disable-navigation-toggle` (on / off, standard false): Determines whether or not to hide the default hamburger button.

Shown live, with JavaScript: https://cprima-resources.github.io/pages-template/#/page
