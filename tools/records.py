"""Writes made-up data of realistic size, always the same, from fixed seeds.

    uv run --no-project python tools/records.py [--check]
    node tools/adapt.mjs ../web-assets/public [--check]      then turns the answers into public/fixtures/data/

samples/answers/ holds answers in the form package registries, an issue tracker and git send them. Nothing is fetched, and nothing in
them is real: names, people and numbers are invented, and every name begins with "mill" so that it meets no existing package.
"""

import ast
import datetime
import difflib
import json
import pathlib
import random
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
ANSWERS, DATA = ROOT / "samples" / "answers", ROOT / "public" / "fixtures" / "data"
FIRST, SECOND = ("Joinery", "Lathe", "Ledger", "Timber", "Varnish", "Workbench", "Dovetail", "Mortise", "Spindle", "Veneer", "Bobbin", "Hinge"), ("Core", "Client", "Parser", "Report", "Cache", "Schema", "Bridge", "Testing", "Import", "Export", "Queue", "Signals")
PEOPLE = ("Tansy Quill", "Orrin Vale", "Linnet Marsh", "Corbin Ashwood", "Wren Hollis", "Bram Tolliver")
LICENCES = ("Apache-2.0", "MIT", "BSD-3-Clause", "MPL-2.0", "")
TAGS = ("wood", "data", "tool", "files", "print", "tables", "time", "network", "numbers", "text")
DOES = ("Reads and writes", "Checks", "Draws", "Sorts", "Compares", "Stores", "Sends", "Counts")
WHAT = ("lists of boards", "orders", "joint plans", "stock numbers", "loan records", "cutting lists", "repair notes", "price tables")
HOW = ("and says what is wrong", "without asking twice", "for more than one workshop", "in the order they came", "", "with a short report at the end")
START = datetime.date(2023, 1, 9)


def draw(*names):
    return random.Random("/".join(map(str, names)))


def versions(rng, most=14):
    """Versions as they grow: fixes, features, now and then something new, sometimes a preview before it."""
    major, minor, fix, day, result = rng.choice((0, 1)), 0, 0, START + datetime.timedelta(rng.randrange(700)), []
    for _ in range(rng.randint(1, most)):
        result.append((f"{major}.{minor}.{fix}", day))
        step = rng.random()
        major, minor, fix = (major + 1, 0, 0) if step < .12 else (major, minor + 1, 0) if step < .5 else (major, minor, fix + 1)
        day += datetime.timedelta(rng.randint(6, 120))
    if rng.random() < .25:
        result.append((f"{major}.{minor}.{fix}-beta.{rng.randint(1, 3)}", day))
    return [one for one in result if one[1] <= datetime.date(2026, 12, 20)] or result[:1]


def packages(kind, number):
    """Name, words, releases; each package needs only packages that stand before it, so that nothing needs itself."""
    rng, made = draw("packages", kind), []
    names = [(a, b) for a in FIRST for b in SECOND]
    rng.shuffle(names)
    for at, (a, b) in enumerate(names[:number]):
        needs = rng.sample(made[-60:], min(len(made), rng.choice((0, 0, 1, 2, 2, 3, 4, 7)))) if made else []
        made.append({"parts": (a, b), "summary": "" if at % 37 == 9 else f"{rng.choice(DOES)} {rng.choice(WHAT)} {rng.choice(HOW)}".strip() + ".", "license": rng.choice(LICENCES),
                     "authors": rng.sample(PEOPLE, rng.choice((1, 1, 2))), "tags": rng.sample(TAGS, rng.randint(0, 5)), "releases": versions(rng), "needs": needs, "old": rng.random() < .06, "gone": rng.random() < .08})
    # One package that is long in every way, and one that is as empty as it may be.
    made[3].update(parts=("JoineryAndTimberMeasurementConversionUtilities", "ExtendedCompatibilityLayerForOlderWorkshops"), summary="Converts measurements between every unit that was ever used in a workshop, including some that only one workshop ever used, and explains for each of them where it came from, who used it, and why nobody should use it again. " * 2)
    made[5].update(summary="", license="", authors=["Wren Hollis"], tags=[], needs=[])
    return made


def stamp(day):
    return f"{day.isoformat()}T09:30:00"


def nuget():
    title = lambda one: f"Mill.{one['parts'][0]}.{one['parts'][1]}"  # noqa: E731
    answers = []
    for one in packages("nuget", 130):
        items = []
        for at, (version, day) in enumerate(one["releases"]):
            needs = [{"id": title(other), "range": f"[{other['releases'][0][0]}, )"} for other in one["needs"][:at + 1]]
            entry = {"id": title(one), "version": version, "published": stamp(day) + "+00:00", "description": one["summary"], "licenseExpression": one["license"], "authors": ", ".join(one["authors"]), "tags": one["tags"], "projectUrl": "https://example.com/packages",
                     "listed": not (one["gone"] and at == 1), "dependencyGroups": [{"targetFramework": framework, "dependencies": needs} for framework in ("net8.0", "netstandard2.0")] if needs else []}
            if one["old"] and at < len(one["releases"]) - 1:
                entry["deprecation"] = {"message": "Use a newer version.", "reasons": ["Legacy"]}
            items.append({"catalogEntry": entry})
        answers.append({"count": 1, "items": [{"items": items}]})
    return answers


