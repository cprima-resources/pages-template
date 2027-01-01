# Markdown

Turns simple marked-up text into a formatted one. Only for text you trust: it is not cleaned.

## Headings, lists and links

```html
<wa-markdown>
  <script type="text/markdown">
    ### Packing list

    Needed **before** Friday:

    - screws, 4 mm
    - oil, *not* varnish
    - see [all lists](#/lists)
  </script>
</wa-markdown>
```

## Table and quote

```html
<wa-markdown>
  <script type="text/markdown">
    | Wood  | Price |
    | ----- | ----: |
    | Oak   |    24 |
    | Beech |    17 |

    > Measure twice, cut once.
  </script>
</wa-markdown>
```

## Attributes of `<wa-markdown>`

- `tab-size` (number, standard 4): The tab stop width used when converting leading tabs to spaces during whitespace normalization.

Shown live, with JavaScript: https://cprima-resources.github.io/pages-template/#/markdown
