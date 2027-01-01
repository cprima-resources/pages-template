# Scroller

Lets wide or tall content move inside its frame, and shows that there is more.

## Sideways

```html
<wa-scroller>
  <div style="display: flex; gap: 1rem; width: max-content">
    <div class="day">Monday</div><div class="day">Tuesday</div><div class="day">Wednesday</div><div class="day">Thursday</div>
    <div class="day">Friday</div><div class="day">Saturday</div><div class="day">Sunday</div>
  </div>
</wa-scroller>
<style>.day { width: 9rem; padding: 1.5rem 0; text-align: center; background: var(--theme-surface); border: 1px solid var(--theme-border); }</style>
```

## Up and down

```html
<wa-scroller orientation="vertical" style="max-height: 9rem">
  <p>Measure the seat and cut the board a little larger.</p>
  <p>Mark the holes, drill them, and smooth the edges.</p>
  <p>Put on the first coat of oil and wait for a day.</p>
  <p>Rub it down, put on the second coat, and wait again.</p>
  <p>Screw the seat to the frame.</p>
</wa-scroller>
```

## Attributes of `<wa-scroller>`

- `orientation` (horizontal | vertical, standard horizontal): The scroller's orientation.
- `without-scrollbar` (on / off, standard false): Removes the visible scrollbar.
- `without-shadow` (on / off, standard false): Removes the shadows.

Shown live, with JavaScript: https://cprima-resources.github.io/pages-template/#/scroller
