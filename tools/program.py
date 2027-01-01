"""Writes the made-up data of the two panels: a program, a project, and a list of findings. The same run gives the same bytes.

Run: python tools/program.py [--check]

The program is written in an invented notation; its steps and its text are made together, so that the lines always agree.
"""

import json
import pathlib
import random
import sys
from xml.sax.saxutils import quoteattr

ROOT = pathlib.Path(__file__).resolve().parent.parent / "public/fixtures/data"
chance = random.Random(2027)
LONG = 'join(", ", from part in order.parts where part.wood == "oak" and part.length > stock.longest("oak") and not part.optional select part.name + " (" + text(part.length) + " mm)")'


def step(kind, name, *parts, values=(), note=None, file=None, state=None):
    """parts: lists of steps, or (caption, list of steps)."""
    return {"kind": kind, "name": name, "parts": parts, "values": values, "note": note, "file": file, "state": state}


def each_part(wood):
    return [
        step("If", f"Is the {wood} board long enough?",
             ("Then", [step("Assign", f"Reserve the {wood} board", values=[("board.reserved", "in", "true"), ("order.cost", "both", "order.cost + board.price")]),
                       step("Log", "Say which board", values=[("text", "in", f'"{wood}: " + board.number')])]),
             ("Else", [step("Assign", "Count what is missing", values=[("missing", "both", "missing + 1")]),
                       step("If", "Can two boards be joined?",
                            ("Then", [step("Call", "Ask for a joint", values=[("width", "in", "part.width"), ("joint", "out", "part.joint")], file="Parts/Joint.flow", state="limit")]),
                            ("Else", [step("Throw", "Give the order back", values=[("reason", "in", f'"no {wood} for " + part.name')])]))]),
             values=[("condition", "in", f'stock.longest("{wood}") >= part.length')])]


INCLUDED = [  # the content of another file, shown in place
    step("Read", "Open the price table", values=[("path", "in", '"prices.csv"'), ("rows", "out", "prices")]),
    step("For each", "Every row", ("Content", [
        step("Assign", "Price with tax", values=[("row.total", "out", "row.net * 1.19")]),
        step("If", "Is the price older than a year?", ("Then", [step("Log", "Say that the price is old", values=[("text", "in", '"old price: " + row.name')])]))]),
         values=[("row", "out", "one of prices")]),
]
PROGRAM = [
    step("Block", "Prepare", [
        step("Read", "Read the order", values=[("path", "in", '"orders/" + number + ".json"'), ("order", "out", "order")],
             note="The office writes this file in the evening. Until six o'clock it may still be the one of the day before."),
        step("Call", "Load the prices", ("Content", INCLUDED), file="Prices/Load.flow", values=[("prices", "out", "prices")]),
        step("Call", "Load the calendar", file="Calendar/Load.flow", state="missing"),
        step("Assign", "Nothing is missing yet", values=[("missing", "out", "0")]),
    ]),
    step("Try", "Work on the order",
         ("Try", [
             step("For each", "Every part of the order", ("Content", [
                 step("Choose", "Which wood?", *[(wood.capitalize(), each_part(wood)) for wood in ("oak", "beech", "ash", "walnut")], values=[("value", "in", "part.wood")]),
                 step("Assign", "Sum up the time", values=[("order.minutes", "both", "order.minutes + part.minutes")]),
             ]), values=[("part", "out", "one of order.parts")]),
             step("Assign", "List what has to be bought", values=[("shopping", "out", LONG)], note="One line for the merchant.\nThe lengths are in millimetres, as on the drawing."),
             step("At the same time", "Tell everybody",
                  *[(f"Branch {at}", [step("Send", f"Write to {who}", values=[("to", "in", f'staff("{who}")'), ("text", "in", "letter(order)")])]) for at, who in enumerate(("the office", "the workshop", "the driver", "the customer"), 1)]),
         ]),
         ("If it fails", [step("Log", "Say what happened", values=[("text", "in", "error.message"), ("level", "in", '"error"')]),
                          step("Call", "Start again", file="Order.flow", state="circle")]),
         ("In any case", [step("Close", "Close the files")])),
    step("Call", "Chosen by the kind of order", file="Kinds/{order.kind}.flow", state="unknown", values=[("order", "both", "order")]),
    step("Block", "Finish", [step("Write", f"Write the {what}", values=[("path", "in", f'"out/{what.replace(" ", "-")}.txt"')]) for what in ("delivery note", "label", "bill", "list for the next day")]),
]


