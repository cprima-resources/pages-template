"""Writes the sample articles: Latin filler from fixed seeds, and invented figures. Nothing in them means anything.

    uv run --no-project python tools/articles.py [--check]     --check changes nothing and fails when a file would differ

The same seed gives the same words, and no passage of six words appears twice; the script checks that.
To put a real article in the place of a sample, write its file by hand and take its line out of ARTICLES below.
"""

import json
import pathlib
import sys

FOLDER = pathlib.Path(__file__).resolve().parent.parent / "public" / "fixtures" / "articles"
AUTHOR = "Lorem Ipsum"
NOTE = "invented figures, made for this example"
WORDS = """ab ad aestas ager alius altus amicus annus antiquus aqua arbor ars atque aurora autem avis bene bonus brevis caelum
campus carmen carta causa celer certus circa civis clarus collis color copia cum cura dies dignus diu domus donec dulcis dum
ergo et etiam fabula facilis fama fenestra ferrum flumen folium fons forma fortis frater frons fructus gaudium genus gradus
gratus gravis herba hiems hodie homo hora hortus iam ignis imago inter ita iter iuxta labor lacus laetus lapis largus latus
lente levis liber lignum limen linea lingua litus locus longus lorem ludus lumen luna lux magister magnus manus mare mater
memoria mensa mensis modus mons mox multus mundus murus nam navis nemus nihil nomen nox novus nubes numerus nunc ordo opus
orbis ovum panis parvus pater pax pes placidus planus plenus pons porta post primus probus prope pulcher quercus quies quod
radius ramus rarus rivus rosa rota ruber saepe sanus saxum scala semper senex serus sicut signum silva simplex sol sonus
spatium stella suavis sub summus tabula tamen tectum tempus tenuis terra tranquillus tutus umbra unda urbs usque vacuus
valde vallis velum ventus ver verbum verus vesper vetus via vicus vinum viridis vita vix vox""".split()


def chances(seed):
    """Endless numbers from 0 to 32767, the same for the same seed."""
    state = 7
    for letter in seed:
        state = (state * 131 + ord(letter)) % 2147483647
    while True:
        state = (state * 1103515245 + 12345) % 2147483648
        yield state // 65536


def words(seed, count):
    """One sentence after the other, "count" words in all."""
    draw = chances(seed)
    made, left, start, before = [], 7 + next(draw) % 11, True, ""
    for _ in range(count):
        word = WORDS[next(draw) % len(WORDS)]
        while word == before:
            word = WORDS[next(draw) % len(WORDS)]
        before = word
        left -= 1
        shown = word.capitalize() if start else word
        start = left <= 0
        if start:
            shown, left = shown + ".", 7 + next(draw) % 11
        elif left > 3 and next(draw) % 10 == 0:
            shown += ","
        made.append(shown)
    return made


def sentence(seed, count):
    return " ".join(words(seed, count)).rstrip(".,") + "."


def line(seed, count):
    """A headline: no full stop and no comma."""
    return " ".join(word.strip(".,").lower() for word in words(seed, count)).capitalize()


def text(seed, *lengths):
    return [sentence(f"{seed}-{at}", length) for at, length in enumerate(lengths)]


def article(name, kicker, headline, deck=0, author=True, picture=None, body=()):
    made = {"id": name, "lang": "la", "kicker": line(f"{name}-kicker", kicker), "headline": line(f"{name}-headline", headline)}
    if deck:
        made["deck"] = sentence(f"{name}-deck", deck)
    if author:
        made["author"] = AUTHOR
    if picture:
        art, ratio, alt = picture
        made["picture"] = {"art": art, "seed": name, "ratio": ratio, "alt": alt, "caption": sentence(f"{name}-caption", 9)}
    made["body"] = list(body)
    return made


def items(name, count, low, high, title=3, by=False):
    draw = chances(f"{name}-sizes")
    return {"items": [{"title": line(f"{name}-{at}-title", title), "text": sentence(f"{name}-{at}", low + next(draw) % (high - low + 1)),
                       **({"by": AUTHOR} if by else {})} for at in range(count)]}


def chart(element, name):
    return {"chart": {"element": element, "src": f"{name}.json"}}


