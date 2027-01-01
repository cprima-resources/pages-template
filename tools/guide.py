"""Writes what language models and programs read, from the files of web-assets, so that nothing is stated twice:

  public/tokens.json   the design tokens
  public/llms.txt      the index
  public/brand.md      only its two tables, between the marks
  public/text/*.md     every page about a pattern or an element, as text, because the pages themselves need JavaScript

Run: uv run --no-project python tools/guide.py ../web-assets/public [--check]
--check changes nothing and fails when one of the files is not up to date.
"""

import html
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent / "public"
SITE = "https://cprima-resources.github.io/pages-template"
PUBLISHED = "https://assets.cprima.net"
assets = pathlib.Path(sys.argv[1])
check = "--check" in sys.argv

versions = dict(re.findall(r'(\w+): "([\d.]+[\w.-]*)"', re.search(r"versions = \{(.*?)\}", (ROOT / "assets.js").read_text("utf-8")).group(1)))
theme_css = (assets / "theme" / versions["theme"] / "theme.css").read_text("utf-8")
ui = assets / "ui" / versions["ui"]
layouts = json.loads((ui / "layouts.json").read_text("utf-8"))
patterns = json.loads((ui / "patterns.json").read_text("utf-8"))["patterns"]


def block(selector, css):
    return css[css.index(selector):].split("{", 1)[1].split("}", 1)[0]


def values(text, prefix):
    return dict(re.findall(rf"(--{prefix}-[\w-]+):\s*([^;]+);", text))


palette = values(block(":root {", theme_css), "solarized")
light = values(block('[data-theme="solarized-light"] {', theme_css), "theme")
dark = values(block('[data-theme="solarized-dark"] {', theme_css), "theme")
sizes = values(block(":root {", (ui / "tokens.css").read_text("utf-8")), "ui")
names = {value: name.removeprefix("--") for name, value in palette.items()}


