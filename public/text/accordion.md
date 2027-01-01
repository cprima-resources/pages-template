# Accordion

Several folded parts that form one list.

## One open at a time

```html
<wa-accordion mode="single-collapsible">
  <wa-accordion-item label="Delivery" expanded>Three working days.</wa-accordion-item>
  <wa-accordion-item label="Payment">By bill, after delivery.</wa-accordion-item>
  <wa-accordion-item label="Guarantee">Two years.</wa-accordion-item>
</wa-accordion>
```

## Several open

```html
<wa-accordion mode="multiple" appearance="filled" icon-placement="start">
  <wa-accordion-item label="Wood" expanded>Oak, oiled.</wa-accordion-item>
  <wa-accordion-item label="Size" expanded>45 by 50 by 90 cm.</wa-accordion-item>
  <wa-accordion-item label="Weight" disabled>Not known yet.</wa-accordion-item>
</wa-accordion>
```

## Attributes of `<wa-accordion>`

- `mode` (single | single-collapsible | multiple, standard multiple): Controls how items can be expanded.
- `icon-placement` (start | end, standard end): The location of the expand/collapse icon in child items.
- `heading-level` (text, standard 3): The heading level for child item triggers (1–6), or "none" to omit the heading wrapper.
- `appearance` (filled | outlined | filled-outlined | plain, standard outlined): The accordion's visual appearance.

## Attributes of `<wa-accordion-item>`

- `label` (text): The text label shown in the header.
- `expanded` (on / off, standard false): Expands the accordion item.
- `disabled` (on / off, standard false): Disables the accordion item so it can't be toggled.

Shown live, with JavaScript: https://cprima-resources.github.io/pages-template/#/accordion