def npm():
    title = lambda one: f"@mill/{one['parts'][0]}-{one['parts'][1]}".lower()  # noqa: E731
    answers = []
    for one in packages("npm", 120):
        listed = {}
        for at, (version, _) in enumerate(one["releases"]):
            listed[version] = {"name": title(one), "version": version, "dependencies": {title(other): f"^{other['releases'][0][0]}" for other in one["needs"][:at + 1]}}
            if one["old"] and at < len(one["releases"]) - 1:
                listed[version]["deprecated"] = "Use a newer version."
        answers.append({"name": title(one), "description": one["summary"], "license": one["license"], "author": {"name": one["authors"][0]}, "maintainers": [{"name": name} for name in one["authors"]], "keywords": one["tags"],
                        "homepage": "https://example.com/packages", "time": {"created": stamp(START) + ".000Z", **{version: stamp(day) + ".000Z" for version, day in one["releases"]}}, "versions": listed})
    return answers


def pypi():
    title = lambda one: f"mill-{one['parts'][0]}-{one['parts'][1]}".lower()  # noqa: E731
    answers = []
    for one in packages("pypi", 110):
        plain = [(version.replace("-beta.", "b"), day) for version, day in one["releases"]]
        newest = [version for version, _ in plain if "b" not in version][-1:] or [plain[-1][0]]
        needs = [f"{title(other)} (>={other['releases'][0][0].split('-')[0]})" for other in one["needs"]]
        answers.append({"info": {"name": title(one), "version": newest[0], "summary": one["summary"], "license": one["license"], "author": ", ".join(one["authors"]), "keywords": ",".join(one["tags"]), "home_page": "https://example.com/packages",
                                 "requires_dist": needs[:-1] + [f"{needs[-1]}; extra == 'all'"] if needs else None},
                        "releases": {version: [{"upload_time_iso_8601": stamp(day) + "Z", "yanked": one["gone"] and at == 0 and len(plain) > 1, "yanked_reason": "Wrong numbers" if one["gone"] and at == 0 else None}] for at, (version, day) in enumerate(plain)}})
    return answers


def issues():
    rng, result = draw("issues"), []
    faults = ("The list is empty after an import", "Numbers are cut off in the report", "Two boards get the same label", "The search ignores the last word", "Printing takes a minute", "The order of the steps changes", "A missing price is shown as zero",
              "Saving twice creates a second entry", "The page jumps when a picture loads", "Long names run out of the table")
    wishes = ("Say which line is wrong", "Show the last change", "Keep the chosen filter", "Add a way back to the list", "Sort by the day of the loan", "Export the table as text")
    for number in range(1, 181):
        pull = rng.random() < .3
        created = datetime.datetime(2026, 1, 5, 8) + datetime.timedelta(hours=number * 46 + rng.randrange(40))
        closed = rng.random() < (.85 if number < 130 else .35)
        fault = rng.random() < .6
        labels = [{"name": "bug" if fault else "wish"}] + ([{"name": rng.choice(("import", "report", "search", "print"))}] if rng.random() < .6 else []) + ([{"name": "needs an answer"}] if not closed and rng.random() < .3 else [])
        one = {"number": number, "title": ("Fix: " if pull and fault else "") + rng.choice(faults if fault else wishes), "state": "closed" if closed else "open", "created_at": created.strftime("%Y-%m-%dT%H:%M:%SZ"), "user": {"login": rng.choice(PEOPLE).split()[0].lower()}, "labels": labels if rng.random() > .05 else [],
               "body": None if rng.random() < .15 else f"Seen with version {rng.randint(1, 4)}.{rng.randint(0, 9)}.{rng.randint(0, 9)}. Steps: open the list, change one entry, go back."}
        if pull:
            one["pull_request"] = {"merged_at": (created + datetime.timedelta(days=3)).strftime("%Y-%m-%dT%H:%M:%SZ") if closed and rng.random() < .8 else None}
        result.append(one)
    return result


def module(names, careful, extra=()):
    """The text of a Python file that reads records; "careful" adds checks. It is a real program, and is read by Python's own parser below."""
    lines = ['"""Reads the records of a workshop, and counts what is in them."""', "", "import csv", "import datetime", *(["import logging"] if careful else []), "", "LIMIT = 500", ""]
    for name in names:
        kind = name.title().replace("_", "")
        lines += ["", f"class {kind}Reader:", f'    """Reads {name.replace("_", " ")} from a file with one entry per line."""', "", "    def __init__(self, path, limit=LIMIT):", "        self.path = path", "        self.limit = limit", "        self.entries = []", ""]
        if careful:
            lines += ["    def read(self):", "        with open(self.path, encoding=\"utf-8\", newline=\"\") as file:", "            for number, row in enumerate(csv.reader(file), 1):", "                if number > self.limit:", f"                    raise ValueError(f\"{{self.path}}: more than {{self.limit}} {name}\")",
                      "                if not row or not row[0].strip():", "                    logging.warning(\"%s: line %d is empty\", self.path, number)", "                    continue", "                self.entries.append(self.entry(row))", "        return self", ""]
        else:
            lines += ["    def read(self):", "        for row in csv.reader(open(self.path)):", "            self.entries.append(self.entry(row))", "        return self", ""]
        lines += ["    def entry(self, row):", "        name, amount, day = row[0], row[1], row[2]", *(["        amount = int(amount) if amount else None  # missing is not zero"] if careful else ["        amount = int(amount or 0)"]),
                  "        return {\"name\": name, \"amount\": amount, \"day\": datetime.date.fromisoformat(day)}", "", "    def total(self):", *(["        known = [one[\"amount\"] for one in self.entries if one[\"amount\"] is not None]", "        return sum(known)"] if careful else ["        return sum(one[\"amount\"] for one in self.entries)"]), ""]
    for name in extra:
        lines += ["", f"def {name}(entries):", f'    """What {name.replace("_", " ")} means is said in the handbook."""', "    found = {}", "    for one in entries:", "        if one[\"amount\"] is None:", "            continue", "        for word in one[\"name\"].split():", "            if len(word) > 3:", "                found.setdefault(word.lower(), []).append(one)", "    return found", ""]
    return "\n".join(lines).rstrip() + "\n"


