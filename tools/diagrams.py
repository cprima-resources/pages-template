"""Writes the made-up processes and decisions of this demo, with the coordinates that a drawing program would put in.

    uv run --no-project python tools/diagrams.py [--check]

public/fixtures/diagrams/ gets two files of each kind: a small one, and one that holds every sort of sign. Nothing in them is real.
"""

import pathlib
import sys
from xml.sax.saxutils import escape, quoteattr

ROOT = pathlib.Path(__file__).resolve().parent.parent / "public" / "fixtures" / "diagrams"


def tag(name, attributes=None, *inner):
    head = name + "".join(f" {key}={quoteattr(str(value))}" for key, value in (attributes or {}).items() if value is not None)
    content = "".join(inner)
    return f"<{head}>{content}</{name}>" if content else f"<{head}/>"


def pretty(text):
    """One element in a line, with its depth as spaces; words stay in the line of their element."""
    out, depth, at = [], 0, 0
    while at < len(text):
        end = text.index(">", at) + 1
        one = text[at:end]
        if one.startswith("</"):
            depth -= 1
            out.append("  " * depth + one)
        elif one.endswith("/>") or one.startswith("<?"):
            out.append("  " * depth + one)
        else:
            after = text.index("<", end)
            if after > end:  # words
                close = text.index(">", after) + 1
                out.append("  " * depth + one + text[end:close])
                end = close
            else:
                out.append("  " * depth + one)
                depth += 1
        at = end
    return "\n".join(out) + "\n"


class Drawing:
    """Places of shapes, and lines that begin and end at the middle of a side."""

    def __init__(self, kind):
        self.kind, self.places, self.shapes, self.edges = kind, {}, [], []
        self.reference = "bpmnElement" if kind == "bpmn" else "dmnElementRef"
        self.prefix = "bpmndi:BPMN" if kind == "bpmn" else "dmndi:DMN"

    def shape(self, name, x, y, width, height, label=None, **more):
        self.places[name] = (x, y, width, height)
        bounds = tag("dc:Bounds", {"x": x, "y": y, "width": width, "height": height})
        words = tag(f"{self.prefix}Label", {}, tag("dc:Bounds", dict(zip(("x", "y", "width", "height"), label)))) if label else ""
        self.shapes.append(tag(f"{self.prefix}Shape", {"id": f"{name}_shape", self.reference: name, **more}, bounds, words))

    def port(self, name, side):
        x, y, width, height = self.places[name]
        return {"l": (x, y + height / 2), "r": (x + width, y + height / 2), "t": (x + width / 2, y), "b": (x + width / 2, y + height)}[side]

    def edge(self, name, start, end, *between):
        points = [self.port(*start) if isinstance(start[0], str) else start, *between, self.port(*end) if isinstance(end[0], str) else end]
        self.edges.append(tag(f"{self.prefix}Edge", {"id": f"{name}_edge", self.reference: name}, *(tag("di:waypoint", {"x": f"{x:g}", "y": f"{y:g}"}) for x, y in points)))


BPMN = {
    "xmlns:bpmn": "http://www.omg.org/spec/BPMN/20100524/MODEL", "xmlns:bpmndi": "http://www.omg.org/spec/BPMN/20100524/DI",
    "xmlns:dc": "http://www.omg.org/spec/DD/20100524/DC", "xmlns:di": "http://www.omg.org/spec/DD/20100524/DI",
    "xmlns:xsi": "http://www.w3.org/2001/XMLSchema-instance",
}


class Process:
    def __init__(self):
        self.drawing, self.model = Drawing("bpmn"), []

    def add(self, kind, name, title, x, y, width, height, *inner, attributes=None, into=None, label=None, **more):
        (self.model if into is None else into).append(tag(f"bpmn:{kind}", {"id": name, "name": title or None, **(attributes or {})}, *inner))
        self.drawing.shape(name, x, y, width, height, label, **more)

    def event(self, kind, name, title, x, y, definition=None, **more):
        inner = (tag(f"bpmn:{definition}EventDefinition", {"id": f"{name}_{definition}"}),) if definition else ()
        self.add(kind, name, title, x, y, 36, 36, *inner, **more)

    def flow(self, start, end, *between, name=None, condition=None, into=None):
        ident = f"{start[0]}_to_{end[0]}"
        inner = tag("bpmn:conditionExpression", {"xsi:type": "bpmn:tFormalExpression"}, escape(condition)) if condition else ""
        (self.model if into is None else into).append(tag("bpmn:sequenceFlow", {"id": ident, "name": name, "sourceRef": start[0], "targetRef": end[0]}, inner))
        self.drawing.edge(ident, start, end, *between)


