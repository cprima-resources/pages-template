# Timeline

What happened, in order.

## Upright

```html
<wa-timeline>
  <wa-timeline-item variant="success"><wa-icon slot="icon" name="check"></wa-icon><strong>Ordered</strong><br>Monday, 9:12</wa-timeline-item>
  <wa-timeline-item variant="success"><wa-icon slot="icon" name="hammer"></wa-icon><strong>Repaired</strong><br>Wednesday, 16:40</wa-timeline-item>
  <wa-timeline-item variant="brand"><wa-icon slot="icon" name="truck"></wa-icon><strong>On its way</strong><br>Today</wa-timeline-item>
</wa-timeline>
```

## Both sides

```html
<wa-timeline marker-placement="alternate">
  <wa-timeline-item><span slot="opposite">2019</span>First workshop</wa-timeline-item>
  <wa-timeline-item variant="brand"><span slot="opposite">2023</span>Moved to the mill</wa-timeline-item>
  <wa-timeline-item variant="success"><span slot="opposite">2027</span>Ten people</wa-timeline-item>
</wa-timeline>
```

## Lying

```html
<wa-scroller>
  <wa-timeline orientation="horizontal" style="min-width: 30rem">
    <wa-timeline-item variant="success">Plan</wa-timeline-item>
    <wa-timeline-item variant="success">Build</wa-timeline-item>
    <wa-timeline-item>Deliver</wa-timeline-item>
  </wa-timeline>
</wa-scroller>
```

## Attributes of `<wa-timeline>`

- `orientation` (horizontal | vertical | auto, standard vertical): The timeline's layout direction.
- `marker-placement` (start | end | alternate, standard start): Which side of each item's content the marker sits on.
- `marker-alignment` (start | center, standard start): Where the marker sits along its item.
- `label` (text): A label that describes the timeline to assistive devices.

## Attributes of `<wa-timeline-item>`

- `variant` (neutral | brand | success | warning | danger, standard neutral): Colors the item's marker.

Shown live, with JavaScript: https://cprima-resources.github.io/pages-template/#/timeline