FILES = ("boards", "orders", "loans", "repairs", "price_tables", "cutting_lists", "invoices", "machines", "opening_hours", "deliveries")


def sources():
    before = {"mill/readers.py": module(FILES, False), "mill/search.py": module((), False, ("words",)), "README.md": "# Mill\n\nReads the records of a workshop.\n", "mill/old_names.py": "NAMES = {}\n", "mill/day.py": "def today():\n    return None\n"}
    after = {"mill/readers.py": module(FILES, True), "mill/search.py": module((), False, ("words", "long_words")), "README.md": "# Mill\n\nReads the records of a workshop, and says which line is wrong.\n\n## Use\n\nRun `mill read boards.csv`.\n",
             "mill/errors.py": "class RecordError(ValueError):\n    \"\"\"A line that cannot be read.\"\"\"\n", "mill/calendar.py": before["mill/day.py"]}
    return before, after


def diff():
    """The changes in the form git prints them."""
    before, after = sources()
    parts = []
    for path in sorted({*before, *after} - {"mill/day.py", "mill/calendar.py"}):
        old, new = before.get(path), after.get(path)
        parts.append(f"diff --git a/{path} b/{path}\n" + ("new file mode 100644\n" if old is None else "deleted file mode 100644\n" if new is None else ""))
        lines = list(difflib.unified_diff((old or "").splitlines(True), (new or "").splitlines(True), f"a/{path}" if old is not None else "/dev/null", f"b/{path}" if new is not None else "/dev/null"))
        parts.append("".join(lines))
    parts.append("diff --git a/mill/day.py b/mill/calendar.py\nsimilarity index 100%\nrename from mill/day.py\nrename to mill/calendar.py\n")
    return "".join(parts)


def tree_of(text):
    """What Python's own parser finds in a file, in the form of the contract."""
    number = iter(range(1, 100000))

    def node(one):
        name = getattr(one, "name", None) or getattr(one, "id", None) or getattr(one, "attr", None) or getattr(one, "arg", None)
        children = [node(child) for child in ast.iter_child_nodes(one) if hasattr(child, "lineno")]
        made = {"id": f"n{next(number)}", "label": name or type(one).__name__, "kind": type(one).__name__, "from": one.lineno, "to": one.end_lineno}
        return {**made, "children": children} if children else made

    return [node(one) for one in ast.parse(text).body]


def code():
    _, after = sources()
    files = []
    for path in ("mill/readers.py", "mill/search.py", "mill/errors.py"):
        text, findings = after[path], []
        for at, line in enumerate(text.split("\n"), 1):
            if len(line) > 88:
                findings.append({"line": at, "severity": "warning", "code": "LONG-LINE", "message": f"The line has {len(line)} characters; 88 are allowed."})
            if "raise ValueError" in line:
                findings.append({"line": at, "severity": "error", "code": "OWN-ERROR", "message": "Raise RecordError, so that callers can tell it from other errors."})
            if "row[2]" in line:
                findings.append({"line": at, "severity": "note", "code": "FIXED-PLACE", "message": "The place of a column is written into the program."})
        files.append({"path": path, "language": "python", "text": text.rstrip("\n"), "tree": tree_of(text), "findings": findings})
    return {"contract": "code/1", "title": "Mill, a reader of records", "files": files}


def trace():
    """Insertion sort, really carried out; the steps are what happened."""
    lines = ["function sort(list)", "  for at from 1 to length(list) - 1", "    one = list[at]", "    to = at", "    while to > 0 and list[to - 1] > one", "      list[to] = list[to - 1]", "      to = to - 1", "    list[to] = one", "  return list"]
    values, steps = [7, 3, 9, 1, 4], []
    say = lambda line, text, **more: steps.append({"line": line, "text": text, "values": {"list": " ".join(map(str, values)), **more}})  # noqa: E731
    say(1, "The list arrives.")
    for at in range(1, len(values)):
        one, to = values[at], at
        say(3, f"Take {one} out of place {at}.", at=at, one=one, to=None)
        while to > 0 and values[to - 1] > one:
            values[to] = values[to - 1]
            say(6, f"{values[to]} is larger than {one} and moves to the right.", at=at, one=one, to=to)
            to -= 1
        values[to] = one
        say(8, f"{one} goes to place {to}.", at=at, one=one, to=to)
    say(9, "Everything stands in its order.")
    assert values == sorted(values)
    return {"contract": "trace/1", "title": "Sorting by insertion", "summary": "Each number is taken out and put where it belongs among those before it.", "lines": lines, "steps": steps}


