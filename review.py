"""Recount the four combinations of residence limits and regular hours. Python 3, no packages."""
import csv
import io
import sys
from collections import Counter
from pathlib import Path
from urllib.request import urlopen

source = "https://truejobs.co.in/news/india-hiring/shift-study.csv"
if len(sys.argv) == 2:
    raw = Path(sys.argv[1]).read_bytes()
else:
    with urlopen(source, timeout=20) as response:
        raw = response.read()
rows = list(csv.DictReader(io.StringIO(raw.decode("utf-8-sig"))))
dates = {row["Checked UTC"][:10] for row in rows}
if len({row["Employer source"] for row in rows}) != len(rows):
    raise ValueError("Duplicate posting URLs. Check the source before counting.")
columns = ("Explicit restriction", "Regular shift clock times")
pairs = [tuple(row[key].strip().lower() for key in columns) for row in rows]
if any(value not in {"yes", "no"} for pair in pairs for value in pair):
    raise ValueError("Unexpected coding. Review the source labels.")
print("Observation dates", sorted(dates))
print("Postings", len(rows), "Employers", len({row["Employer"] for row in rows}))
order = [("yes","yes"),("yes","no"),("no","yes"),("no","no")]
print("Group | Both | Location only | Hours only | Neither")
for field in ["All"] + sorted({row["Field"] for row in rows}):
    counts = Counter(pair for row, pair in zip(rows,pairs) if field in ("All",row["Field"]))
    print(field, *(counts[key] for key in order), sep=" | ")
print("Employers naming local restrictions", dict(Counter(
    row["Employer"] for row, pair in zip(rows,pairs) if pair[0]=="yes")))

