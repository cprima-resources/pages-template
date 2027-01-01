# Loading and error states

Stands where content is loading, missing or failed.

Use: `<ui-state kind="loading|empty|error" heading="...">What to do next</ui-state>`

- Say what happened and what the reader can do.

Files: https://assets.cprima.net/ui/0.1.0-alpha.1/state.js, https://assets.cprima.net/ui/0.1.0-alpha.1/patterns.css. All of them are part of https://assets.cprima.net/ui/0.1.0-alpha.1/ui.js and ui.css.

Stands where content is loading, missing or failed, and says what to do next.

## Loading

```html
<ui-state kind="loading" heading="Loading the orders"></ui-state>
```

## Empty

```html
<ui-state kind="empty" heading="There are no orders yet"><p>The first one appears here.</p><button type="button" class="ui-button">New order</button></ui-state>
```

## Error

```html
<ui-state kind="error" heading="The orders could not be loaded"><p>Check the connection, then try again.</p><button type="button" class="ui-button">Try again</button></ui-state>
```

Shown live, with JavaScript: https://cprima-resources.github.io/pages-template/#/loading-and-error-states