def definitions(process, collaboration="", before="", more_diagrams="", plane="lending", name="Lend a machine", planes=None):
    diagram = tag("bpmndi:BPMNDiagram", {"id": "picture", "name": name}, tag("bpmndi:BPMNPlane", {"id": "plane", "bpmnElement": planes or plane}, *process.drawing.shapes, *process.drawing.edges))
    body = tag("bpmn:process", {"id": plane, "name": name, "isExecutable": "false"}, *process.model)
    return pretty('<?xml version="1.0" encoding="UTF-8"?>' + tag("bpmn:definitions", {**BPMN, "id": "definitions", "targetNamespace": "urn:example:workshop"}, before, collaboration, body, diagram, more_diagrams))


def small_process():
    p = Process()
    p.event("startEvent", "asked", "Somebody asks", 60, 142)
    p.add("userTask", "look", "Look for the machine", 150, 120, 100, 80)
    p.add("exclusiveGateway", "free", "Is it free?", 310, 135, 50, 50, attributes={"default": "free_to_note"}, label=(366, 152, 70, 16))
    p.add("userTask", "hand", "Hand it over", 430, 40, 100, 80)
    p.add("task", "note", "Write down the wish", 430, 200, 100, 80)
    p.event("endEvent", "lent", "Lent", 600, 62)
    p.event("endEvent", "waiting", "On the list", 600, 222)
    p.flow(("asked", "r"), ("look", "l"))
    p.flow(("look", "r"), ("free", "l"))
    p.flow(("free", "t"), ("hand", "l"), (335, 80), name="yes", condition="free = true")
    p.flow(("free", "b"), ("note", "l"), (335, 240), name="no")
    p.flow(("hand", "r"), ("lent", "l"))
    p.flow(("note", "r"), ("waiting", "l"))
    return definitions(p)


