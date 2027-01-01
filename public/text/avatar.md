# Avatar

Stands for a person: a picture, letters, or an icon.

## Contents

```html
<wa-avatar image="images/person.svg" label="Kim"></wa-avatar>
<wa-avatar initials="AL" label="Alex"></wa-avatar>
<wa-avatar label="Unknown"></wa-avatar>
<wa-avatar label="Team"><wa-icon slot="icon" name="users"></wa-icon></wa-avatar>
```

## Shapes

```html
<wa-avatar shape="circle" initials="A" label="Circle"></wa-avatar>
<wa-avatar shape="rounded" initials="B" label="Rounded"></wa-avatar>
<wa-avatar shape="square" initials="C" label="Square"></wa-avatar>
```

## Sizes and groups

```html
<wa-avatar initials="S" label="Small" style="--size: 2rem"></wa-avatar>
<wa-avatar initials="L" label="Large" style="--size: 5rem"></wa-avatar>
<div class="team">
  <wa-avatar image="images/person.svg" label="Kim"></wa-avatar>
  <wa-avatar initials="AL" label="Alex"></wa-avatar>
  <wa-avatar initials="RO" label="Robin"></wa-avatar>
</div>
<style>.team { display: flex; } .team wa-avatar:not(:first-child) { margin-left: -.75rem; } .team wa-avatar::part(base) { border: 2px solid var(--theme-ground); }</style>
```

## Attributes of `<wa-avatar>`

- `image` (text): The image source to use for the avatar.
- `label` (text): A label to use to describe the avatar to assistive devices.
- `initials` (text): Initials to use as a fallback when no image is available (1-2 characters max recommended).
- `loading` (eager | lazy, standard eager): Indicates how the browser should load the image.
- `shape` (circle | square | rounded, standard circle): The shape of the avatar.

Shown live, with JavaScript: https://cprima-resources.github.io/pages-template/#/avatar
