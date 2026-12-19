from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
import csv

root = Path(r"C:\Users\<user>\OneDrive\Documents\ChatGPT\New project\outputs\tcu-sensor-plots-20261009")
source_dir = root / "video_frames" / "selected"
review_dir = root / "selected_review"
review_dir.mkdir(parents=True, exist_ok=True)
font = ImageFont.load_default(size=22)
logger_rows = list(csv.DictReader((root / "selected_logger_points.csv").open(encoding="utf-8-sig")))
paths = sorted(source_dir.glob("*.jpg"))

for path in paths:
    with Image.open(path) as source:
        upright = source.rotate(270, expand=True)
        upright.save(review_dir / path.name, quality=96)

for batch_start in range(0, len(paths), 4):
    selected = paths[batch_start:batch_start + 4]
    canvas = Image.new("RGB", (2160, 1960), "white")
    draw = ImageDraw.Draw(canvas)
    for index, path in enumerate(selected):
        point_number = int(path.stem.split("_")[1])
        row = logger_rows[point_number - 1]
        with Image.open(review_dir / path.name) as image:
            image.thumbnail((1060, 1840))
            x = (index % 2) * 1080 + 10
            y = (index // 2) * 980 + 55
            canvas.paste(image, (x, y))
            label = (
                f"P{point_number:02d}  bout {row['bout']}  {row['front_mph']} mph  "
                f"video {float(row['video_s']):.3f}s  turbine {row['turbine_rpm']} rpm"
            )
            draw.text((x + 8, y - 40), label, fill="black", font=font)
    output = review_dir / f"review_{batch_start // 4 + 1:02d}.jpg"
    canvas.save(output, quality=94)
    print(output)