def large_process():
    p = Process()
    d = p.drawing
    d.shape("workshop", 160, 80, 1740, 760, isHorizontal="true")
    d.shape("counter", 190, 80, 1710, 360, isHorizontal="true")
    d.shape("store", 190, 440, 1710, 400, isHorizontal="true")
    d.shape("customer", 160, 900, 1740, 60, isHorizontal="true")
    # at the counter
    p.event("startEvent", "request", "Request comes in", 250, 242, "message", label=(218, 205, 100, 16))
    p.add("userTask", "check", "Check the request", 330, 220, 100, 80, tag("bpmn:documentation", {}, "Name, machine and dates must be there."))
    p.event("boundaryEvent", "late", "After a day", 362, 282, "timer", attributes={"attachedToRef": "check", "cancelActivity": "false"}, label=(290, 330, 80, 16))
    p.add("manualTask", "remind", "Remind the clerk", 430, 340, 100, 80)
    p.event("endEvent", "told", "Chief is told", 590, 362, "escalation")
    p.add("exclusiveGateway", "known", "Known customer?", 480, 235, 50, 50, attributes={"default": "known_to_price"})
    p.add("sendTask", "papers", "Ask for papers", 580, 100, 100, 80)
    p.add("eventBasedGateway", "waits", "", 730, 115, 50, 50)
    p.event("intermediateCatchEvent", "came", "Papers came", 840, 122, "message")
    p.event("intermediateCatchEvent", "week", "After a week", 840, 182, "timer")
    p.event("endEvent", "given", "Given up", 910, 182, "terminate")
    p.add("businessRuleTask", "price", "Work out the price", 580, 220, 100, 80)
    p.add("scriptTask", "offer", "Write the offer", 710, 220, 100, 80)
    p.add("exclusiveGateway", "ready", "", 950, 235, 50, 50, isMarkerVisible="false")
    p.add("parallelGateway", "both", "", 1050, 235, 50, 50)
    p.add("callActivity", "deposit", "Take the deposit", 1170, 220, 100, 80)
    p.add("parallelGateway", "done", "", 1340, 235, 50, 50)
    p.add("inclusiveGateway", "wants", "What is wanted?", 1440, 235, 50, 50)
    p.add("task", "print", "Print the papers", 1560, 100, 100, 80, tag("bpmn:multiInstanceLoopCharacteristics"))
    p.add("receiveTask", "show", "Wait for the signature", 1560, 220, 100, 80, tag("bpmn:standardLoopCharacteristics"))
    p.add("inclusiveGateway", "all", "", 1710, 235, 50, 50)
    p.event("endEvent", "gone", "Machine is lent", 1810, 242, "message", label=(1778, 205, 100, 16))
    # in the store
    p.event("startEvent", "low", "Oil is low", 300, 502, "conditional", attributes={"isInterrupting": "true"})
    p.add("serviceTask", "oil", "Order oil", 390, 480, 100, 80,
          tag("bpmn:dataInputAssociation", {"id": "reads"}, tag("bpmn:sourceRef", {}, "stock"), tag("bpmn:targetRef", {}, "oil")),
          tag("bpmn:dataOutputAssociation", {"id": "writes"}, tag("bpmn:sourceRef", {}, "oil"), tag("bpmn:targetRef", {}, "order")))
    p.event("intermediateThrowEvent", "ordered", "Oil ordered", 540, 502, "signal")
    p.event("endEvent", "calm", "", 620, 502)
    p.add("dataStoreReference", "stock", "Stock", 415, 620, 50, 50)
    p.model.append(tag("bpmn:dataObject", {"id": "order_data", "isCollection": "true"}))
    p.add("dataObjectReference", "order", "Order", 540, 620, 36, 50, tag("bpmn:dataState", {"name": "sent"}), attributes={"dataObjectRef": "order_data"})
    p.add("textAnnotation", "why", "", 690, 620, 190, 50, tag("bpmn:text", {}, "Only when fewer than five litres are left."))
    p.add("group", "money", "", 565, 196, 260, 116, attributes={"categoryValueRef": "money_value"})
    p.add("choreographyTask", "meeting", "Meet at the gate", 940, 600, 100, 80)
    p.add("serviceTask", "reserve", "Reserve the machine", 1120, 480, 100, 80)
    inner = []
    p.event("startEvent", "begin", "", 1295, 552, into=inner)
    p.add("task", "clean", "Clean it", 1360, 530, 100, 80, into=inner)
    p.add("adHocSubProcess", "test", "Test everything", 1490, 530, 100, 80, into=inner)
    p.event("endEvent", "fine", "", 1630, 552, into=inner)
    d.shape("prepare", 1270, 460, 420, 220, isExpanded="true")
    p.flow(("begin", "r"), ("clean", "l"), into=inner)
    p.flow(("clean", "r"), ("test", "l"), into=inner)
    p.flow(("test", "r"), ("fine", "l"), into=inner)
    p.model.append(tag("bpmn:subProcess", {"id": "prepare", "name": "Get the machine ready"}, *inner))
    p.event("boundaryEvent", "broken", "It is broken", 1462, 662, "error", attributes={"attachedToRef": "prepare"}, label=(1380, 704, 90, 16))
    repair = Process()
    repair.event("startEvent", "seen", "", 60, 82)
    repair.add("manualTask", "mend", "Mend it", 150, 60, 100, 80)
    repair.event("endEvent", "mended", "", 310, 82)
    repair.flow(("seen", "r"), ("mend", "l"))
    repair.flow(("mend", "r"), ("mended", "l"))
    p.add("subProcess", "repair", "Repair", 1560, 720, 100, 80, *repair.model, isExpanded="false")
    p.event("endEvent", "off", "Not lent", 1740, 742, "error")
    # the flow
    p.flow(("request", "r"), ("check", "l"))
    p.flow(("check", "r"), ("known", "l"))
    p.flow(("late", "b"), ("remind", "l"), (380, 380))
    p.flow(("remind", "r"), ("told", "l"))
    p.flow(("known", "t"), ("papers", "l"), (505, 140), name="no", condition="known = false")
    p.flow(("known", "r"), ("price", "l"))
    p.flow(("papers", "r"), ("waits", "l"))
    p.flow(("waits", "r"), ("came", "l"))
    p.flow(("waits", "b"), ("week", "l"), (755, 200))
    p.flow(("week", "r"), ("given", "l"))
    p.flow(("came", "r"), ("ready", "t"), (975, 140))
    p.flow(("price", "r"), ("offer", "l"))
    p.flow(("offer", "r"), ("ready", "l"))
    p.flow(("ready", "r"), ("both", "l"))
    p.flow(("both", "r"), ("deposit", "l"))
    p.flow(("both", "b"), ("reserve", "l"), (1075, 520))
    p.flow(("reserve", "r"), ("prepare", "l"), (1245, 520), (1245, 570))
    p.flow(("prepare", "t"), ("done", "b"), (1480, 420), (1365, 420))
    p.flow(("deposit", "r"), ("done", "l"))
    p.flow(("done", "r"), ("wants", "l"))
    p.flow(("wants", "t"), ("print", "l"), (1465, 140), name="papers", condition="papers = true")
    p.flow(("wants", "r"), ("show", "l"))
    p.flow(("print", "r"), ("all", "t"), (1735, 140))
    p.flow(("show", "r"), ("all", "l"))
    p.flow(("all", "r"), ("gone", "l"))
    p.flow(("broken", "b"), ("repair", "l"), (1480, 760))
    p.flow(("repair", "r"), ("off", "l"))
    p.flow(("low", "r"), ("oil", "l"))
    p.flow(("oil", "r"), ("ordered", "l"))
    p.flow(("ordered", "r"), ("calm", "l"))
    d.edge("reads", ("stock", "t"), ("oil", "b"))
    d.edge("writes", (490, 550), ("order", "t"))
    d.edge("hint", ("why", "l"), ("order", "r"))
    d.edge("asks", (268, 900), ("request", "b"))
    d.edge("receipt", ("gone", "b"), (1828, 900))
    p.model.append(tag("bpmn:association", {"id": "hint", "sourceRef": "why", "targetRef": "order"}))
    counter = ["request", "check", "late", "remind", "told", "known", "papers", "waits", "came", "week", "given", "price", "offer", "ready", "both", "deposit", "done", "wants", "print", "show", "all", "gone"]
    store = ["low", "oil", "ordered", "calm", "reserve", "prepare", "broken", "repair", "off", "stock", "order"]
    p.model.insert(0, tag("bpmn:laneSet", {"id": "lanes"}, *(tag("bpmn:lane", {"id": name, "name": title}, *(tag("bpmn:flowNodeRef", {}, one) for one in those)) for name, title, those in (("counter", "Counter", counter), ("store", "Store", store)))))
    together = tag("bpmn:collaboration", {"id": "together", "name": "Lend a machine, with everything"},
                   tag("bpmn:participant", {"id": "workshop", "name": "Workshop", "processRef": "lending"}), tag("bpmn:participant", {"id": "customer", "name": "Customer"}),
                   tag("bpmn:messageFlow", {"id": "asks", "name": "Request", "sourceRef": "customer", "targetRef": "request"}),
                   tag("bpmn:messageFlow", {"id": "receipt", "name": "Receipt", "sourceRef": "gone", "targetRef": "customer"}))
    second = tag("bpmndi:BPMNDiagram", {"id": "picture_2", "name": "Repair"}, tag("bpmndi:BPMNPlane", {"id": "plane_2", "bpmnElement": "repair"}, *repair.drawing.shapes, *repair.drawing.edges))
    category = tag("bpmn:category", {"id": "categories"}, tag("bpmn:categoryValue", {"id": "money_value", "value": "Money"}))
    return definitions(p, together, category, second, planes="together")