TERMS = {  # id: term, category, also, related, definition
    "package": ("Package", "Packages", ["library"], ["release", "registry", "dependency"], "Files that belong together and are given away under one name."),
    "release": ("Release", "Packages", ["version"], ["package", "preview", "withdrawn"], "One state of a package, with a number of its own. It never changes afterwards."),
    "registry": ("Registry", "Packages", ["feed"], ["package"], "The place where packages are kept and found by their names."),
    "dependency": ("Dependency", "Packages", ["requirement"], ["range", "package", "graph"], "Another package that is needed for this one to work."),
    "range": ("Range", "Versions", [], ["dependency", "release"], "The versions of a dependency that will do: from, up to, or exactly one."),
    "preview": ("Preview", "Versions", ["beta", "alpha"], ["release"], "A release for trying out. It comes before the release with the same number."),
    "deprecated": ("Deprecated", "Versions", ["outdated"], ["withdrawn", "release"], "Still there, but no longer recommended; the note says what to use instead."),
    "withdrawn": ("Withdrawn", "Versions", ["unlisted", "yanked"], ["deprecated"], "No longer offered, because something is wrong with it. Whoever names it exactly still gets it."),
    "lock-file": ("Lock file", "Versions", [], ["range", "checksum"], "The list of the exact versions that were chosen, so that the next person gets the same."),
    "checksum": ("Checksum", "Trust", ["hash"], ["signature", "lock-file"], "A short number calculated from a file. If one sign of the file changes, the number changes."),
    "signature": ("Signature", "Trust", [], ["checksum"], "Proof that a file comes from who it says, and was not changed on the way."),
    "licence": ("Licence", "Trust", ["license"], ["package"], "What others may do with the work, and what they have to do in return."),
    "contract": ("Data contract", "Data", ["schema"], ["adapter", "renderer", "validation"], "What data has to look like before anybody works with it."),
    "adapter": ("Adapter", "Data", [], ["contract", "source"], "Turns the answer of one source into data that keeps a contract."),
    "renderer": ("Renderer", "Data", ["view"], ["contract"], "Draws data that keeps a contract. It does not know where the data comes from."),
    "source": ("Source", "Data", [], ["adapter", "registry"], "Where data comes from: a registry, an issue tracker, a file."),
    "validation": ("Validation", "Data", ["check"], ["contract"], "Comparing data with its contract, and saying exactly where it breaks it."),
    "graph": ("Dependency graph", "Structure", [], ["dependency", "cycle"], "All things, and a line from each to what it needs."),
    "cycle": ("Cycle", "Structure", ["loop"], ["graph"], "A way through the graph that comes back to where it began. Nothing in it can be built first."),
    "syntax-tree": ("Syntax tree", "Structure", ["AST"], ["diagnostic"], "A program as the parts it consists of, each inside the one it belongs to."),
    "diagnostic": ("Diagnostic", "Structure", ["finding"], ["syntax-tree"], "Something a program found in another program, with its place and how serious it is."),
    "pull-request": ("Pull request", "Work", ["merge request"], ["issue", "diff"], "A change that somebody proposes, and others look at before it is taken."),
    "issue": ("Issue", "Work", ["ticket"], ["pull-request"], "A fault or a wish, written down with a number."),
    "diff": ("Diff", "Work", ["comparison"], ["pull-request"], "Two states of a file beside each other: what went, what came."),
}


def course():
    """A course as a graph: units, lessons, and what has to come before."""
    units = {"Reading data": ("What a contract is", "Missing is not zero", "Dates that can be sorted"), "Telling sources apart": ("Three registries, one list", "When an answer is an error", "Names that change"),
             "Drawing": ("From data to a table", "From a table to a chart", "What a reader sees first"), "Testing": ("Made-up data that is honest", "Faults on purpose", "Pictures as evidence")}
    nodes, edges, before = [], [], None
    for unit, lessons in units.items():
        name = unit.lower().replace(" ", "-")
        nodes.append({"id": name, "label": unit, "kind": "unit"})
        last = before
        for at, lesson in enumerate(lessons, 1):
            nodes.append({"id": f"{name}-{at}", "label": lesson, "kind": "lesson", "note": f"{5 + 5 * at} minutes"})
            edges.append({"from": f"{name}-{at}", "to": last or name, **({"label": "after"} if last else {})})
            last = f"{name}-{at}"
        before = last
    return {"contract": "graph/1", "title": "Data that can be trusted: a course", "nodes": nodes, "edges": edges}


