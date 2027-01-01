# Known date

A date people know by heart, such as a birthday, typed in three fields.

## Empty and filled

```html
<wa-known-date label="Date of birth" hint="For example 27 3 1987" locale="en-GB"></wa-known-date>
<wa-known-date label="Date of the contract" value="2027-03-27" locale="en-GB"></wa-known-date>
```

## Order of the country

The order of the fields follows the language.

```html
<wa-known-date label="United States" value="2027-03-27" locale="en-US"></wa-known-date>
<wa-known-date label="Deutschland" value="2027-03-27" locale="de-DE"></wa-known-date>
```

## States

```html
<wa-known-date label="Only to read" value="2027-01-01" readonly locale="en-GB"></wa-known-date>
<wa-known-date label="Switched off" value="2027-01-01" disabled locale="en-GB"></wa-known-date>
```

## Attributes of `<wa-known-date>`

- `value` (text): The default value used for form reset.
- `disabled` (on / off, standard false): Disables the known date.
- `required` (on / off, standard false): Makes the known date required for form submission.
- `readonly` (on / off, standard false): Makes the fields non-editable.
- `size` (xs | s | m | l | xl, standard m): The known date's size.
- `appearance` (text, standard outlined): The known date's visual appearance.
- `pill` (on / off, standard false): Draws pill-style fields with rounded edges.
- `label` (text): The known date's label.
- `hint` (text): The known date's hint.
- `autocomplete` (text): Browser autofill family.
- `min` (text): Earliest selectable date as YYYY-MM-DD.
- `max` (text): Latest selectable date as YYYY-MM-DD.
- `locale` (text): BCP-47 locale override.

Shown live, with JavaScript: https://cprima-resources.github.io/pages-template/#/known-date