def luminance(colour):
    parts = [int(colour[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    return sum(w * (c / 12.92 if c <= .04045 else ((c + .055) / 1.055) ** 2.4) for w, c in zip((.2126, .7152, .0722), parts))


def contrast(a, b):
    high, low = sorted((luminance(a), luminance(b)), reverse=True)
    return (high + .05) / (low + .05)


def allowed(ratio):
    return "any text" if ratio >= 4.5 else "large or bold text only" if ratio >= 3 else "no text"


def cut(ratio):  # for showing only; what is allowed is decided with the exact value
    return round(ratio, 3)


ROLES = [
    ("Background", "ground", "The page itself", ()),
    ("Surface", "surface", "Areas that stand out a little", ()),
    ("Border", "border", "Lines and frames", ()),
    ("Primary text", "text", "Ordinary text", ("ground", "surface")),
    ("Quiet text", "quiet", "Less important text", ("ground", "surface")),
    ("Accent for interactive elements", "accent", "Links and main actions", ("ground", "surface")),
    ("Success", "success", "It worked", ("ground", "surface")),
    ("Warning", "warning", "Take care", ("ground", "surface")),
    ("Danger", "danger", "It failed, or cannot be undone", ("ground", "surface")),
    ("Brand identity", "brand", "The bar at the top of a page", ()),
    ("Text on the brand colour", "on-brand", "Text in the bar", ("brand",)),
]
if {f"--theme-{role[1]}" for role in ROLES} != set(light) or set(light) != set(dark):
    sys.exit("the roles in tools/guide.py and the names in theme.css differ")


# Roles whose value is not Solarized, and the Solarized colour that would be too faint for them.
STANDS_FOR = {"quiet": "base00", "accent": "blue", "success": "green", "warning": "yellow", "danger": "red"}


def tone(theme, name):
    value = theme[f"--theme-{name}"]
    if value in names:
        return {"value": value, "solarized": names[value]}
    if name == "on-brand":
        return {"value": value, "solarized": None, "name": "white"}
    near = f"--solarized-{STANDS_FOR[name]}"
    return {"value": value, "solarized": None, "instead_of": near.removeprefix("--"),
            "because": f"{near.removeprefix('--')} reaches only {min(contrast(palette[near], theme[f'--theme-{ground}']) for ground in ('ground', 'surface')):.2f} to 1 on the background or a surface"}


icon = json.loads((assets / "ui" / versions["ui"] / "brand.json").read_text("utf-8"))["icon"]
tokens = {
    "description": "Design tokens of the brand. Pages use the names (token), never the values.",
    "generated_from": {"colours": f"{PUBLISHED}/theme/{versions['theme']}/theme.css", "sizes": f"{PUBLISHED}/ui/{versions['ui']}/tokens.css"},
    "versions": versions,
    "icon": icon,
    "roles": [{
        "role": role, "token": f"--theme-{name}", "use": use,
        "solarized-light": tone(light, name), "solarized-dark": tone(dark, name),
        **({"contrast": {theme: {f"on --theme-{ground}": cut(contrast(values_[f"--theme-{name}"], values_[f"--theme-{ground}"])) for ground in grounds}
                         for theme, values_ in (("solarized-light", light), ("solarized-dark", dark))}} if grounds else {}),
    } for role, name, use, grounds in ROLES],
    "note": "\"solarized\" is null where a value is not one of the 16 Solarized colours. Such a value has no colour name; \"instead_of\" names the Solarized colour it stands in for.",
    "solarized": {name.removeprefix("--"): value for name, value in palette.items()},
    "sizes": sizes,
    "solarized-orange": {
        "value": palette["--solarized-orange"],
        "rule": "WCAG 2: 4.5 to 1 for text; 3 to 1 for text of at least 24 px, or at least 18.66 px and bold.",
        "contrast": [{"with": name, "value": value, "ratio": cut(contrast(palette["--solarized-orange"], value)),
                      "allowed_for": allowed(contrast(palette["--solarized-orange"], value))}
                     for name, value in [("white", "#ffffff"), ("black", "#000000"),
                                         *((n.removeprefix("--"), v) for n, v in palette.items() if "base" in n)]],
    },
}

def called(name):
    it = tone(light, name)
    return it["solarized"] or it.get("name") or f"not Solarized; instead of {it['instead_of']}, {contrast(palette['--' + it['instead_of']], light['--theme-ground']):.2f} to 1 on the background"


roles_table = "\n".join(["| Role | Name in a page | Solarized name | Value |", "| --- | --- | --- | --- |"] + [
    f"| {role} | `--theme-{name}` | {called(name)} | `{light[f'--theme-{name}']}` |" for role, name, *_ in ROLES])
contrast_table = "\n".join(["| With solarized-orange | Value | Contrast | Allowed for |", "| --- | --- | --- | --- |"] + [
    f"| {entry['with']} | `{entry['value']}` | {entry['ratio']:.3f} | {entry['allowed_for']} |" for entry in tokens["solarized-orange"]["contrast"]])
brand = (ROOT / "brand.md").read_text("utf-8")
icon_text = (f"**Decision, {icon['decision']}:** the icon of the brand is `{icon['name']}` of {icon['library']}. It is not in the free files, so it only shows on a website with its own kit or its own "
             f"copy of the icons; everywhere else `{icon['fallback']}` stands in its place. It is never redrawn or imitated. The favicon is a file, and stays as it is. To change the icon, change brand.json in web-assets.")
for name, table in (("roles", roles_table), ("contrast", contrast_table), ("icon", icon_text)):
    brand = re.sub(rf"(<!-- {name}:start -->\n).*?(<!-- {name}:end -->)", lambda m, t=table: f"{m[1]}{t}\n{m[2]}", brand, flags=re.S)

at = {name: f"{PUBLISHED}/{name}/{version}" for name, version in versions.items()}
HEAD = f"""<script src="{at['theme']}/theme.js"></script>
<script src="{at['ui']}/width.js"></script>
<link rel="stylesheet" href="{at['webawesome']}/styles/webawesome.css">
<link rel="stylesheet" href="{at['fontawesome']}/css/all.min.css">
<link rel="stylesheet" href="{at['theme']}/theme.css">
<link rel="stylesheet" href="{at['theme']}/fontawesome.css">
<link rel="stylesheet" href="{at['theme']}/webawesome.css">
<link rel="stylesheet" href="{at['ui']}/ui.css">
<script type="importmap">{{ "imports": {{ "ui": "{at['ui']}/ui.js" }} }}</script>
<script type="module" src="{at['ui']}/ui.js"></script>"""

# ---- the pages as text, from the same files the website shows
site = (ROOT / "site.js").read_text("utf-8")
attributes = json.loads((ROOT / "attributes.json").read_text("utf-8"))["elements"]
by_page = {pattern["id"]: pattern for pattern in patterns}


def given(text, name):
    found = re.search(rf'\b{name}="([^"]*)"', text)
    return html.unescape(found[1]) if found else ""


def unindent(code):
    lines = re.sub(r"^\s*\n|\s+$", "", code).split("\n")
    indent = min(len(line) - len(line.lstrip(" ")) for line in lines if line.strip())
    return "\n".join(line[indent:] for line in lines)


def table_as_text(found):
    """A table with a bar between the cells and a line below its head."""
    rows = [[re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", cell)).strip() for cell in re.findall(r"<t[hd]\b[^>]*>(.*?)</t[hd]>", row, re.S)] for row in re.findall(r"<tr\b[^>]*>(.*?)</tr>", found[0], re.S)]
    rows = [row for row in rows if row]
    if not rows:
        return ""
    return "\n\n" + "\n".join("| " + " | ".join(row) + " |" for row in [rows[0], ["---"] * len(rows[0]), *rows[1:]]) + "\n\n"


def plain(markup):
    """The words of a piece of HTML, with its headings and lists."""
    markup = re.sub(r"<(script|style)\b.*?</\1>", "", markup, flags=re.S)
    markup = re.sub(r"<table\b.*?</table>", table_as_text, markup, flags=re.S)
    markup = re.sub(r"<h([23])[^>]*>(.*?)</h\1>", lambda m: f"\n\n{'#' * int(m[1])} {m[2]}\n\n", markup, flags=re.S)
    markup = re.sub(r"</(p|div|ul|ol|section|tr|wa-callout|figure|blockquote)>", "\n\n", markup)
    markup = re.sub(r"<li[^>]*>", "\n- ", markup)
    markup = re.sub(r"</?code>", "`", markup)
    words = html.unescape(re.sub(r"<[^>]+>", "", markup))
    return re.sub(r"\n{3,}", "\n\n", "\n".join(re.sub(r"[ \t]+", " ", line).strip() for line in words.split("\n"))).strip()


def as_text(page, title, body, tags):
    parts = [f"# {title}"]
    if page in by_page:
        pattern = by_page[page]
        parts += [pattern["purpose"], f"Use: `{pattern['use']}`", "\n".join(f"- {rule}" for rule in pattern["rules"])]
        if pattern["files"]:
            parts.append("Files: " + ", ".join(f"{at['ui']}/{file}" for file in pattern["files"]) + f". All of them are part of {at['ui']}/ui.js and ui.css."
                         if not {"slides.css", "studio-panel.css", "editor-panel.css"} & set(pattern["files"]) else "Files: " + ", ".join(f"{at['ui']}/{file}" for file in pattern["files"]))
    at_ = 0
    for found in re.finditer(r"<(live-example|code-block)([^>]*)>(.*?)</\1>", body, re.S):
        parts.append(plain(body[at_:found.start()]))
        at_ = found.end()
        if found[1] == "live-example":
            parts += [f"## {given(found[2], 'title')}", given(found[2], "text")]
        else:
            parts.append(f"{given(found[2], 'label')}:")
        parts.append(f"```html\n{unindent(found[3])}\n```")
    parts.append(plain(body[at_:]))
    for tag in tags.split():
        parts.append(f"## Attributes of `<{tag}>`")
        parts.append("\n".join(f"- `{one['name']}` ({one['values']}{', standard ' + one['standard'] if one['standard'] else ''}): {one['text']}"
                               for one in attributes[tag]) or "It has none of its own.")
    parts.append(f"Shown live, with JavaScript: {SITE}/#/{page}")
    return "\n\n".join(part for part in parts if part) + "\n"


texts, groups = {}, []
for group in re.findall(r"\n  \{\n(.*?)\n  \},", site, re.S):
    if "plain: true" in group :
        continue
    content = (ROOT / given(group.replace(": ", "="), "file")).read_text("utf-8")
    listed = []
    for title in re.findall(r'"([^"]+)"', re.search(r"pages: \[(.*?)\]", group, re.S)[1]):
        page = re.sub(r"^-|-$", "", re.sub(r"[^a-z0-9]+", "-", title.lower()))  # as in site.js
        if page == "brand-guide":
            continue  # it is brand.md
        found = re.search(rf'<page-content id="{page}"([^>]*)>(.*?)</page-content>', content, re.S)
        texts[page] = as_text(page, title, found[2], given(found[1], "tags"))
        lead = plain(re.search(r'<p class="ui-lead">(.*?)</p>', found[2], re.S)[1])
        listed.append((page, title, lead))
    groups.append((given(group.replace(": ", "="), "title"), listed))


def link(page, title, lead):
    return f"- [{title}]({SITE}/text/{page}.md): {lead} For people: {SITE}/#/{page}\n"


footer = json.loads((assets / "site/footer.json").read_text("utf-8"))
shared = f"- [{footer['identity']['name']}]({footer['identity']['url']})\n" + "".join(f"- [{entry['label']}]({entry['href']})\n" for group in footer["groups"].values() for entry in group["links"].values() if "href" in entry)

contracts = sorted(file.name.removesuffix(".schema.json") for file in (ui / "contracts").glob("*.schema.json"))
llms = f"""# cprima styleguide

> Colours, typefaces, layouts, patterns and elements for the websites of the brand. Solarized light is the main theme. solarized-orange ({light['--theme-brand']}) is the bar at the top of a page, with white text. Everything is plain HTML, CSS and JavaScript and needs no build step.

Rules that always apply:

- Use the names of roles (`--theme-...`), never the values. A Solarized colour is called by its Solarized name only, such as solarized-base3 (#fdf6e3); never invent a name for a colour.
- Linux Libertine is for text (`--ui-font-text`), Linux Biolinum for headings and controls (`--ui-font-heading`, `--ui-font-control`), Noto Sans Mono for code (`--ui-font-code`). ui.css loads them.
- No page sets a maximum width; the visitor chooses it, and layouts use `--ui-width`.
- Text on `--theme-brand` has the colour `--theme-on-brand` (white, {contrast(light['--theme-brand'], light['--theme-on-brand']):.3f} to 1). solarized-base3 on solarized-orange ({contrast(palette['--solarized-orange'], palette['--solarized-base3']):.3f} to 1) is for large or bold text only.
- Links and buttons use `--theme-accent` ({light['--theme-accent']} in Solarized light; not Solarized).
- A published version never changes. Name the version in every address.
- The icon of the brand is `{icon['name']}` ({icon['decision']}); without a kit of its own, a website shows `{icon['fallback']}`. `<site-header>` does this by itself.

The links lead to files that can be read without JavaScript. Addresses after "For people" need JavaScript.

## Brand

- [Brand guide]({SITE}/brand.md): the colours, the use of solarized-orange, typefaces, domains, where the patterns come from, dos and don'ts, what is measured and what is a decision
- [Design tokens]({SITE}/tokens.json): every colour role with its value in both themes, sizes, the typefaces, and the contrast of solarized-orange with every base tone

## Start a page

Copy these lines into the head of a page, in this order:

```html
{HEAD}
```

The line with `importmap` lets scripts write `import {{ notify }} from "ui"`, as all examples do.

Then choose a theme; the choice is kept in the browser:

- Solarized light: `themes.choose("solarized-light")`. Solarized dark: `themes.choose("solarized-dark")`. By the device: `themes.choose("automatic")`
- An own theme: a block `[data-theme="mine"]` in the stylesheet of the website, with the same names as in [theme.css]({at['theme']}/theme.css), and directly after theme.js `themes.add({{ id: "mine", label: "My theme", scheme: "light" }})`
- `<theme-switcher></theme-switcher>` lets the reader choose

## Layouts

Set `data-layout="<id>"` on the html element and `data-region="<name>"` on its parts. Each link is a whole page whose HTML can be read and copied.

- [layouts.json]({at['ui']}/layouts.json): all layouts with id, purpose, regions and status
- [tokens.css]({at['ui']}/tokens.css): sizes and distances, `--ui-...`
""" + "".join(f"- [{layout['title']}]({SITE}/patterns/{layout['id']}.html): `{layout['id']}`. {layout['purpose']} Regions: {', '.join(layout['regions'])}\n"
              for layout in layouts["layouts"] if layout["status"] == "implemented") + f"""
Planned and not usable yet: {', '.join(f"`{layout['id']}`" for layout in layouts['layouts'] if layout['status'] == 'planned')}.

## All patterns as data

- [patterns.json]({at['ui']}/patterns.json): purpose, use, files and rules of every pattern
- Data contracts: what the elements read, as JSON Schema: {', '.join(f"[{name}]({at['ui']}/contracts/{name}.schema.json)" for name in contracts)}. Data that breaks its contract is not shown; the page says what is wrong.
""" + "".join(f"\n## {title}\n\n{''.join(link(*entry) for entry in listed)}" for title, listed in groups) + f"""
## Example pictures

- [List of the screenshots]({SITE}/fixtures/screenshots/index.json): made-up screens with address, checksums, and two versions each: of the metadata format and of the pictured thing. For people: {SITE}/screenshots.html
- [Schema of their metadata]({SITE}/fixtures/screenshots/artifact-metadata-0.1.1-draft.schema.json): a proposal, not approved

## Shared by all websites

Every page ends with `<footer data-region="footer"><site-footer></site-footer></footer>`, and nothing is typed into it. Its content comes from the default, [footer.json]({PUBLISHED}/site/footer.json); a website changes it with a file of its own, named in the site object as `footer: "footer.json"`. In a change, left out means inherited, a value replaces, `null` removes, and a new id adds. Repository (public or private) and licence have to stand in the file of the website. [How it works, with examples]({SITE}/text/footer.md), [schema of a change]({PUBLISHED}/site/footer-override.schema.json).

The default has these links:

{shared}
## Optional

- [attributes.json]({SITE}/attributes.json): the attributes of every component
"""

wanted = {"tokens.json": json.dumps(tokens, ensure_ascii=False, indent=2) + "\n", "llms.txt": llms, "brand.md": brand, **{f"text/{page}.md": text for page, text in texts.items()}}
left = sorted(f"text/{file.name}" for file in (ROOT / "text").glob("*.md") if f"text/{file.name}" not in wanted)
old = left + [name for name, text in wanted.items() if name in wanted and not (ROOT / name).exists() or (ROOT / name).read_text("utf-8") != text]
if check:
    if old:
        sys.exit(f"not up to date, run tools/guide.py: {', '.join(old)}")
    print("llms.txt, tokens.json, brand.md and the pages as text agree with web-assets and content/")
else:
    (ROOT / "text").mkdir(exist_ok=True)
    for name in left:
        (ROOT / name).unlink()
    for name, text in wanted.items():
        (ROOT / name).write_text(text, "utf-8", newline="\n")
    print("written: tokens.json, llms.txt, brand.md and", len(texts), "pages as text")
