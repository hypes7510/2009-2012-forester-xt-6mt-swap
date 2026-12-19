from pathlib import Path
from PIL import Image

root = Path(r"C:\Users\<user>\OneDrive\Documents\ChatGPT\New project\outputs\tcu-sensor-plots-20261009\video_frames")
for stem in ["edge_0002", "edge_0004", "edge_0006", "edge_0008", "edge_1050", "edge_1052", "edge_1054", "edge_1056", "edge_1058", "edge_1078"]:
    source = root / f"{stem}.jpg"
    if source.exists():
        with Image.open(source) as image:
            image.rotate(270, expand=True).save(root / f"{stem}_upright.jpg", quality=96)
