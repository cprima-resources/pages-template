# Event timeline

Use it for: events in their order. Not for: how long something took.

Use: `<ui-timeline src="data.json" direction="across">, data as the contract timeline/1`

- Distances are equal, not true; for true distances use the incident timeline.

Files: https://assets.cprima.net/ui/0.1.0-alpha.1/press.js, https://assets.cprima.net/ui/0.1.0-alpha.1/press.css. All of them are part of https://assets.cprima.net/ui/0.1.0-alpha.1/ui.js and ui.css.

Events in their order, beside each other or below each other. The distances are equal; where they have to be true, use the incident timeline.

## Beside each other

Where there is no room for that, they stand below each other.

```html
<ui-timeline src="fixtures/articles/timeline.json" direction="across" id="timeline-across"></ui-timeline>
```

## Below each other

For longer texts, and for many events.

```html
<ui-timeline id="timeline-down"></ui-timeline>
<script type="module">
  import "ui";
  document.getElementById("timeline-down").data = {
    title: "One chair", summary: "Four days, two of them only for waiting.", source: "an invented story", contract: "timeline/1",
    events: [{ id: "1", date: "2026-10-05", title: "It arrives", text: "One leg is loose, and the seat has a hole." }, { id: "2", date: "2026-10-06", title: "It is glued", text: "The glue needs a day and a night." }, { id: "3", date: "2026-10-08", title: "It gets a new seat" }, { id: "4", date: "2026-10-09", title: "It goes home" }],
  };
</script>
```

Shown live, with JavaScript: https://cprima-resources.github.io/pages-template/#/event-timeline