ARTICLES = [
    article("lead", 2, 7, 16, picture=("engraving", "16/9", "Drawing: a sun over ruled hills"),
            body=[*text("lead", 62, 55, 48, 66), {"quote": sentence("lead-quote", 11)}, *text("lead-b", 58, 64, 51, 47)]),
    article("brief", 1, 5, author=False, body=text("brief", 42, 30)),
    article("opinion", 2, 6, 14, picture=("trees", "3/2", "Drawing: bare trees on a line"),
            body=[*text("opinion", 68, 57), {"quote": sentence("opinion-quote", 9)}, *text("opinion-b", 61, 54, 63)]),
    article("letters", 1, 4, author=False, body=[items("letters", 5, 28, 52, by=True)]),
    article("long-read", 2, 6, 20, picture=("contours", "16/9", "Drawing: contour lines of a few hills"), body=[
        {"heading": line("long-read-one", 3)}, *text("long-read-a", 64, 59, 71, 66, 52),
        {"notice": {"title": line("long-read-box", 2), "text": sentence("long-read-box-text", 34)}},
        {"heading": line("long-read-two", 3)}, *text("long-read-b", 58, 67, 49, 73, 61), {"quote": sentence("long-read-quote", 12)}, *text("long-read-c", 56, 44)]),
    article("corrections", 1, 3, author=False, body=[items("corrections", 4, 14, 26, title=2)]),
    article("notices", 1, 3, author=False, body=[items("notices", 12, 10, 22, title=2)]),
    article("figures", 2, 6, 15, body=[*text("figures", 52, 47), chart("ui-bars", "chart-visits"), *text("figures-b", 55, 41),
                                       chart("ui-scores", "chart-scores")]),
]