# ------------------------------------------------ decisions
DMN = {
    "xmlns": "https://www.omg.org/spec/DMN/20191111/MODEL/", "xmlns:dmndi": "https://www.omg.org/spec/DMN/20191111/DMNDI/",
    "xmlns:dc": "http://www.omg.org/spec/DMN/20180521/DC/", "xmlns:di": "http://www.omg.org/spec/DMN/20180521/DI/",
}


def said(name, text, **attributes):
    return tag(name, attributes, tag("text", {}, escape(text)))


def rules(name, policy, inputs, outputs, rows, notes=(), aggregation=None):
    """inputs: (title, type, allowed); outputs: (name, type, allowed)."""
    return tag("decisionTable", {"id": f"{name}_table", "hitPolicy": policy, "aggregation": aggregation},
               *(tag("input", {"id": f"{name}_in{at}", "label": title}, said("inputExpression", title, typeRef=type_), said("inputValues", allowed) if allowed else "") for at, (title, type_, allowed) in enumerate(inputs, 1)),
               *(tag("output", {"id": f"{name}_out{at}", "name": title, "typeRef": type_}, said("outputValues", allowed) if allowed else "") for at, (title, type_, allowed) in enumerate(outputs, 1)),
               *(tag("annotation", {"name": title}) for title in notes),
               *(tag("rule", {"id": f"{name}_rule{at}"}, *(said("inputEntry", one) for one in row[:len(inputs)]), *(said("outputEntry", one) for one in row[len(inputs):len(inputs) + len(outputs)]),
                     *(said("annotationEntry", one) for one in row[len(inputs) + len(outputs):])) for at, row in enumerate(rows, 1)))


