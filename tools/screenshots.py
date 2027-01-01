# /// script
# requires-python = "==3.13.*"
# dependencies = ["pillow==11.3.0"]
# ///
"""Draws the made-up screenshots and puts their metadata into them. Fixed seeds: same script, same bytes.

    uv run --python 3.13 tools/screenshots.py [--check]     --check changes nothing and fails when a file would differ

No picture shows a real program. Where content would be there is generative art. The metadata follows the PROPOSAL
public/fixtures/screenshots/artifact-metadata-0.1.1-draft.schema.json.
"""

import hashlib
import json
import math
import random
import struct
import sys
import uuid
import zlib
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

OUT = Path(__file__).resolve().parent.parent / "public" / "fixtures" / "screenshots"
SITE = "https://cprima-resources.github.io/pages-template/fixtures/screenshots"
CREATED = "2027-01-01T12:00:00Z"
PRODUCER = {"name": "pages-template screenshot generator", "version": "0.1.0-alpha.1"}
FORMAT = "0.1.1-draft"

ORANGE, WHITE = "#cb4b16", "#ffffff"
ART = ["#b58900", "#cb4b16", "#d33682", "#6c71c4", "#268bd2", "#2aa198", "#859900"]
THEMES = {
    "solarized-light": {"ground": "#fdf6e3", "surface": "#eee8d5", "border": "#93a1a1", "text": "#073642", "quiet": "#50656c",
                        "accent": "#19608f", "danger": "#b3211f", "success": "#5a6800", "on": "#fdf6e3"},
    "solarized-dark": {"ground": "#002b36", "surface": "#073642", "border": "#586e75", "text": "#eee8d5", "quiet": "#93a1a1",
                       "accent": "#4fa8e8", "danger": "#f0846a", "success": "#9db414", "on": "#002b36"},
}


