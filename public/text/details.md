# Details

Folds away what not everybody needs.

## Open and closed

```html
<wa-details summary="What is in the box?" open>The chair, four screws and a cloth.</wa-details>
<wa-details summary="How do I send it back?">In the same box, within 30 days.</wa-details>
<wa-details summary="Not available" disabled>Nobody sees this.</wa-details>
```

## Looks and arrow

```html
<wa-details summary="Filled" appearance="filled">With a ground of its own.</wa-details>
<wa-details summary="Plain, arrow in front" appearance="plain" icon-placement="start">Without a frame.</wa-details>
```

## Only one open

The same name makes them a group.

```html
<wa-details name="questions" summary="First question" open>First answer</wa-details>
<wa-details name="questions" summary="Second question">Second answer</wa-details>
```

## Attributes of `<wa-details>`

- `open` (on / off, standard false): Indicates whether or not the details is open.
- `summary` (text): The summary to show in the header.
- `disabled` (on / off, standard false): Disables the details so it can't be toggled.
- `appearance` (filled | outlined | filled-outlined | plain, standard outlined): The element's visual appearance.
- `icon-placement` (start | end, standard end): The location of the expand/collapse icon.

Shown live, with JavaScript: https://cprima-resources.github.io/pages-template/#/details
