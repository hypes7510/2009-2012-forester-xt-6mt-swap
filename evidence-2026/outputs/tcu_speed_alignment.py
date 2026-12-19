from pathlib import Path
from datetime import datetime
from bisect import bisect_left, bisect_right
import csv, json, statistics

base=Path(__file__).resolve().parent
out=base/'tcu-review-20261003'
source=Path('C:/Users/<user>/Downloads/romraiderlog_20261002_193704.csv')
raw=list(csv.DictReader(source.open(encoding='utf-8-sig')))
start=datetime.strptime(raw[0]['Time'],'%H:%M:%S.%f')
samples=[]
for i,r in enumerate(raw,1):
    samples.append(dict(time=round((datetime.strptime(r['Time'],'%H:%M:%S.%f')-start).total_seconds(),3),row=i,clock=r['Time'],front=float(r['Front Wheel Speed (mph)']),rear=float(r['Rear Wheel Speed (mph)']),engine=float(r['Engine Speed (rpm)']),turbine=float(r['Turbine Revolution Speed (rpm)']),gear=r['Gear Position (gear)']))
times=[r['time'] for r in samples]
frames=json.loads((out/'additional_frame_readings.json').read_text(encoding='utf-8'))
early=[r for r in frames if '5297' in r['recording']]
known=[r for r in early if r['speed'] is not None]
context_keys=['speed_before','speed_before_time_s','speed_before_distance_s','speed_before_source','speed_after','speed_after_time_s','speed_after_distance_s','speed_after_source','speed_context_units','speed_context_limits']
for r in frames:
    t=r['video_seconds']
    before=after=None
    if '5297' in r['recording']:
        r['speed_source']='Autel display in IMG_5297 frame; unknown where clipped/unreadable. No CSV assigned.'
        r['engine_rpm_source']='Autel display in IMG_5297 frame; unknown where clipped/unreadable.'
        left=[k for k in known if k['video_seconds']<t]
        right=[k for k in known if k['video_seconds']>t]
        if left:before=dict(speed=left[-1]['speed'],time=left[-1]['video_seconds'],source=left[-1]['saved_frame'])
        if right:after=dict(speed=right[0]['speed'],time=right[0]['video_seconds'],source=right[0]['saved_frame'])
        limits='Nearest readable speed among selected reviewed frames of this recording, not necessarily the adjacent video frame. Interior speeds remain unknown; no interpolation or monotonicity assumed.'
    else:
        r['speed_source']='Original romraiderlog_20261002_193704.csv, nearest sample under provisional time alignment; no Autel value taken from the picture.'
        r['engine_rpm_source']='Original romraiderlog_20261002_193704.csv, nearest sample under provisional time alignment.'
        lo=bisect_left(times,t)-1
        hi=bisect_right(times,t)
        if lo>=0:before=dict(speed=samples[lo]['front'],time=times[lo],source=f"original CSV row {samples[lo]['row']} / {samples[lo]['clock']}")
        if hi<len(samples):after=dict(speed=samples[hi]['front'],time=times[hi],source=f"original CSV row {samples[hi]['row']} / {samples[hi]['clock']}")
        limits='Logged front speed immediately before/after provisional video time under zero offset; alignment +/-0.5 s plus LCD refresh. Brackets do not determine speed inside gaps.'
        if t>times[-1]:limits+=' After logger ends; before-speed is historical context only, not a contemporaneous measurement.'
    for label,s in [('before',before),('after',after)]:
        r[f'speed_{label}']=s['speed'] if s else None
        r[f'speed_{label}_time_s']=s['time'] if s else None
        r[f'speed_{label}_distance_s']=round(abs(t-s['time']),6) if s else None
        r[f'speed_{label}_source']=s['source'] if s else None
    r['speed_context_units']=r['speed_units']
    r['speed_context_limits']=limits

gaps=[]
for a,b in zip(samples,samples[1:]):
    duration=round(b['time']-a['time'],3)
    if duration<=1:continue
    gaps.append(dict(kind='logger missing samples',recording='IMG_5306.Mp4',speed_units='mph',before_time_s=a['time'],after_time_s=b['time'],duration_s=duration,before_front_speed=a['front'],after_front_speed=b['front'],before_rear_speed=a['rear'],after_rear_speed=b['rear'],before_engine_rpm=a['engine'],after_engine_rpm=b['engine'],before_turbine_rpm=a['turbine'],after_turbine_rpm=b['turbine'],before_gear=a['gear'],after_gear=b['gear'],before_source=f"original CSV row {a['row']} / {a['clock']}",after_source=f"original CSV row {b['row']} / {b['clock']}",limits='No samples inside this interval. Video times provisional under zero offset +/-0.5 s; no interpolation.'))

unknown_runs=[]
run=[]
for r in early+[None]:
    if r is not None and r['speed'] is None:run.append(r);continue
    if not run:continue
    first,last=run[0],run[-1]
    unknown_runs.append(dict(first=first,last=last,frames=[k['saved_frame'] for k in run]))
    run=[]

