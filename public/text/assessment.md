# Assessment

Use it for: questions with points. Not for: grades that count; nothing is sent or kept.

Use: `For questions in a text file (GIFT), one at a time and with feedback: <ui-quiz src="questions.gift" label="..." summary="...">, for practice and not for exams, because the answers are in the file. With points: <ui-quiz src="data.json">, data as the contract assessment/1 (contracts/assessment.schema.json)`

- An answer in own words is never judged by the page.

Files: https://assets.cprima.net/ui/0.1.0-alpha.1/games.js, https://assets.cprima.net/ui/0.1.0-alpha.1/contracts.js, https://assets.cprima.net/ui/0.1.0-alpha.1/press.css. All of them are part of https://assets.cprima.net/ui/0.1.0-alpha.1/ui.js and ui.css.

Questions with points, answers to choose from or to write, and the reason for each answer. It is the same quiz as the one of the newspaper.

## After the first unit

What you write yourself is never judged by the page.

```html
<ui-quiz id="assessment" src="fixtures/data/assessment.json"></ui-quiz>
```

## Questions as a text file

The same element also reads questions from a file in the text format GIFT, one after the other and each with its own answer: see the lesson with questions.

Shown live, with JavaScript: https://cprima-resources.github.io/pages-template/#/assessment
