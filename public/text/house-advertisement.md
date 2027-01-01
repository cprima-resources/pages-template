# House advertisement

Use it for: pointing to something of one’s own. Not for: paid messages.

Use: `<section class="ui-display-ad" data-house aria-label="From this paper">`

- It looks different from a paid advertisement.

Files: https://assets.cprima.net/ui/0.1.0-alpha.1/press.css. All of them are part of https://assets.cprima.net/ui/0.1.0-alpha.1/ui.js and ui.css.

The paper advertises itself. It looks different from an advertisement that somebody paid for, and says so.

## From the paper itself

A dashed frame, and its own words at the top.

```html
<section class="ui-display-ad" data-house id="house-ad" aria-label="From this paper">
  <p class="ui-ad-mark">From this paper</p>
  <h3>Read it slowly</h3>
  <p>The long read has two parts and no hurry.</p>
  <p><a href="patterns/newspaper.html#/section/reading">Open the long read</a></p>
</section>
```

Shown live, with JavaScript: https://cprima-resources.github.io/pages-template/#/house-advertisement
