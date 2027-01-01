# Zoomable frame

Another page inside this one, which can be made larger and smaller.

## A page

```html
<wa-zoomable-frame src="examples/page.html" zoom="0.5" title="Example of a page"></wa-zoomable-frame>
```

## Written in place, without buttons

```html
<wa-zoomable-frame srcdoc="&lt;p style='font: 2rem sans-serif; text-align: center'&gt;Hello from inside&lt;/p&gt;" without-controls title="A greeting" style="aspect-ratio: 4 / 1; background: #fff"></wa-zoomable-frame>
```

## Attributes of `<wa-zoomable-frame>`

- `src` (text): The URL of the content to display.
- `srcdoc` (text): Inline HTML to display.
- `allow` (text): A Permissions Policy that controls which features the embedded content can use, e.g. clipboard-write; fullscreen.
- `allowfullscreen` (on / off, standard false): Allows fullscreen mode.
- `loading` (eager | lazy, standard eager): Controls iframe loading behavior.
- `referrerpolicy` (text): Controls referrer information.
- `sandbox` (text): Security restrictions for the iframe.
- `label` (text): An accessible name for the frame.
- `zoom` (number, standard 1): The current zoom of the frame, e.g. 0 = 0% and 1 = 100%.
- `zoom-levels` (text, standard 25% 50% 75% 100% 125% 150% 175% 200%): The zoom levels to step through when using zoom controls.
- `without-controls` (on / off, standard false): Removes the zoom controls.
- `without-interaction` (on / off, standard false): Disables interaction when present.
- `with-theme-sync` (on / off, standard false): Enables automatic theme syncing (light/dark mode and theme selector classes) from the host document to the iframe.

Shown live, with JavaScript: https://cprima-resources.github.io/pages-template/#/zoomable-frame
