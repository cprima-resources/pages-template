"""Writes public/build.json: version, commit and time of this build. Only the publishing workflow runs it; the file is never committed.

Run: python tools/build.py COMMIT
"""

import datetime
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent / "public"
commit = sys.argv[1]
if not re.fullmatch(r"[0-9a-f]{40}", commit):
    sys.exit("the commit has to be its full name of 40 signs")
version = re.search(r'ui: "([^"]+)"', (ROOT / "assets.js").read_text("utf-8"))[1]
time = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
(ROOT / "build.json").write_text(json.dumps({"version": version, "commit": commit, "buildTime": time}) + "\n", "utf-8", newline="\n")
