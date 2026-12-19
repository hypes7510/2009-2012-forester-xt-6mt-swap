import csv

logger_path = r"C:\Users\<user>\Downloads\romraiderlog_hhhh_20261005_060915.csv"
with open(logger_path, newline="", encoding="utf-8-sig") as handle:
    rows = list(csv.DictReader(handle))

print("LOGGER_ROWS", len(rows))
print("FIRST_TIME", rows[0]["Time"], "LAST_TIME", rows[-1]["Time"])
columns = [
    "Engine Speed (rpm)",
    "Front Wheel Speed (mph)",
    "Rear Wheel Speed (mph)",
    "Turbine Revolution Speed (rpm)",
    "Gear Position (gear)",
]
for column in columns:
    values = [float(row[column]) for row in rows if row[column] != ""]
    print(column, "min", min(values), "max", max(values), "unique", len(set(values)))
print(
    "NONZERO front",
    sum(float(row["Front Wheel Speed (mph)"]) != 0 for row in rows),
    "turbine",
    sum(float(row["Turbine Revolution Speed (rpm)"]) != 0 for row in rows),
)
print("HEAD_COMPACT")
for row in rows[:3]:
    print({column: row[column] for column in ["Time"] + columns})
print("TAIL_COMPACT")
for row in rows[-3:]:
    print({column: row[column] for column in ["Time"] + columns})

ledger_path = r"C:\Users\<user>\OneDrive\Documents\ChatGPT\New project\outputs\tcu-review-20261003\measurement_ledger.csv"
with open(ledger_path, newline="", encoding="utf-8-sig") as handle:
    ledger_rows = list(csv.DictReader(handle))
turbine_rows = [row for row in ledger_rows if row.get("sensor", "").lower().startswith("turbine")]
print("TURBINE_LEDGER_ROWS", len(turbine_rows))
for row in turbine_rows:
    print(
        {
            key: row.get(key)
            for key in [
                "sensor",
                "pair",
                "timestamp",
                "speed",
                "rpm",
                "value",
                "uncertainty",
                "fluke_value_raw",
                "scope_value_raw",
                "scope_frequency_raw",
                "source",
            ]
        }
    )
