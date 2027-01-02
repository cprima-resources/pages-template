# pages-template

A website that shows every theme, icon and component of [web-assets](https://github.com/cprima-resources/web-assets)
live, with the code to copy. It is two things:

- **Demo:** <https://cprima-resources.github.io/pages-template/>
- **Template** for new websites: header, navigation, sidebar with search, content, "on this page", footer, three themes.

It is made of plain files: change a file, and the website has changed. Only made-up data, texts for language models and some
pictures are written by the scripts in `tools/`.

## The files

| File | What it is |
| --- | --- |
| `public/index.html` | the frame: header, sidebar, main area, footer, and the lines that load web-assets |
| `public/site.js` | the navigation: every group and every page, one line each |
| `public/content/*.html` | the content, one file per group, one `<page-content id="...">` per page |
| `public/app.js`, `public/app.css` | the behaviour and the look of the frame |
| `public/theme.css` | the website's own theme |
| `public/attributes.json` | data of the attribute tables; written by `tools/attributes.py`, do not change it by hand |
| `public/checks.js` | the page "Checks" |
| `public/examples/`, `public/images/` | files the examples use; the pictures are drawn for this website |
| `public/patterns/` | whole pages: documentation, newspaper, landing pages, slides and others |
| `public/fixtures/`, `samples/` | made-up data that the examples show |
| `public/llms.txt`, `public/brand.md`, `public/tokens.json`, `public/text/` | the same guide for language models; written by `tools/guide.py` |
| `tools/` | scripts that write the files named above; each has its command at its top |
| `tests/` | the check that runs before publishing |

## Write a page

Add a line to `public/site.js`, and a part with the same name to the content file of that group:

```html
<page-content id="opening-hours">
<p class="ui-lead">One sentence on what this page is about.</p>
<p>Ordinary HTML.</p>
</page-content>
```

The address of the page is then `#/opening-hours`. Two more elements are understood there:

- `<live-example title="..." text="..." layout="row">...</live-example>` shows its content live and as code with a copy
  button. `layout` is `row`, `stack` or `block`.
- `<code-block label="...">...</code-block>` shows its content as code only.

Scripts inside a page are written as `<script type="module">`.

## Make a website from it

1. On GitHub: "Use this template", then "Create a new repository". On the free plan it has to be public.
2. Name its branch `exploration`, or change the name in `.github/workflows/pages.yml`.
3. Switch Pages on: Settings, Pages, Source: "GitHub Actions". Then run the workflow "Check and publish" once by hand.
4. Change the name of the website in `public/index.html` and at the top of `public/app.js`, and the links in the footer.
5. Delete what shows the elements: all files in `public/content/` except `pages.html`, their groups in `public/site.js`,
   `public/attributes.json`, `public/examples/`, `public/patterns/`, `public/fixtures/`, `public/images/` except `icon.svg`,
   `public/checks.js`, `samples/`, `tools/` except `build.py` and `footer.mjs`, and `tests/`. In the workflow delete the job
   `check` and the line `needs: check`.
6. Write your own pages in `public/content/pages.html`, and keep the page `start`.
7. Change the values in `public/theme.css`, or delete the file and its two lines in `public/index.html`.

## Check it

    uv run tests/check.py BROWSER [--assets ../web-assets/public]

`BROWSER` is the path of a Chromium-based browser. It is started hidden with an empty profile and opens every page in
every theme at 390, 820 and 1440 pixels. It reports script errors, requests that fail or go to another address than
assets.cprima.net and the website, components that do not load, examples with nothing to see, text with a contrast below
4.5 to 1 (3 to 1 for large text), and pages that scroll sideways. It also uses the menu, the search and the keyboard.
`--address URL` checks a published website, `--pictures FOLDER` saves a picture of every page. `--assets` tests with a copy of
web-assets that is not published yet. `--part NAME,NAME` runs only some checks.

After a change of content, data or patterns:

    uv run --no-project python tools/guide.py ../web-assets/public

Every other script in `tools/` that writes files has `--check`, which changes nothing and fails when a file is not as the
script writes it; the workflow uses it. The reference pictures of the layouts are made with `--part look --update`; look at
them before you keep them. By hand, now and then: `uv run tools/quotations.py` asks the sources whether the quotations still
stand there, and `uv run --python 3.13 tools/screenshots.py --check` and `tools/drawings.py --check` compare the pictures.
Their bytes depend on the Python version, so the workflow leaves them out.

## A new version of web-assets

Change the version numbers in `public/index.html`, `public/examples/page.html` and the code on the start page. For a new
version of the components also write the attribute tables again; the command is at the top of `tools/attributes.py`.

## The footer

1. Every page ends with an empty `<site-footer>`. Its kind follows from the layout. The page "Footer" shows how it works.
2. `public/footer.json` says what this website has different. **Change repository and licence there first** in a new website.
3. Contact, Impressum and privacy have their addresses in the default, for all websites. This file can change them. The test
   knows that contact and privacy do not exist yet; see `PAGES_TO_COME` in `tests/check.py`.
4. The workflow runs `tools/footer.mjs`, which writes the finished footer into the pages it uploads. Do not commit its result.
   It fails while an address is not set.
5. `tools/build.py` writes `public/build.json` in the workflow. Do not commit it; on localhost the footer says "local preview".

The default stands in the repository web-assets, in `public/site/footer.json`; after a change run `tools/guide.py` here, so
that `llms.txt` has it too.

## With a domain of its own

**Keep this order.** Otherwise GitHub may remember for up to an hour that the domain does not exist.

1. Where the domain is managed: a record of type `CNAME` from the name to `<owner>.github.io`.
2. Wait until it is found: `nslookup -type=CNAME <name> 1.1.1.1`
3. On GitHub: Settings, Pages, Custom domain.
4. When the certificate is there, switch on "Enforce HTTPS", and check that the domain is still entered.

Licence: [Apache 2.0](LICENSE). The descriptions in `public/attributes.json` come from the component library (MIT
licence, <https://assets.cprima.net/webawesome/3.16.0/LICENSE.md>).
