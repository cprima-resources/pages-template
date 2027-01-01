"""Makes the files of the example to download, and the block that presents them. The same run gives the same bytes.

Run: uv run --no-project python tools/solution.py [--check]

It writes the files themselves (public/fixtures/downloads/*.zip), measures them, writes their size and SHA-256 into solution.json
(contract solution/1), and puts the block as plain HTML between the two marks in the pages that show it. So the block needs no
script, and no number in it was typed by hand. Everything in it is made up.
"""

import hashlib
import html
import io
import json
import pathlib
import sys
import zipfile

ROOT = pathlib.Path(__file__).resolve().parent.parent / "public"
OUT = ROOT / "fixtures/downloads"
# page, level of the first heading, way from the page to public/
PAGES = (("content/brand-patterns.html", 3, ""), ("patterns/landing-resource.html", 2, "../"))
QUESTIONS = ("patterns/lesson-with-questions.html", "fixtures/questions/missing-is-not-zero.gift", "1.0.0", "2027-01-01")
BEGIN, END = "<!-- made by tools/solution.py -->", "<!-- end of what tools/solution.py made -->"

READ_ME = """List with two places

A drawer knows what lies in it, and a thing knows its drawer. Move a thing, and both lists have to change.

1. Open drawers.json and things.json.
2. Move the plane from drawer A to drawer B.
3. Compare your result with expected.json.

This example is made up. It contains no program, only text.
"""
DRAWERS = {"A": ["plane", "chisel"], "B": ["saw"]}
THINGS = {"plane": "A", "chisel": "A", "saw": "B"}
VERSIONS = (
    ("1.1.0", "2026-12-03", "Says what the result has to be.", {"read-me.txt": READ_ME, "drawers.json": DRAWERS, "things.json": THINGS, "expected.json": {"drawers": {"A": ["chisel"], "B": ["saw", "plane"]}, "things": {"plane": "B", "chisel": "A", "saw": "B"}}}),
    ("1.0.0", "2026-11-12", "The first version.", {"read-me.txt": READ_ME.replace("3. Compare your result with expected.json.\n", ""), "drawers.json": DRAWERS, "things.json": THINGS}),
)


def packed(files, day):
    """A zip file without compression and with a fixed time, so that every computer makes the same bytes."""
    made = io.BytesIO()
    with zipfile.ZipFile(made, "w", zipfile.ZIP_STORED) as archive:
        for name, content in files.items():
            entry = zipfile.ZipInfo(name, (*map(int, day.split("-")), 8, 0, 0))
            entry.create_system, entry.external_attr = 3, 0o644 << 16
            archive.writestr(entry, content if isinstance(content, str) else json.dumps(content, indent=2) + "\n")
    return made.getvalue()


def picture(name, alt):
    listed = json.loads((ROOT / "fixtures/screenshots/index.json").read_text("utf-8"))["pictures"]
    one = next(one for one in listed if one["file"] == name)
    return {"src": f"fixtures/screenshots/{name}", "alt": alt, "width": one["width"], "height": one["height"]}


FILES, deliverables = {}, []
for version, day, note, files in VERSIONS:
    name, data = f"two-places-{version}.zip", packed(files, day)
    FILES[name] = data
    deliverables.append({"version": version, "day": day, "note": note, "newest": version == VERSIONS[0][0], "files": [{"name": name, "href": f"fixtures/downloads/{name}", "size": len(data), "sha256": hashlib.sha256(data).hexdigest()}]})

