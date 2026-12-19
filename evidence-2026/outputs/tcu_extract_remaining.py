from pathlib import Path
import csv, json
from PIL import Image, ImageDraw

base = Path(__file__).resolve().parent
out = base / 'tcu-review-20261003'
dest = out / 'additional_frame_review'
dest.mkdir(exist_ok=True)
groups = {
    '5297': [0,20,40,160,180,200,220,240,260,280,300,320,340,360,380,400,420,440,460,476,480,500,520,527,528,529,530,531,532],
    '5306': [24,76,160,164,168,172,232,236,240,244,248,252,328,332,340,344,348,360,420,424,428,432,436,543,563,618,621,628],
}
manifest = []
for rec, indices in groups.items():
    for start in range(0, len(indices), 4):
        subset = indices[start:start+4]
        sheet = Image.new('RGB', (1920,1140), 'white')
        draw = ImageDraw.Draw(sheet)
        for j, idx in enumerate(subset):
            path = base / f'{rec}-video/timed_frames/{rec}_{idx:06d}.jpg'
            assert path.is_file(), path
            with Image.open(path) as im:
                im.thumbnail((960,540))
                x, y = (j % 2)*960, (j // 2)*570
                sheet.paste(im, (x,y+30))
                draw.text((x+10,y+8), f'{rec} saved frame {idx}', fill='black')
        path = dest / f'{rec}_review_{start//4+1:02d}.jpg'
        sheet.save(path, quality=95)
        manifest.append({'recording':rec, 'frames':subset, 'sheet_path':path.as_posix()})
(dest/'contact_sheet_manifest.json').write_text(json.dumps(manifest,indent=2),encoding='utf-8')
print(f'Prepared {len(manifest)} sheets of {sum(len(v) for v in groups.values())} selected frames, not an exhaustive transcription of every saved frame.')
