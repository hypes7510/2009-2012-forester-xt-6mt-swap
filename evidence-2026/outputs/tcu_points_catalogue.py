from pathlib import Path
import csv,json,re,collections

base=Path(__file__).resolve().parent
out=base/'tcu-review-20261003'
rows=list(csv.DictReader((out/'measurement_ledger.csv').open(encoding='utf-8-sig')))
matches=list(csv.DictReader((out/'5306_timepoint_recheck.csv').open(encoding='utf-8-sig')))

def link(path,label):return f'[{label}](<{Path(path).as_posix()}>)'
def cell(v):return ('—' if v is None or v == '' else str(v)).replace('|',' / ').replace('\n',' ')
def table(headers,records):return '\n'.join(['| '+' | '.join(headers)+' |','| '+' | '.join(['---']*len(headers))+' |']+['| '+' | '.join(cell(x) for x in r)+' |' for r in records])
def raw(r):return json.loads(r['value']) if r['value'].startswith('{') else {}
def framelabel(r):
    data=raw(r);p=re.search(r'<([^>]+)>',data['Picture']).group(1)
    return link(p,f"{float(r['timestamp']):.3f}s / {Path(p).stem}")
def pointid(i,r):return ('T' if r['sensor']=='turbine' else 'F')+f'{i+1:03d}'

intro='''# All available TCU sensor points

## Current decision

We have enough front-sensor evidence to plan a controlled one-channel signal-generator experiment and review the remaining frames. We do **not** yet have a calibrated electrical specification for a sensor replacement. That distinction lets bench learning begin without claiming the current measurements are conclusive.

The likely next characterization target is turbine, B55-1/2. It can add useful stationary observations while the remaining front-frame review continues. Rear B55-26/15 still needs its own measurements; its powered three-wire circuit must not be copied from front.

This catalogue contains all 92 observation rows in the saved ledger, grouped by source. A row is an observation, not necessarily an independent event: spoken and visual records may overlap. Original readings remain intact. `—` means missing, unreadable or unavailable, never zero. Scope fields are displayed/user-reported statistics, not validated waveform specifications. Engine RPM is not turbine RPM.

There are also **651 original logger samples**, containing front/rear speed in mph, engine/turbine rpm and other TCU data. They are not 651 analog sensor measurements. The 639+537+207 saved timed frames contain further possible readings that have not all been transcribed. The derived frame CSVs are indexes, not new vehicle recordings.

Front pair: B55-27 signal / 16 return. Turbine: B55-1 / 2. Rear: B55-26 / 15. Pair assignment in recordings remains user-reported; frames do not show the full probe-to-connector path. The existing review contains manual verification and the corrected B55-2 blue wire color.

## Front — earlier spoken readings, no established frame timestamp

Original speed units are retained. Similar speed does not make two moments the same sample. Uncertain numbers stay uncertain. These rows are not joined to the 5306 CSV.

'''
parts=[intro]; grouped=collections.defaultdict(list)
for i,r in enumerate(rows):grouped[r['section']].append((pointid(i,r),r))
sec='Front speed sensor: earlier standalone observations and verbal readings'
parts.append(table(['ID','Speed as reported','Engine rpm','Scope displayed Hz','Scope envelope / RMS','Fluke / other','Uncertainty'],[[pid,r['speed'],r['rpm'],r['scope_frequency_raw'],r['scope_value_raw'],r['fluke_value_raw'],r['uncertainty']] for pid,r in grouped[sec]]))
parts.append('''

## Front — 5306 spoken points

The historical speed/RPM associations below are explicitly retained as **superseded estimates**. Do not plot those pairs as exact under the current zero-offset ±0.5 s alignment. Spoken scope readings must first be matched to a specific frame; whole-second labels and LCD refresh can differ.

''')
sec='Front speed sensor: user-reported IMG_5306 timed readings'
parts.append(table(['ID','Spoken video time','Old speed / engine rpm association (superseded)','Scope readout as spoken','Fluke VAC as spoken','Uncertainty'],[[pid,r['timestamp'],raw(r).get('Earlier approximate CSV speed/RPM',''),r['scope_value_raw'],r['fluke_value_raw'],r['uncertainty']] for pid,r in grouped[sec]]))
parts.append('''

## Front — 5306 exact-frame checks

Speed, engine/turbine RPM and gear below are nearest **logged** samples to the target time. They are associated with the frame under zero offset ±0.5 s, with additional instrument refresh uncertainty. They are not direct shaft-speed measurements. Reported gear is the TCU's logged gear. The scope values have not been transcribed for this exact-frame table.

''')
fresh={r['timestamp']:(pid,r) for pid,r in grouped['5306 fresh frame check']}
records=[]
for m in matches:
    pid,r=fresh.get(m['frame_time_s'],('no fresh voltage row',{}));frame=Path(m['frame_path'])
    records.append([pid,link(frame,f"{float(m['frame_time_s']):.3f}s / {frame.stem}"),m['front_mph'],m['rear_mph'],m['engine_rpm'],m['turbine_rpm'],m['gear'],r.get('value','not transcribed'),m['front_mph_range_within_half_second']])