def v(x):return '—' if x is None else f'{x:g}' if isinstance(x,(int,float)) else str(x)
def table(headers,rows):return '\n'.join(['| '+' | '.join(headers)+' |','| '+' | '.join(['---']*len(headers))+' |']+['| '+' | '.join(v(x) for x in row)+' |' for row in rows])
def link(path,label):return f'[{label}](<{Path(path).as_posix()}>)'
text='''# Speed before and after data gaps

The current 62-frame CSV now includes before/after speed, timestamp, time distance, source and units for every reviewed frame. These provide alignment clues for missing or obscured scope/Fluke/speed fields. Original speed fields remain unchanged. A bracket is context, not a filled-in value or proof that speed stayed between its endpoints.

**Recording identification:** the scope/Fluke pictures without an Autel device are from CSV-linked **IMG_5306**. Their speed and RPM come from the logger, not the picture. **IMG_5297** is the separate recording with an Autel device; its 35 → 2 km/h endpoints do not apply to the 5306 pictures. Every current frame row now explicitly identifies its speed and engine-RPM source.

**User clarification:** the dark footage without the Autel was recorded at a different time/test session. Its timeline stays separate from the Autel footage. Similar frame numbers, elapsed times, speeds or voltages do not establish a shared event across those sessions. Speed/RPM alignment for the dark footage uses its corresponding CSV only; the video-to-CSV timing assumption remains provisional.

## Actual gaps in the 5306 logger

Each boundary below is the last recorded sample before a missing interval and the first recorded sample after it. Speeds are mph. Times are logger elapsed seconds; corresponding video times assume zero offset with ±0.5 s uncertainty plus instrument refresh. Rear speed, engine/turbine RPM and gear boundaries are also saved in the gap CSV.

'''
text+=table(['Before s','After s','Missing interval s','Front mph before → after','Rear mph before → after','Engine rpm before → after','CSV rows'],[[g['before_time_s'],g['after_time_s'],g['duration_s'],f"{v(g['before_front_speed'])} → {v(g['after_front_speed'])}",f"{v(g['before_rear_speed'])} → {v(g['after_rear_speed'])}",f"{v(g['before_engine_rpm'])} → {v(g['after_engine_rpm'])}",g['before_source']+' → '+g['after_source']] for g in gaps])
text+='''

## Unreadable speed runs among selected 5297 frames

These are runs in the reviewed selection, not established recording gaps. Other video frames may contain additional readings. Speed is km/h from Autel; source frame links identify the nearest readable selected point on each side. The unknown speeds remain unknown. The same endpoint speed does not prove constant speed throughout a run.

'''
rows=[]
for run in unknown_runs:
    a,b=run['first'],run['last']
    def anchor(r,side):
        name=r[f'speed_{side}_source']
        if name is None:return '—'
        return link(base/'5297-video/timed_frames'/name,f"{v(r[f'speed_{side}'])} km/h at {v(r[f'speed_{side}_time_s'])} s / {name}")
    rows.append([f"{a['video_seconds']:.3f}–{b['video_seconds']:.3f} s",', '.join(run['frames']),anchor(a,'before'),anchor(b,'after')])
text+=table(['Unclear speed times','Reviewed frames','Readable speed before','Readable speed after'],rows)
text+=f'''\n\n## End of logger coverage\n\nThe last original logger sample is at **{times[-1]:.3f} s**, front **{v(samples[-1]['front'])} mph**, rear **{v(samples[-1]['rear'])} mph**. The 5306 frame at 157.095 s is later than that; there is no after-speed sample. Its prior zero-speed sample is historical context only.\n\n'''
text+='- '+link(out/'front_frame_plot_points.csv','62-frame table with before/after speed context')+'\n'
text+='- '+link(out/'logger_speed_gap_boundaries.csv','Logger gap boundaries, RPM, gear and source rows')+'\n'
(out/'speed_gap_alignment.md').write_text(text,encoding='utf-8')
(out/'additional_frame_readings.json').write_text(json.dumps(frames,indent=2,ensure_ascii=False),encoding='utf-8')
with (out/'front_frame_plot_points.csv').open('w',encoding='utf-8-sig',newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(frames[0]));w.writeheader();w.writerows(frames)
with (out/'logger_speed_gap_boundaries.csv').open('w',encoding='utf-8-sig',newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(gaps[0]));w.writeheader();w.writerows(gaps)
# Re-running adds one idempotent link to each existing main document.
marker='\n\n<!-- speed-gap-context -->'
for name in ['all_sensor_points.md','readable_sensor_data_summary.md']:
    p=out/name
    body=p.read_text(encoding='utf-8').split(marker)[0]
    p.write_text(body+marker+'\n\n## Speed context around gaps\n\n'+link(out/'speed_gap_alignment.md','Before/after speeds with timestamps and source references')+' are now recorded for alignment. The 62-frame CSV includes speed_before / speed_after, source times and distances for each reviewed frame. Unknown speeds remain unknown. **Scope/Fluke-only IMG_5306 pictures use CSV speed/RPM; the Autel-based 35 → 2 km/h endpoints belong to the separate IMG_5297 recording.** Explicit speed_source and engine_rpm_source fields identify each source.\n',encoding='utf-8')

assert len(samples)==651 and len(gaps)==3 and len(frames)==62
assert all(r['speed'] is None for r in frames if r['saved_frame'] in ['5297_000480.jpg','5297_000500.jpg','5306_000628.jpg'])
assert all(r['speed_before_time_s'] is None or r['speed_before_time_s']<r['video_seconds'] for r in frames)
assert all(r['speed_after_time_s'] is None or r['speed_after_time_s']>r['video_seconds'] for r in frames)
print(json.dumps(dict(logger_gap_boundaries=gaps,unreadable_speed_runs=len(unknown_runs),context_added_to_frames=len(frames)),indent=2))