def assessment():
    q = lambda id_, kind, question, points=1, answers=None, right=None, why=None: {k: v for k, v in {"id": id_, "kind": kind, "question": question, "answers": answers, "right": right, "why": why, "points": points}.items() if v is not None}  # noqa: E731
    return {"contract": "assessment/1", "title": "After the first unit", "summary": "Five questions, eight points; six are enough. Nothing is sent or kept.", "pass": 6, "questions": [
        q("zero", "choice", "A price is missing in the file. What does the table show?", 1, ["0.00", "Nothing", "no value"], [2], "Zero is a price. An empty cell could be a mistake of the table. Only the words say that the price is not known."),
        q("date", "choice", "Which of these dates sort correctly as text?", 1, ["31.1.2027", "2027-01-31", "Jan 31, 2027"], [1], "Year, month and day stand from large to small, each with a fixed number of digits."),
        q("fault", "several", "An answer does not keep its contract. What belongs in the message?", 2, ["Where the fault is", "What was expected there", "The name of the programmer", "An empty list, so that the page looks complete"], [0, 1], "Place and expectation let somebody repair it. An empty list looks like a result."),
        q("source", "choice", "The same package comes from another registry. What has to change?", 2, ["The page", "The table", "Only the adapter"], [2], "The contract stays the same, so everything after the adapter stays the same as well."),
        q("own", "text", "Name a number from your own work where missing and zero mean something different.", 2, why="For example the stock of a store that was not counted. This question is for you; no program can judge it.")]}


def components():
    """Parts of a made-up workshop program, to be filtered. One record per line, so that the file can be read."""
    rng, kinds, made, used = draw("components"), ("Library", "Tool", "Schema", "Template"), [], set()
    subjects = ("config", "orders", "boards", "prices", "labels", "stock", "calendar", "invoice", "joints", "report", "password", "export")
    roles = {"Library": ("reader", "core", "client"), "Tool": ("check", "print", "sync"), "Schema": ("schema", "contract"), "Template": ("letter", "page")}
    while len(made) < 60:
        at, kind = len(made), rng.choice(kinds)
        name = f"{rng.choice(subjects)}-{rng.choice(roles[kind])}"
        if name in used:
            continue
        used.add(name)
        tags = [tag for tag, often in (("stable", .5), ("internal", .3), ("windows", .25), ("network", .2), ("deprecated", .15)) if rng.random() < often]
        notes = [{"name": "owner", "value": rng.choice(("finance", "finance-night-shift", "workshop", "office"))}] if rng.random() < .8 else []
        if rng.random() < .5:
            notes.append({"name": "reviewed-by", "value": rng.choice(("finance", "workshop", "office"))})
        if rng.random() < .25:
            notes.append({"name": "todo", "value": rng.choice(("write the help", "ask finance", "remove the old name"))})
        made.append({"name": name, "kind": kind, "version": f"{rng.randint(0, 4)}.{rng.randint(0, 12)}.{rng.randint(0, 9)}", "severity": rng.choice(("none", "none", "note", "warning", "error")),
                     "findings": 0, "sizeKb": None if at in (7, 31) else rng.choice((rng.randint(2, 90), rng.randint(90, 2400))), "tag": tags, "annotation": notes})
        made[-1]["findings"] = 0 if made[-1]["severity"] == "none" else rng.randint(1, 30)
    field = lambda name, label, type_="text", **more: {"name": name, "label": label, "type": type_, **more}
    top = {"contract": "records/1", "title": "Components",
           "fields": [field("name", "Name"), field("kind", "Kind"), field("version", "Version"), field("severity", "Worst finding"), field("findings", "Findings", "number"), field("sizeKb", "Size in KB", "number"), field("tag", "Tags", "list"),
                      field("annotation", "Annotations", "objects", fields=[field("name", "Name"), field("value", "Value")])],
           "examples": [{"filter": one, "text": text} for one, text in (
               ("kind == Library", "A field has this value"), ("sizeKb > 100 and name ~ config", "A number, and a text that contains something"), ("not tag == deprecated", "Everything but these"),
               ("(severity == error or severity == warning) and tag == network", "Groups in brackets"), ("annotation[name == owner && value ~ finance]", "Both conditions for the same annotation"),
               ("not sizeKb", "The value is missing"), ("password", "A bare word is looked for in all fields"), ("colour == red", "A mistake: there is no such field"), ("version > 2", "A mistake: > compares numbers, and a version is text"))]}
    line = lambda value: json.dumps(value, ensure_ascii=False)
    parts = [f'  "{key}": [\n' + ",\n".join(f"    {line(one)}" for one in value) + "\n  ]" if isinstance(value, list) else f'  "{key}": {line(value)}' for key, value in {**top, "records": made}.items()]
    return "{\n" + ",\n".join(parts) + "\n}\n"