parts.append(table(['ID','Frame / video time','Front mph','Rear mph','Engine rpm','Turbine rpm','Gear','Fluke VAC','Front mph within ±0.5 s'],records))
parts.append('''

The four rows without a fresh voltage transcription (6, 19, 63 and 90 s targets) still have usable CSV associations. The 157 s frame is after the CSV ends; it has no contemporaneous CSV point. `1:23.x` remains an unknown fractional time and is not assigned a guessed frame. Logger gaps remain unfilled.

## Front — 5297 visual points, no CSV

Speed and engine RPM come from Autel displays. These are prior visual transcriptions, except the additional scope review below. Each linked frame is available for checking the missing fields.

''')
sec='Selected IMG_5297 instrument readings'
parts.append(table(['ID','Frame / video seconds','Speed km/h','Engine rpm','Fluke VAC','Scope displayed Hz','Notes'],[[pid,framelabel(r),r['speed'],r['rpm'],r['fluke_value_raw'],r['scope_frequency_raw'],raw(r).get('Reading notes','')] for pid,r in grouped[sec]]))
confirmation_file=out/'frame_review_confirmations.json'
if confirmation_file.exists():
    confirmations=json.loads(confirmation_file.read_text(encoding='utf-8'))
    for c in confirmations:
        if c.get('fluke_reading_quality'):
            c['fluke_across_pair_vac']='tentative '+str(c['fluke_across_pair_vac'])
    parts.append('\n\n### User-reviewed frame readings\n\nThese supplement the existing frame observations; they are not additional independent samples. Probe-to-pin mapping, ground clips and selected range remain unconfirmed. The earlier untimed 9 km/h / 1487 RPM report remains separate.\n\n'+table(['Recording / frame','Video seconds','Speed km/h','Engine rpm','Fluke VAC','Scope max V','Scope min V','Scope RMS V','Displayed Hz','Frequency ambiguity / inference','Source'],[[c['saved_frame'],c['video_seconds'],c['speed_kmh'],c['engine_rpm'],c['fluke_across_pair_vac'],c['scope_display_max_v'],c['scope_display_min_v'],c['scope_display_rms_v'],c['scope_display_frequency_hz'],c.get('frequency_preference_basis',''),c['source']] for c in confirmations]))
parts.append('''

## Front (provisional) — 5298 stationary visual points, no CSV

Autel displayed 0 km/h at these selected frames. Pair identity is provisional, based on context. Gear calls come from approximate speech transcription; the selector was not visually confirmed. All resistance displays below occurred with the engine running and isolation unconfirmed, so they are not isolated, unpowered coil resistance tests.

''')
additional_file=out/'additional_frame_readings.json'
additional=json.loads(additional_file.read_text(encoding='utf-8')) if additional_file.exists() else []
if additional:
    parts.append('''

## Consolidated frame review, 2026-10-03

The following **62 distinct frame records** consolidate 57 selected frames and five nearby frames inspected in this review. They overlap historical observations above and are not 62 new independent measurements. These are the current frame-specific transcriptions; uncertain candidate digits remain in the notes. Read the evidence/limits column before plotting. This is not an exhaustive transcription of all saved frames.

For 5306 only, speed/RPM/gear are CSV associations under the stated timing assumption. Scope automatic frequency and voltage statistics are displayed numbers, not validated waveform specifications. A frequency displayed with a nearly flat trace at logged zero speed is excluded from calibration. Several +3.6 V readings occur with the trace at the upper screen boundary; clipping or measurement limits are possible, not proven TCU clamping. Inconsistent extrema/RMS may reflect retained measurements or different acquisition windows; the cause is unresolved.

The old 5306 Fluke transcriptions at frames 172, 348 and 618 conflict with the fresh image review. Both candidates remain in notes and the current numeric field is blank. Do not select one silently. The 17 km/h frequency remains ambiguous; interpolation does not resolve the original digits.

''')
    for rec,unit in [('5297','km/h'),('5306','mph')]:
        parts.append('\n### '+rec+' — speed in '+unit+'\n\n'+table(['Frame / seconds','Speed '+unit,'Engine rpm','Turbine rpm (CSV)','Gear (CSV)','Fluke VAC','Scope max V','Scope min V','Scope RMS V','Displayed Hz','Evidence / limits'],[[link(r['frame_path'],f"{r['saved_frame']} / {r['video_seconds']:.3f}s"),r['speed'],r['engine_rpm'],r['turbine_rpm'],r['logged_gear'],r['fluke_vac'],r['scope_max_v'],r['scope_min_v'],r['scope_rms_v'],r['scope_display_hz'],r['evidence_type']+'; '+r['notes']] for r in additional if rec in r['recording']]))
    parts.append('\n\n- '+link(out/'front_frame_plot_points.csv','Download consolidated 62-frame table with provenance, units and uncertainty')+'\n')
    parts.append('\n\n## Front (provisional) — stationary readings continued\n\n')
