from pathlib import Path
import csv, zipfile, io, json
from datetime import datetime
from pypdf import PdfReader
from PIL import Image, ImageDraw

root=Path(__file__).resolve().parent
out=root/'tcu-review-20261003'; out.mkdir(exist_ok=True)
archive=Path('X:/CARS/subie/USDM Forester FSM 2010.zip')
with zipfile.ZipFile(archive) as z:
    for name in z.namelist():
        if ('4ATdiag/5 ' in name or '4ATdiag/15 ' in name or 'WIRING SYSTEM SECTION/10 ' in name or 'WIRING SYSTEM SECTION/52 ' in name):
            dest=out/Path(name).name; dest.write_bytes(z.read(name))
            doc=PdfReader(dest)
            (dest.with_suffix('.txt')).write_text('\n'.join(f'\nPDF PAGE {i+1}\n'+p.extract_text() for i,p in enumerate(doc.pages)),encoding='utf-8')

rows=[]
for filename in ['TCU_project_evidence.md','5297-5298_review.md']:
    heading=''; header=None
    for lineno,line in enumerate((root/filename).read_text(encoding='utf-8-sig').splitlines(),1):
        if line.startswith('#'): heading=line.lstrip('# ').strip(); header=None
        if not line.startswith('|'): continue
        cells=[x.strip() for x in line.strip('|').split('|')]
        if all(set(x)<=set(' -:') for x in cells): continue
        if header is None: header=cells; continue
        if len(cells)!=len(header): continue
        record=dict(zip(header,cells))
        if not any(k in record for k in ['Fluke across pair','Fluke V AC across','Fluke V AC','Fluke display']): continue
        rows.append(dict(sensor='front (user-identified; 5298 provisional)',pair='B55 16/27 (manual confirmation pending)',timestamp=record.get('Video time',record.get('Video seconds',record.get('Source/condition','not supplied'))),speed=record.get('Speed',record.get('Speed km/h','')),speed_units='km/h' if 'Speed km/h' in record or '5298' in heading else 'see raw fields',rpm=record.get('Engine RPM',''),probe_setup='Fluke across pair per user; scope reference not independently confirmed',value=json.dumps(record,ensure_ascii=False),uncertainty=record.get('Status',record.get('Review status',record.get('Reading notes','prior review; not freshly visually checked'))),source=f'{filename}:{lineno}',evidence_type='user-reported' if 'verbal' in line.lower() or 'timed readings' in heading.lower() else 'prior visual transcription',section=heading))
for value,setup,note in [('596 ohms','key off, across B55 1/2','user-reported; connector isolation not stated here'),('777.2 Hz; max 9 V; min -0.73 V; RMS 5.6 V','scope CH1 to chassis','corrected frequency in archive item 41; ~1200 engine RPM is approximate'),('2.4–2.7 V AC','Fluke across B55 1/2, engine running Neutral','separate observation')]:
    rows.append(dict(sensor='turbine',pair='B55 1/2',timestamp='not supplied',speed='',speed_units='',rpm='~1200 only for scope observation' if 'Hz' in value else '',probe_setup=setup,value=value,uncertainty=note,source='TCU_project_evidence.md; conversation archive items 40–43 for frequency correction',evidence_type='user-reported',section='turbine'))
with Path('C:/Users/<user>/Downloads/romraiderlog_20261002_193704.csv').open() as f: logged=list(csv.DictReader(f))
t0=datetime.strptime(logged[0]['Time'],'%H:%M:%S.%f')
for r in logged:r['elapsed']=(datetime.strptime(r['Time'],'%H:%M:%S.%f')-t0).total_seconds()
with (root/'5306-video/5306_frames_with_csv.csv').open() as f:frames=list(csv.DictReader(f))
times=[6,19,40,41,42,43,58,59,60,61,62,63,82,83,85,86,87,90,105,106,107,108,109,135.832,140.835,154.593,155.343,157]
matches=[]
for t in times:
    fr=min(frames,key=lambda x:abs(float(x['video_seconds_exact'])-t))
    r=min(logged,key=lambda x:abs(x['elapsed']-t)); window=[x for x in logged if abs(x['elapsed']-t)<=.5]
    matches.append(dict(video_target_s=t,frame_time_s=fr['video_seconds_exact'],frame_path=fr['frame_path'],csv_elapsed_s=r['elapsed'],csv_time=r['Time'],front_mph=r['Front Wheel Speed (mph)'],rear_mph=r['Rear Wheel Speed (mph)'],engine_rpm=r['Engine Speed (rpm)'],turbine_rpm=r['Turbine Revolution Speed (rpm)'],gear=r['Gear Position (gear)'],front_mph_range_within_half_second=f"{min(int(x['Front Wheel Speed (mph)']) for x in window)}–{max(int(x['Front Wheel Speed (mph)']) for x in window)}" if window else 'NO SAMPLES',alignment='zero offset assumed ±0.5 s; display latency additional',source='original logger CSV, nearest sample; not physical probe identification'))