def symbols():
    """An API of some hundred entries, up to seven levels deep, as a generator of references would describe it."""
    rng, made = draw("symbols"), []
    areas = {"readers": ("boards", "orders"), "reports": ("letters", "tables"), "stock": ("counting", "shelves"), "planning": ("calendar", "cutting"), "trade": ("loans", "prices"), "checks": ("numbers", "names")}
    nouns, verbs = ("Reader", "Writer", "Plan", "List", "Rule", "Entry", "Index"), ("read", "write", "check", "find", "add", "remove", "sort", "compare", "count", "close")
    about = {"read": "Reads everything from the source", "write": "Writes all entries to the target", "check": "Says what is wrong, and where", "find": "Finds the entries that fit", "add": "Adds one entry at the end", "remove": "Takes one entry out", "sort": "Puts the entries in order", "compare": "Compares with another state", "count": "Counts the entries that fit", "close": "Closes the source and keeps what was read"}
    arguments = (("path", "str", "Where the file is.", None), ("limit", "int", "The most entries that are read.", "500"), ("strict", "bool", "Stop at the first fault.", "False"), ("when", "date", "Only entries from this day on.", "None"), ("words", "list[str]", "Every word has to occur.", "()"), ("other", None, "What it is compared with.", None))

    def put(name, kind, parent, summary, **more):
        id_ = f"{parent}.{name}" if parent else name
        made.append({"id": id_, "name": name, "kind": kind, **({"parent": parent} if parent else {}), "summary": summary, **{key: value for key, value in more.items() if value}})
        return id_

    def a_class(name, parent):
        own = put(name, "class", parent, f"Works with {parent.split('.')[-1]} as a {name.lower()}.", signature=f"class {name}(path: str, limit: int = 500)", since=f"1.{rng.randint(0, 9)}", source=f"{parent.replace('.', '/')}.py:{rng.randint(8, 900)}", example=f"from {parent} import {name}\n\nwith {name}(\"boards.csv\") as source:\n    for entry in source.read():\n        print(entry)" if rng.random() < .5 else None)
        for prop in rng.sample(("path", "limit", "entries", "faults"), 2):
            put(prop, "property", own, {"path": "Where the source is.", "limit": "The most entries that are read.", "entries": "What was read so far.", "faults": "What could not be read."}[prop], signature=f"{prop}: {dict(path='str', limit='int', entries='list[Entry]', faults='list[RecordError]')[prop]}")
        for verb in rng.sample(verbs, rng.randint(4, 7)):
            chosen = [one for one in arguments if rng.random() < .45 and not (one[3] is None and verb in ("close", "count"))]
            chosen.sort(key=lambda one: one[3] is not None)
            shown = ", ".join(f"{name_}: {type_ or name}{'' if standard is None else f' = {standard}'}" for name_, type_, _, standard in chosen)
            back = {"count": "int", "check": "list[mill.errors.RecordError]", "compare": "bool", "close": "None"}.get(verb, own)
            put(verb, "method", own, about[verb] + ".", signature=f"def {verb}(self{', ' + shown if shown else ''}) -> {back.split('.')[-1].rstrip(']') + (']' if back.endswith(']') else '')}", parameters=[{"name": name_, "type": type_ or own, "text": text, **({} if standard is None else {"standard": standard})} for name_, type_, text, standard in chosen],
                returns=None if back == "None" else {"type": back, "text": {"count": "how many there are", "check": "empty when nothing is wrong", "compare": "true when both are the same"}.get(verb, "the same object, so that calls can be joined")}, throws=[{"type": "mill.errors.RecordError", "text": "a line cannot be read, and strict is set"}] if verb in ("read", "add", "check") else None,
                deprecated="Use check; it also says where the fault is." if verb == "find" and rng.random() < .3 else None)
        return own

    put("mill", "module", None, "Reads, checks and prints the records of a workshop.", since="1.0")
    put("errors", "module", "mill", "What can go wrong.")
    put("RecordError", "class", "mill.errors", "A line that cannot be read.", signature="class RecordError(ValueError)", since="1.2", source="mill/errors.py:1", text=["The message names the file and the line. Nothing that was read before is lost."])
    for area, parts in areas.items():
        put(area, "module", "mill", f"Everything about {area}.")
        for part in parts:
            put(part, "module", f"mill.{area}", f"The part for {part}.")
            for noun in rng.sample(nouns, 3):
                a_class(f"{part.title()}{noun}", f"mill.{area}.{part}")
            put(f"open_{part}", "function", f"mill.{area}.{part}", f"Opens {part} by the name of the file.", signature=f"def open_{part}(path: str) -> Reader", parameters=[{"name": "path", "type": "str", "text": "Where the file is."}])
    deep = "mill.stock.shelves"
    for name in ("labels", "formats"):
        deep = put(name, "module", deep, "")
    own = a_class("LabelWithAVeryLongNameThatNobodyWantsToTypeMoreThanOnce", deep)
    put("Options", "class", own, "", signature="class Options")
    put("convert_every_measurement_of_every_shelf_to_the_unit_of_the_workshop_that_asks", "method", f"{own}.Options", "", signature="def convert_every_measurement_of_every_shelf_to_the_unit_of_the_workshop_that_asks(self, measurements: dict[str, list[tuple[int, int, str]]], unit: str = \"mm\", rounding: str = \"half-even\") -> dict[str, list[tuple[int, int, str]]]", related=["mill.errors.RecordError"])
    return {"contract": "symbols/1", "title": "mill", "version": "4.2.0", "summary": "The made-up library of this demo: it reads, checks and prints the records of a workshop.", "symbols": made}


