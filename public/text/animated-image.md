# Animated image

A moving picture that can be stopped.

## Start and stop

A click on the picture.

```html
<wa-animated-image src="images/rolling.svg" alt="A wheel rolls over a plane" style="width: 20rem; max-width: 100%"></wa-animated-image>
```

## Control by a switch

```html
<wa-animated-image id="wheel" src="images/rolling.svg" alt="A wheel rolls over a plane" style="width: 12rem"></wa-animated-image>
<wa-switch id="wheel-switch">Moving</wa-switch>
<script type="module">
  const wheel = document.getElementById("wheel");
  document.getElementById("wheel-switch").addEventListener("change", (event) => { wheel.play = event.target.checked; });
</script>
```

## Attributes of `<wa-animated-image>`

- `src` (text): The path to the image to load.
- `alt` (text): A description of the image used by assistive devices.
- `play` (on / off): Plays the animation.

Shown live, with JavaScript: https://cprima-resources.github.io/pages-template/#/animated-image