CHARTS = {
    "chart-visits": {
        "title": "Visits per month", "summary": "From June on, more people read on a phone than on a computer.", "source": NOTE, "unit": "thousand visits",
        "series": [{"id": "phone", "label": "Phone"}, {"id": "computer", "label": "Computer"}],
        "rows": [{"label": month, "values": {"phone": phone, "computer": computer}} for month, phone, computer in (
            ("Jan", 18, 41), ("Feb", 21, 39), ("Mar", 24, 40), ("Apr", 29, 36), ("May", 33, 35), ("Jun", 37, 31), ("Jul", 42, 24), ("Aug", 45, 27))]},
    "chart-scores": {
        "title": "The year in four numbers", "summary": "Most visitors find what they look for in less than half a minute.", "source": NOTE,
        "scores": [{"value": 249, "unit": "thousand", "label": "visits from a phone"}, {"value": 26, "unit": "s", "label": "until the page is found"},
                   {"value": 0, "label": "complaints about the typeface"}, {"value": None, "label": "visits on paper", "note": "nobody counts them"}]},
    "chart-tools": {
        "title": "Tools lent out", "summary": "The ladder is lent out most often, and the saws come back last.", "source": NOTE, "by": "loans",
        "columns": [{"id": "loans", "label": "Loans"}, {"id": "late", "label": "Late"}, {"id": "days", "label": "Longest loan"}],
        "rows": [{"label": label, "values": {"loans": loans, "late": late, "days": days}} for label, loans, late, days in (
            ("Drill", 64, 5, "9 days"), ("Ladder", 91, 12, "3 weeks"), ("Hand saw", 38, 17, "2 months"), ("Level", 38, 1, "4 days"),
            ("Glue clamp", 7, 0, "1 day"), ("Workbench", None, None, "not lent out"))]},
    "chart-steps": {
        "title": "How a text is published", "summary": "Three steps lead to the reader; a text that is not clear goes back to the beginning.", "source": NOTE,
        "steps": [{"id": "draft", "label": "Draft", "note": "one person writes"}, {"id": "proof", "label": "Proofreading", "note": "another person reads"},
                  {"id": "approve", "label": "Approval"}, {"id": "publish", "label": "Published"}],
        "arrows": [{"from": "approve", "to": "publish", "label": "if clear"}, {"from": "approve", "to": "draft", "label": "not clear: write again"}]},
    "chart-layers": {
        "title": "What lies in the archive", "summary": "Two years hold more than half of all drawings; 2022 left none.", "source": NOTE, "unit": "drawings",
        "layers": [{"label": str(year), "value": value} for year, value in ((2026, 74), (2025, 131), (2024, 48), (2023, 96), (2022, 0), (2021, 27), (2020, 9))],
        "omitted": "the years before 2020"},
    "chart-incident": {
        "title": "The morning the lights went out", "summary": "It took 48 minutes until all lamps were on again, and half of that time was spent looking for the key.", "source": "an invented event",
        "events": [{"time": "08:12", "title": "The lights go out", "text": "On the ground floor only."}, {"time": "08:15", "title": "Somebody asks who has the key"},
                   {"time": "08:39", "title": "The key is found", "text": "It hung beside the door."}, {"time": "08:44", "title": "The fuse is replaced"},
                   {"time": "09:00", "title": "All lamps are on"}]},
    "chart-check-answer": {
        "title": "Before the workshop opens", "summary": "One person asks, another looks and answers.", "source": "an invented list", "mode": "challenge-response", "code": "List 1", "revision": "second version",
        "items": [{"challenge": "Floor", "response": "Dry"}, {"challenge": "Windows", "response": "Open"}, {"challenge": "First-aid box", "response": "Full"}, {"challenge": "Machines", "response": "Off"}]},
    "chart-check-do": {
        "title": "When a lamp does not work", "summary": "Four steps, in this order.", "source": "an invented list", "mode": "read-do", "code": "List 2", "revision": "first version",
        "condition": "one lamp is dark and the others are not",
        "items": [{"action": "Switch the lamp off."}, {"action": "Wait until it is cold."}, {"action": "Put in a new bulb."}, {"action": "Switch the lamp on again."}]},
    "plot-line": {
        "title": "Members of the workshop", "summary": "Since 2023 there are more young members than older ones.", "source": NOTE, "kind": "line", "x": {"label": "Year"}, "y": {"label": "Members"},
        "series": [{"label": "Under 30", "points": [{"x": 2019 + at, "y": value} for at, value in enumerate((12, 15, None, 31, 48, 57, 66, 71))]},
                   {"label": "30 and older", "points": [{"x": 2019 + at, "y": value} for at, value in enumerate((40, 42, 41, 43, 42, 44, 43, 45))]}]},
    "plot-bar": {
        "title": "Chairs repaired", "summary": "Most chairs come in spring, before the gardens open.", "source": NOTE, "kind": "bar", "x": {"label": "Season"}, "y": {"label": "Chairs"},
        "series": [{"label": "Chairs", "points": [{"x": "Spring", "y": 34}, {"x": "Summer", "y": 21}, {"x": "Autumn", "y": 17}, {"x": "Winter", "y": 0}]}]},
    "plot-scatter": {
        "title": "Heavy tools are lent out for longer", "summary": "From about six kilograms on, people keep a tool for more than a week; the ladder is the exception.", "source": NOTE, "kind": "scatter",
        "x": {"label": "Weight", "unit": "kg"}, "y": {"label": "Loan", "unit": "days"},
        "series": [{"label": "Tools", "points": [{"x": x, "y": y, "label": label} for label, x, y in (
            ("Hand saw", .6, 2), ("Level", .8, 1), ("Drill", 2.1, 3), ("Sander", 2.8, 4), ("Jigsaw", 2.4, 5), ("Planer", 4.2, 6), ("Router", 5.1, 6), ("Bench saw", 9.5, 12), ("Mixer", 7.8, 9), ("Ladder", 11, 2))]}]},
    "timeline": {
        "title": "From one room to three", "summary": "The workshop grew slowly, and moved twice.", "source": "an invented story", "contract": "timeline/1",
        "events": [{"id": "1", "date": "2012", "title": "One room", "text": "Two people and one workbench."}, {"id": "2", "date": "2016", "title": "The first move"}, {"id": "3", "date": "2021", "title": "Tools to lend", "text": "Twelve at first."},
                   {"id": "4", "date": "2024-05", "title": "The second move", "text": "Three rooms and a yard."}, {"id": "5", "date": "2026-11-28", "title": "An open day"}]},
    "diagram": {
        "title": "How a loan is kept", "summary": "Everything goes through the register; the board on the wall only shows what the register says.", "source": "an invented system",
        "parts": [{"id": "person", "label": "Person", "note": "takes and returns", "col": 0, "row": 0}, {"id": "desk", "label": "Desk", "col": 1, "row": 0}, {"id": "shelf", "label": "Shelf", "note": "where the tools are", "col": 2, "row": 0},
                  {"id": "register", "label": "Register", "col": 1, "row": 1}, {"id": "board", "label": "Board", "note": "shows what is out", "col": 2, "row": 1}, {"id": "letters", "label": "Reminders", "col": 0, "row": 1}],
        "links": [{"from": "person", "to": "desk", "label": "asks", "both": True}, {"from": "desk", "to": "shelf", "label": "fetches"}, {"from": "desk", "to": "register", "label": "writes"},
                  {"from": "register", "to": "board", "label": "daily"}, {"from": "register", "to": "letters", "label": "if late"}, {"from": "letters", "to": "person", "label": "reach"}]},
    "data-table": {
        "title": "Wood in store", "summary": "The points stand below each other, so that sizes can be compared at a glance.", "source": NOTE, "sum": "Together",
        "columns": [{"id": "boards", "label": "Boards"}, {"id": "volume", "label": "Volume", "unit": "m³"}, {"id": "dry", "label": "Dry since"}],
        "rows": [{"label": label, "values": {"boards": boards, "volume": volume, "dry": dry}} for label, boards, volume, dry in (
            ("Ash", 48, 1.25, "2024"), ("Beech", 112, 3.5, "2025"), ("Larch", 9, .375, "2026"), ("Oak", 1030, 18, "2022"), ("Pear", None, None, "not counted"))]},
    "classifieds": {
        "title": "Small advertisements", "summary": "Three groups; each entry begins with the word people look for.", "source": "invented advertisements",
        "groups": [
            {"title": "For sale", "items": [{"title": "Workbench,", "text": "beech, two vices, one of them stubborn.", "price": "140", "contact": "bench@example.com"}, {"title": "Chairs,", "text": "six, four alike.", "price": "60 together", "contact": "six@example.com"},
                                            {"title": "Lamp,", "text": "brass, works when it wants to.", "price": "15", "contact": "lamp@example.com"}, {"title": "Books", "text": "about wood, one shelf full.", "price": "free", "contact": "shelf@example.com"}]},
            {"title": "Wanted", "items": [{"title": "Key", "text": "for an old cupboard. Any key. We will try them all.", "contact": "cupboard@example.com"}, {"title": "Ladder,", "text": "three metres, to borrow for a weekend.", "contact": "high@example.com"}]},
            {"title": "Work", "items": [{"title": "Helper", "text": "for Saturdays, who likes sweeping and silence.", "contact": "saturday@example.com"}, {"title": "Painter", "text": "looks for fences.", "contact": "fence@example.com"}]}]},
    "classified-one": {
        "title": "One advertisement", "summary": "As little room as possible, and everything that is needed.", "source": "an invented advertisement",
        "groups": [{"title": "For sale", "items": [{"title": "Workbench,", "text": "beech, two vices, one of them stubborn.", "price": "140", "contact": "bench@example.com"}]}]},
    "directory": {
        "title": "Who repairs what", "summary": "Six people, sorted by name.", "source": "invented people",
        "entries": [{"name": "Tansy Quill", "what": "Books and paper", "place": "Room 1", "contact": "quill@example.com"}, {"name": "Orrin Vale", "what": "Chairs and tables", "place": "Room 2", "contact": "vale@example.com"},
                    {"name": "Linnet Marsh", "what": "Lamps", "place": "Room 2", "contact": "marsh@example.com"}, {"name": "Corbin Ashwood", "what": "Doors and windows", "place": "Yard", "contact": "ashwood@example.com"},
                    {"name": "Wren Hollis", "what": "Clocks, by appointment", "contact": "hollis@example.com"}, {"name": "Bram Tolliver", "what": "Baskets", "place": "Yard", "contact": "tolliver@example.com"}]},
    "comic-strip": {
        "title": "Circle and Square build a shelf", "summary": "Four frames, from left to right.", "source": "drawn for this example",
        "frames": [{"alt": "Circle looks glad, Square looks at Circle.", "figures": [{"shape": "circle", "mood": "glad", "says": "I have read the instructions."}, {"shape": "square", "says": "All of them?"}]},
                   {"alt": "Circle still looks glad, Square is surprised.", "figures": [{"shape": "circle", "mood": "glad", "says": "The pictures."}, {"shape": "square", "mood": "surprised"}]},
                   {"alt": "Triangle stands between Circle and Square.", "caption": "Later", "figures": [{"shape": "circle", "mood": "flat"}, {"shape": "triangle", "mood": "glad", "says": "I was the shelf."}, {"shape": "square", "mood": "sad"}]},
                   {"alt": "Circle and Square look at each other, both glad.", "figures": [{"shape": "circle", "mood": "glad", "says": "It leans."}, {"shape": "square", "mood": "glad", "says": "So do the books."}]}]},
    "cartoon": {
        "title": "The meeting", "summary": "One drawing and one sentence.", "source": "drawn for this example",
        "frames": [{"alt": "A circle, a triangle and a square stand in a row; only the triangle looks glad.", "caption": "“Before we begin: who has brought the agenda?”",
                    "figures": [{"shape": "circle", "mood": "flat"}, {"shape": "triangle", "mood": "glad"}, {"shape": "square", "mood": "surprised"}]}]},
    "quiz": {
        "title": "What belongs to a good chart?", "summary": "Three questions; every answer says why.", "source": "written for this example", "contract": "assessment/1", "pass": 2,
        "questions": [
            {"id": "a", "kind": "choice", "points": 1, "question": "Where does the axis of a bar chart begin?", "answers": ["At the smallest value", "At zero", "Where it looks best"], "right": [1], "why": "The length of a bar is its value; a bar that is cut off shows a wrong one."},
            {"id": "b", "kind": "choice", "points": 1, "question": "How is a missing value shown?", "answers": ["As zero", "Not at all", "As missing"], "right": [2], "why": "Zero is a result, and a gap without a word looks like a mistake."},
            {"id": "c", "kind": "choice", "points": 1, "question": "What tells two lines apart?", "answers": ["Their colour alone", "Colour, dashes and signs"], "right": [1], "why": "Not everybody sees the colours, and not every printer has them."}]},
    "horoscope": {
        "title": "The stars, in Latin", "summary": "Twelve short entries. The texts are filler, like all horoscopes.", "source": "a script with fixed seeds", "lang": "la",
        "entries": [{"sign": sign, "from": first, "to": last, "text": sentence(f"horoscope-{sign}", 15)} for sign, first, last in (
            ("Aries", "21 March", "20 April"), ("Taurus", "21 April", "20 May"), ("Gemini", "21 May", "21 June"), ("Cancer", "22 June", "22 July"), ("Leo", "23 July", "23 August"), ("Virgo", "24 August", "23 September"),
            ("Libra", "24 September", "23 October"), ("Scorpio", "24 October", "22 November"), ("Sagittarius", "23 November", "21 December"), ("Capricorn", "22 December", "20 January"), ("Aquarius", "21 January", "19 February"), ("Pisces", "20 February", "20 March"))]},
}

