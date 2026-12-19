from pathlib import Path
import json, csv

base=Path(__file__).resolve().parent
out=base/'tcu-review-20261003'
frames=json.loads((out/'additional_frame_readings.json').read_text(encoding='utf-8'))
ledger=list(csv.DictReader((out/'measurement_ledger.csv').open(encoding='utf-8-sig')))
def val(x):return '—' if x is None or x == '' else str(x)
def link(p,label):return f'[{label}](<{Path(p).as_posix()}>)'
def table(headers,rows):return '\n'.join(['| '+' | '.join(headers)+' |','| '+' | '.join(['---']*len(headers))+' |']+['| '+' | '.join(val(x).replace('|',' / ') for x in r)+' |' for r in rows])

text='''# Readable Subaru TCU sensor data

All currently transcribed data is consolidated in the full catalogue linked below: the original 92 observation rows, six user-reviewed frames, and a current table of 62 distinct reviewed frames. These collections overlap; they must not be added together as independent samples. This review inspected 57 selected frames plus five nearby frames, not every saved image. Unknown numbers remain blank in the CSV and appear as — here; a recorded zero remains zero.

## Front: B55-27 signal / 16 return

The table below includes every reviewed 5297 frame with readable vehicle speed. Speed and engine RPM come from Autel. Scope values for frames 160, 180, 280, 320, 360 and 400 incorporate user review; other readable fields are visual transcriptions. Same-speed rows are separate events. Probe reference and differential waveform remain unverified. Scope RMS and Fluke VAC are separate readings.

'''
rows=[]
for r in frames:
    if '5297' not in r['recording'] or r['speed'] is None:continue
    hz=r['scope_display_hz']
    if r['preferred_frequency_hz'] is not None:hz='148.6 or 168.6; unresolved'
    fluke=r['fluke_vac']
    if r['saved_frame']=='5297_000400.jpg':fluke='5.745 tentative'
    rows.append([link(r['frame_path'],f"{r['video_seconds']:.3f}s / {r['saved_frame']}"),r['speed'],r['engine_rpm'],fluke,r['scope_max_v'],r['scope_min_v'],r['scope_rms_v'],hz])
text+=table(['Frame','km/h','Engine rpm','Fluke VAC','Scope max V','Min V','RMS V','Displayed Hz'],rows)
text+='''

At 17 km/h, 168.6 Hz fits a simple interpolation better, but this does not establish what the instrument displayed. Both candidates remain recorded. At 28 km/h, “out of range” was clarified as the Fluke display being unavailable in the image; no meter OL measurement was established.

The newly reviewed preceding frame is **35 km/h, 943 engine RPM, 3.525 VAC at 119.065 s**. The following frames show 3.506, 3.419, 3.301 and 3.253 VAC with 943 RPM, but their vehicle-speed display is clipped. They cannot inherit 35 km/h from the earlier frame.

IMG_5306 contributes another 28 reviewed frames with CSV-associated speeds in **mph**, engine/turbine RPM and logged gear. Only this video has an associated logger CSV: 651 original rows. The full frame table includes its readable scope readings. Video/CSV matching assumes zero offset, with ±0.5 s association uncertainty plus display refresh; logger gaps remain unfilled.

Important unresolved 5306 observations:

- At approximately 36 mph, automatic frequency changes from 555.6 to 201.6 Hz in adjacent reviewed moments. These are retained as instrument display readings and excluded from a calibrated speed curve.
- At logged zero speed and Fluke 0.000 VAC, a nearly flat trace still has an automatic-frequency candidate around 147.69 Hz. That candidate is not accepted as a physical sensor frequency.
- Repeated +3.6 V maximum values occur with the trace reaching the upper screen boundary. Display/acquisition clipping is possible; a true sensor voltage ceiling is not established.
- Three Fluke re-reads conflict with previous transcriptions: frame 172, 1.485 versus 1.805 VAC; frame 348, 2.609 versus 2.698 VAC; frame 618, 0.223 versus 0.293 VAC. Numeric fields remain unknown and both candidates are preserved.

## Stationary resistance readings: provisionally front

These are the resistance readings requested as separate data, not tests using added resistors. All selected frames below show 0 km/h and a running engine. Connector isolation and pair identity are not visually established. Approximate spoken gear labels remain separate; no exact Park/Neutral/Drive/Reverse assignment is guessed.

'''
stationary=[]
for r in ledger:
    if r['section']!='Selected IMG_5298 instrument readings':continue
    data=json.loads(r['value'])
    if data.get('Mode')!='ohms':continue
    stationary.append([r['timestamp'],r['rpm'],r['fluke_value_raw']])
