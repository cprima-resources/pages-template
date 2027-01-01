# Rating

A judgement in stars.

## Values

Half stars are possible.

```html
<wa-rating label="Whole stars" value="3"></wa-rating>
<wa-rating label="Half stars" value="3.5" precision="0.5"></wa-rating>
<wa-rating label="Out of ten" value="7" max="10"></wa-rating>
```

## Sizes and states

```html
<wa-rating label="Small" size="s" value="4"></wa-rating>
<wa-rating label="Large" size="l" value="4"></wa-rating>
<wa-rating label="Only to read" value="2" readonly></wa-rating>
<wa-rating label="Switched off" value="2" disabled></wa-rating>
```

## React to it

```html
<wa-rating id="my-rating" label="Your judgement"></wa-rating>
<output id="my-rating-text">Not rated yet</output>
<script type="module">
  document.getElementById("my-rating").addEventListener("change", (event) => {
    document.getElementById("my-rating-text").textContent = `${event.target.value} of 5`;
  });
</script>
```

## Attributes of `<wa-rating>`

- `label` (text): A label that describes the rating to assistive devices.
- `value` (number, standard 0): The current rating.
- `default-value` (number, standard 0): The default value of the form control.
- `max` (number, standard 5): The highest rating to show.
- `precision` (number, standard 1): The precision at which the rating will increase and decrease.
- `readonly` (on / off, standard false): Makes the rating readonly.
- `disabled` (on / off, standard false): Disables the rating.
- `required` (on / off, standard false): Makes the rating a required field.
- `getSymbol` (on / off): A function that customizes the symbol to be rendered.
- `size` (xs | s | m | l | xl, standard m): The component's size.

Shown live, with JavaScript: https://cprima-resources.github.io/pages-template/#/rating
