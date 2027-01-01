# Process diagram

Use it for: a process that was drawn in another program and saved as a BPMN 2.0 file. Not for: drawing or running a process.

Use: `<ui-process-diagram src="process.bpmn">, with choose for a file of the visitor; on a slide with data-steps`

- The places are those of the file; nothing is arranged anew.
- What has no sign here is a labelled box and is named below the picture.
- A file without coordinates becomes a list, and the page says so.
- Nothing is executed, loaded from elsewhere or sent.

Files: https://assets.cprima.net/ui/0.1.0-alpha.1/process-diagram.js, https://assets.cprima.net/ui/0.1.0-alpha.1/diagram.js, https://assets.cprima.net/ui/0.1.0-alpha.1/charts.js, https://assets.cprima.net/ui/0.1.0-alpha.1/slide-parts.js, https://assets.cprima.net/ui/0.1.0-alpha.1/diagram.css. All of them are part of https://assets.cprima.net/ui/0.1.0-alpha.1/ui.js and ui.css.

Shows a process that was drawn in another program and saved as a file of the kind BPMN 2.0. Every part stands where the file puts it. Nothing is executed, and a file that you open stays in your browser.

## A small process

Choose a part with the mouse, or go along the flow with the arrow keys: right and left along the lines, up and down between the ways.

```html
<ui-process-diagram src="fixtures/diagrams/lending-small.bpmn"></ui-process-diagram>
```

## Everything that is known here

Two parties, lanes, all sorts of tasks, events and gateways, a second picture, and one thing that has no sign here and is shown as a labelled box.

```html
<ui-process-diagram id="process-all" src="fixtures/diagrams/lending-everything.bpmn"></ui-process-diagram>
```

## A file of yours

The file is read in this browser and sent nowhere. At most 5 MB.

```html
<ui-process-diagram choose></ui-process-diagram>
```

## On a slide

On a slide the process is walked through part by part. What has been reached is strong, what is still to come is quiet, and the words below say what it is.

### From the question to the machine

Shown live, with JavaScript: https://cprima-resources.github.io/pages-template/#/process-diagram