sec='Selected IMG_5298 instrument readings'
parts.append(table(['ID','Frame / video seconds','Speed km/h','Engine rpm','Fluke display','Mode'],[[pid,framelabel(r),r['speed'],r['rpm'],r['fluke_value_raw'],raw(r).get('Mode','')] for pid,r in grouped[sec]]))
parts.append('''

Early scope baseline was previously read as roughly 0.8–0.9 V DC with 5 ms/div and CH1 2 V/div. That approximate baseline is not a speed-frequency point. A transient OL at 50.027 s is followed by 573.9 Ω at 51.528 s; the clip does not end with an established open-circuit fault.

## Turbine — all reported measurement sets

''')
parts.append(table(['ID','Measurement','Setup / condition','RPM / timestamp','Uncertainty'],[[pid,r['value'],r['probe_setup'],r['rpm']+'; timestamp not supplied',r['uncertainty']] for pid,r in grouped['turbine']]))
parts.append('''

No saved turbine frame or waveform has been assigned to those sets here. The 777.2 Hz correction comes from original user archive item 41. The associated ~1200 rpm is approximate engine RPM, not verified turbine RPM. The 596 Ω result was key-off; sensor isolation still needs confirmation.

Latest direct user setup clarification: turbine pin 1 (red) showed the waveform; pin 2 (user-observed green) was mostly flat with some spikes, measured relative to chassis. Historical channel A/B labels are not established by this clarification. The recovered diagram gives B55-2 blue at the TCM end; retain the observed green separately pending connector/loom identification. See `sensor_probe_setups.md` and `turbine_probe_setup.json`; do not import the front channel arrangement.

## Rear — no verified electrical plot points

No measured rear waveform, voltage/frequency curve or isolated sensor-resistance result is available. The logger contains rear-speed values, but those do not supply its electrical output specification or prove which pair was probed. The manual shows a separate ignition supply at rear sensor AT4-3. Do not apply front/turbine's coil-resistance range or output stage to rear.

## Separate front-sensor resistance data

The user clarified that “resistor combinations” meant the recorded resistance readings. Keep the 5298 stationary readings in the front-sensor section, with the pair assignment still provisional. The Park/Neutral/Drive/Reverse callouts need checking against individual frames/audio; do not distribute the readings among gears by guessing. The reviewed resistance frames show nonzero engine RPM, so they cannot be relabeled as key-off measurements. No additional clean front key-off/key-on pair has been established here. The 596 Ω key-off report belongs to turbine, not front.

For emulator design, the useful additional resistance check is one unpowered, isolated front-sensor measurement with the connector state recorded. Even a clean DC resistance does not establish the coil's inductance, the TCU input loading or the live waveform. The existing energized readings remain useful historical observations but cannot select an output resistance by themselves.

## What is needed before front replacement is calibrated

1. Verify frequency from cycle spacing on readable waveforms with a confirmed timebase, at low/medium/high steady speeds. Do not calibrate from automatic frequency readouts alone. Saved frames can help if cycles and settings are readable.
2. Establish the voltage **between 27 and 16**, including DC bias, waveform shape, polarity, amplitude and loading with the TCU connected. Separate wire-to-chassis statistics and across-pair VAC cannot reconstruct every differential detail.
3. Determine a valid independent speed reference, its timing and conversion to frequency. Whole-mph logger resolution and ±0.5 s alignment limit transient calibration.
4. Test a measured analog output interface into a controlled bench TCU setup and confirm decoded front speed, startup, low-speed dropout and DTC behavior. Pico digital GPIO alone is not the replacement signal.

These gaps are about the missing kinds of measurements, not simply needing more rows. Filling more screen readings can improve the catalogue without settling interface loading or protection.

The shared Pico board can ultimately include all three channels, with each output circuit chosen for its own measured signal. Validate one channel at a time before combining them. Continue front frame review; characterize turbine next; capture rear separately before finalizing the three-channel PCB.

## Source files

''')
for p,label in [(base/'TCU_project_evidence.md','Historical evidence'),(base/'TCU_project_conversation_archive.md','158-item conversation archive'),(out/'measurement_ledger.csv','Full 92-row ledger with original fields and source locations'),(out/'5306_timepoint_recheck.csv','5306 CSV associations'),(Path('C:/Users/<user>/Downloads/romraiderlog_20261002_193704.csv'),'Original 651-row logger CSV'),(out/'continuation_review.md','Manual review and engineering plan')]:parts.append('- '+link(p,label))
if (out/'speed_gap_alignment.md').exists():
    parts.append('\n\n## Speed context around gaps\n\n'+link(out/'speed_gap_alignment.md','Before/after speeds with timestamps and source references')+' are recorded for alignment. The current 62-frame CSV includes boundary speeds, source times and time distances. Unknown speeds remain unknown.\n')