class Decisions:
    def __init__(self, title):
        self.title, self.drawing, self.model = title, Drawing("dmn"), []

    def add(self, kind, name, title, x, y, width, height, *inner, type_=None, needs=(), **more):
        variable = tag("variable", {"name": title, "typeRef": type_}) if type_ else ""
        kinds = {"informationRequirement": {"input": "requiredInput", "decision": "requiredDecision"}, "knowledgeRequirement": {"rule": "requiredKnowledge"}, "authorityRequirement": {"source": "requiredAuthority"}}
        wants = "".join(tag(need, {"id": f"{other}_to_{name}"}, tag(kinds[need][sort], {"href": f"#{other}"})) for need, sort, other in needs)
        before = [one for one in inner if one.startswith(("<description", "<question"))]
        rest = [one for one in inner if one not in before]
        self.model.append(tag(kind, {"id": name, "name": title}, *before, variable, wants, *rest))
        self.drawing.shape(name, x, y, width, height, **more)

    def line(self, start, end, *between):
        self.drawing.edge(f"{start[0]}_to_{end[0]}", start, end, *between)

    def text(self, *types):
        picture = tag("dmndi:DMNDI", {}, tag("dmndi:DMNDiagram", {"id": "picture"}, *self.drawing.shapes, *self.drawing.edges))
        return pretty('<?xml version="1.0" encoding="UTF-8"?>' + tag("definitions", {**DMN, "id": "definitions", "name": self.title, "namespace": "urn:example:workshop"}, *types, *self.model, picture))


INFORMATION, KNOWLEDGE, AUTHORITY = "informationRequirement", "knowledgeRequirement", "authorityRequirement"


def small_decision():
    d = Decisions("Deposit for a machine")
    d.add("inputData", "value", "Value of the machine", 60, 200, 160, 50, type_="number")
    d.add("inputData", "known", "Known customer", 280, 200, 160, 50, type_="boolean")
    d.add("decision", "deposit", "Deposit", 160, 60, 180, 70, tag("question", {}, "How much does the customer leave here?"),
          rules("deposit", "UNIQUE", [("Value of the machine", "number", None), ("Known customer", "boolean", None)], [("Deposit", "number", None)],
                [("< 100", "-", "0"), ("[100..500]", "true", "20"), ("[100..500]", "false", "50"), ("> 500", "true", "80"), ("> 500", "false", "200")]),
          type_="number", needs=[(INFORMATION, "input", "value"), (INFORMATION, "input", "known")])
    d.line(("value", "t"), ("deposit", "b"))
    d.line(("known", "t"), ("deposit", "b"))
    return d.text()


