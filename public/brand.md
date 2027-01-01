# Brand guide

How the websites of the brand look, and why. This text is for people and for language models. The same facts as data are
in `tokens.json`; the index of everything is `llms.txt`.

Statements are marked where it matters: **measured** was calculated, and anyone can repeat it. **Decision** is a choice,
without a claim that it is better than another one.

## In short

- Background: solarized-base3 (`#fdf6e3`). Text: solarized-base02 (`#073642`).
- The bar at the top of a page: solarized-orange (`#cb4b16`), with white (`#ffffff`) text.
- Links and buttons: `#19608f`, which is **not Solarized**. solarized-orange is not used for them.
- Text is set in Linux Libertine, headings and controls in Linux Biolinum, code in Noto Sans Mono.
- Pages use the names of roles, such as `--theme-brand`, and never the values. A theme gives the roles their values.

## The icon

<!-- icon:start -->
**Decision, for now:** the icon of the brand is `head-side-gear` of Font Awesome. It is not in the free files, so it only shows on a website with its own kit or its own copy of the icons; everywhere else `shapes` stands in its place. It is never redrawn or imitated. The favicon is a file, and stays as it is. To change the icon, change brand.json in web-assets.
<!-- icon:end -->

## Names of colours

The 16 colours of Solarized have names of their own, and only those are used: solarized-base03 to solarized-base3,
solarized-yellow, solarized-orange, solarized-red, solarized-magenta, solarized-violet, solarized-blue, solarized-cyan and
solarized-green. In a stylesheet they are `--solarized-orange` and so on.

A role says what a colour is used for. It is not the name of a colour. In the theme Solarized light:

<!-- roles:start -->
| Role | Name in a page | Solarized name | Value |
| --- | --- | --- | --- |
| Background | `--theme-ground` | solarized-base3 | `#fdf6e3` |
| Surface | `--theme-surface` | solarized-base2 | `#eee8d5` |
| Border | `--theme-border` | solarized-base1 | `#93a1a1` |
| Primary text | `--theme-text` | solarized-base02 | `#073642` |
| Quiet text | `--theme-quiet` | not Solarized; instead of solarized-base00, 4.13 to 1 on the background | `#50656c` |
| Accent for interactive elements | `--theme-accent` | not Solarized; instead of solarized-blue, 3.41 to 1 on the background | `#19608f` |
| Success | `--theme-success` | not Solarized; instead of solarized-green, 2.97 to 1 on the background | `#5a6800` |
| Warning | `--theme-warning` | not Solarized; instead of solarized-yellow, 2.98 to 1 on the background | `#7c5e00` |
| Danger | `--theme-danger` | not Solarized; instead of solarized-red, 4.29 to 1 on the background | `#b3211f` |
| Brand identity | `--theme-brand` | solarized-orange | `#cb4b16` |
| Text on the brand colour | `--theme-on-brand` | white | `#ffffff` |
<!-- roles:end -->

Where the table says "not Solarized", the Solarized colour for that role is too faint for text. **Measured**: text needs
4.5 to 1, and every value was made darker or lighter until it passed on the background and on surfaces. These values have
no colour names; call them by their role and value.

## solarized-orange

Decisions of the brand:

- solarized-orange is the first colour of the brand. It stands for the sender, in the bar at the top of the page.
- The heading in the bar is short.
- solarized-orange may mark things that are not text: the line under a main heading, the line beside a quotation or a command.
- A statement, one large and bold sentence, may be solarized-orange.
- The highlighted price tier has a frame and a strip in solarized-orange. In the strip it says in words why it stands out.

Measured: the contrast of solarized-orange with white, black and every base tone, by the formula of the Web Content
Accessibility Guidelines (WCAG) 2. It is the same in both directions. Text needs 4.5 to 1. Large text needs 3 to 1; large
means at least 24 pixels, or at least 18.66 pixels and bold.

<!-- contrast:start -->
| With solarized-orange | Value | Contrast | Allowed for |
| --- | --- | --- | --- |
| white | `#ffffff` | 4.608 | any text |
| black | `#000000` | 4.557 | any text |
| solarized-base03 | `#002b36` | 3.258 | large or bold text only |
| solarized-base02 | `#073642` | 2.821 | no text |
| solarized-base01 | `#586e75` | 1.168 | no text |
| solarized-base00 | `#657b83` | 1.034 | no text |
| solarized-base0 | `#839496` | 1.457 | no text |
| solarized-base1 | `#93a1a1` | 1.723 | no text |
| solarized-base2 | `#eee8d5` | 3.761 | large or bold text only |
| solarized-base3 | `#fdf6e3` | 4.272 | large or bold text only |
<!-- contrast:end -->

What follows from it:

