# Ambiance

Takes the main colours out of a picture, so that what stands around it can match.

## A card in the colours of its picture

```html
<wa-ambiance>
  <div class="trip">
    <img src="images/sea.svg" width="800" height="450" alt="The sea in the evening">
    <div><strong>An evening at the sea</strong><br>Two hours by boat, back at ten.</div>
  </div>
</wa-ambiance>
<style>
  .trip { display: flex; flex-wrap: wrap; align-items: center; gap: 1.25rem; padding: 1.25rem; border-radius: .5rem; background: var(--ambiance-1); color: var(--ambiance-on-1); }
  .trip img { width: 12rem; height: auto; border-radius: .35rem; }
</style>
```

## The colours it finds

The five most frequent ones, and one that stands out.

```html
<wa-ambiance>
  <div class="found">
    <img src="images/hills.svg" width="800" height="450" alt="Green hills in the morning">
    <span style="background: var(--ambiance-1)"></span>
    <span style="background: var(--ambiance-2)"></span>
    <span style="background: var(--ambiance-3)"></span>
    <span style="background: var(--ambiance-4)"></span>
    <span style="background: var(--ambiance-5)"></span>
    <span style="background: var(--ambiance-accent)"></span>
  </div>
</wa-ambiance>
<style>
  .found { display: flex; flex-wrap: wrap; align-items: center; gap: .75rem; }
  .found img { width: 10rem; height: auto; border-radius: .35rem; }
  .found span { width: 3rem; height: 3rem; border: 1px solid var(--theme-border); border-radius: .35rem; }
</style>
```

## Attributes of `<wa-ambiance>`

- `recolor` (brand): Set to brand to recolor brand components, focus rings, links, and form controls inside with the image's accent color.

Shown live, with JavaScript: https://cprima-resources.github.io/pages-template/#/ambiance
