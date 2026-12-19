import csv
from datetime import datetime
from pathlib import Path
from statistics import median

CSV_PATH = Path(r"C:\Users\<user>\Downloads\romraiderlog_hhhh_20261005_060915.csv")
VIDEO_START_S = 8.245


def tod_seconds(text):
    value = datetime.strptime(text, "%H:%M:%S.%f")
    return value.hour * 3600 + value.minute * 60 + value.second + value.microsecond / 1_000_000


with CSV_PATH.open(newline="", encoding="utf-8-sig") as handle:
    rows = list(csv.DictReader(handle))

raw_times = [tod_seconds(row["Time"]) for row in rows]
good_steps = [b - a for a, b in zip(raw_times, raw_times[1:]) if 0 < b - a <= 5]
nominal_step = median(good_steps)
continuous = [0.0]
for previous, current in zip(raw_times, raw_times[1:]):
    step = current - previous
    continuous.append(continuous[-1] + (step if 0 < step <= 5 else nominal_step))

for row, elapsed in zip(rows, continuous):
    row["continuous_elapsed_s"] = elapsed
    row["video_s"] = VIDEO_START_S + elapsed
    row["front_mph_num"] = float(row["Front Wheel Speed (mph)"])
    row["rear_mph_num"] = float(row["Rear Wheel Speed (mph)"])
    row["engine_rpm_num"] = float(row["Engine Speed (rpm)"])
    row["turbine_rpm_num"] = float(row["Turbine Revolution Speed (rpm)"])

moving = [row["front_mph_num"] > 0 for row in rows]
bouts = []
index = 0
while index < len(rows):
    if not moving[index]:
        index += 1
        continue
    start = index
    last_moving = index
    zero_run_start = None
    index += 1
    while index < len(rows):
        if moving[index]:
            last_moving = index
            zero_run_start = None
        elif zero_run_start is None:
            zero_run_start = index
        if zero_run_start is not None and continuous[index] - continuous[zero_run_start] > 8:
            break
        index += 1
    end = last_moving
    bouts.append((start, end))

print("nominal_step", nominal_step, "continuous_duration", continuous[-1], "video_end", VIDEO_START_S + continuous[-1])
print("moving_bouts", len(bouts))
for number, (a, b) in enumerate(bouts, 1):
    subset = rows[a:b + 1]
    print(
        number,
        "rows", a + 2, b + 2,
        "video", round(rows[a]["video_s"], 3), round(rows[b]["video_s"], 3),
        "duration", round(rows[b]["continuous_elapsed_s"] - rows[a]["continuous_elapsed_s"], 1),
        "max_mph", max(row["front_mph_num"] for row in subset),
        "max_turbine", max(row["turbine_rpm_num"] for row in subset),
    )

# Choose one nearest row per 5 mph target on each monotonic-looking moving bout.
selected = []
for bout_number, (a, b) in enumerate(bouts, 1):
    subset = rows[a:b + 1]
    max_speed = int(max(row["front_mph_num"] for row in subset))
    targets = list(range(5, max_speed + 1, 5))
    for target in targets:
        candidates = [row for row in subset if abs(row["front_mph_num"] - target) <= 0.01]
        if not candidates:
            continue
        # Prefer the candidate farthest from the bout edges and with the smallest local speed change.
        chosen = min(
            candidates,
            key=lambda row: abs(row["engine_rpm_num"] - median(r["engine_rpm_num"] for r in candidates)),
        )
        selected.append((bout_number, target, chosen))

out = Path(r"C:\Users\<user>\OneDrive\Documents\ChatGPT\New project\outputs\tcu-sensor-plots-20261009\selected_logger_points.csv")
with out.open("w", newline="", encoding="utf-8-sig") as handle:
    fieldnames = ["bout", "target_speed_mph", "video_s", "csv_time", "continuous_elapsed_s", "front_mph", "rear_mph", "engine_rpm", "turbine_rpm", "gear"]
    writer = csv.DictWriter(handle, fieldnames=fieldnames)
    writer.writeheader()
    for bout_number, target, row in selected:
        writer.writerow({
            "bout": bout_number,
            "target_speed_mph": target,
            "video_s": f'{row["video_s"]:.3f}',
            "csv_time": row["Time"],
            "continuous_elapsed_s": f'{row["continuous_elapsed_s"]:.3f}',
            "front_mph": row["Front Wheel Speed (mph)"],
            "rear_mph": row["Rear Wheel Speed (mph)"],
            "engine_rpm": row["Engine Speed (rpm)"],
            "turbine_rpm": row["Turbine Revolution Speed (rpm)"],
            "gear": row["Gear Position (gear)"],
        })
print("selected", len(selected), "->", out)