class Screen:
    """A made-up window. Sizes are in pixels of the finished picture."""

    def __init__(self, width, height, theme, title, version, seed, bar=44):
        self.image = Image.new("RGB", (width, height), THEMES[theme]["ground"])
        self.pen = ImageDraw.Draw(self.image)
        self.c = THEMES[theme]
        self.rng = random.Random(seed)
        self.width, self.height, self.bar = width, height, bar
        if bar:
            self.box(0, 0, width, bar, ORANGE)
            self.text(16, 11, title, WHITE, 18)
            self.text(width - 16, 13, version, WHITE, 15, "right")

    def box(self, x, y, w, h, fill=None, line=None, radius=0, width=1):
        if fill and fill.startswith("$"):
            fill = self.c[fill[1:]]
        if line and line.startswith("$"):
            line = self.c[line[1:]]
        self.pen.rounded_rectangle([x, y, x + w - 1, y + h - 1], radius, fill, line, width)

    def text(self, x, y, text, colour="$text", size=15, side="left"):
        if colour.startswith("$"):
            colour = self.c[colour[1:]]
        font = ImageFont.load_default(size)
        x -= {"left": 0, "right": 1, "middle": .5}[side] * self.pen.textlength(text, font)
        self.pen.text((round(x), y), text, colour, font)

    def words(self, x, y, w, colour="$border", height=8):
        """Stands for a line of text."""
        end = x + w
        while x < end - 8:
            size = min(self.rng.randint(18, 62), end - x)
            self.box(x, y, size, height, colour, radius=3)
            x += size + 8

    def button(self, x, y, w, text, main=False):
        self.box(x, y, w, 34, "$accent" if main else None, None if main else "$border", 6)
        self.text(x + w / 2, y + 8, text, "$on" if main else "$text", 15, "middle")

    def art(self, x, y, w, h, kind=None):
        """Generative art, drawn at double size and halved, for smooth edges."""
        rng, back = self.rng, self.c["surface"]
        picture = Image.new("RGB", (w * 2, h * 2), back)
        pen = ImageDraw.Draw(picture)
        kind = kind or rng.choice(["flow", "tiles", "circles"])
        if kind == "flow":
            a, b, c = (rng.uniform(.003, .008) for _ in range(3))
            for _ in range(w * h // 900):
                px, py = rng.uniform(0, 2 * w), rng.uniform(0, 2 * h)
                line = [(px, py)]
                for _ in range(rng.randint(12, 50)):
                    turn = 2.2 * (math.sin(px * a) + math.cos(py * b) + math.sin((px + py) * c))
                    px, py = px + 8 * math.cos(turn), py + 8 * math.sin(turn)
                    line.append((px, py))
                pen.line(line, rng.choice(ART), rng.choice([3, 4, 6]), "curve")
        elif kind == "tiles":
            size = 40
            for ty in range(0, 2 * h, size):
                for tx in range(0, 2 * w, size):
                    tile = Image.new("RGB", (size, size), back)
                    corners = [(0, 0), (size, size)] if rng.random() < .5 else [(size, 0), (0, size)]
                    colour = rng.choice(ART)
                    for cx, cy in corners:
                        r = size // 2 + 4
                        ImageDraw.Draw(tile).ellipse([cx - r, cy - r, cx + r, cy + r], outline=colour, width=8)
                    picture.paste(tile, (tx, ty))
        else:
            placed = []
            for _ in range(1500):
                px, py = rng.uniform(0, 2 * w), rng.uniform(0, 2 * h)
                r = min([h / 3] + [math.hypot(px - ox, py - oy) - other - 4 for ox, oy, other in placed])
                if r > 5:
                    placed.append((px, py, r))
                    pen.ellipse([px - r, py - r, px + r, py + r], rng.choice(ART))
        self.image.paste(picture.resize((w, h), Image.Resampling.LANCZOS), (x, y))


def table(s, step):
    """1.0.0: a plain list. 1.1.0: with a search field and states. 2.0.0: with a sidebar and a preview."""
    left = 0
    if step >= 2:
        left = 200
        s.box(0, s.bar, left, s.height - s.bar, "$surface")
        for i, name in enumerate(["All", "Open", "Done", "Archive"]):
            if i == 1:
                s.box(10, 64 + i * 36, 180, 30, "$accent", radius=5)
            s.text(22, 70 + i * 36, name, "$on" if i == 1 else "$text")
    top = 64
    right = s.width - (280 if step >= 2 else 24)
    if step >= 1:
        s.box(left + 24, top, 260, 34, "$ground", "$border", 6)
        s.text(left + 36, top + 8, "Search", "$quiet")
        s.button(right - 110, top, 110, "New item", True)
        top += 54
    s.box(left + 24, top, right - left - 24, 32, "$surface")
    columns = ["Item", "Place", "State"] if step >= 1 else ["Item", "Place"]
    span = (right - left - 40) / len(columns)
    for i, name in enumerate(columns):
        s.text(left + 36 + i * span, top + 7, name)
    row = top + 32
    number = 0
    while row + 40 < s.height - 12:
        for i in range(2):
            s.words(round(left + 36 + i * span), row + 16, round(span * .7))
        if step >= 1:
            done = number % 3 == 1
            s.text(left + 36 + 2 * span, row + 11, "done" if done else "open", "$success" if done else "$accent")
        s.box(left + 24, row + 40, right - left - 24, 1, "$border")
        row += 41
        number += 1
    if step >= 2:
        s.art(right + 20, 64, 240, 180, "flow")
        for i in range(6):
            s.words(right + 20, 268 + i * 24, 220)


def dashboard(s, step):
    """1.0.0: three figures. 1.1.0: with a chart. 2.0.0: darker, with a second chart and a list."""
    w = (s.width - 24 * 4) // 3
    for i, (name, value) in enumerate([("Open", "12"), ("Done", "48"), ("Late", "3")]):
        x = 24 + i * (w + 24)
        s.box(x, 68, w, 110, "$surface", "$border", 8)
        s.text(x + 18, 82, name, "$quiet")
        s.text(x + 18, 108, value, "$danger" if name == "Late" else "$text", 42)
    if step == 0:
        s.art(24, 202, s.width - 48, s.height - 226, "tiles")
        return
    wide = s.width - 48 if step == 1 else (s.width - 72) * 2 // 3
    s.box(24, 202, wide, s.height - 226, None, "$border", 8)
    s.text(42, 216, "Items per week")
    count, base = 12, s.height - 46
    for i in range(count):
        high = round((s.height - 320) * (.35 + .6 * s.rng.random()))
        x = 42 + i * (wide - 36) // count
        s.box(x, base - high, (wide - 36) // count - 10, high, "$accent")
    if step == 2:
        x = 48 + wide
        s.art(x, 202, s.width - x - 24, 170, "circles")
        for i in range((s.height - 410) // 30):
            s.words(x, 394 + i * 30, s.width - x - 40)


def form(s, step):
    for i, name in enumerate(["Name", "Place", "Note"]):
        y = 72 + i * 84
        s.text(40, y, name)
        s.box(40, y + 24, 420, 40, "$ground", "$border", 6)
        if i < 2:
            s.words(54, y + 40, 180 + i * 60, "$quiet")
    s.text(40, 330, "Keep a copy")
    s.box(160, 328, 44, 24, "$accent", radius=12)
    s.pen.ellipse([183, 331, 200, 348], s.c["ground"])
    s.button(40, 386, 110, "Save", True)
    s.button(166, 386, 110, "Cancel")
    s.art(500, 72, s.width - 540, s.height - 112, "circles")


def dialog(s, step):
    s.art(0, s.bar, s.width, s.height - s.bar, "tiles")
    x, y, w, h = s.width // 2 - 220, 150, 440, 220
    s.box(x - 4, y - 4, w + 8, h + 8, "$text", radius=12)
    s.box(x, y, w, h, "$ground", radius=10)
    s.text(x + 28, y + 26, "Remove this item?", size=22)
    s.words(x + 28, y + 76, 370)
    s.words(x + 28, y + 98, 250)
    s.button(x + 170, y + 156, 110, "Keep")
    s.button(x + 296, y + 156, 116, "Remove", True)


def editor(s, step):
    s.box(0, s.bar, 210, s.height - s.bar, "$surface")
    for i in range(9):
        s.words(20 + 16 * (i % 3 > 0), 68 + i * 30, 120)
    for i in range(18):
        y = 68 + i * 24
        if y > s.height - 130:
            break
        s.text(244, y - 5, str(i + 1), "$quiet", 13, "right")
        x = 262 + 24 * (i % 5 in (1, 2, 3)) + 24 * (i % 5 == 2)
        for _ in range(s.rng.randint(2, 6)):
            size = s.rng.randint(24, 90)
            s.box(x, y, size, 8, s.rng.choice(["$accent", "$success", "$quiet", "$text"]), radius=3)
            x += size + 10
    s.box(210, s.height - 110, s.width - 210, 110, None, "$border")
    s.text(228, s.height - 98, "Messages")
    s.text(228, s.height - 70, "2 files read", "$success")
    s.text(228, s.height - 46, "1 note", "$accent")


def error(s, step):
    s.art(s.width // 2 - 110, 90, 220, 150, "flow")
    s.text(s.width / 2, 268, "The list could not be loaded", size=26, side="middle")
    s.text(s.width / 2, 312, "Check the connection, then try again.", "$quiet", 17, "middle")
    s.button(s.width // 2 - 65, 356, 130, "Try again", True)


def phone(s, step):
    for i in range(7):
        y = 60 + i * 92
        s.art(16, y, 72, 72)
        s.words(104, y + 16, s.width - 130, "$quiet", 10)
        s.words(104, y + 42, s.width - 190)
        s.box(16, y + 81, s.width - 32, 1, "$border")
    s.box(0, s.height - 64, s.width, 64, "$surface")
    for i, name in enumerate(["List", "Find", "More"]):
        s.text(s.width * (i + .5) / 3, s.height - 42, name, "$accent" if i == 0 else "$text", 16, "middle")


def slide(s, step):
    s.box(0, 0, s.width, 14, ORANGE)
    s.text(60, 70, "Three things to remember", size=44)
    for i in range(3):
        s.pen.ellipse([62, 184 + i * 74, 78, 200 + i * 74], ORANGE)
        s.words(100, 186 + i * 74, 340, "$quiet", 14)
    s.art(520, 160, s.width - 580, 270, "circles")
    s.box(0, s.height - 34, s.width, 34, "$surface")
    s.text(s.width - 20, s.height - 27, "3 / 12", "$text", 15, "right")


# file, subject, version, drawing, step, size, theme, layout
SCREENS = [
    ("table-1.0.0", "Example table", "1.0.0", table, 0, (960, 600), "solarized-light", "explorer"),
    ("table-1.1.0", "Example table", "1.1.0", table, 1, (960, 600), "solarized-light", "explorer"),
    ("table-2.0.0", "Example table", "2.0.0", table, 2, (960, 600), "solarized-light", "explorer"),
    ("dashboard-1.0.0", "Example dashboard", "1.0.0", dashboard, 0, (960, 600), "solarized-light", "dashboard"),
    ("dashboard-1.1.0", "Example dashboard", "1.1.0", dashboard, 1, (960, 600), "solarized-light", "dashboard"),
    ("dashboard-2.0.0", "Example dashboard", "2.0.0", dashboard, 2, (960, 600), "solarized-dark", "dashboard"),
    ("form-1.0.0", "Example form", "1.0.0", form, 0, (960, 500), "solarized-light", "webpage"),
    ("dialog-1.0.0", "Example dialog", "1.0.0", dialog, 0, (960, 540), "solarized-dark", "explorer"),
    ("editor-1.2.0", "Example editor", "1.2.0", editor, 0, (960, 600), "solarized-dark", "playground"),
    ("error-1.0.1", "Example error message", "1.0.1", error, 0, (960, 500), "solarized-light", "webpage"),
    ("phone-1.0.0", "Example phone list", "1.0.0", phone, 0, (390, 780), "solarized-light", "webpage"),
    ("slide-1.0.0", "Example slide", "1.0.0", slide, 0, (960, 540), "solarized-dark", "slide"),
]


def box(x, y, width, height):
    return {"x": x, "y": y, "width": width, "height": height}


# Marks are data: the pixels stay unmarked.
MARKS = {
    "table-1.1.0": [{"kind": "highlight", "box": box(622, 118, 122, 458), "label": "New: state", "role": "accent"},
                    {"kind": "rectangle", "box": box(820, 58, 122, 46), "label": "New: button", "labelAt": "left", "role": "brand"}],
    "form-1.0.0": [{"kind": "dim", "strength": 0.6, "holes": [{"shape": "ellipse", "box": box(146, 314, 72, 52)}, {"box": box(32, 378, 126, 50)}]},
                   {"kind": "highlight", "box": box(40, 96, 420, 40), "label": "Needed", "role": "warning"}],
    "dialog-1.0.0": [{"kind": "dim", "holes": [{"box": box(256, 146, 448, 228)}]},
                     {"kind": "rectangle", "box": box(550, 300, 128, 46), "label": "Cannot be undone", "role": "danger"}],
}


def chunk(kind, data):
    return struct.pack(">I", len(data)) + kind + data + struct.pack(">I", zlib.crc32(kind + data))


def encode(image, metadata):
    """Every row as the difference to the one above it. Written here, so that the bytes do not depend on a library."""
    pixels, stride = image.tobytes(), image.width * 3
    before, rows = bytes(stride), []
    for at in range(0, len(pixels), stride):
        row = pixels[at:at + stride]
        rows.append(b"\2" + bytes((a - b) & 255 for a, b in zip(row, before)))
        before = row
    text = json.dumps(metadata, ensure_ascii=False, separators=(",", ":")).encode("utf-8")
    return (b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", image.width, image.height, 8, 2, 0, 0, 0))
            + chunk(b"iTXt", b"artifact-metadata\0\0\0\0\0" + text)
            + chunk(b"IDAT", zlib.compress(b"".join(rows), 9)) + chunk(b"IEND", b""))


files, listed, last = {}, [], {}
for number, (name, subject, version, draw, step, size, theme, layout) in enumerate(SCREENS):
    screen = Screen(*size, theme, subject, version, 1000 + number, 0 if draw is slide else 44)
    draw(screen, step)
    pixels = hashlib.sha256(screen.image.tobytes()).hexdigest()
    key = str(uuid.uuid5(uuid.NAMESPACE_URL, f"{SITE}/{name}.png"))
    details = {"subject": {"name": subject, "version": version}, "layout": layout, "theme": theme, "language": "en",
               "viewport": {"width": size[0], "height": size[1]}, "scale": 1, "masking": "off"}
    if name in MARKS:
        details["annotations"] = MARKS[name]
    if subject in last:
        details["replaces"] = last[subject]
    last[subject] = {"id": key, "version": version, "pixelsSha256": pixels}
    data = encode(screen.image, {
        "schema": "artifact-metadata", "schemaVersion": FORMAT, "kind": "screenshot", "id": key, "title": f"{subject} {version}",
        "createdAt": CREATED, "producer": PRODUCER, "image": {"width": size[0], "height": size[1], "pixelsSha256": pixels}, "details": details})
    files[f"{name}.png"] = data
    listed.append({"file": f"{name}.png", "address": f"{SITE}/{name}.png", "id": key, "title": f"{subject} {version}", "subject": subject,
                   "subjectVersion": version, "formatVersion": FORMAT, "layout": layout, "theme": theme, "language": "en", "width": size[0],
                   "height": size[1], "bytes": len(data), "sha256": hashlib.sha256(data).hexdigest(), "pixelsSha256": pixels,
                   "replaces": details.get("replaces", {}).get("id"),
                   "annotations": [mark["kind"] for mark in MARKS.get(name, [])]})
files["index.json"] = (json.dumps({
    "description": "Made-up screenshots with metadata inside. formatVersion is the version of the metadata format, subjectVersion the version of the pictured thing.",
    "format": {"version": FORMAT, "status": "proposal, not approved", "schema": f"{SITE}/artifact-metadata-{FORMAT}.schema.json"},
    "pictures": listed}, indent=1) + "\n").encode()

different = [name for name, data in files.items() if not (OUT / name).exists() or (OUT / name).read_bytes() != data]
if "--check" in sys.argv:
    print(f"differ: {', '.join(different)}" if different else f"{len(files)} files are the same, byte for byte")
    sys.exit(bool(different))
OUT.mkdir(parents=True, exist_ok=True)
for name, data in files.items():
    (OUT / name).write_bytes(data)
print(len(listed), "pictures,", sum(map(len, files.values())) // 1024, "KiB")
