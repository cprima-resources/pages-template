# Animation

Moves an element, once or again and again.

## Kinds

```html
<wa-animation name="bounce" duration="2000" play><div class="ball">bounce</div></wa-animation>
<wa-animation name="jello" duration="2000" play><div class="ball">jello</div></wa-animation>
<wa-animation name="heartBeat" duration="2000" play><div class="ball">heartBeat</div></wa-animation>
<wa-animation name="flip" duration="2000" play><div class="ball">flip</div></wa-animation>
<style>.ball { display: grid; place-items: center; width: 6rem; height: 6rem; border-radius: .5rem; background: var(--theme-accent); color: var(--theme-ground); }</style>
```

## Once, after a click

```html
<wa-animation id="shake" name="headShake" duration="800" iterations="1"><wa-button id="shake-button" variant="brand">Press me</wa-button></wa-animation>
<script type="module">
  document.getElementById("shake-button").addEventListener("click", () => { document.getElementById("shake").play = true; });
</script>
```

Movement can make people unwell. Use it rarely, and not for anything that must be read.

## Attributes of `<wa-animation>`

- `play` (on / off, standard false): Plays the animation.
- `delay` (number, standard 0): The number of milliseconds to delay the start of the animation.
- `direction` (text, standard normal): Determines the direction of playback as well as the behavior when reaching the end of an iteration.
- `duration` (number, standard 1000): The number of milliseconds each iteration of the animation takes to complete.
- `easing` (text, standard linear): The easing function to use for the animation.
- `end-delay` (number, standard 0): The number of milliseconds to delay after the active period of an animation sequence.
- `fill` (text, standard auto): Sets how the animation applies styles to its target before and after its execution.
- `iterations` (number, standard Infinity): The number of iterations to run before the animation completes.
- `iteration-start` (number, standard 0): The offset at which to start the animation, usually between 0 (start) and 1 (end).
- `playback-rate` (number, standard 1): Sets the animation's playback rate.

Shown live, with JavaScript: https://cprima-resources.github.io/pages-template/#/animation
