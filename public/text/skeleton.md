# Skeleton

Holds the place of content that is still on its way.

## A card that is loading

```html
<div class="loading" aria-busy="true" aria-label="Loading">
  <wa-skeleton effect="sheen" class="round"></wa-skeleton>
  <div>
    <wa-skeleton effect="sheen" style="width: 60%"></wa-skeleton>
    <wa-skeleton effect="sheen"></wa-skeleton>
    <wa-skeleton effect="sheen" style="width: 80%"></wa-skeleton>
  </div>
</div>
<style>
  .loading { display: flex; gap: 1rem; max-width: 24rem; }
  .loading .round { flex: 0 0 3rem; width: 3rem; height: 3rem; }
  .loading .round::part(indicator) { border-radius: 50%; }
  .loading div { flex: 1; display: grid; gap: .75rem; }
</style>
```

## Movement

```html
<wa-skeleton effect="none"></wa-skeleton>
<wa-skeleton effect="pulse"></wa-skeleton>
<wa-skeleton effect="sheen"></wa-skeleton>
```

## Attributes of `<wa-skeleton>`

- `effect` (pulse | sheen | none, standard none): Determines which effect the skeleton will use.

Shown live, with JavaScript: https://cprima-resources.github.io/pages-template/#/skeleton
