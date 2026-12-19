from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

root = Path(r"C:\Users\<user>\OneDrive\Documents\ChatGPT\New project\outputs\tcu-sensor-plots-20261009")
frame_dir = root / "video_frames"
contact_dir = root / "contact_sheets"
contact_dir.mkdir(parents=True, exist_ok=True)
frames = sorted(frame_dir.glob("coarse_*.jpg"))
font = ImageFont.load_default(size=20)

for batch_start in range(0, len(frames), 12):
    selected = frames[batch_start:batch_start + 12]
    canvas = Image.new("RGB", (1600, 2250), "white")
    draw = ImageDraw.Draw(canvas)
    for index, path in enumerate(selected):
        with Image.open(path) as source:
            image = source.rotate(90, expand=True)
            image.thumbnail((390, 710))
            x = (index % 4) * 400 + 5
            y = (index // 4) * 750 + 35
            canvas.paste(image, (x, y))
            seconds = int(path.stem.split("_")[1])
            draw.text((x + 8, y - 28), f"video {seconds // 60:02d}:{seconds % 60:02d}", fill="black", font=font)
    output = contact_dir / f"coarse_{batch_start // 12 + 1:02d}.jpg"
    canvas.save(output, quality=92)
    print(output)

edge_frames = sorted(frame_dir.glob("edge_*.jpg"))
for batch_start in range(0, len(edge_frames), 8):
    selected = edge_frames[batch_start:batch_start + 8]
    canvas = Image.new("RGB", (1600, 1500), "white")
    draw = ImageDraw.Draw(canvas)
    for index, path in enumerate(selected):
        with Image.open(path) as source:
            image = source.rotate(90, expand=True)
            image.thumbnail((390, 710))
            x = (index % 4) * 400 + 5
            y = (index // 4) * 750 + 35
            canvas.paste(image, (x, y))
            seconds = int(path.stem.split("_")[1])
            draw.text((x + 8, y - 28), f"video {seconds // 60:02d}:{seconds % 60:02d}", fill="black", font=font)
    output = contact_dir / f"edge_{batch_start // 8 + 1:02d}.jpg"
    canvas.save(output, quality=94)
    print(output)

align_frames = sorted(frame_dir.glob("align_*.jpg"))
for batch_start in range(0, len(align_frames), 8):
    selected = align_frames[batch_start:batch_start + 8]
    canvas = Image.new("RGB", (1600, 1500), "white")
    draw = ImageDraw.Draw(canvas)
    for index, path in enumerate(selected):
        with Image.open(path) as source:
            image = source.rotate(270, expand=True)
            image.thumbnail((390, 710))
            x = (index % 4) * 400 + 5
            y = (index // 4) * 750 + 35
            canvas.paste(image, (x, y))
            seconds = int(path.stem.split("_")[1]) / 1000
            draw.text((x + 8, y - 28), f"video {seconds:.2f} s", fill="black", font=font)
    output = contact_dir / f"align_{batch_start // 8 + 1:02d}.jpg"
    canvas.save(output, quality=94)
    print(output)
