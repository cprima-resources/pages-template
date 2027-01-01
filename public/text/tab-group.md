# Tab group

Several views of the same thing in one place. From the component library.

Use: `<wa-tab-group><wa-tab panel="a">A</wa-tab><wa-tab-panel name="a">...</wa-tab-panel></wa-tab-group>`

- Not for steps that follow each other.

Several contents in one place, one visible at a time.

## Tabs above

```html
<wa-tab-group active="work">
  <wa-tab panel="work">Work</wa-tab>
  <wa-tab panel="price">Price</wa-tab>
  <wa-tab panel="later" disabled>Later</wa-tab>
  <wa-tab-panel name="work">A new seat for the chair, and oil for the wood.</wa-tab-panel>
  <wa-tab-panel name="price">65 €, with the material.</wa-tab-panel>
  <wa-tab-panel name="later">Nothing yet.</wa-tab-panel>
</wa-tab-group>
```

## Tabs at the side

```html
<wa-tab-group placement="start">
  <wa-tab panel="profile">Profile</wa-tab>
  <wa-tab panel="notices">Notices</wa-tab>
  <wa-tab-panel name="profile">Name and picture</wa-tab-panel>
  <wa-tab-panel name="notices">When we may write to you</wa-tab-panel>
</wa-tab-group>
```

## Many tabs

Arrows appear when there is no room.

```html
<wa-tab-group>
  <wa-tab panel="m1">January</wa-tab><wa-tab panel="m2">February</wa-tab><wa-tab panel="m3">March</wa-tab>
  <wa-tab panel="m4">April</wa-tab><wa-tab panel="m5">May</wa-tab><wa-tab panel="m6">June</wa-tab>
  <wa-tab panel="m7">July</wa-tab><wa-tab panel="m8">August</wa-tab><wa-tab panel="m9">September</wa-tab>
  <wa-tab-panel name="m1">31 days</wa-tab-panel><wa-tab-panel name="m2">28 days</wa-tab-panel><wa-tab-panel name="m3">31 days</wa-tab-panel>
  <wa-tab-panel name="m4">30 days</wa-tab-panel><wa-tab-panel name="m5">31 days</wa-tab-panel><wa-tab-panel name="m6">30 days</wa-tab-panel>
  <wa-tab-panel name="m7">31 days</wa-tab-panel><wa-tab-panel name="m8">31 days</wa-tab-panel><wa-tab-panel name="m9">30 days</wa-tab-panel>
</wa-tab-group>
```

## Attributes of `<wa-tab-group>`

- `active` (text): Sets the active tab.
- `placement` (top | bottom | start | end, standard top): The placement of the tabs.
- `activation` (auto | manual, standard auto): When set to auto, navigating tabs with the arrow keys will instantly show the corresponding tab panel.
- `without-scroll-controls` (on / off, standard false): Disables the scroll arrows that appear when tabs overflow.

## Attributes of `<wa-tab>`

- `panel` (text): The name of the tab panel this tab is associated with.
- `disabled` (on / off, standard false): Disables the tab and prevents selection.

## Attributes of `<wa-tab-panel>`

- `active` (on / off, standard false): When true, the tab panel will be shown.

Shown live, with JavaScript: https://cprima-resources.github.io/pages-template/#/tab-group
