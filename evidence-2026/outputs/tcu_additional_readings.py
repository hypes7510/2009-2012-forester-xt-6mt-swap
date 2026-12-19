from pathlib import Path
import csv, json, re

base = Path(__file__).resolve().parent
out = base / 'tcu-review-20261003'
ledger = list(csv.DictReader((out/'measurement_ledger.csv').open(encoding='utf-8-sig')))
confirmed = {c['saved_frame']:c for c in json.loads((out/'frame_review_confirmations.json').read_text(encoding='utf-8'))}
logged = {Path(r['frame_path']).name:r for r in csv.DictReader((out/'5306_timepoint_recheck.csv').open(encoding='utf-8-sig'))}
frame_csv = {r['frame_filename']:r for r in csv.DictReader((base/'5306-video/5306_frames_with_csv.csv').open(encoding='utf-8-sig'))}
times = {}
for rec in ['5297','5306']:
    manifest = 'precise_frame_manifest.csv' if rec == '5306' else 'frame_manifest.csv'
    for r in csv.DictReader((base/f'{rec}-video/{manifest}').open(encoding='utf-8-sig')):
        times[r['filename']] = float(r['video_seconds'])

# Full-size images or labelled sheets inspected on 2026-10-03. None are new user confirmations.
# idx, Autel km/h, engine rpm, Fluke VAC, max V, min V, RMS V, displayed Hz, notes
early = [
 (0,26,1413,2.902,5.6,-3.7,3.1,None,'CH1 ON, DC, X1; 5 ms/div, CH1 2 V/div visible; frequency dashes.'),
 (20,None,None,None,None,None,None,None,'Fluke candidate 2.916 VAC; glare prevents exact transcription; Autel speed/RPM clipped.'),
 (40,27,1509,None,None,None,None,None,'Meter clipped/glare; scope obscured.'),
 (160,9,1143,1.463,None,None,None,None,'User-confirmed scope values applied separately.'),
 (180,22,1620,2.813,None,None,None,None,'User-confirmed scope values applied separately.'),
 (200,35,1250,2.651,None,None,None,None,'Autel reads 35 km/h, not a guessed association to an earlier verbal 25 km/h point.'),
 (220,13,1448,1.440,None,None,None,None,'Scope statistics partly hidden by glare; waveform and 5 ms/div, 2 V/div, DC, X1 settings visible.'),
 (240,21,None,None,None,None,None,None,'Engine RPM candidate 1626; meter partly clipped; scope statistics obscured.'),
 (260,25,1469,2.910,None,None,None,None,'Scope statistics hidden by finger/reflections; DC and X1 visible.'),
 (280,27,1538,2.985,None,None,None,None,'User-confirmed scope values applied separately.'),
 (300,16,750,None,None,None,None,None,'Meter out of view; scope statistics obscured.'),
 (320,17,1028,None,None,None,None,None,'User-confirmed voltage values and two frequency candidates applied separately.'),
 (340,24,1792,3.109,None,None,None,None,'Finger covers scope statistics; frequency not transcribed.'),
 (360,28,1573,None,None,None,None,None,'User-confirmed readings for frames 358-362 applied separately.'),
 (380,32,1855,None,6.4,-4.6,3.8,280.2,'Fluke display partly clipped; no exact meter reading. Visual scope values, not user-confirmed.'),
 (400,56,2936,None,None,None,None,None,'User-confirmed scope fields applied separately; Fluke remains tentative.'),
 (420,61,2110,None,7.1,-7.6,6.0,None,'Frequency dashes. Fluke out of image.'),
 (440,None,None,None,None,None,None,None,'Motion blur; speed candidate 67 km/h and RPM candidate 4092 not accepted as exact; scope text not reliable.'),
 (460,63,1330,None,7.1,-7.7,5.9,None,'Fluke clipped: visible suffix 5.50, possible 5.550 VAC, remains unknown. Frequency dashes. Speed is 63 km/h.'),
 (476,35,943,3.525,None,None,None,None,'Scope glare; separate observation from frame 480, not a speed fill for frame 480.'),
 (480,None,943,3.253,None,None,None,None,'User skipped scope review; retained readable meter and RPM.'),
 (500,None,None,2.431,None,None,None,None,'Speed/RPM clipped; scope glare.'),
 (520,None,None,None,None,None,None,None,'Fluke candidate 0.811 VAC partially hidden by reflection; scope and Autel unavailable.'),
 (527,None,None,0.375,None,None,None,None,'Autel values and scope statistics unreadable.'),
 (528,None,None,0.277,None,None,None,None,'Autel values and scope statistics unreadable.'),
 (529,None,None,0.188,None,None,None,None,'Autel values and scope statistics unreadable.'),
 (530,2,None,0.016,None,None,None,None,'Engine digits blurry; scope unreadable; no frequency inferred.'),
 (531,0,669,0.025,None,None,None,None,'Stop displayed on Autel; scope obscured.'),
 (532,0,669,0.000,None,None,None,None,'Stop displayed on Autel; meter zero; scope obscured.'),
 (477,None,943,3.506,None,None,None,None,'Neighbor before frame 480; speed clipped, scope glare.'),
 (478,None,943,3.419,None,None,None,None,'Neighbor before frame 480; speed clipped, scope glare.'),
 (479,None,943,3.301,None,None,None,None,'Neighbor before frame 480; speed clipped, scope glare.'),
 (501,None,None,2.314,None,None,None,None,'Neighbor after frame 500; speed/RPM unavailable, scope glare.'),
 (502,None,None,2.260,None,None,None,None,'Neighbor after frame 500; speed/RPM unavailable, scope glare.'),
]
# idx, scope max V, min V, RMS V, auto Hz, notes. Fluke baseline retained from exact-frame ledger.
later = [
 (24,.350,-.300,.3161,None,'Scope reads 350.0/-300.0 mV and RMS 316.1 mV while yellow trace spans several divisions: statistics/waveform consistency unresolved. Fluke candidate 1.346 VAC; refresh/blur, left unknown.'),
 (76,None,None,None,None,'Motion blur; Fluke candidate 4.371 VAC, scope fields unresolved.'),
 (160,3.6,-4.4,3.3,None,'Frequency dashes; yellow trace reaches upper screen boundary.'),
 (164,3.6,-4.4,3.3,None,'Frequency dashes; yellow trace reaches upper screen boundary.'),
 (168,3.6,-4.4,2.9,74.63,'Displayed automatic Hz is suspect; upper trace reaches screen boundary.'),
 (172,2.7,-2.5,1.4,120.2,'Fluke re-read candidate 1.485 VAC disagrees with saved 1.805 VAC; retain both and leave numeric Fluke unknown pending review.'),
 (232,3.6,-4.4,3.2,None,'Frequency dashes; upper trace reaches screen boundary.'),
 (236,3.6,-4.6,3.0,None,'Scope digits visually transcribed with motion blur; frequency unresolved.'),
 (240,None,None,None,None,'Scope statistics motion-blurred; do not borrow values from frame 236 or 244.'),
 (244,3.6,-4.0,2.6,195.7,'Displayed automatic Hz only; no cycle-spacing calibration.'),
 (248,3.2,-3.2,2.0,152.8,'Displayed automatic Hz only; no cycle-spacing calibration.'),
 (252,2.8,-2.8,1.8,130.9,'Motion blur; scope numbers tentative visual transcription; Fluke reads 1.362 VAC.'),
 (328,3.6,-4.4,3.4,None,'Frequency dashes; upper trace reaches screen boundary.'),
 (332,3.6,-4.8,3.2,253.2,'Displayed automatic Hz visually transcribed; upper trace reaches screen boundary.'),
 (340,3.6,-4.6,2.9,None,'Hz candidate 168.5 partly covered by reflection; leave exact frequency unknown.'),
 (344,3.6,-4.6,2.9,168.5,'Displayed automatic Hz tentative because motion blur; not calibrated.'),
 (348,3.6,-4.1,2.7,202.7,'Fluke re-read 2.609 VAC disagrees with saved 2.698 VAC; preserve both, numeric unknown pending review.'),
 (360,3.6,-4.4,2.9,220.8,'Fluke candidate 2.834 or 2.934 VAC; blur prevents exact transcription.'),
 (420,None,None,None,None,'High-speed scope statistics motion-blurred; waveform reaches screen boundary.'),
 (424,3.6,-4.4,4.0,None,'Frequency candidate 210.6 Hz partly hidden by glare; upper trace reaches screen boundary.'),
 (428,3.6,-4.4,4.0,555.6,'Displayed automatic Hz only; waveform reaches upper boundary.'),
 (432,3.6,-4.4,4.0,201.6,'Displayed automatic Hz only; waveform reaches upper boundary.'),
 (436,3.6,-4.4,4.0,201.6,'Actual frame still shows 201.6 Hz; do not copy spoken 526.3 Hz from another moment.'),
 (543,.850,-.850,None,None,'Scope RMS/frequency under glare; trace lacks a complete visible repeating cycle.'),
 (563,.050,-.050,.0643,None,'Nearly flat trace plus isolated spike; displayed RMS exceeds stated extrema magnitude, so statistics consistency unresolved.'),
 (618,1.1,-1.0,.5438,7.62,'Nearly flat trace; logger speed 0 mph (within half-second range 0-1). Fluke re-read candidate .223 VAC disagrees with saved .293; keep both pending review.'),
 (621,1.1,-1.0,.5438,None,'Flat-looking trace and Fluke .000 at logged zero speed. Auto-Hz candidate about 147.69; no accepted physical frequency. Voltage statistics may be retained/stale.'),
 (628,None,None,None,None,'Scope dark/unreadable; after logger ends; Fluke .000.'),
]
existing_fluke = {}
for r in ledger:
    if r['section']=='5306 fresh frame check':
        # Lookup via exact time rather than guessed spoken labels.
        existing_fluke[r['timestamp']] = r['value']

