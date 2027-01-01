# Stepper

Shows the steps of a task and which one is next.

## Steps

```html
<wa-stepper active="address">
  <wa-step name="basket" completed>Basket</wa-step>
  <wa-step name="address">Address</wa-step>
  <wa-step name="pay">Payment</wa-step>
</wa-stepper>
```

## Upright, with descriptions

```html
<wa-stepper active="saw" orientation="vertical">
  <wa-step name="measure" completed>Measure<span slot="description">Twice</span></wa-step>
  <wa-step name="saw">Saw<span slot="description">Once</span></wa-step>
  <wa-step name="smooth">Smooth<span slot="description">Along the grain</span></wa-step>
</wa-stepper>
```

## Icons, and going there by a click

```html
<wa-stepper active="one" clickable>
  <wa-step name="one"><wa-icon slot="icon" name="user"></wa-icon>Person</wa-step>
  <wa-step name="two"><wa-icon slot="icon" name="truck"></wa-icon>Delivery</wa-step>
  <wa-step name="three" variant="success"><wa-icon slot="icon" name="flag"></wa-icon>Ready</wa-step>
</wa-stepper>
```

## Attributes of `<wa-stepper>`

- `active` (text): The name of the active step.
- `orientation` (horizontal | vertical | auto, standard horizontal): The stepper's layout direction.
- `linear` (on / off, standard false): Requires steps to be completed in order.
- `clickable` (on / off, standard false): Allows clicking a step, or focusing it and pressing Enter/Space, to jump straight to it.
- `label` (text): A label that describes the stepper to assistive devices.

## Attributes of `<wa-step>`

- `completed` (on / off, standard false): Marks the step done.
- `loading` (on / off, standard false): Shows a loading indicator instead of the step number, e.g. while an async transition is in progress.
- `disabled` (on / off, standard false): Makes the step non-interactive.
- `variant` (neutral | brand | success | warning | danger, standard brand): Colors the step's marker with a semantic color.
- `attention` (none | pulse | bounce, standard none): Adds an animation to the step's marker to draw attention to it, e.g. the step the user should do next.
- `active` (on / off, standard false): Draws the step as the stepper's current step.

Shown live, with JavaScript: https://cprima-resources.github.io/pages-template/#/stepper
