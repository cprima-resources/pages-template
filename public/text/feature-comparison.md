# Feature comparison

A table of the tiers; on a phone every feature becomes a block of its own.

Use: `<ui-compare><table>...</table></ui-compare>`

- Column and row headings are th elements.
- Write yes and no, not only a tick.

Files: https://assets.cprima.net/ui/0.1.0-alpha.1/prices.js, https://assets.cprima.net/ui/0.1.0-alpha.1/marketing.css. All of them are part of https://assets.cprima.net/ui/0.1.0-alpha.1/ui.js and ui.css.

A table that compares the tiers. On a phone every feature becomes a block of its own, so nothing has to be scrolled sideways.

## Three tiers compared

Words instead of ticks alone.

```html
<ui-compare><table>
  <thead><tr><th scope="col">Feature</th><th scope="col">Single</th><th scope="col">Team</th><th scope="col">House</th></tr></thead>
  <tbody>
    <tr><th scope="row">Entries</th><td>50</td><td>any number</td><td>any number</td></tr>
    <tr><th scope="row">Shared lists</th><td>no</td><td>yes</td><td>yes</td></tr>
    <tr><th scope="row">Places</th><td>1</td><td>1</td><td>up to 20</td></tr>
  </tbody>
</table></ui-compare>
```

## Two columns

```html
<ui-compare><table>
  <thead><tr><th scope="col">Question</th><th scope="col">With a list</th><th scope="col">Without</th></tr></thead>
  <tbody><tr><th scope="row">Where is the saw?</th><td>Shelf 3</td><td>Somewhere</td></tr></tbody>
</table></ui-compare>
```

## On a slide

Eight rows fit on one slide. These thirteen go on two: the head is repeated, and nothing is made smaller. The switch shows the same content as slides.

### Everything in the three tiers

| Feature | Single | Team | House |
| --- | --- | --- | --- |
| Entries | 50 | any number | any number |
| Shared lists | no | yes | yes |
| Places | 1 | 1 | up to 20 |
| People | 1 | up to 10 | any number |
| Pictures | no | yes | yes |
| Reminders | no | yes | yes |
| Search | yes | yes | yes |
| Labels to print | no | yes | yes |
| Export as a table | yes | yes | yes |
| Roles | no | no | yes |
| History of changes | 7 days | 1 year | without end |
| Help by e-mail | no | yes | yes |
| Help by telephone | no | no | yes |

Shown live, with JavaScript: https://cprima-resources.github.io/pages-template/#/feature-comparison