def files():
    """A project of some hundred files. Three of them are the files whose parts code.json knows."""
    rng, made = draw("files"), []
    _, after = sources()
    notes = ("Say which line is wrong", "Shorter names", "Read empty cells as unknown", "A test for the last line", "Words for the help", "Sort by the day of the loan")

    def put(path, text=None, language=None, size=None):
        made.append({"path": path, "size": len(text.encode()) if text is not None else size, "changed": (datetime.date(2024, 2, 1) + datetime.timedelta(rng.randrange(1040))).isoformat(), **({"by": rng.choice(PEOPLE)} if rng.random() > .05 else {}), **({"note": rng.choice(notes)} if rng.random() > .1 else {}), **({"language": language} if language else {}), **({"text": text} if text is not None else {})})

    for path, text in after.items():
        put(path, text.rstrip("\n"), "markdown" if path.endswith(".md") else "python")
    for area in ("readers", "reports", "stock", "planning", "trade", "checks"):
        for part in ("core", "files", "print"):
            for name in rng.sample(("entry", "index", "names", "numbers", "plan", "rules", "state", "words"), 5):
                put(f"mill/{area}_parts/{part}/{name}.py", f'"""{name.title()} of {area}, for {part}."""\n\nLIMIT = {rng.randint(1, 9) * 100}\n\n\ndef {name}(entries):\n    return [one for one in entries if one][:LIMIT]', "python")
                put(f"tests/{area}/{part}/test_{name}.py", f"from mill.{area}_parts.{part}.{name} import {name}\n\n\ndef test_empty():\n    assert {name}([]) == []\n\n\ndef test_keeps_order():\n    assert {name}([3, 1, 2]) == [3, 1, 2]", "python")
            put(f"tests/{area}/{part}/data/{rng.choice(('boards', 'orders', 'loans'))}.csv", "name,amount,day\noak,3,2026-01-31\nash,,2026-02-01", "csv")
    for language in ("en", "de", "fr"):
        for chapter in ("first-steps", "reading", "printing", "faults"):
            for page in ("index", "example", "questions"):
                put(f"docs/manual/{language}/{chapter}/{page}.md", f"# {chapter.replace('-', ' ').title()}\n\nThis page is part of the made-up manual.", "markdown")
    put("docs/manual/en/first-steps/pictures/wide/high-resolution/the-first-time-somebody-opens-the-program-and-sees-an-empty-list.png", size=482113)
    put("empty.txt", "", "text")
    return {"contract": "files/1", "title": "mill", "summary": "The made-up project of this demo, as it stands on the main branch.", "files": made}


def git_history():
    """A repository with everything a graph of commits has to show. Written down from the oldest commit to the newest."""
    rng, now, made, names = draw("git"), datetime.datetime(2026, 10, 1, 8, 5), [], {}
    paths = ("mill/read.py", "mill/plan.py", "mill/print.py", "mill/stock.py", "docs/help.md", "tests/test_read.py", "tests/test_plan.py", "calendar/days.py")

    def commit(name, parents, message, refs=(), who=None, files=None):
        nonlocal now
        now += datetime.timedelta(hours=rng.randrange(3, 60), minutes=rng.randrange(60))
        names[name] = f"{rng.randrange(16 ** 40):040x}"
        merge = len(parents.split()) > 1
        changed = [] if merge else rng.sample(paths, files or rng.choice((1, 1, 2, 3)))
        made.append({"id": names[name], "parents": [names.get(one, one) for one in parents.split()], "message": message, "author": who or rng.choice(PEOPLE), "date": f"{now:%Y-%m-%dT%H:%M:%SZ}",
                     **({"refs": [{"name": one, "kind": kind} for kind, one in (ref.split(" ", 1) for ref in refs)]} if refs else {}),
                     **({} if merge else {"files": [{"path": path, "added": rng.randrange(1, 90), "removed": rng.randrange(40)} for path in sorted(changed)]})})

    before = "".join(rng.choice("0123456789abcdef") for _ in range(40))  # the parent of the oldest commit is not in the file
    commit("a1", before, "Read the stock from a table")
    commit("a2", "a1", "Say which line is wrong", ["tag v1.0.0"])
    commit("f1", "a2", "Plan: sort by the day of the loan")
    commit("a3", "a2", "Close files that were opened")
    commit("f2", "f1", "Plan: keep the order of equal days")
    commit("f3", "f2", "Plan: a test for an empty day")
    commit("a4", "a3 f3", "Merge the branch plan\n\nThe plan is sorted by the day of the loan. Equal days keep their order.")
    commit("g1", "a4", "Print: long names in two lines")
    commit("h1", "a4", "Help: words for the three columns")
    commit("g2", "g1", "Print: page numbers")
    commit("h2", "h1", "Help: an example with empty cells")
    commit("a5", "a4", "Read empty cells as unknown")
    commit("g3", "g2", "Print: no empty last page")
    commit("a6", "a5 h2", "Merge the branch help")
    commit("a7", "a6 g3", "Merge the branch print")
    commit("r1", "a7", "Prepare version 1.1", ["tag v1.1.0-rc.1"])
    commit("a8", "a7", "Begin with version 1.2")
    commit("c1", "", "Calendar: the first days")
    commit("r2", "r1", "Do not stop at the last line", ["tag v1.1.0"])
    commit("c2", "c1", "Calendar: free days of the workshop")
    commit("a9", "a8 r2", "Take the repair of version 1.1")
    commit("c3", "c2", "Calendar: read the days from a file")
    commit("b1", "a9 c3", "Take in the calendar\n\nIt had a repository of its own until now. Its history comes with it, so this repository has two beginnings.")
    commit("r3", "r2", "Repair: names with a comma", ["branch release/1.1", "tag v1.1.1"])
    commit("i1", "b1", "Stock: count boards by length")
    commit("j1", "b1", "Reports: one file for each month")
    commit("k1", "b1", "Checks: run them in the workflow")
    commit("x1", "b1", "Try a faster way to read\n\nAn experiment. It is not clear yet whether it is worth it.")
    commit("i2", "i1", "Stock: say what has to be ordered")
    commit("j2", "j1", "Reports: sums at the end")
    commit("b2", "b1", "Shorter names for the readers")
    commit("b3", "b2 i2 j2 k1", "Merge the branches stock, reports and checks\n\nThree branches in one step. Nothing in them touches the same file.")
    commit("x2", "x1", "Read four lines at once", ["branch experiment/faster-reading"])
    commit("b4", "b3", "Move the calendar to its own folder")
    commit("m1", "b4", "Letters: a letter for each late tool")
    commit("b5", "b4", "A test for the last line")
    commit("m2", "m1 b5", "Take the newest state into the branch letters")
    commit("b6", "b5", "Write down how to make a version", ["tag v1.2.0"])
    commit("m3", "m2", "Letters: write the day in words, because readers in different countries read numbers of days in a different order", ["branch letters"])
    commit("b7", "b6", "Begin with version 1.3", ["head HEAD", "branch main"])
    return {"contract": "commits/1", "title": "History of mill", "commits": made[::-1]}


