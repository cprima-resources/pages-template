# Price tiers

Three or four offers side by side, one highlighted, with a switch between monthly and yearly.

Use: `<ui-prices currency="EUR" tax="including 19 % tax"><ul class="ui-tiers"><li class="ui-tier" data-highlight>...<p class="ui-price" data-month="12" data-year="120">...</p></li></ul></ui-prices>`

- The price shows currency, period and tax.
- Mark the highlighted tier in words (ui-tier-mark), not by colour alone.
- Nothing is selected in advance that costs extra, and no condition is hidden.

Files: https://assets.cprima.net/ui/0.1.0-alpha.1/prices.js, https://assets.cprima.net/ui/0.1.0-alpha.1/marketing.css. All of them are part of https://assets.cprima.net/ui/0.1.0-alpha.1/ui.js and ui.css.

What it costs, side by side. The price says currency, period and tax, and monthly or yearly changes all of it together.

## Three tiers

The suggested one is marked in words and in the brand colour. Product and prices are invented.

```html
<ui-prices currency="EUR" tax="including 19 % tax">
  <ul class="ui-tiers">
    <li class="ui-tier">
      <h3>Single</h3>
      <p>For one person.</p>
      <p class="ui-price" data-month="0" data-year="0">0 € per month, including 19 % tax</p>
      <ul><li>50 entries</li><li>One list</li></ul>
      <wa-button appearance="outlined" variant="neutral">Start with Single</wa-button>
    </li>
    <li class="ui-tier" data-highlight>
      <p class="ui-tier-mark">Our suggestion for teams</p>
      <h3>Team</h3>
      <p>For up to ten people.</p>
      <p class="ui-price" data-month="12" data-year="120">12 € per month, including 19 % tax</p>
      <ul><li>Any number of entries</li><li>Shared lists</li><li>Reminders</li></ul>
      <wa-button variant="brand">Choose Team</wa-button>
    </li>
    <li class="ui-tier">
      <h3>House</h3>
      <p>For more than ten people.</p>
      <p class="ui-price" data-month="39" data-year="390">39 € per month, including 19 % tax</p>
      <ul><li>Everything in Team</li><li>Several places</li><li>Help by telephone</li></ul>
      <wa-button appearance="outlined" variant="neutral">Choose House</wa-button>
    </li>
  </ul>
</ui-prices>
```

## Yearly from the start

Set the period by script. Say in the text when something other than the monthly price is shown first.

```html
<ui-prices id="prices-year" currency="EUR" tax="including 19 % tax" label="Shown first: yearly">
  <ul class="ui-tiers">
    <li class="ui-tier"><h3>Team</h3><p class="ui-price" data-month="12.5" data-year="125">12.50 € per month</p></li>
    <li class="ui-tier"><h3>House</h3><p class="ui-price" data-month="39" data-year="390">39 € per month</p></li>
  </ul>
</ui-prices>
<script type="module">
  import "ui";
  document.getElementById("prices-year").period = "year";
</script>
```

## On a slide

Three tiers fit on one slide, the suggested one marked in words. More than four go on two slides, and both say which one they are. The switch shows the same content as slides.

### Three tiers

- SingleFor one person.

0 € per month

- 50 entries
- One list

- Our suggestion for teams

TeamFor up to ten people.

12 € per month

- Any number of entries
- Shared lists

- HouseFor more than ten.

39 € per month

- Everything in Team
- Several places

### Six tiers

- SingleFor one person.

0 € per month

- PairFor two people.

5 € per month

- Our suggestion for teams

TeamFor up to ten people.

12 € per month

- FloorFor up to thirty.

25 € per month

- HouseFor up to a hundred.

39 € per month

- StreetFor more than that.

90 € per month

Shown live, with JavaScript: https://cprima-resources.github.io/pages-template/#/price-tiers
