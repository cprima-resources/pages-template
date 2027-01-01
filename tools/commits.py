"""Makes the data for <ui-commits> (contract commits/1) from what git says about a repository.

In the repository:
  git log --all --date-order --decorate=full --numstat --format="%x1e%H%x1f%P%x1f%an%x1f%aI%x1f%D%x1f%B%x1f" > history.txt
Then:
  python tools/commits.py history.txt "Title" > commits.json
  python tools/commits.py --test

"--date-order" is needed: it puts every commit above its parents. "-n 200" cuts the history off; the picture says so.
Names of authors go into the file, their addresses do not. Look at the file before you publish it.
"""

import datetime
import json
import pathlib
import sys


def refs(text):
    """HEAD -> refs/heads/main, tag: refs/tags/v1, refs/remotes/origin/main"""
    found = []
    for one in filter(None, (part.strip() for part in text.split(","))):
        if one == "HEAD" or one.startswith("HEAD -> "):
            found.append({"name": "HEAD", "kind": "head"})
            one = one.removeprefix("HEAD").removeprefix(" -> ")
        if one.startswith("tag: "):
            found.append({"name": one.removeprefix("tag: ").removeprefix("refs/tags/"), "kind": "tag"})
        elif one and not one.endswith("/HEAD"):
            found.append({"name": one.removeprefix("refs/heads/").removeprefix("refs/remotes/"), "kind": "branch"})
    return found


def files(text):
    found = []
    for line in filter(None, text.splitlines()):
        added, removed, path = line.split("\t", 2)
        found.append({"path": path, "added": None if added == "-" else int(added), "removed": None if removed == "-" else int(removed)})
    return found


def commits(text, title):
    made = []
    for entry in text.split("\x1e")[1:]:
        number, parents, author, date, names, message, changed = entry.split("\x1f")
        when = datetime.datetime.fromisoformat(date).astimezone(datetime.timezone.utc)
        made.append({"id": number, "parents": parents.split(), "message": message.strip() or "(no message)", "author": author or "(no name)", "date": f"{when:%Y-%m-%dT%H:%M:%SZ}",
                     **({"refs": refs(names)} if names else {}), **({"files": files(changed)} if changed.strip() else {})})
    return {"contract": "commits/1", "title": title, "commits": made}


def test():
    text = ("\x1eccc\x1fbbb aaa\x1fOrrin Vale\x1f2026-12-31T23:30:00-02:00\x1fHEAD -> refs/heads/main, tag: refs/tags/v1, refs/remotes/origin/main, refs/remotes/origin/HEAD\x1fTake it in\n\nWith a reason.\n\x1f\n"
            "\x1ebbb\x1f\x1fTansy Quill\x1f2026-12-30T10:00:00+00:00\x1f\x1fFirst\n\x1f\n\n3\t1\tread me.txt\n-\t-\tplane.png\n")
    one, two = commits(text, "T")["commits"]
    assert one == {"id": "ccc", "parents": ["bbb", "aaa"], "message": "Take it in\n\nWith a reason.", "author": "Orrin Vale", "date": "2027-01-01T01:30:00Z",
                   "refs": [{"name": "HEAD", "kind": "head"}, {"name": "main", "kind": "branch"}, {"name": "v1", "kind": "tag"}, {"name": "origin/main", "kind": "branch"}]}, one
    assert two["parents"] == [] and "refs" not in two and two["files"] == [{"path": "read me.txt", "added": 3, "removed": 1}, {"path": "plane.png", "added": None, "removed": None}], two
    print("the converter keeps what git says")


if __name__ == "__main__":
    if sys.argv[1:] == ["--test"]:
        test()
    elif len(sys.argv) == 3:
        sys.stdout.reconfigure(encoding="utf-8", newline="\n")
        print(json.dumps(commits(pathlib.Path(sys.argv[1]).read_text("utf-8"), sys.argv[2]), ensure_ascii=False, separators=(",", ":")))
    else:
        sys.exit(__doc__)