def lessons():
    """A course with units inside units. Each lesson has text; some have an example and questions."""
    plan = {"Reading data": {"Before you read": ("What a contract is", "Who keeps to it"), "Values": ("Missing is not zero", "Dates that can be sorted", "Numbers with units"), "Faults": ("Say where the fault is", "Stop, or go on")},
            "Telling sources apart": {"Registries": ("Three registries, one list", "Names that change"), "Answers": ("When an answer is an error", "Answers in pages")},
            "Drawing": {"Tables": ("From data to a table", "Long names, empty cells"), "Charts": ("From a table to a chart", "What a reader sees first", "Colours are not enough")},
            "Testing": {"Data for tests": ("Made-up data that is honest", "The same data every time"), "Evidence": ("Faults on purpose", "Pictures as evidence", "When a picture may change")}}
    say = ("A program that reads foreign data has to decide what it believes. Write the decision down before the first line of the program.",
           "Try it with the smallest case first: no entry, one entry, two. Most faults show themselves there, and they are easy to see.",
           "Whoever reads the result does not know what you left out. So say it in the result, in words, and not only in the notes of the program.",
           "Compare what you expected with what is there. A difference is not always a fault, but it always has a reason.")
    asked = [one for one in assessment()["questions"]]
    rng, units, number = draw("lessons"), [], 0
    for unit, chapters in plan.items():
        inside = []
        for chapter, names in chapters.items():
            entries = []
            for name in names:
                entry = {"id": name.lower().replace(",", "").replace(" ", "-"), "title": name, "minutes": rng.choice((5, 10, 15, 20)), "text": rng.sample(say, rng.choice((2, 3)))}
                if number % 3 == 0:
                    entry["code"] = "amount = int(cell) if cell else None  # missing is not zero\nif amount is None:\n    print(\"not known\")"
                if number % 2 == 0:
                    entry["questions"] = [asked[number // 2 % len(asked)], *([asked[(number // 2 + 1) % len(asked)]] if number % 4 == 0 else [])]
                number += 1
                entries.append(entry)
            inside.append({"id": f"chapter-{chapter.lower().replace(' ', '-')}", "title": chapter, "lessons": entries})
        units.append({"id": f"unit-{unit.lower().replace(' ', '-')}", "title": unit, "summary": {"Reading data": "What may be believed, and what has to be checked.", "Telling sources apart": "The same thing, told by different services.", "Drawing": "How numbers become something to look at.", "Testing": "How you find out that it still works."}[unit], "units": inside})
    return {"contract": "course/1", "title": "Data that can be trusted", "summary": "A short course for people who read data that others have written.", "units": units}


changes, seen = [], []


def write(path, data):
    text = data if isinstance(data, str) else json.dumps(data, ensure_ascii=False, separators=(",", ":")) + "\n"
    seen.append(path)
    if path.exists() and path.read_text("utf-8") == text:
        return
    changes.append(path.name)
    if "--check" not in sys.argv:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, "utf-8", newline="\n")


for name, made in (("nuget", nuget), ("npm", npm), ("pypi", pypi), ("issues", issues)):
    write(ANSWERS / f"{name}.json", made())
write(ANSWERS / "changes.diff", diff())
write(DATA / "dictionary.json", {"contract": "dictionary/1", "title": "Words of this demo", "terms": [{"id": id_, "term": term, "definition": text, "category": category, **({"also": also} if also else {}), "related": related} for id_, (term, category, also, related, text) in TERMS.items()]})
write(DATA / "code.json", code())
write(DATA / "components.json", components())
write(DATA / "trace.json", trace())
write(DATA / "course.json", course())
write(DATA / "symbols.json", symbols())
write(DATA / "files.json", files())
write(DATA / "git-history.json", git_history())
write(DATA / "lessons.json", lessons())
write(DATA / "assessment.json", assessment())
if changes and "--check" in sys.argv:
    sys.exit(f"not as the script writes them: {', '.join(changes)}")
print(f"{len(seen)} files, {sum(path.stat().st_size for path in seen) // 1024} KB, {len(changes)} written")
