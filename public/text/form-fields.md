# Form fields

Fields for text, numbers and dates, each inside its label.

## Kinds

The kind decides which keyboard a phone shows.

```html
<label>Name <input type="text" autocomplete="name" placeholder="First and last name"></label>
<label>E-mail <input type="email" autocomplete="email" placeholder="name@example.org"></label>
<label>Number <input type="number" value="3" min="1" max="10"></label>
<label>Date <input type="date" value="2027-03-01"></label>
<label>Password <input type="password" value="not a real one" autocomplete="off"></label>
```

## Longer text and lists

```html
<label>Message <textarea rows="3">Several lines fit in here.</textarea></label>
<label>Country
  <select>
    <option>Austria</option>
    <option selected>Germany</option>
    <option>Switzerland</option>
  </select>
</label>
```

## States

```html
<label>Required <input type="text" required placeholder="Must be filled in"></label>
<label>Only to read <input type="text" value="Order 1042" readonly></label>
<label>Switched off <input type="text" value="Not available" disabled></label>
```

## Group

A field set names fields that belong together.

```html
<form>
  <fieldset class="wa-stack">
    <legend>Address</legend>
    <label>Street <input type="text" autocomplete="off"></label>
    <label>Town <input type="text" autocomplete="off"></label>
  </fieldset>
</form>
```

Shown live, with JavaScript: https://cprima-resources.github.io/pages-template/#/form-fields
