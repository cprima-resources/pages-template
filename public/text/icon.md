# Icon

A single icon, loaded on its own instead of a whole font.

## Families

The free icons come solid, in part regular, and as brands.

```html
<wa-icon name="heart" style="font-size: 2rem"></wa-icon>
<wa-icon name="heart" variant="regular" style="font-size: 2rem"></wa-icon>
<wa-icon name="github" family="brands" style="font-size: 2rem"></wa-icon>
```

## Size and colour

Both come from the text around it.

```html
<wa-icon name="star"></wa-icon>
<wa-icon name="star" style="font-size: 1.5rem; color: var(--theme-warning)"></wa-icon>
<wa-icon name="star" style="font-size: 2.5rem; color: var(--theme-accent)"></wa-icon>
```

## Turned, mirrored and moving

```html
<wa-icon name="arrow-right" rotate="45" style="font-size: 2rem"></wa-icon>
<wa-icon name="truck" flip="x" style="font-size: 2rem"></wa-icon>
<wa-icon name="gear" animation="spin" style="font-size: 2rem"></wa-icon>
<wa-icon name="bell" animation="shake" style="font-size: 2rem"></wa-icon>
```

## With a meaning

An icon that stands alone needs a label; without one, screen readers pass over it.

```html
<wa-icon name="lock" label="Locked" style="font-size: 1.5rem"></wa-icon>
<span><wa-icon name="lock"></wa-icon> Locked</span>
```

## Attributes of `<wa-icon>`

- `family` (text): The family of icons to choose from.
- `variant` (text): The name of the icon's variant.
- `canvas` (text): Sets the icon canvas — the box the icon is centered within.
- `auto-width` (on / off, standard false): Sets the width of the icon to match the cropped SVG viewBox.
- `swap-opacity` (on / off, standard false): Swaps the opacity of duotone icons.
- `src` (text): An external URL of an SVG file.
- `label` (text): An alternate description to use for assistive devices.
- `library` (text, standard default): The name of a registered custom icon library.
- `rotate` (number, standard 0): Sets the rotation degree of the icon
- `flip` (x | y | both): Sets the flip direction of the icon along the 'x' (horizontal), 'y' (vertical), or 'both' axes.
- `animation` (text): Sets the animation for the icon

Shown live, with JavaScript: https://cprima-resources.github.io/pages-template/#/icon
