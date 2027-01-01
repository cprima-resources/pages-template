# Spacing

Ten steps of distance, so that things belonging together stand together.

## The steps

Use the names instead of numbers of your own.

## Side by side

A cluster puts things in a row and wraps when there is no room.

```html
<div class="wa-cluster wa-gap-m">
  <wa-button>Back</wa-button>
  <wa-button variant="brand">Next</wa-button>
  <span>Step 2 of 4</span>
</div>
```

## One below the other

A stack keeps the same distance between all its parts.

```html
<div class="wa-stack wa-gap-s">
  <div class="box">First</div>
  <div class="box">Second</div>
  <div class="box">Third</div>
</div>
<style>.box { padding: .75rem 1rem; border: 1px solid var(--theme-border); background: var(--theme-surface); }</style>
```

## Grid

As many columns as fit; on a phone it becomes one.

```html
<div class="wa-grid wa-gap-m" style="--min-column-size: 9rem">
  <div class="cell">One</div>
  <div class="cell">Two</div>
  <div class="cell">Three</div>
  <div class="cell">Four</div>
  <div class="cell">Five</div>
</div>
<style>.cell { padding: 1rem; background: var(--theme-surface); border-left: 4px solid var(--theme-accent); }</style>
```

Shown live, with JavaScript: https://cprima-resources.github.io/pages-template/#/spacing
