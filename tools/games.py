"""Writes the sample puzzles: a crossword, a sudoku and a word search, from fixed seeds and an invented list of words.

    uv run --no-project python tools/games.py [--check]     --check changes nothing and fails when a file would differ

The elements refuse a wrong puzzle by themselves; tests/games.mjs of web-assets and tests/check.py test the files again.
"""

import itertools
import json
import pathlib
import random
import sys

FOLDER = pathlib.Path(__file__).resolve().parent.parent / "public" / "fixtures" / "games"
NOTE = "made for this example"
CLUES = {
    "HAMMER": "It drives nails", "NAIL": "Small, pointed, and hit on the head", "SAW": "It has teeth and does not bite", "WOOD": "What a chair is made of",
    "GLUE": "It holds two things together", "CHAIR": "Four legs, and nobody walks on them", "TABLE": "People sit around it", "LAMP": "It makes a dark room light",
    "DOOR": "Open or closed", "KEY": "Small thing that opens large ones", "BRUSH": "It carries paint", "PAPER": "It is patient", "INK": "It makes paper speak",
    "MAP": "The world, folded", "ROPE": "Long, and only useful when it is tied", "LADDER": "The way up, one step at a time", "WINDOW": "A wall that can be looked through",
    "STOOL": "A chair without a back", "SHELF": "Books stand on it", "OAK": "A hard wood", "LEVEL": "A tool with a bubble", "RULER": "It measures",
}


def crossword(seed, wanted, size):
    """Tries many orders of the words and keeps the grid with the most of them."""
    draw = random.Random(seed)
    best = []
    for _ in range(400):
        words = sorted(CLUES, key=lambda word: (-len(word) + draw.random() * 4))
        cells, placed = {}, []

        def fits(word, row, col, down):
            crossings = 0
            step = (1, 0) if down else (0, 1)
            before, after = (row - step[0], col - step[1]), (row + step[0] * len(word), col + step[1] * len(word))
            if before in cells or after in cells or row < 0 or col < 0 or after[0] - step[0] >= size or after[1] - step[1] >= size:
                return 0
            for at, letter in enumerate(word):
                here = (row + step[0] * at, col + step[1] * at)
                if here in cells:
                    if cells[here] != letter:
                        return 0
                    crossings += 1
                elif any(side in cells for side in ((here[0] + step[1], here[1] + step[0]), (here[0] - step[1], here[1] - step[0]))):
                    return 0
            return crossings if crossings < len(word) else 0

        def put(word, row, col, down):
            for at, letter in enumerate(word):
                cells[(row + at, col) if down else (row, col + at)] = letter
            placed.append({"answer": word, "clue": CLUES[word], "row": row, "col": col, "direction": "down" if down else "across"})

        put(words[0], size // 2, 0, False)
        for word in words[1:]:
            if len(placed) == wanted:
                break
            options = [(fits(word, row, col, down), row, col, down) for row in range(size) for col in range(size) for down in (False, True)]
            options = [option for option in options if option[0]]
            if options:
                most = max(option[0] for option in options)
                put(word, *draw.choice([option for option in options if option[0] == most])[1:])
        if len(placed) > len(best):
            best = placed
        if len(best) == wanted:
            break
    top, left = min(word["row"] for word in best), min(word["col"] for word in best)
    return [{**word, "row": word["row"] - top, "col": word["col"] - left} for word in sorted(best, key=lambda word: (word["row"], word["col"]))]


def solutions(cells, most=2):
    """How many solutions, counted up to "most"."""
    best, free = None, None
    for at, value in enumerate(cells):
        if value:
            continue
        row, col = divmod(at, 9)
        used = {cells[row * 9 + other] for other in range(9)} | {cells[other * 9 + col] for other in range(9)}
        used |= {cells[(row // 3 * 3 + a) * 9 + col // 3 * 3 + b] for a in range(3) for b in range(3)}
        open_ = [value for value in range(1, 10) if value not in used]
        if best is None or len(open_) < len(free):
            best, free = at, open_
        if not open_:
            return 0
    if best is None:
        return 1
    found = 0
    for value in free:
        cells[best] = value
        found += solutions(cells, most - found)
        cells[best] = 0
        if found >= most:
            break
    return found


def sudoku(seed, empty):
    draw = random.Random(seed)
    rows = [block * 3 + row for block in draw.sample(range(3), 3) for row in draw.sample(range(3), 3)]
    cols = [block * 3 + col for block in draw.sample(range(3), 3) for col in draw.sample(range(3), 3)]
    signs = draw.sample(range(1, 10), 9)
    cells = [signs[(row * 3 + row // 3 + col) % 9] for row, col in itertools.product(rows, cols)]
    for at in draw.sample(range(81), 81):
        if cells.count(0) == empty:
            break
        kept, cells[at] = cells[at], 0
        if solutions(cells[:]) != 1:
            cells[at] = kept
    return "".join(str(value) if value else "." for value in cells)


def word_search(seed, words, size):
    draw = random.Random(seed)
    ways = [(0, 1), (1, 0), (1, 1), (-1, 1), (0, -1)]
    while True:
        cells = {}
        for word in sorted(words, key=len, reverse=True):
            options = []
            for row, col, (down, right) in itertools.product(range(size), range(size), ways):
                place = [(row + down * at, col + right * at) for at in range(len(word))]
                if all(0 <= r < size and 0 <= c < size and cells.get((r, c), letter) == letter for (r, c), letter in zip(place, word)):
                    options.append(place)
            if not options:
                break
            cells |= dict(zip(draw.choice(options), word))
        else:
            grid = ["".join(cells.get((row, col)) or draw.choice("ABCDEFGHIKLMNOPRSTUW") for col in range(size)) for row in range(size)]
            if all(count(grid, word) == 1 for word in words):
                return grid


def count(grid, word):
    size = len(grid)
    found = set()
    for row, col, down, right in itertools.product(range(size), range(size), (-1, 0, 1), (-1, 0, 1)):
        place = [(row + down * at, col + right * at) for at in range(len(word))]
        if (down or right) and all(0 <= r < size and 0 <= c < size and grid[r][c] == letter for (r, c), letter in zip(place, word)):
            found.add(frozenset(place))
    return len(found)


LOOK_FOR = ["HAMMER", "LADDER", "WINDOW", "TABLE", "BRUSH", "ROPE", "NAIL", "LAMP"]
files = {
    "crossword.json": {"title": "In the workshop", "summary": "All answers are things from a workshop or a house.", "source": NOTE, "words": crossword("workshop", 9, 11)},
    "sudoku.json": {"title": "Sudoku", "summary": "Each row, each column and each block holds the numbers 1 to 9 once.", "source": NOTE, "puzzle": sudoku("first", 45)},
    "word-search.json": {"title": "Eight things", "summary": "The words run across, down, slanting or backwards.", "source": NOTE, "letters": word_search("eight", LOOK_FOR, 10), "words": sorted(LOOK_FOR)},
}
wrong = []
for name, data in files.items():
    new, path = json.dumps(data, indent=1) + "\n", FOLDER / name
    if "--check" in sys.argv:
        if not path.exists() or path.read_text("utf-8") != new:
            wrong.append(name)
    else:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(new, "utf-8", newline="\n")
if wrong:
    sys.exit(f"not as the script writes them: {', '.join(wrong)}")
print(f"crossword with {len(files['crossword.json']['words'])} words, sudoku with {files['sudoku.json']['puzzle'].count('.')} empty cells, word search with {len(LOOK_FOR)} words")