SOLUTION = {
    "contract": "solution/1", "title": "List with two places", "summary": "Shows how a thing moves from one drawer to another, and why two lists have to change together.",
    "day": "2026-12-03", "license": "Apache-2.0",
    "tools": [{"name": "Example program", "versions": ["1.0", "1.1"]}, {"name": "Any text editor", "versions": []}],
    "included": [{"name": "Text", "count": 1}, {"name": "Data", "count": 3}],
    "pictures": [picture("table-2.0.0.png", "The list after the move: the plane stands in drawer B."), picture("form-1.0.0.png", "The form in which a thing gets another drawer.")],
    "deliverables": deliverables,
    "parts": [
        {"id": "drawers", "title": "Drawers", "text": "What lies in which drawer. The order is the order in which the things were put in.", "pictures": [],
         "inputs": [{"name": "drawer", "type": "text", "standard": "A", "text": "The drawer the thing comes from."}, {"name": "thing", "type": "text", "text": "The name of the thing."}],
         "outputs": [{"name": "drawers", "type": "list", "text": "All drawers, after the move."}]},
        {"id": "things", "title": "Things", "text": "Which thing belongs into which drawer. This list answers the question people really ask.", "pictures": [picture("dialog-1.0.0.png", "The question before a thing is moved.")],
         "inputs": [{"name": "thing", "type": "text", "text": "The name of the thing."}, {"name": "to", "type": "text", "standard": "B", "text": "The drawer it goes to."}],
         "outputs": [{"name": "things", "type": "list", "text": "All things with their drawers, after the move."}]},
        {"id": "expected", "title": "Expected result", "text": "Both lists as they have to be. Compare them with yours.", "pictures": [], "inputs": [], "outputs": []},
    ],
    "reading": [{"title": "Dictionary", "href": "index.html#/dictionary", "text": "The words that are used here."}, {"title": "From source to view", "href": "index.html#/from-source-to-view", "text": "Why data is checked before it is shown."}],
    "observations": [
        {"id": "On a desktop", "day": "2026-12-04", "environment": "Example program 1.1, desktop, version 1.1.0 of the files", "result": "passed", "context": "Both lists agree after the move.", "findings": [{"severity": "low", "message": "The drawers are not sorted by name."}]},
        {"id": "On a phone", "day": "2026-12-05", "environment": "Example program 1.1, phone, version 1.1.0 of the files", "result": "failed", "context": "The thing was moved in one list only.", "findings": [{"severity": "high", "message": "The plane lies in two drawers."}, {"severity": "medium", "message": "No message says that something went wrong."}]},
        {"id": "With an old program", "day": "2026-11-13", "environment": "Example program 1.0, desktop, version 1.0.0 of the files", "result": "error", "context": "The program stopped while it read the files.", "findings": [{"severity": "high", "message": "An empty line at the end is not understood."}]},
    ],
    "use": ["Download the newest version and unpack it into a folder of its own.", "Read read-me.txt first.", "Move the plane, and compare with expected.json."],
}

WORDS = {"passed": ("success", "Passed"), "failed": ("danger", "Failed"), "error": ("warning", "Error")}
text = lambda words: html.escape(str(words), quote=True)  # noqa: E731


def day(iso):
    year, month, number = iso.split("-")
    return f'<time datetime="{iso}">{int(number)} {("January February March April May June July August September October November December").split()[int(month) - 1]} {year}</time>'


def size(count):
    return f"{count:,} bytes" if count < 1024 else f"{count / 1024:.1f} KB"