text+=table(['IMG_5298 video seconds','Engine rpm','Resistance display Ω'],stationary)
text+='''

Other selected stationary frames show 0.000 VAC at 0, 5.003, 20.010, 25.013 and 30.017 s. The transient OL at 50.027 s is followed by 573.9 Ω, so the recording does not establish a persistent open circuit. The 573.5–576.4 Ω readings were energized/isolation-unconfirmed; they cannot select an emulator resistor by themselves.

## Turbine: B55-1 / 2

| Available measurement | Reported condition | Limit |
| --- | --- | --- |
| 596 Ω | Key off, across 1/2 | Isolation not stated |
| 777.2 Hz; max +9 V; min −0.73 V; RMS 5.6 V | Scope CH1 to chassis, about 1200 engine RPM | Corrected user report; engine RPM is not turbine RPM; no assigned frame |
| 2.4–2.7 VAC | Across 1/2, engine running in Neutral | Separate measurement; no time match to scope report |

Turbine setup clarification: user reports pin 1/red as the changing waveform and pin 2/green as mostly flat with spikes, each measured relative to chassis. Preserve the observed green color; recovered TCM-end wiring labels B55-2 blue, with exact observed loom location unresolved. This clarification does not assign a historical A/B channel or exact turbine RPM. Detailed setup is recorded in `sensor_probe_setups.md` and `turbine_probe_setup.json`.

## Rear: B55-26 signal / 15 return

No verified rear electrical plot points are available. Logged rear speed is available, but it does not give voltage, waveform or frequency. The manual shows a powered three-wire sensor, including ignition supply at sensor terminal AT4-3, so its output interface requires separate characterization.

## Readiness

Front has enough evidence to plan a controlled bench signal-generator experiment. It does not yet have a calibrated replacement specification. The remaining decisive measurements are verified cycle spacing at known steady speeds, voltage/waveform between 27 and 16 with probe/reference and loading recorded, an isolated unpowered resistance measurement, and a bench check of the TCU's decoded speed and fault behavior.

We can move to turbine characterization while those front gaps remain open. Finalizing the shared Pico board requires the rear measurements too. No output circuit, firmware or PCB has been validated by this frame review.

## Full records and source images

'''
for p,label in [(out/'all_sensor_points.md','Full sensor catalogue, historical observations and source-linked tables'),(out/'front_frame_plot_points.csv','Current 62-frame CSV with units, provenance and uncertainty'),(out/'measurement_ledger.csv','Original 92-row observation ledger'),(out/'frame_review_queue.md','Frame links and remaining unresolved fields'),(out/'continuation_review.md','Manual review and bench plan')]:text+='- '+link(p,label)+'\n'
if (out/'speed_gap_alignment.md').exists():
    text+='\n\n## Speed context around gaps\n\n'+link(out/'speed_gap_alignment.md','Before/after speeds with timestamps and source references')+' are recorded for alignment. The current 62-frame CSV includes boundary speeds, source times and time distances. Unknown speeds remain unknown.\n'
(out/'readable_sensor_data_summary.md').write_text(text,encoding='utf-8')
progress_file=out/'frame_review_progress.json'
progress=json.loads(progress_file.read_text(encoding='utf-8'))
progress=[p for p in progress if p.get('review_id')!='consolidation-20261003']
progress.append(dict(review_id='consolidation-20261003',review_status='User requested autonomous consolidation of relevant readable data',reviewed_frame_records=62,recordings=['IMG_5297.Mp4','IMG_5306.Mp4'],data_file='additional_frame_readings.json',limits='Selected-frame review, not exhaustive. Blurred/candidate/conflicting readings are retained as uncertain; original ledger unchanged. No calibrated output specification established.'))
progress_file.write_text(json.dumps(progress,indent=2),encoding='utf-8')

# Integrity checks for this consolidation, not electrical validation.
assert len(frames)==62 and len(ledger)==92
assert all(Path(r['frame_path']).is_file() for r in frames)
assert len({r['saved_frame'] for r in frames})==62
assert next(r for r in frames if r['saved_frame']=='5297_000532.jpg')['speed']==0
assert next(r for r in frames if r['saved_frame']=='5306_000621.jpg')['fluke_vac']==0
assert all(r['fluke_vac'] is None for r in frames if r['saved_frame'] in ['5306_000172.jpg','5306_000348.jpg','5306_000618.jpg'])
assert next(r for r in frames if r['saved_frame']=='5297_000320.jpg')['scope_display_hz'] is None
assert next(r for r in frames if r['saved_frame']=='5306_000628.jpg')['speed'] is None
print('Summary saved; counts, frame paths, zero readings, conflicts and unknown frequency checked.')