def large_decision():
    d = Decisions("Price of a loan, with everything")
    types = (tag("itemDefinition", {"name": "season"}, tag("typeRef", {}, "string"), said("allowedValues", '"summer", "winter"')),)
    d.add("inputData", "days", "Days", 60, 430, 140, 50, type_="number")
    d.add("inputData", "season", "Season", 240, 430, 140, 50, type_="season")
    d.add("inputData", "damage", "Damage", 440, 430, 140, 50, type_="string")
    d.add("inputData", "training", "Training", 620, 430, 140, 50, type_="boolean")
    d.add("decision", "basic", "Basic price", 130, 250, 180, 70, tag("description", {}, "For one machine, without extras."),
          rules("basic", "FIRST", [("Days", "number", None), ("Season", "season", '"summer", "winter"')], [("Basic price", "number", None), ("Why", "string", '"short", "long", "cheap season"')],
                [("<= 2", "-", "30", '"short"', "The machine is hardly used."), ("-", '"winter"', "12 * Days", '"cheap season"', ""), ("-", "-", "18 * Days", '"long"', "Everything else.")], notes=("Note",)),
          type_="number", needs=[(INFORMATION, "input", "days"), (INFORMATION, "input", "season")])
    d.add("decision", "extras", "Extras", 510, 250, 180, 70,
          rules("extras", "COLLECT", [("Damage", "string", '"none", "small", "large"'), ("Training", "boolean", None)], [("Extras", "number", None)],
                [('"small"', "-", "15"), ('"large"', "-", "90"), ("-", "true", "25")], aggregation="SUM"),
          type_="number", needs=[(INFORMATION, "input", "damage"), (INFORMATION, "input", "training"), (AUTHORITY, "source", "terms")])
    d.add("knowledgeSource", "terms", "Terms of the workshop", 760, 250, 160, 70)
    d.add("businessKnowledgeModel", "rounding", "Round to whole coins", 620, 70, 170, 70,
          tag("encapsulatedLogic", {}, tag("formalParameter", {"name": "amount", "typeRef": "number"}), said("literalExpression", "floor(amount + 0.5)")))
    d.add("decision", "price", "Price", 320, 70, 180, 70, tag("question", {}, "What does the customer pay?"),
          tag("context", {}, tag("contextEntry", {}, tag("variable", {"name": "Sum"}), said("literalExpression", "Basic price + Extras")),
              tag("contextEntry", {}, tag("variable", {"name": "Least"}), said("literalExpression", "30")),
              tag("contextEntry", {}, said("literalExpression", "if Sum < Least\nthen Least\nelse Round to whole coins(Sum)"))),
          type_="number", needs=[(INFORMATION, "decision", "basic"), (INFORMATION, "decision", "extras"), (KNOWLEDGE, "rule", "rounding")])
    d.add("textAnnotation", "why", None, 70, 75, 170, 60, tag("text", {}, "Taxes are not part of this example."))
    d.model.append(tag("association", {"id": "why_to_price"}, tag("sourceRef", {"href": "#why"}), tag("targetRef", {"href": "#price"})))
    for start, end in ((("days", "t"), ("basic", "b")), (("season", "t"), ("basic", "b")), (("damage", "t"), ("extras", "b")), (("training", "t"), ("extras", "b")), (("terms", "l"), ("extras", "r")),
                       (("basic", "t"), ("price", "b")), (("extras", "t"), ("price", "b")), (("rounding", "l"), ("price", "r")), (("why", "r"), ("price", "l"))):
        d.line(start, end)
    return d.text(*types)


changes, seen = [], []
for name, make in (("lending-small.bpmn", small_process), ("lending-everything.bpmn", large_process), ("deposit-small.dmn", small_decision), ("price-everything.dmn", large_decision)):
    path, text = ROOT / name, make()
    seen.append(path)
    if path.exists() and path.read_text("utf-8") == text:
        continue
    changes.append(name)
    if "--check" not in sys.argv:
        ROOT.mkdir(parents=True, exist_ok=True)
        path.write_text(text, "utf-8", newline="\n")
if changes and "--check" in sys.argv:
    sys.exit(f"not as the script writes them: {', '.join(changes)}")
print(f"{len(seen)} files, {sum(path.stat().st_size for path in seen) // 1024} KB, {len(changes)} written")
