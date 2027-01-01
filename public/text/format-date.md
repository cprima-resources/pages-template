# Format date

Writes a date and a time the way the reader's language does.

## Lengths

```html
<span>Short: <wa-format-date date="2027-03-27T14:30:00" lang="en-GB"></wa-format-date></span>
<span>Long: <wa-format-date date="2027-03-27T14:30:00" weekday="long" day="numeric" month="long" year="numeric" lang="en-GB"></wa-format-date></span>
<span>With time: <wa-format-date date="2027-03-27T14:30:00" day="numeric" month="short" hour="numeric" minute="2-digit" hour-format="24" lang="en-GB"></wa-format-date></span>
```

## Languages

```html
<span>German: <wa-format-date date="2027-03-27T14:30:00" day="numeric" month="long" year="numeric" lang="de"></wa-format-date></span>
<span>French: <wa-format-date date="2027-03-27T14:30:00" day="numeric" month="long" year="numeric" lang="fr"></wa-format-date></span>
```

## Attributes of `<wa-format-date>`

- `date` (text, standard new Date()): The date/time to format.
- `weekday` (narrow | short | long): The format for displaying the weekday.
- `era` (narrow | short | long): The format for displaying the era.
- `year` (numeric | 2-digit): The format for displaying the year.
- `month` (numeric | 2-digit | narrow | short | long): The format for displaying the month.
- `day` (numeric | 2-digit): The format for displaying the day.
- `hour` (numeric | 2-digit): The format for displaying the hour.
- `minute` (numeric | 2-digit): The format for displaying the minute.
- `second` (numeric | 2-digit): The format for displaying the second.
- `time-zone-name` (short | long): The format for displaying the time.
- `time-zone` (text): The time zone to express the time in.
- `hour-format` (auto | 12 | 24, standard auto): The format for displaying the hour.

Shown live, with JavaScript: https://cprima-resources.github.io/pages-template/#/format-date
