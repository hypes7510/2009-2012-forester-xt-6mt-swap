import csv
from datetime import datetime
from pathlib import Path

path = Path(r"C:\Users\<user>\Downloads\romraiderlog_hhhh_20261005_060915.csv")
with path.open(newline="", encoding="utf-8-sig") as handle:
    rows = list(csv.DictReader(handle))

def seconds(text):
    dt = datetime.strptime(text, "%H:%M:%S.%f")
    return dt.hour * 3600 + dt.minute * 60 + dt.second + dt.microsecond / 1_000_000

segments = []
start = 0
for index in range(1, len(rows)):
    gap = seconds(rows[index]["Time"]) - seconds(rows[index - 1]["Time"])
    if gap > 5 or gap <= 0:
        segments.append((start, index - 1, gap))
        start = index
segments.append((start, len(rows) - 1, None))

print("segment_count", len(segments))
for number, (a, b, following_gap) in enumerate(segments, 1):
    duration = seconds(rows[b]["Time"]) - seconds(rows[a]["Time"])
    speeds = [float(row["Front Wheel Speed (mph)"]) for row in rows[a:b + 1]]
    engines = [float(row["Engine Speed (rpm)"]) for row in rows[a:b + 1]]
    turbines = [float(row["Turbine Revolution Speed (rpm)"]) for row in rows[a:b + 1]]
    print(
        number,
        "rows", a + 2, "to", b + 2, "count", b - a + 1,
        "time", rows[a]["Time"], "to", rows[b]["Time"],
        "duration_s", round(duration, 3),
        "next_gap_s", None if following_gap is None else round(following_gap, 3),
        "front_mph", (min(speeds), max(speeds)),
        "engine_rpm", (min(engines), max(engines)),
        "turbine_rpm", (min(turbines), max(turbines)),
    )