ISSUE = {
    "name": "The Sample Paper", "motto": "Filler text in good order", "edition": "Example issue", "note": "Nothing here is news", "articles": "",
    "front": {"lead": "lead", "side": ["brief", "corrections"], "below": ["long-read", "figures", "opinion"], "paragraphs": 3},
    "sections": [
        {"id": "news", "title": "News", "line": "Nothing has happened", "pages": {"lead": 2, "brief": 2, "figures": 3}},
        {"id": "opinion", "title": "Opinion", "line": "Signed by nobody", "pages": {"opinion": 4, "letters": 5, "corrections": 5}},
        {"id": "reading", "title": "Long read", "line": "In two parts", "pages": {"long-read": 6}},
        {"id": "notices", "title": "Notices", "line": "Nothing is for sale", "pages": {"notices": 8}},
    ],
    "colophon": {"title": "About this paper", "text": "The texts are Latin filler that a script writes from fixed seeds; they mean nothing. All figures are invented. "
                 "Set in Linux Libertine and Linux Biolinum."},
}


def all_text(value):
    if isinstance(value, str):
        yield value
    elif isinstance(value, dict):
        for key, inner in value.items():
            if key not in ("id", "lang", "author", "by", "art", "seed", "ratio", "alt", "chart"):
                yield from all_text(inner)
    elif isinstance(value, list):
        for inner in value:
            yield from all_text(inner)


seen = {}
for one in ARTICLES:
    for passage in all_text(one):
        run = [word.strip(".,").lower() for word in passage.split()]
        for at in range(len(run) - 5):
            six = tuple(run[at:at + 6])
            if six in seen:
                sys.exit(f"the same six words twice: {' '.join(six)} in {one['id']} and {seen[six]}")
            seen[six] = one["id"]
placed = [name for section in ISSUE["sections"] for name in section["pages"]]
if sorted(placed) != sorted(one["id"] for one in ARTICLES):
    sys.exit("the sections and the articles do not agree")

files = {f"{one['id']}.json": one for one in ARTICLES} | {f"{name}.json": data for name, data in CHARTS.items()} | {"issue.json": ISSUE}
wrong = []
for name, data in files.items():
    new = json.dumps(data, ensure_ascii=False, indent=1) + "\n"
    path = FOLDER / name
    if "--check" in sys.argv:
        if not path.exists() or path.read_text("utf-8") != new:
            wrong.append(name)
    else:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(new, "utf-8", newline="\n")
if wrong:
    sys.exit(f"not as the script writes them: {', '.join(wrong)}")
print(f"{len(ARTICLES)} articles, {len(CHARTS)} charts, one issue; {len(seen)} passages of six words, none twice")
