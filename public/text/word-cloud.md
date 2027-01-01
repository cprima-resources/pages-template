# Word cloud

Words as large as their weight, for an impression at one glance; on a page and on a slide.

Use: `<ui-word-cloud src="words.json"></ui-word-cloud> or element.data = { title, summary, unit, words: [{ text, weight, group, link }] }; countWords(text, { language }) makes the words; power, vertical, seed, words, least, most, spacing, shape, colour-by and colours can be set; on a slide data-steps="word" or "group"`

- Not for comparing exact values: use a ranked table or bars.
- The size follows from the weight by a power that can be set; some words are written upwards, the heaviest never.
- Colour means nothing, unless colour-by says group or weight; there are at most four groups.
- Words without room are counted and named.

Files: https://assets.cprima.net/ui/0.1.0-alpha.1/word-cloud.js, https://assets.cprima.net/ui/0.1.0-alpha.1/cloud.js, https://assets.cprima.net/ui/0.1.0-alpha.1/slide-parts.js, https://assets.cprima.net/ui/0.1.0-alpha.1/newspaper.css. All of them are part of https://assets.cprima.net/ui/0.1.0-alpha.1/ui.js and ui.css.

What a text or a talk is about, at one glance: the more often a word is there, the larger it stands. For exact values it is the wrong form.

## Words of a workshop

Words stand horizontally and upwards, and small ones stand inside the letters of large ones. Two of them are links. Change the arrangement with the controls.

```html
<ui-word-cloud src="fixtures/data/word-cloud.json" id="cloud"></ui-word-cloud>
<form id="cloud-controls" class="ui-cloud-controls">
  <label>Power of the weight <output>0.7</output><input name="power" type="range" min="0" max="1.5" step="0.1" value="0.7"></label>
  <label>Written upwards <output>0.35</output><input name="vertical" type="range" min="0" max="1" step="0.05" value="0.35"></label>
  <label>Words <output>120</output><input name="words" type="range" min="10" max="120" step="10" value="120"></label>
  <label>Colour by <select name="colour-by"><option value="word">word, without a meaning</option><option value="group">group</option><option value="weight">weight</option></select></label>
  <label>Colours <select name="colours"><option value="">of the theme</option><option value="var(--theme-text)">one colour</option><option value="#19608f #b3211f">two of my own</option><option value="#eee8d5 #b3211f">one that cannot be read</option></select></label>
  <label>Shape <select name="shape"><option>rectangle</option><option>ellipse</option></select></label>
  <button type="button" name="seed" value="1">Arrange anew</button>
</form>
<script type="module">
  import "ui";
  const [form, cloud] = [document.getElementById("cloud-controls"), document.getElementById("cloud")];
  form.addEventListener("submit", (event) => event.preventDefault());
  form.addEventListener("change", ({ target }) => {
    cloud.setAttribute(target.name, target.value);
    const said = target.parentElement.querySelector("output");
    if (said) said.textContent = target.value;
  });
  form.elements.seed.addEventListener("click", ({ target }) => { cloud.setAttribute("seed", target.value = Number(target.value) + 1); });
</script>
```

## Words of your own text

Counted in this page, from the text in the field. Write or paste another one; it stays here.

```html
<form id="count-form" class="ui-cloud-form">
  <label for="count-text">Text</label>
  <textarea id="count-text" rows="6">A workshop has a drawer for every thing, and every drawer has a label. The label says what belongs in the drawer, not what lies in it. Whoever takes a plane out of its drawer leaves a card there, and the card says who has the plane. In the evening somebody walks along the shelf and reads the cards. A drawer with a card is a question, and an empty drawer without a card is a mistake.

The list is another matter. A list says how many planes, saws and chisels there are, and somebody has to count them for it. When the list is written by hand, it is wrong after a week: a saw was lent, a chisel was broken, a hammer came back to another shelf. So the workshop counts again, and the new list disagrees with the old list, and nobody knows which list is right.

One workshop stopped writing lists. Every tool got a number, and the number stands on the tool, on the drawer and on the card. Now the list is made from the cards, every night, by a machine. Nobody writes the list, so nobody forgets the list. When the list is wrong, a card is wrong, and a card can be found in its drawer. The teacher says it to every learner on the first morning: keep the card, and the list will keep itself.</textarea>
  <label for="count-language">Language</label>
  <select id="count-language"><option value="en">English</option><option value="de">German</option></select>
  <p><button type="submit">Count the words</button></p>
</form>
<ui-word-cloud id="counted"></ui-word-cloud>
<script type="module">
  import { countWords } from "ui";
  const [form, cloud] = [document.getElementById("count-form"), document.getElementById("counted")];
  const show = () => {
    const words = countWords(document.getElementById("count-text").value, { language: document.getElementById("count-language").value });
    cloud.data = { title: "Counted words", summary: words.length ? `${words.length} different words, without the small ones.` : "There is no word that could be counted.", unit: "Times in the text", words };
  };
  form.addEventListener("submit", (event) => { event.preventDefault(); show(); });
  show();
</script>
```

## What can be set

| Attribute | Without it | What it does |
| --- | --- | --- |
| power | 0.7 | How the size follows from the weight: 1 in proportion, 0.5 the square root, 0 all words equal |
| vertical | 0.35 | The share of words that are written upwards; 0 switches them off. The heaviest word never is |
| seed | 1 | Another number arranges the same words in another way |
| words | 120 | So many words at most, the heaviest |
| least, most | 12, none | The smallest and the largest size of a letter, in pixels |
| spacing | 2 | Pixels between two words |
| shape | rectangle | rectangle or ellipse |
| font-weight | 700 | How bold the letters are |
| colour-by | word | word: neighbours differ, and the colour means nothing; group; weight: from heavy to light |
| colours | of the theme | Your own colours, separated by spaces. One that cannot be read on the background is named below the picture |
| height | from the width | Pixels |

## How the words are counted

- A word begins with a letter. Numbers and single letters are not counted; “mill-plane” and “don’t” are one word each.

- Capital and small letters count together, and the most frequent way of writing is shown.

- Small words such as “the” and “and” are left out. There is a list for English and one for German, and `leaveOut` adds your own.

- “house” and “houses” stay two words. Nothing guesses what belongs together.

## What can be read, and what cannot

- For comparing exact values, use a ranked table or bars: long words look heavier than short ones with the same weight.

- The place and the direction of a word mean nothing. Heavy words stand near the middle, and that is all.

- The size does not repeat the weight exactly: with the power 0.7 a word of twice the weight is about 1.6 times as large.

- No letter is smaller than 12 pixels. Words raised to that size, and words for which there was no room, are counted below the picture. The table has all of them.

- The same words with the same seed give the same picture, every time.

## The data

## On a slide

In a deck the same element is enough; `startSlides()` connects it. With `data-steps="word"` the words appear one by one, with `data-steps="group"` group by group. In the view for printing, and for people who want less movement, everything is there at once. See the slide in the example deck.

A word cloud on a slide:

```html
<section id="words">
  <h2>What we talk about</h2>
  <ui-word-cloud src="word-cloud.json" height="410" words="60" colour-by="group" data-steps="group"></ui-word-cloud>
</section>
```

Without `startSlides()`, give the plugin to Reveal.js yourself: `plugins: [slideParts()]`.

Shown live, with JavaScript: https://cprima-resources.github.io/pages-template/#/word-cloud
