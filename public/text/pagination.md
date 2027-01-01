# Pagination

Moves through a long list, page by page.

## Pages

```html
<wa-pagination id="list-pages" total="120" page-size="10" page="4" label="Pages of the list"></wa-pagination>
<output id="list-page">Page 4</output>
<script type="module">
  const pagination = document.getElementById("list-pages");
  pagination.addEventListener("wa-page-change", () => setTimeout(() => {
    document.getElementById("list-page").textContent = `Page ${pagination.page}`;
  }));
</script>
```

## Compact, with a summary

```html
<wa-pagination total="120" page-size="10" page="2" format="compact" label="Compact"></wa-pagination>
<wa-pagination total="45" page-size="10" page="1" with-summary with-edges label="With summary"></wa-pagination>
```

## Looks and sizes

```html
<wa-pagination total="50" page-size="10" page="2" appearance="filled" label="Filled"></wa-pagination>
<wa-pagination total="50" page-size="10" page="2" appearance="plain" size="s" label="Plain and small"></wa-pagination>
```

## Attributes of `<wa-pagination>`

- `total` (number, standard 0): The total number of items to paginate.
- `page-size` (number, standard 10): The number of items shown per page.
- `page` (number, standard 1): The current page, starting at 1.
- `sibling-count` (number, standard 2): The number of pages to show on each side of the current page.
- `boundary-count` (number, standard 1): The number of pages to always show at the start and end.
- `without-nav` (on / off, standard false): Hides the previous and next buttons.
- `with-edges` (on / off, standard false): Shows buttons that jump to the first and last pages.
- `with-summary` (on / off, standard false): Shows a summary of the items on the current page, e.g. "1–10 of 237".
- `format` (standard | compact, standard standard): The pagination's layout.
- `href-template` (number): A URL template used to render page items as links instead of buttons.
- `hide-single-page` (on / off, standard false): Renders nothing when there's only one page.
- `label` (text): A label that describes the pagination to assistive devices.
- `appearance` (outlined | filled | plain, standard outlined): The pagination's visual appearance.
- `disabled` (on / off, standard false): Disables the pagination.

Shown live, with JavaScript: https://cprima-resources.github.io/pages-template/#/pagination