def block(data, level, way):
    """The whole block. Everything that may be missing is left out together with its heading."""
    head = lambda words, more=0: f"<h{level + more}>{text(words)}</h{level + more}>"  # noqa: E731
    address = lambda to: to if to.startswith("http") else way + to  # noqa: E731
    shown = lambda all: [f'  <div class="ui-solution-pictures">', *(f'    <a href="{text(address(one["src"]))}"><img src="{text(address(one["src"]))}" width="{one["width"]}" height="{one["height"]}" alt="{text(one["alt"])}" loading="lazy"></a>' for one in all), "  </div>"] if all else []  # noqa: E731

    def table(label, heads, rows):
        return [f'  <div class="ui-table ui-table-fit" tabindex="0" role="region" aria-label="{text(label)}"><table>', f"    <caption>{text(label)}</caption>", "    <thead><tr>" + "".join(f'<th scope="col">{one}</th>' for one in heads) + "</tr></thead>",
                "    <tbody>", *("      <tr>" + f'<th scope="row">{row[0]}</th>' + "".join(f"<td>{cell}</td>" for cell in row[1:]) + "</tr>" for row in rows), "    </tbody>", "  </table></div>"]

    out = ['<section class="ui-solution">', f"  {head(data['title'])}", f"  <p>{text(data['summary'])}</p>", *shown(data["pictures"]), '  <dl class="ui-solution-facts">']
    for one in data["tools"]:
        out.append(f"    <div><dt>{text(one['name'])}</dt><dd>{text(', '.join(one['versions'])) or 'every version'}</dd></div>")
    out += [f"    <div><dt>Included</dt><dd>{text(', '.join(f'{one['name']}: {one['count']}' for one in data['included']))}</dd></div>", f"    <div><dt>Last change</dt><dd>{day(data['day'])}</dd></div>", f"    <div><dt>Licence</dt><dd>{text(data['license'])}</dd></div>", "  </dl>"]
    out.append(f"  {head('Deliverables' if sum(len(one['files']) for one in data['deliverables']) > 1 else 'Deliverable', 1)}")
    out.append('  <ul class="ui-files">')
    for one in data["deliverables"]:
        for file in one["files"]:
            mark = ' <wa-badge variant="success">Newest</wa-badge>' if one["newest"] else ""
            out += ["    <li>", '      <i class="fa-solid fa-paperclip" aria-hidden="true"></i>', f"      <span><strong>{text(file['name'])}</strong>{mark}<br>Version {text(one['version'])}, {day(one['day'])}, {size(file['size'])}. {text(one['note'])}</span>",
                    f'      <a href="{text(address(file["href"]))}" download aria-label="Download {text(file["name"])}">Download</a>', f'      <small>SHA-256 <code>{file["sha256"]}</code></small>', "    </li>"]
    out += ["  </ul>", f"  {head('What is inside?', 1)}", '  <ui-parts label="What is inside?">']
    for one in data["parts"]:
        out += ["  <section>", f"  {head(one['title'], 2)}", f"  <p>{text(one['text'])}</p>", *shown(one["pictures"])]
        for name, label in (("inputs", "Goes in"), ("outputs", "Comes out")):
            if one[name]:
                out += table(f"{one['title']}: {label.lower()}", ("Name", "Type", *(("If not given",) if name == "inputs" else ()), "What it is"),
                             [(f"<code>{text(field['name'])}</code>", text(field["type"]), *(((f"<code>{text(field['standard'])}</code>" if "standard" in field else "needed"),) if name == "inputs" else ()), text(field["text"])) for field in one[name]])
        out.append("  </section>")
    out += ["  </ui-parts>", f"  {head('Where it was tried', 1)}", '  <ul class="ui-observations">']
    for one in data["observations"]:
        kind, word = WORDS[one["result"]]
        out += ["    <li>", f'      <p><wa-badge variant="{kind}">{word}</wa-badge> <strong>{text(one["id"])}</strong>, {day(one["day"])}</p>', f"      <p>{text(one['environment'])}. {text(one['context'])}</p>"]
        if one["findings"]:
            out += ["      <ul>", *(f"        <li><strong>{finding['severity'].capitalize()}:</strong> {text(finding['message'])}</li>" for finding in one["findings"]), "      </ul>"]
        out.append("    </li>")
    out += ["  </ul>", f"  {head('How to use it', 1)}", "  <ol>", *(f"    <li>{text(one)}</li>" for one in data["use"]), "  </ol>", f"  {head('Read more', 1)}", "  <ul>", *(f'    <li><a href="{text(address(one["href"]))}">{text(one["title"])}</a>: {text(one["text"])}</li>' for one in data["reading"]), "  </ul>", "</section>"]
    return "\n".join(out)


def main():
    old = []

    def write(file, data):
        if file.is_file() and file.read_bytes() == data:
            return
        old.append(file.name)
        if "--check" not in sys.argv:
            file.parent.mkdir(parents=True, exist_ok=True)
            file.write_bytes(data)

    for name, data in FILES.items():
        write(OUT / name, data)
    write(OUT / "solution.json", (json.dumps(SOLUTION, ensure_ascii=False, indent=2) + "\n").encode())
    for page, level, way in PAGES:
        file = ROOT / page
        whole = file.read_text("utf-8")
        before, rest = whole.split(BEGIN)
        after = rest.split(END)[1]
        write(file, f"{before}{BEGIN}\n{block(SOLUTION, level, way)}\n{END}{after}".encode())
    page, gift, version, when = QUESTIONS
    data = (ROOT / gift).read_bytes()
    row = f'''<section class="ui-solution">
  <ul class="ui-files">
    <li>
      <i class="fa-solid fa-paperclip" aria-hidden="true"></i>
      <span><strong>{pathlib.Path(gift).name}</strong><br>Version {version}, {day(when)}, {size(len(data))}. Text in UTF-8.</span>
      <a href="../{gift}" download aria-label="Download {pathlib.Path(gift).name}">Download</a>
      <small>SHA-256 <code>{hashlib.sha256(data).hexdigest()}</code></small>
    </li>
  </ul>
</section>'''
    begin = BEGIN.replace(" -->", ": questions -->")
    before, rest = (ROOT / page).read_text("utf-8").split(begin)
    write(ROOT / page, f"{before}{begin}\n{row}\n{END}{rest.split(END)[1]}".encode())
    if old and "--check" in sys.argv:
        sys.exit(f"not up to date, run tools/solution.py: {', '.join(old)}")
    print(f"{len(FILES)} files to download, {len(PAGES)} pages with the block, {len(old)} written")


if __name__ == "__main__":
    main()
