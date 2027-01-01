"""Writes public/attributes.json, the source of the attribute tables, from the component library's own description.

Run: uv run --no-project python -I tools/attributes.py CUSTOM_ELEMENTS_JSON
CUSTOM_ELEMENTS_JSON is the file dist-cdn/custom-elements.json in the library's package, in the version web-assets serves.
"""

import json
import pathlib
import re
import sys

# Set by the library itself, or the same on every element.
LEFT_OUT = {"dir", "lang", "did-ssr", "role", "tabindex", "title", "custom-error", "form", "name", "view"}


def plain(text):
    text = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", text or "")
    return re.sub(r"\s+", " ", text.replace("`", "").replace("**", "")).strip()


def first_sentence(text):
    return re.split(r"(?<!e\.g\.)(?<!i\.e\.)(?<=[.!?])\s+", plain(text))[0]


def values(attribute):
    text = plain((attribute.get("type") or {}).get("text", ""))
    choices = re.findall(r"'([^']*)'", text)
    if choices:
        return " | ".join(choices)
    kinds = [kind for kind in ("boolean", "number", "string") if re.search(rf"\b{kind}\b", text)]
    return {"boolean": "on / off", "number": "number", "string": "text"}[kinds[0]] if kinds else "text"


source = json.loads(pathlib.Path(sys.argv[1]).read_text("utf-8"))
elements = {}
for module in source["modules"]:
    for declaration in module.get("declarations", []):
        if not declaration.get("tagName"):
            continue
        elements[declaration["tagName"]] = [
            {
                "name": attribute["name"],
                "values": values(attribute),
                "standard": re.sub(r"^[A-Z_]{4,}$|^null$", "", plain(attribute.get("default")).strip("'\"")),
                "text": first_sentence(attribute.get("description")),
            }
            for attribute in declaration.get("attributes", [])
            if attribute.get("name") and attribute["name"] not in LEFT_OUT
            and not (attribute["name"].startswith("with-") and "SSR" in (attribute.get("description") or ""))
        ]

target = pathlib.Path(__file__).resolve().parent.parent / "public/attributes.json"
target.write_text(json.dumps({
    "source": "Descriptions from the component library, MIT licence: "
              "https://assets.cprima.net/webawesome/3.16.0/LICENSE.md",
    "elements": dict(sorted(elements.items())),
}, indent=1, ensure_ascii=False) + "\n", "utf-8", newline="\n")
print(len(elements), "elements,", sum(map(len, elements.values())), "attributes")
