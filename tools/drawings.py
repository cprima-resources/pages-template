"""Draws the pictures of the gallery, public/images/drawing-01.svg and so on. Fixed seeds: same script, same bytes.

    uv run --no-project python tools/drawings.py [--check]
"""

import math
import random
import sys
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "public" / "images"
W, H = 800, 600
BASE03, BASE02, BASE2, BASE3 = "#002b36", "#073642", "#eee8d5", "#fdf6e3"
TONES = ["#b58900", "#cb4b16", "#dc322f", "#d33682", "#6c71c4", "#268bd2", "#2aa198", "#859900"]


def circles(r):
    placed, out = [], []
    for _ in range(900):
        x, y = r.uniform(0, W), r.uniform(0, H)
        size = min([110] + [math.hypot(x - a, y - b) - c - 5 for a, b, c in placed])
        if size > 9:
            placed.append((x, y, size))
            out.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{size:.0f}" fill="{r.choice(TONES)}"/>')
    return out


def waves(r):
    out = []
    for i in range(14):
        y, a, b, c = 40 + i * 42, r.uniform(10, 34), r.uniform(.006, .016), r.uniform(0, 6)
        points = " ".join(f"{x},{y + a * math.sin(x * b + c):.0f}" for x in range(0, W + 1, 20))
        out.append(f'<polyline points="{points}" fill="none" stroke="{TONES[i % 8]}" stroke-width="{r.choice([6, 10, 16])}"/>')
    return out


def tiles(r):
    out, s = [], 100
    for y in range(0, H, s):
        for x in range(0, W, s):
            turn = r.choice([0, 90, 180, 270])
            out.append(f'<path transform="rotate({turn} {x + 50} {y + 50})" d="M{x} {y}h{s}a{s} {s} 0 0 1 -{s} {s}z" fill="{r.choice(TONES)}"/>')
    return out


def strips(r):
    out, x = [], 0
    while x < W:
        w, h = r.randint(14, 70), r.randint(120, 560)
        out.append(f'<rect x="{x}" y="{H - h}" width="{w}" height="{h}" fill="{r.choice(TONES)}"/>')
        x += w + 8
    return out


def rings(r):
    x, y = r.uniform(250, 550), r.uniform(200, 400)
    return [f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{30 + i * 34}" fill="none" stroke="{r.choice(TONES)}" stroke-width="18" '
            f'stroke-dasharray="{r.randint(60, 400)} {r.randint(10, 90)}"/>' for i in range(16)]


def rays(r):
    out, n = [], 36
    for i in range(n):
        a, b = 2 * math.pi * i / n, 2 * math.pi * (i + .62) / n
        size = r.uniform(180, 520)
        out.append(f'<path d="M400 300L{400 + size * math.cos(a):.0f} {300 + size * math.sin(a):.0f}L{400 + size * math.cos(b):.0f} {300 + size * math.sin(b):.0f}z" fill="{r.choice(TONES)}"/>')
    return out


DRAWINGS = [("Circles", circles), ("Waves", waves), ("Quarter circles", tiles), ("Strips", strips), ("Rings", rings), ("Rays", rays)] * 2
different = []
for number, (title, draw) in enumerate(DRAWINGS, 1):
    dark = number > 6
    text = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}"><rect width="{W}" height="{H}" '
            f'fill="{BASE03 if dark else BASE3}"/>{"".join(draw(random.Random(number)))}</svg>\n').encode()
    file = OUT / f"drawing-{number:02}.svg"
    if "--check" in sys.argv:
        if not file.exists() or file.read_bytes() != text:
            different.append(file.name)
    else:
        file.write_bytes(text)
print("differ: " + ", ".join(different) if different else f"{len(DRAWINGS)} drawings")
sys.exit(bool(different))