- White on solarized-orange is right for text of any size. This is what the themes use.
- solarized-base3 on solarized-orange is for large or bold text only. The same holds the other way round.
- No other base tone makes readable ordinary text on solarized-orange.

## Typefaces

| Use | Typeface | Token |
| --- | --- | --- |
| Long text | Linux Libertine | `--ui-font-text` |
| Headings | Linux Biolinum | `--ui-font-heading` |
| Controls, labels, navigation, tables | Linux Biolinum | `--ui-font-control` |
| Code | Noto Sans Mono | `--ui-font-code` |

- Decision of the brand: these three families, Linux Libertine for text and Linux Biolinum for main headings. That
  controls, navigation and tables have Linux Biolinum too is a decision made for this styleguide.
- Measured: the small letters of Linux Libertine reach 0.43 of the size, those of Noto Sans Mono 0.54. So text is set at 19
  pixels instead of the usual 16, and code at 0.82 of the text around it.
- All three have the letters ä, ö, ü and ß. None of them has Armenian letters, as in ՍՈՆԱ. Those come from Sylfaen or
  Noto Serif Armenian, or from what the device has.
- While they load, and if they cannot be loaded, Charter, Georgia or Cambria stand in for Linux Libertine, and the typeface
  of the device for Linux Biolinum.
- The files are on assets.cprima.net under `fonts/`, with their licences. They are packed but otherwise unchanged, which
  the SIL Open Font License asks for when the reserved names are kept.

## Domains

Work of the brand is sorted by four domains. The idea comes from TOGAF, a method for describing organisations; no
conformity is claimed. Each has a coloured dot, and always its words beside it:

| Domain | Words | Colour |
| --- | --- | --- |
| `biz` | Business | solarized-blue (`#268bd2`) |
| `dat` | Data | solarized-red (`#dc322f`) |
| `app` | Application | solarized-yellow (`#b58900`) |
| `tec` | Technology | solarized-green (`#859900`) |

## Where the patterns come from

Earlier websites of the brand are the evidence. What was corrected, was corrected because of the measured contrast.

- **MotifMinimalism**: the band for the alpha version above the bar, the round sign in the bar, the long article, topics that
  are not written yet, sources, glossary, examples to download with results. Corrected: the text in the band had
  solarized-blue on solarized-base01, 1.46 to 1; unfinished topics were too faint.
- **Practical Digital Housekeeping**: the opening block between two lines, the statement, the dash above a heading, the
  command with a line at its left. Corrected: the small print in the footer was too faint.
- **GuidedMapping**: the filled opening block with a line in solarized-yellow, the line under the main heading. Corrected:
  ordinary text in the block is white instead of solarized-base3.
- **The career website and cprima-forge**: the minimal page, one narrow column with a statement or a thin line at the top.

## Width of a page

The visitor chooses between narrow, standard, wide and full, and the choice holds for every page of a website. Running text
is never wider than `--ui-read`, because long lines are hard to follow; tables, pictures and code use the space.

## Do

- Use the bar in solarized-orange once per page, at the top.
- Use white for text in the bar.
- Use `--theme-accent` for links and buttons.
- Say "passed" and "failed" in words too, not only with a colour.

## Do not

- No solarized-base3 for ordinary text in the bar: 4.272 to 1 is too little.
- No solarized-orange for ordinary text on solarized-base3: it is the same 4.272 to 1.
- No solarized-orange for an error. Errors have a role of their own, `--theme-danger`.
- No fixed values in a page. They stay light when the page turns dark.
- No invented names for colours.

## Themes

Solarized light and Solarized dark. "Automatic" follows the device. A website can add themes of its own. The bar stays
solarized-orange in both.

## What has no source

- No study about solarized-orange was found, and none is claimed here. That it is the brand's colour is a decision. What is
  measured is only how well it can be read.
- The brand has a picture for dos and don'ts, with a thumb down in solarized-orange and a thumb up in solarized-green. It
  contains no written rules, so the lists above were not taken from it.
- In that picture solarized-orange stands for "do not". Beside the bar this can be misunderstood. The brand has not decided
  that question.
- Earlier material names solarized-blue (`#268bd2`) for links. The themes deviate from it, because it reaches only 3.41 to
  1 on solarized-base3.

The 16 Solarized colours are by Ethan Schoonover, under the MIT licence.

## Panels inside other programs

- **Inside UiPath Studio** (layout `studio-panel`) the bar at the top is solarized-orange with white text, and it is the only place of the brand. The panel has schemes of its own: light, dark, and high contrast, dark and light.
- **Inside VS Code** (layout `editor-panel`) there is no brand at all: no bar, no colour of Solarized, no typeface of its own. Every colour is a variable of the editor.
- The typefaces of the brand and the width switcher apply to neither. Text in a panel stands directly beside text of the program, and the program decides the width.
- Neither has the header or the footer of the websites.