with (out/'5306_timepoint_recheck.csv').open('w',newline='',encoding='utf-8-sig') as f:
    w=csv.DictWriter(f,fieldnames=list(matches[0]));w.writeheader();w.writerows(matches)
for batch in range(4):
    subset=matches[batch*7:(batch+1)*7]
    sheet=Image.new('RGB',(1400,420*4),'white');d=ImageDraw.Draw(sheet)
    for j,r in enumerate(subset):
        im=Image.open(r['frame_path']);im.thumbnail((680,380));x=(j%2)*700;y=(j//2)*420;sheet.paste(im,(x,y+30));label=f"{r['front_mph']} mph / {r['engine_rpm']} rpm" if r['video_target_s']<=logged[-1]['elapsed'] else 'AFTER LOGGER END';d.text((x+5,y+5),f"target {r['video_target_s']} s / frame {r['frame_time_s']} / {label}",fill='black')
    sheet.save(out/f'5306_contact_{batch+1}.jpg')
fresh={40:'3.465',41:'3.074',42:'2.490',43:'1.805',58:'3.111',59:'2.859',60:'2.521',61:'2.161',62:'1.853',82:'3.436',83:'3.216',85:'2.783',86:'2.618',87:'2.698',105:'6.000',106:'6.181',107:'6.153',108:'6.076',109:'5.893',135.832:'0.308',140.835:'0.026',154.593:'0.293',155.343:'0.000',157:'0.000'}
for r in matches:
    if r['video_target_s'] not in fresh:continue
    rows.append(dict(sensor='front (user-identified)',pair='B55 16/27 (manual confirms pair; physical wiring still user-reported)',timestamp=r['frame_time_s'],speed=r['front_mph'],speed_units='mph (CSV nearest target second)',rpm=r['engine_rpm'],probe_setup='Fluke display; across pair per user, probe path not visible',value=fresh[r['video_target_s']]+' V AC',uncertainty='fresh visual reading; CSV association ±0.5 s plus instrument refresh; separate from verbal sample',source=r['frame_path']+'; original CSV '+r['csv_time'],evidence_type='visually observed + CSV-logged association',section='5306 fresh frame check'))
for r in rows:
    if r['section']=='Selected IMG_5298 instrument readings':
        r['speed']='0';r['speed_units']='km/h (prior visual review)';r['probe_setup']='Fluke mode as recorded; engine running, isolation unconfirmed; resistance is not isolated coil resistance'
    r['rpm_units']='engine rpm; approximate/uncertain text preserved'
    r['timestamp_units']='video seconds or original time notation; blank/not supplied remains unknown'
    if r['value'].startswith('{'):
        fields=json.loads(r['value']);r['fluke_value_raw']=fields.get('Fluke across pair',fields.get('Fluke V AC across',fields.get('Fluke V AC',fields.get('Fluke display',''))));r['scope_value_raw']=fields.get('Scope readout as reported',fields.get('Scope envelope/RMS as reported',''));r['scope_frequency_raw']=fields.get('Scope frequency',fields.get('Scope displayed Hz',''))
    else:r['fluke_value_raw']='';r['scope_value_raw']='';r['scope_frequency_raw']=''
    if r['section']=='Front speed sensor: user-reported IMG_5306 timed readings':
        r['speed_units']='mph; historical approximate CSV association superseded by recheck'
    if r['evidence_type']=='visually observed + CSV-logged association' and float(r['timestamp'])>logged[-1]['elapsed']:
        r['speed']='';r['rpm']='';r['evidence_type']='visually observed';r['uncertainty']='frame is after logger end; no simultaneous CSV association'
for r in matches:
    r['match_status']='nearest sample under provisional alignment'
    if r['video_target_s']>logged[-1]['elapsed']:
        r['match_status']='after original logger end; no contemporaneous sample'
        for k in ['csv_elapsed_s','csv_time','front_mph','rear_mph','engine_rpm','turbine_rpm','gear','front_mph_range_within_half_second']:r[k]=''
with (out/'5306_timepoint_recheck.csv').open('w',newline='',encoding='utf-8-sig') as f:
    w=csv.DictWriter(f,fieldnames=list(matches[0]));w.writeheader();w.writerows(matches)
with (out/'measurement_ledger.csv').open('w',newline='',encoding='utf-8-sig') as f:
    w=csv.DictWriter(f,fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
with zipfile.ZipFile('C:/Users/<user>/Downloads/Downloads.zip') as z:
    png=[n for n in z.namelist() if n.lower().endswith('.png')]
    (out/'zip_inventory.json').write_text(json.dumps(dict(source='C:/Users/<user>/Downloads/Downloads.zip',png_count=len(png),source_identity='5306 per user, despite 5297 filename prefix',entries=png),indent=2),encoding='utf-8')
print(f'{len(rows)} ledger rows; {len(logged)} original CSV rows; {len(matches)} time points')
