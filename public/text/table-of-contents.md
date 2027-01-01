# Table of contents

Lists the sections of a page and marks the one being read.

Use: `<ui-toc for="main" label="On this page"></ui-toc>; refresh() after the content has changed`

- Sections need an id and a heading.
- It hides itself when there are fewer than two.

Files: https://assets.cprima.net/ui/0.1.0-alpha.1/toc.js, https://assets.cprima.net/ui/0.1.0-alpha.1/patterns.css. All of them are part of https://assets.cprima.net/ui/0.1.0-alpha.1/ui.js and ui.css.

Lists the sections of a page and marks the one being read. On a wide screen it stands at the right of this page.

## For one article

It reads the sections that have a name and a heading.

```html
<div class="toc-example">
  <article id="toc-article">
    <section id="toc-plan"><h3>Plan</h3><p>Measure twice.</p></section>
    <section id="toc-cut"><h3>Cut</h3><p>Cut once.</p></section>
  </article>
  <ui-toc for="toc-article" label="In this article" id="toc-example"></ui-toc>
</div>
<style>.toc-example { display: flex; flex-wrap: wrap; gap: 1rem 3rem; }</style>
<script type="module">
  import "ui";
  const toc = document.getElementById("toc-example");
  toc.link = (id) => `#/table-of-contents/for-one-article`; // in an ordinary page this line is not needed
  toc.refresh();
</script>
```

## After a change

Call refresh when sections are added.

```html
<button type="button" class="ui-button" id="toc-add">Add a section</button>
<div class="toc-example">
  <article id="toc-growing"><section id="toc-one"><h3>First</h3></section><section id="toc-two"><h3>Second</h3></section></article>
  <ui-toc for="toc-growing" label="Growing" id="toc-grows"></ui-toc>
</div>
<script type="module">
  import "ui";
  const toc = document.getElementById("toc-grows");
  toc.link = () => "#/table-of-contents/after-a-change";
  toc.refresh();
  let count = 2;
  document.getElementById("toc-add").addEventListener("click", () => {
    document.getElementById("toc-growing").insertAdjacentHTML("beforeend", `<section id="toc-${++count}"><h3>Section ${count}</h3></section>`);
    toc.refresh();
  });
</script>
```

Shown live, with JavaScript: https://cprima-resources.github.io/pages-template/#/table-of-contents