(out/'all_sensor_points.md').write_text('\n'.join(parts),encoding='utf-8')

queue=[]
for m in matches:
    t=m['frame_time_s'];pid,r=fresh.get(t,('',{}))
    queue.append(dict(recording='5306',time_s=t,frame_path=m['frame_path'],known_fluke=r.get('value','not transcribed'),known_speed=f"front {m['front_mph']} / rear {m['rear_mph']} mph" if m['front_mph'] else 'after logger end',known_engine_rpm=m['engine_rpm'],known_turbine_rpm=m['turbine_rpm'],known_gear=m['gear'],fields_to_review='CH1 max/min/RMS/Hz; CH2 max/min/RMS; timebase/divisions; coupling/probe attenuation; cycle spacing; exact correspondence to spoken reading'+('; Fluke digits' if not r else ''),limits='connector path not visible; differential waveform not established; CSV association ±0.5 s'))
for sec,rec in [('Selected IMG_5297 instrument readings','5297'),('Selected IMG_5298 instrument readings','5298')]:
    for pid,r in grouped[sec]:
        data=raw(r);p=re.search(r'<([^>]+)>',data['Picture']).group(1)
        queue.append(dict(recording=rec,time_s=r['timestamp'],frame_path=p,known_fluke=r['fluke_value_raw']+' '+data.get('Mode','VAC'),known_speed=r['speed']+' km/h',known_engine_rpm=r['rpm'],known_turbine_rpm='',known_gear='not visually established',fields_to_review=('scope max/min/RMS/Hz, timebase/coupling/attenuation; unreadable speed/RPM/Fluke where present' if rec=='5297' else 'gear/selector if visible; probe connection; mode; scope DC baseline'),limits='no logger CSV; resistance in 5298 energized/isolation unconfirmed' if rec=='5298' else 'no logger CSV; some screens clipped/glare'))
current_frames={r['saved_frame']:r for r in additional}
for q in queue:
    current=current_frames.get(Path(q['frame_path']).name)
    if current:
        q['known_fluke']='unknown / candidate only' if current['fluke_vac'] is None else str(current['fluke_vac'])+' VAC'
        q['fields_to_review']='Reviewed: readable CH1 fields saved in consolidated table. Remaining: unresolved digits, CH2, probe mapping, cycle spacing and acquisition consistency; see per-frame notes.'
with (out/'frame_review_queue.csv').open('w',encoding='utf-8-sig',newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(queue[0]));w.writeheader();w.writerows(queue)
qtext='''# Frames to review together

56 selected frames are listed below. This is a starting queue, not every saved frame. Click a frame to see its original upright JPEG. If a digit remains unreadable, leave it blank and review neighboring images rather than borrowing a nearby point's value.

The six user-reviewed 5297 frames and the additional selected frames have now been incorporated into `all_sensor_points.md` and `front_frame_plot_points.csv`. The queue retains source links for checking unresolved fields; it does not mean their readable statistics still need transcription. Review 5306's 40–43 s neighborhood separately if resolving whole-second spoken labels.

For scope readings, confirm which channel's statistics are displayed. A blue flat-looking trace is not proof of chassis ground. A screenshot might give period/shape but does not reveal every probe connection or loading condition.

'''
for rec in ['5297','5306','5298']:
    qtext+='\n## '+rec+'\n\n'+table(['Video s / frame','Known speed','Engine rpm','Known Fluke','Still to check'],[[link(q['frame_path'],f"{float(q['time_s']):.3f} / {Path(q['frame_path']).stem}"),q['known_speed'],q['known_engine_rpm'],q['known_fluke'],q['fields_to_review']] for q in queue if q['recording']==rec])+'\n'
(out/'frame_review_queue.md').write_text(qtext,encoding='utf-8')
assert len(rows)==92 and len(queue)==56
assert all(Path(q['frame_path']).is_file() for q in queue)
print('92 observation rows catalogued; 56 review-frame links verified')