def written(steps, lines, made, prefix, level=1, here=True):
    """Gives the steps their ids and lines, and writes the text. Steps of another file count in a text of their own."""
    result = []
    for at, one in enumerate(steps, 1):
        number = f"{prefix}{at}"
        pad = "  " * level
        start = len(lines) + 1
        inner = [part if isinstance(part, tuple) else (None, part) for part in one["parts"]]
        file = f" file={quoteattr(one['file'])}" if one["file"] else ""
        empty = not (one["note"] or one["values"] or (inner and not one["file"]))
        lines.append(f"{pad}<step kind={quoteattr(one['kind'])} name={quoteattr(one['name'])}{file}{'/' if empty else ''}>")
        if one["note"]:
            lines += [f"{pad}  <note>{one['note'].splitlines()[0]}", *[f"{pad}    {line}" for line in one["note"].splitlines()[1:]]]
            lines[-1] += "</note>"
        for name, direction, value in one["values"]:
            lines.append(f"{pad}  <value name={quoteattr(name)} direction=\"{direction}\">{value}</value>")
        parts = []
        for which, (caption, inside) in enumerate(inner, 1):
            if one["file"]:
                own = ['<program name="Load">']
                below = written(inside, own, made, f"{number}.{which}.")
            else:
                if caption:
                    lines.append(f"{pad}  <part name={quoteattr(caption)}>")
                below = written(inside, lines, made, f"{number}.{which}.", level + (2 if caption else 1))
                if caption:
                    lines.append(f"{pad}  </part>")
            parts.append({**({"name": caption} if caption else {}), "steps": below})
        if not empty:
            lines.append(f"{pad}</step>")
        made.append(number)
        result.append({"id": number, "name": one["name"], "kind": one["kind"], "from": start, "to": len(lines), **{key: one[key] for key in ("note", "file", "state") if one[key]},
                       **({"values": [{"name": name, "direction": direction, "value": value} for name, direction, value in one["values"]]} if one["values"] else {}), **({"parts": parts} if parts else {})})
    return result


lines, made = ['<program name="Order">'], []
steps = written(PROGRAM, lines, made, "s")
lines.append("</program>")
program = {"contract": "program/1", "title": "Order.flow", "path": "workshop/orders/of-the-mill/with-a-folder-that-has-a-rather-long-name/Order.flow", "language": "xml", "text": "\n".join(lines), "steps": steps}

KINDS = ("Chair", "Table", "Shelf", "Repair")
calls = [{"path": "Order.flow", "calls": [
    {"path": "Prices/Load.flow", "calls": [{"path": "Files/Open.flow", "calls": [{"path": "Files/Wait.flow", "calls": [{"path": "Files/Log.flow"}]}]}]},
    {"path": "Calendar/Load.flow", "state": "missing"},
    {"path": "Parts/Joint.flow", "calls": [{"path": "Parts/Measure.flow"}, {"path": "Parts/A_part_with_a_name_that_is_much_longer_than_any_panel_is_wide_and_has_to_be_read_to_the_end.flow"}]},
    {"path": "Order.flow", "state": "circle"},
    {"path": "Kinds/{order.kind}.flow", "state": "unknown"},
]}, {"path": "Evening.flow", "calls": [{"path": f"Kinds/{kind}.flow", "calls": [{"path": "Parts/Measure.flow"}, {"path": "Files/Log.flow"}]} for kind in KINDS]}]
project = {
    "contract": "project/1", "title": "Orders of the mill", "version": "3.2.0", "summary": "Reads the orders of the day, reserves the wood, and writes what the workshop needs in the morning.",
    "facts": [{"name": name, "value": value} for name, value in (("Kind", "Runs without a person"), ("Starts with", "Order.flow, Evening.flow"), ("Last change", "29 December 2026"), ("Made with", "Flow 7.4"))],
    "dependencies": [{"name": f"Mill.{name}", "range": f"[{chance.randint(1, 9)}.{chance.randint(0, 20)}.{chance.randint(0, 9)}]"} for name in ("Calendar", "Files", "Letters", "Measures", "Prices", "Stock", "Tables.And.Everything.That.Belongs.To.Them")],
    "tests": ["Tests/Joint.flow", "Tests/Prices.flow", "Tests/Empty order.flow"], "calls": calls}