records=[]
def base_record(rec,idx):
    name=f'{rec}_{idx:06d}.jpg'
    path=base/f'{rec}-video/timed_frames/{name}'
    assert path.is_file()
    return dict(sensor='front',pair='B55-27/16, user-reported connection',recording=f'IMG_{rec}.Mp4',saved_frame=name,video_seconds=times[name],frame_path=path.as_posix(),speed=None,speed_units='km/h' if rec=='5297' else 'mph',engine_rpm=None,turbine_rpm=None,logged_gear=None,fluke_vac=None,scope_max_v=None,scope_min_v=None,scope_rms_v=None,scope_display_hz=None,preferred_frequency_hz=None,frequency_status='Unknown; never substitute zero',evidence_type='visually observed; assistant transcription, not user confirmation',measurement_setup='Fluke across pair per user; scope reference/probe mapping unverified',notes='',alignment='No logger CSV' if rec=='5297' else 'Nearest CSV association under zero offset +/-0.5 s; LCD refresh additional; logger gaps unfilled')
for idx,speed,rpm,fluke,mx,mn,rms,hz,notes in early:
    r=base_record('5297',idx)
    r.update(speed=speed,engine_rpm=rpm,fluke_vac=fluke,scope_max_v=mx,scope_min_v=mn,scope_rms_v=rms,scope_display_hz=hz,notes=notes)
    if r['saved_frame'] in confirmed:
        c=confirmed[r['saved_frame']]
        for key,ckey in [('scope_max_v','scope_display_max_v'),('scope_min_v','scope_display_min_v'),('scope_rms_v','scope_display_rms_v'),('scope_display_hz','scope_display_frequency_hz')]:r[key]=c[ckey]
        r['evidence_type']='Mixed: scope user-confirmed; other fields see source confirmation record'
        r['notes']+=' '+c['limits']
        r['preferred_frequency_hz']=c.get('frequency_preferred_candidate_hz')
        if r['preferred_frequency_hz']:
            r['notes']+=' Candidates 148.6 / 168.6 Hz; 168.6 preferred only by interpolation, not accepted observed frequency.'
        if c.get('fluke_reading_quality'):
            r['notes']+=' Fluke candidate 5.745 VAC; tentative leading digit affected by glare.'
            r['fluke_vac']=None
    if r['scope_display_hz'] is not None:r['frequency_status']='Displayed Hz only; calibration unverified'
    records.append(r)
