# Incident timeline

What happened when: a scale with true distances, and the events in words.

Use: `<ui-incident src="data.json"></ui-incident> or element.data = { title, summary, events }`

- Times stand in their order; an earlier time after a later one is refused.

Files: https://assets.cprima.net/ui/0.1.0-alpha.1/records.js, https://assets.cprima.net/ui/0.1.0-alpha.1/newspaper.css. All of them are part of https://assets.cprima.net/ui/0.1.0-alpha.1/ui.js and ui.css.

What happened when, and how long it took from one thing to the next.

## The lights go out

On the scale the distances are true; below it stand the events.

```html
<ui-incident src="fixtures/articles/chart-incident.json" id="incident"></ui-incident>
```

## Close together

Events at nearly the same time stand above each other.

```html
<ui-incident id="incident-edge"></ui-incident>
<script type="module">
  import "ui";
  document.getElementById("incident-edge").data = {
    title: "A quick repair", summary: "Three things in two minutes, and then a long wait.", source: "an invented event",
    events: [{ time: "10:00", title: "It breaks" }, { time: "10:01", title: "It is seen" }, { time: "10:02", title: "It is reported" }, { time: "12:30", title: "It is repaired" }],
  };
</script>
```

Shown live, with JavaScript: https://cprima-resources.github.io/pages-template/#/incident-timeline
