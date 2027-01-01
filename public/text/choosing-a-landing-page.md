# Choosing a landing page

Eight layouts, landing-project to landing-profile, that say what something is and lead to one action.

Use: `<html data-layout="landing-project">; blocks: ui-hero, ui-features, ui-resources, ui-evidence, ui-showcase, ui-quote, ui-logos, ui-questions, ui-band, <ui-prices>`

- Only the opening and the next step are needed.
- One main action; repeated only with the same words and the same address.
- A link says where it leads.
- A claim has a number and a source, or it is left out.
- A demonstration works; a placeholder is called a placeholder.

Files: https://assets.cprima.net/ui/0.1.0-alpha.1/marketing.css. All of them are part of https://assets.cprima.net/ui/0.1.0-alpha.1/ui.js and ui.css.

A landing page says what something is and for whom, and leads to one action. Which page it is follows from what is presented, not from where it is hosted or whether it costs money.

| Page | For | The one action | Layout |
| --- | --- | --- | --- |
| Project page | an open project | Open the repository | landing-project |
| Tool page | something to use at once | Use it, in the page itself | landing-tool |
| Concept page | one idea | Explore it | landing-concept |
| Presentation page | a talk | Open the slides | landing-presentation |
| Resource page | files to take away | Get the files | landing-resource |
| Event page | something on one day | Sign up, or view the programme | landing-event |
| Product page | something that is sold | Buy it or try it | landing-product |
| Profile page | a person or a company | Look at the work | landing-profile |

## The same page as slides

The product page, the project page and the event page are made of frames in the shape 16:9. The switch “Page / Slides” shows the same frames in the other form; nothing is written twice. On a wide screen a frame is at least as high as 16:9 and grows with its content. On a phone held upright it is an ordinary section.

Frames for both forms:

```html
<ui-frames>
  <section class="ui-frame" id="start">One message</section>
  <section class="ui-frame" id="what">The next one <aside class="notes">Only for the speaker</aside></section>
</ui-frames>
```

## Blocks

Only the opening and the next step are needed. Everything else is there when it has something to say.

## Resources

A heading that is a link, one sentence, and what kind of thing it is.

```html
<ul class="ui-resources">
  <li><h3><a href="patterns/learning.html">Exercises</a></h3><p>A short course with questions.</p><p class="ui-quiet">21 lessons</p></li>
  <li><h3><a href="#/dictionary">Words</a></h3><p>What the words on this website mean.</p><p class="ui-quiet">Dictionary</p></li>
</ul>
```

## Evidence

A claim, its number, and where the number can be looked up. Without a source, leave it out.

```html
<dl class="ui-evidence">
  <div><dt>No line runs through a foreign dot</dt><dd><strong>60</strong> made-up histories were measured; the drawing is on the page <a href="#/git-graph">Git graph</a></dd></div>
  <div><dt>Nothing was typed by hand</dt><dd><strong>2</strong> files were measured by a tool; see <a href="#/example-to-download">Example to download</a></dd></div>
</dl>
```

## Pictures of a program

Each picture says in one line what it shows.

```html
<ul class="ui-showcase">
  <li><figure><img src="fixtures/screenshots/table-2.0.0.png" width="1280" height="720" alt="A table with all things and their places" loading="lazy"><figcaption>The list</figcaption></figure></li>
  <li><figure><img src="fixtures/screenshots/form-1.0.0.png" width="1280" height="720" alt="A form for a new thing" loading="lazy"><figcaption>Something new</figcaption></figure></li>
</ul>
```

## Rules

- The first screen says what it is, for whom, and has the one action.

- One main action. It may stand there twice, at the top and at the end, with the same words and the same address.

- A link says where it leads. “Learn more” does not.

- A demonstration works. A picture of a program is a picture, and says so.

- Placeholders for logos and quotes are called placeholders until a real one is there, with permission.

Shown live, with JavaScript: https://cprima-resources.github.io/pages-template/#/choosing-a-landing-page
