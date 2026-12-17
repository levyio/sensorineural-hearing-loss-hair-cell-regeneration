# SPDX-License-Identifier: GPL-3.0-only
"""Check the evidence index against the readable text, with no network calls."""
import csv
from pathlib import Path
from urllib.parse import urlsplit

base = Path(__file__).resolve().parent
document = (base / "EVIDENCE.md").read_text(encoding="utf-8")
with (base / "evidence.csv").open(newline="", encoding="utf-8") as source:
    reader = csv.DictReader(source)
    required = ["id", "evidence", "population", "finding", "limit", "source_url"]
    if reader.fieldnames != required:
        raise SystemExit("Incorrect table headings")
    seen = set()
    for row in reader:
        key = row["id"]
        if None in row or not all(v and v.strip() for v in row.values()):
            raise SystemExit(f"Incomplete row {key}")
        link = urlsplit(row["source_url"])
        if key in seen or link.scheme != "https" or not link.hostname:
            raise SystemExit(f"Duplicate ID or invalid link for {key}")
        seen.add(key)
        heading = "## " + key + " · " + row["evidence"]
        if document.count(heading) != 1:
            raise SystemExit(f"Missing or duplicate section for {key}")
        section = document.split(heading, 1)[1].split("\n## ", 1)[0]
        if any(row[k] not in section for k in required[2:]):
            raise SystemExit(f"Check the text and source for {key}")
if not seen or document.count("\n## ") != len(seen):
    raise SystemExit("Unexpected section count")
print(f"{len(seen)} records match. Verify the claims against the sources separately.")