for idx,mx,mn,rms,hz,notes in later:
    r=base_record('5306',idx)
    m=logged[r['saved_frame']]
    for key,src in [('speed','front_mph'),('engine_rpm','engine_rpm'),('turbine_rpm','turbine_rpm'),('logged_gear','gear')]:
        r[key]=float(m[src]) if m[src] else None
    if r['video_seconds']>156:r['notes']='After logger end. '
    baseline=existing_fluke.get(m['frame_time_s'])
    if baseline:r['fluke_vac']=float(re.search(r'[0-9]+(?:\.[0-9]+)?',baseline).group())
    if idx==252:r['fluke_vac']=1.362
    if idx in [172,348,618]:r['fluke_vac']=None
    r.update(scope_max_v=mx,scope_min_v=mn,scope_rms_v=rms,scope_display_hz=hz,notes=r['notes']+notes)
    r['evidence_type']='Mixed: scope visually observed; speed/RPM/gear CSV-associated; Fluke prior exact-frame transcription unless noted'
    if hz is not None:r['frequency_status']='Displayed automatic Hz; excluded from calibrated speed curve'
    r['notes']+=' Scope shows CH1 1 V/div and 5 ms/div where legible; numeric statistics are display fields, not validated sensor envelope.'
    records.append(r)
records.sort(key=lambda r:(r['recording'],r['video_seconds']))
(out/'additional_frame_readings.json').write_text(json.dumps(records,indent=2,ensure_ascii=False),encoding='utf-8')
with (out/'front_frame_plot_points.csv').open('w',encoding='utf-8-sig',newline='') as f:
    w=csv.DictWriter(f,fieldnames=records[0].keys());w.writeheader();w.writerows(records)
assert len(records)==62
assert len({(r['recording'],r['saved_frame']) for r in records})==62
assert all(r['speed_units']=='km/h' if '5297' in r['recording'] else r['speed_units']=='mph' for r in records)
print('Saved 62 source-linked frame records; uncertainty and mixed provenance retained; original 92-row ledger unchanged.')
# Preserve the user's before/after speed context when rebuilding the frame table.
import runpy
runpy.run_path(str(base/'tcu_speed_alignment.py'), run_name='__main__')
