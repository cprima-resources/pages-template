# /// script
# requires-python = ">=3.10"
# dependencies = ["pypdf>=5,<7"]
# ///
"""Asks the sources whether the quotations still stand there word for word.

Run by hand, because it loads the pages of others: uv run tools/quotations.py
--record   also writes what was found to tests/quotations.json; the tests compare the data with that file, without a network
"""
import html
import io
import json
import pathlib
import re
import sys
import urllib.request

import pypdf

ROOT = pathlib.Path(__file__).resolve().parent.parent
RECORD = ROOT / "tests/quotations.json"
# The address names the publication; its text is in this file.
FILES = {"https://doi.org/10.6028/NIST.SP.800-204C": "https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-204C.pdf"}


def quotations():
    data = json.loads((ROOT / "public/fixtures/data/ci-cd.json").read_text("utf-8"))
    for term in data["terms"]:
        for one in (term, term.get("second")):
            if one and "source" in one:
                yield one["source"]["href"], one["text"]
    for comparison in data["comparisons"]:
        for side in comparison["sides"]:
            if "source" in side:
                yield side["source"]["href"], side["text"]


def words(address):
    request = urllib.request.Request(FILES.get(address, address), headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(request, timeout=60) as answer:
        content = answer.read()
    if content.startswith(b"%PDF"):
        text = " ".join(page.extract_text() for page in pypdf.PdfReader(io.BytesIO(content)).pages)
    else:
        text = re.sub(r"(?s)<(script|style)\b.*?</\1>", "", content.decode("utf-8"))
        text = html.unescape(re.sub(r"</?(a|b|i|em|strong|span|code)\b[^>]*>", "", text))
        text = re.sub(r"<[^>]+>", " ", text)
    return re.sub(r"\s+", " ", text)


def main():
    pages, found, missing = {}, [], 0
    for address, text in quotations():
        if address not in pages:
            pages[address] = words(address)
        for piece in filter(None, (part.strip() for part in text.split("[...]"))):
            there = piece in pages[address]
            missing += not there
            print("still there " if there else "NOT THERE   ", address, "|", piece[:70])
            if there:
                found.append({"address": address, "text": piece})
    if missing:
        sys.exit(f"{missing} quotations do not stand in their source any more")
    if "--record" in sys.argv:
        RECORD.write_text(json.dumps(found, indent=2, ensure_ascii=False) + "\n", "utf-8", newline="\n")
        print("written:", RECORD.name)


main()