RULES = [
    ("error", "M-101", "A file is called that does not exist", "The step calls {file}, and there is no such file."),
    ("error", "M-104", "A value is used before it is set", "{value} is read here, and no step before gives it a value."),
    ("warning", "M-201", "A step has the name it was born with", "“{kind}” says what the step is, and not what it is for."),
    ("warning", "M-207", "A part that does nothing", "The part “Else” is empty. Remove it, or say why nothing happens."),
    ("warning", "M-212", "Waiting for a fixed time", "Wait for the file, not for {number} seconds."),
    ("note", "M-301", "A long list of steps", "{number} steps follow each other. Two files would be easier to read."),
    ("note", "M-305", "No note", "The file has {number} steps and no note."),
]
FILES = [f"{folder}/{name}.flow" for folder in ("Prices", "Parts", "Files", "Kinds", "Calendar") for name in ("Load", "Measure", "Joint", "Open", "Wait", "Chair", "Table")]
findings = []
for at in range(1, 143):
    kind, rule, title, text = chance.choices(RULES, (3, 4, 9, 7, 5, 4, 6))[0]
    findings.append({"id": f"f{at}", "kind": kind, "rule": rule, "title": title, "file": chance.choice(FILES), "step": chance.choice(("Read the order", "Every row", "Say which board", "Assign", "Sum up the time")),
                     "text": text.format(file=chance.choice(FILES), value=chance.choice(("board.price", "order.minutes", "missing")), kind=chance.choice(("Assign", "If", "Block")), number=chance.randint(12, 90))})
findings[3]["file"] = "Parts/A_part_with_a_name_that_is_much_longer_than_any_panel_is_wide_and_has_to_be_read_to_the_end.flow"
order = {"error": 0, "warning": 1, "note": 2}
findings.sort(key=lambda one: (order[one["kind"]], one["rule"], one["file"]))

for at, one in enumerate(findings[::20]):
    project.setdefault("findings", []).append({"path": one["file"], "line": 12 + 31 * at, "severity": one["kind"], "code": one["rule"], "message": one["title"] + "."})

# The same program once more, as entries for the views editor-records: an outline, and a list of problems.
field = lambda name, label, kind="text": {"name": name, "label": label, "type": kind}  # noqa: E731
outline, places = [], {}
for folder in ("Prices", "Parts", "Files", "Kinds", "Calendar"):
    outline.append({"id": folder, "parent": None, "name": folder, "kind": "folder", "path": None, "line": None, "text": None})
for file in FILES:
    folder, name = file.split("/")
    outline.append({"id": file, "parent": folder, "name": name, "kind": "file", "path": file, "line": 1, "text": None})
    for which in range(1, chance.randint(3, 6)):
        step, line = f"{file}#{which}", which * 17
        name = chance.choice(("Read the order", "Every row", "Say which board", "Sum up the time", "Write the letter"))
        outline.append({"id": step, "parent": file, "name": name, "kind": "step", "path": file, "line": line, "text": chance.choice((None, "Done once for each order of the day.", "Waits until the file is there."))})
        if name == "Every row":
            outline.append({"id": f"{step}.1", "parent": step, "name": "Only what is in stock", "kind": "condition", "path": file, "line": line + 2, "text": None})
            outline.append({"id": f"{step}.1.1", "parent": f"{step}.1", "name": "A step with a name that is much longer than any side bar is wide", "kind": "step", "path": file, "line": line + 3, "text": "Long names end in dots. The details have the whole name."})
entries = {"contract": "records/1", "title": "Steps", "fields": [field("id", "Id"), field("parent", "Belongs to"), field("name", "Name"), field("kind", "Kind"), field("path", "File"), field("line", "Line", "number"), field("text", "Note")], "records": outline}
problems = {"contract": "records/1", "title": "Problems", "fields": [field("id", "Id"), field("name", "Problem"), field("severity", "Severity"), field("rule", "Rule"), field("path", "File"), field("line", "Line", "number"), field("step", "Step"), field("text", "What it says")],
            "records": [{"id": one["id"], "name": one["title"], "severity": one["kind"], "rule": one["rule"], "path": one["file"], "line": chance.randint(1, 400) if at % 19 else None, "step": one["step"], "text": one["text"]} for at, one in enumerate(findings)]}

old = []
for name, data in {"outline": entries, "problems": problems, "program": program, "project": project, "findings": {"project": project["title"], "files": len(FILES), "findings": findings}}.items():
    text, file = json.dumps(data, ensure_ascii=False, separators=(",", ":")) + "\n", ROOT / f"{name}.json"
    if not file.is_file() or file.read_text("utf-8") != text:
        old.append(file.name)
        if "--check" not in sys.argv:
            file.write_text(text, "utf-8", newline="\n")
if old and "--check" in sys.argv:
    sys.exit(f"not up to date, run tools/program.py: {', '.join(old)}")
print(f"{len(made)} steps in {len(lines)} lines, {len(findings)} findings, {len(old)} written")
