# Tables

Rows and columns with real heading cells, so that screen readers can say where a value belongs.

## Simple table

```html
<table>
  <caption>Opening hours</caption>
  <thead><tr><th scope="col">Day</th><th scope="col">From</th><th scope="col">To</th></tr></thead>
  <tbody>
    <tr><th scope="row">Monday</th><td>9:00</td><td>17:00</td></tr>
    <tr><th scope="row">Tuesday</th><td>9:00</td><td>19:00</td></tr>
    <tr><th scope="row">Saturday</th><td>10:00</td><td>13:00</td></tr>
  </tbody>
</table>
```

## Numbers and striped rows

Numbers stand on the right, so that they can be compared.

```html
<table class="wa-zebra-rows wa-hover-rows prices">
  <thead><tr><th scope="col">Item</th><th scope="col">Pieces</th><th scope="col">Price</th></tr></thead>
  <tbody>
    <tr><td>Screws</td><td>200</td><td>8.40</td></tr>
    <tr><td>Oak board</td><td>4</td><td>96.00</td></tr>
    <tr><td>Varnish</td><td>1</td><td>17.90</td></tr>
  </tbody>
  <tfoot><tr><td>Sum</td><td></td><td>122.30</td></tr></tfoot>
</table>
<style>.prices :is(th, td):not(:first-child) { text-align: end; font-variant-numeric: tabular-nums; }</style>
```

## Wide table on a phone

The table moves inside its frame, not the whole page.

```html
<div style="overflow-x: auto" tabindex="0" role="region" aria-label="Measurements">
  <table style="min-width: 48rem">
    <thead><tr><th>Place</th><th>January</th><th>February</th><th>March</th><th>April</th><th>May</th><th>June</th></tr></thead>
    <tbody>
      <tr><td>Coast</td><td>3°</td><td>4°</td><td>6°</td><td>9°</td><td>13°</td><td>16°</td></tr>
      <tr><td>Hills</td><td>0°</td><td>1°</td><td>5°</td><td>9°</td><td>14°</td><td>17°</td></tr>
    </tbody>
  </table>
</div>
```

Shown live, with JavaScript: https://cprima-resources.github.io/pages-template/#/tables
