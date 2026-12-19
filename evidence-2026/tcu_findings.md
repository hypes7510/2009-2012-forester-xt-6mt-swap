# Subaru TCU project findings

Updated: December 7, 2026, America/Los_Angeles.

This summarizes the engineering work in this chat and the preserved project evidence. It is a handoff summary, not a validated emulator design. Values below distinguish factory specifications, instrument-display observations, user reports, and interpretations.

**CAN status: NO CAN TRAFFIC HAS BEEN RECORDED.** The user explicitly confirmed this on December 7, 2026. There are no observed arbitration IDs, payload frames, message rates, counters, checksums, or decoded CAN messages in this project.

## Project and current result

- Vehicle, as reported by the user: 2010 Subaru Forester XT with its original 4EAT automatic transmission. Intended replacement: a 2015 STI six-speed manual transmission.
- Goal: handle the original TCU's required functions after the swap while preserving meaningful fault reporting.
- Original project direction: retain the TCU and develop a Raspberry Pi Pico 2 board that reproduces the required speed-sensor inputs. A final output circuit, complete firmware, and TCU acceptance test have not been completed.
- Alternative in the latest recap: remove the TCU and use a small CAN node to provide the messages required by other modules. This is an unvalidated architecture proposal. Required messages have not been identified, because no CAN has been recorded.
- Work completed: source-tagged front-sensor display measurements, three separate turbine observations, logger/video alignment, preserved frame reviews, and factory wiring review.
- Rear: logger speed values exist, but no rear electrical waveform has been successfully captured and verified. The user reported a short unsuccessful scope test on the orange and sky-blue wires.

## 1. TCU connectors and pinout

The factory diagrams identify connector A as **B54** and connector B as **B55**. This is the verified project-related subset, not an exhaustive inventory of every terminal. An unlisted terminal must not be assumed unused.

Wire colors below are at the TCU end, from the factory diagrams. Colors can change farther along the harness. Physical cavity-to-wire correspondence on this particular car has not been independently traced by the assistant.

### B55: sensors, CAN and other relevant inputs

| B55 pin | Function | Factory color | Evidence |
|---|---|---|---|
| 1 | Turbine speed signal | R: red | WI-74; I/O 4AT(diag)-13 [S4, S5] |
| 2 | Turbine sensor return | **G: green** | WI-74, freshly checked in the original PDF [S5] |
| 27 | Front transmission speed signal | L: blue | WI-74; I/O 4AT(diag)-13 [S4, S5] |
| 16 | Front sensor return | R: red | Same |
| 26 | Rear transmission speed signal | Sb: sky blue | WI-74; I/O 4AT(diag)-12 [S4, S5] |
| 15 | Rear sensor return | Or: orange | Same |
| **18** | **CAN High / CAN (+)** | **R: red** | WI-72, WI-169; I/O 4AT(diag)-13 [S4, S5, S6] |
| **17** | **CAN Low / CAN (-)** | **L: blue** | Same |
| 23 | ATF temperature input | Br: brown | WI-74; I/O 4AT(diag)-12 [S4, S5] |
| 12 | ATF temperature return | YW: yellow/white | Same |
| 14 | Inhibitor/range switch: Park | RG: red/green | WI-73; I/O 4AT(diag)-12 [S4, S5] |
| 13 | Inhibitor/range switch: Reverse | WG: white/green | Same |
| 11 | Inhibitor/range switch: Neutral | BG: black/green | Same |
| 10 | Inhibitor/range switch: Drive | LG: blue/green | Same |

**Correction to older project notes:** `continuation_review.md` and a provenance note in `turbine_probe_setup.json` incorrectly claimed that the factory diagram showed B55-2 as blue. A fresh visual inspection of original WI-74 shows **B2 G**, meaning green. This agrees with the user's green-wire report. Do not carry the older blue-wire claim into a harness design. The old files remain preserved as history; this summary records the correction.

### B54: power, grounds and diagnostic signal

| B54 pin | Function | Factory color | Evidence |
|---|---|---|---|
| 1 | Ignition supply | GL: green/blue | WI-71; I/O 4AT(diag)-12 [S4, S5] |
| 2 | Ignition supply | GW: green/white | Same |
| 25 | Backup/battery supply | YG: yellow/green | Same |
| 26 | Backup/battery supply | YB: yellow/black | Same |
| 27 | Backup/battery supply | YW: yellow/white | Same |
| 20 | System ground | Or: orange | WI-74; I/O 4AT(diag)-13 [S4, S5] |
| 21 | System ground | OrG: orange/green | Same |
| 22 | System ground | PW: pink/white | Same |
| 23 | System ground | PL: pink/blue | Same |
| 8 | Subaru Select Monitor data-link signal | VR: violet/red | WI-71; I/O 4AT(diag)-13 [S4, S5] |

These supply/ground assignments are manual information, not newly measured voltages on the car. B54-8's diagnostic signal must not be confused with B55-17/18 CAN.

### Rear sensor's third wire

The rear circuit is powered and has three wires at the sensor connector, **AT4**:

| AT4 pin | Factory function/route | Evidence |
|---|---|---|
| 1 | Return, routed to B55-15 | P1706, printed 4AT(diag)-70 [S7] |
| 2 | Signal, routed to B55-26 | Same |
| 3 | Separate ignition supply; diagnostic supply check is at least 10 V to transmission ground with ignition on and sensor disconnected | Same |

The third wire supplies power; it does not require a third scope channel to observe signal versus return. The diagram alone does not establish Hall sensing, output-driver type, pulse shape, duty cycle, or signal amplitude.

### CAN at the diagnostic connector

The factory **high-speed CAN** schematic, WI-169 / CAN-02, explicitly connects:

- DLC **B40-6, red**, to the same red bus as **TCU B55-18, CAN High**.
- DLC **B40-14, blue**, to the same blue bus as **TCU B55-17, CAN Low**.
- ECM, VDC and other nodes are also shown on that bus. [S6]

Therefore, **the factory diagram supports the OBD/DLC CAN pair being on the TCU's high-speed CAN network**. Actual continuity, aftermarket wiring changes, bus condition and a working capture on this particular car remain unverified. This diagram result does not establish a measured CAN bitrate or any message identifiers.

The factory connector convention uses a terminal/mating-face view; looking from the wire-entry/backprobe side mirrors it. Use the housing and cavity numbers, not color alone. Several different signals use red or blue wires. [S8]

## 2. CAN IDs, messages, frames and rates

| Item | Result |
|---|---|
| Raw CAN capture | **Not recorded**, explicitly confirmed by the user |
| Arbitration IDs | Not observed |
| Message names or sender attribution | Not established |
| Payload bytes or example frames | Not recorded |
| Frame periods/rates | Not measured |
| Counters, checksums or CRC fields | Not identified |
| Measured bus bitrate | Not established |
| Module timeout requirements | Not measured |
| Replay or CAN-node validation | Not performed |

RomRaider fields such as front speed, rear speed, engine RPM and turbine RPM are diagnostic logger values. They do not identify the underlying CAN IDs, bus frame rates or payload encoding.

The latest pasted recap proposes an existing USB-to-CAN adapter and SavvyCAN in listen-only mode. The adapter's exact make/model, interface, firmware, driver, supported bitrates, true listen-only behavior and SavvyCAN compatibility have not been verified. The recap names a Tactrix OpenPort 2.0; the older archive records an `OpenPort.sys` driver/connection problem, but it does not independently establish the hardware model. No successful raw CAN recording from either device is present. [S9; latest user recap]

Keeping the stock transmission and TCU connected for an initial passive CAN capture is a proposed next step, not completed evidence. Required TCU messages must not be guessed from another Subaru or invented from the diagnostic logger.

## 3. Sensor measurements and provenance

### Instruments and measurement references

- Fluke 115 True RMS meter: user-described AC measurements across each sensor pair.
- Zoyi ZT-703S scope: the user described separate probe tips on the two sensor wires with both grounds on chassis. Historical scope min/max/RMS values are therefore individual wire-to-chassis display statistics unless a record explicitly states otherwise.
- Autel: vehicle speed/RPM shown in older videos; some screenshots use km/h.
- RomRaider: diagnostic logger; the preserved speed columns are in mph, with derived km/h separately labeled.
- Hantek 1008C: reported ordered in older evidence; no Hantek waveform recording has been analyzed. Product discussions do not establish device capture compatibility. [S1, S3, S9]

Across-pair AC readings and scope wire-to-chassis statistics are different quantities. DC-coupled RMS also cannot be assumed equal to AC-only RMS. These datasets were not reconciled by changing the measured numbers.

### Master dataset

The complete master is **5,409 records and 82 columns**, preserved in `TC emulation.csv` [S1]:

| Record role | Rows | Meaning |
|---|---:|---|
| Logger context | 5,189 | 4,538 October 5 rows plus 651 October 2 rows |
| Instrument observation | 128 | 66 October 5 selected frames plus 62 older reviewed frames |
| Legacy frame overlap | 39 | Historical entries overlapping reviewed frames; not independent tests |
| Other legacy observation | 50 | Older source-tagged observations, some ambiguous |
| Turbine observation | 3 | Separate untimed observations described below |

All 5,409 record IDs are unique. The 139 populated logger links resolve to logger rows in the appropriate session. A record count is not a count of independent, confirmed calibration points. Missing readings remain blank, not zero. All frequency-calibration flags remain unvalidated.

### Front sensor: latest driving video

Source: `5-60 and pull test.Mp4`, about 1,078.75 seconds, paired with `romraiderlog_hhhh_20261005_060915.csv`. The video is still available at `L:/downloads/5-60 and pull test.Mp4`. The original standalone CSV was not located during the December 7 source check, but all 4,538 logger rows and original row fields are preserved in the master/report data. [S1, S2]

This was a review of **66 selected frames**, not an exhaustive transcription of every native video frame. Sixty frames have readable scope voltage statistics, 60 have readable Fluke AC, and 50 have readable automatic scope frequency.

The following ranges were calculated from populated numeric fields on those 66 master instrument records. They are ranges of **observed display readouts**, including flagged/stale readings, not an approved sensor output specification:

| Quantity | Available range | Number of populated fields |
|---|---:|---:|
| Associated front speed | 4-75 mph, approximately 6.437-120.701 km/h | 66 |
| Scope displayed maximum | +0.25 to +16.0 V | 60 |
| Scope displayed minimum | -15.5 to 0.0 V | 60 |
| Scope displayed RMS | 0.1557-10.5 V | 60 |
| Scope automatic frequency | 71.84-960 Hz | 50 |
| Fluke across-pair AC | 0.785-11.26 VAC | 60 |

Representative rows, with each statistic retained at its own frame:

| Master record | Approx. video time | Associated speed | Scope max / min / RMS | Displayed frequency | Fluke AC | Qualification |
|---|---:|---:|---|---:|---:|---|
| OCT5-P01 | 23.761 s | 5 mph | +1.8 / -1.5 / 1.1 V | 71.84 Hz | 1.012 VAC | Automatic statistics unvalidated |
| OCT5-P41 | 969.341 s | 4 mph | +2.0 / -1.5 / 1.3 V | Unknown | 0.785 VAC | Speed changes within association window |
| OCT5-P63 | 1009.076 s | 62 mph | +14.5 / -14.5 / 10.0 V | 885.8 Hz | 9.41 VAC | Speed changes within association window |
| OCT5-P64 | 1009.983 s | 65 mph | +14.5 / -14.5 / 10.0 V | 885.8 Hz | 9.97 VAC | Scope readouts repeat P63; possible display lag |
| OCT5-P65 | 1011.573 s | 71 mph | +16.0 / -15.5 / 10.5 V | 960 Hz | 10.68 VAC | Frequency read as 0.96 kHz; about 10 Hz display resolution; changing speed |
| OCT5-P66 | 1013.161 s | 75 mph | Unknown / unknown / unknown | Unknown | 11.26 VAC | Scope blurred; no voltage/frequency invented |

Do not combine the +16 V/-15.5 V scope reading at 71 mph with the 11.26 VAC reading at 75 mph as if they were simultaneous.

The full October 5 logger covers 0-75 mph. Logged engine RPM spans 531-6,441; logged turbine RPM spans 0-6,176. These are diagnostic values, not additional turbine electrical measurements. [S1]

### Front sensor: older recordings and verbal readings

| Session | Preserved reviewed frames | Speed coverage represented in numeric instrument rows | Scope display observations | Source |
|---|---:|---|---|---|
| IMG_5297 | 34 | 0-63 km/h where readable, approximately 0-39.146 mph | Maximum +3.2 to +7.1 V; minimum -7.7 to -1.4 V; RMS 1.7-6.0 V. Three accepted numeric frequency fields span 105.9-280.2 Hz; other readings remain uncertain. | OLD-F001 through OLD-F034 and underlying frames [S1, S3] |
| IMG_5306 | 28 | 0-37 mph at paired logger rows | Maximum +0.05 to +3.6 V; minimum -4.8 to -0.05 V; RMS 0.0643-4.0 V. Thirteen automatic frequency fields span 7.62-555.6 Hz and include suspect/stale values. | OLD-F035 through OLD-F062 and October 2 logger context [S1, S3] |

These are display ranges, not mutually consistent instantaneous extrema or calibrated operating envelopes. The older videos use their own instrument scales/settings. An apparent flat trace can coexist with stale numerical statistics.

Specific corrected or unresolved older points:

- **OLD-F004**, IMG_5297 at 40.023333 s: 9 km/h, scope maximum +3.2 V, minimum **-1.4 V** confirmed by the user, RMS 1.7 V, displayed 105.9 Hz, Fluke 1.463 VAC. The older untimed 9 km/h / 1,487 engine-RPM narration is a different observation.
- **OLD-F012**, IMG_5297 at 80.045 s: 17 km/h, maximum +4.0 V, minimum -2.2 V, RMS 2.0 V. Frequency remains **148.6 or 168.6 Hz**. The earlier preference for 168.6 was interpolation, not a confirmed display reading; the accepted frequency field is blank.
- **OLD-F040**, IMG_5306 at 43.026667 s: Fluke alternatives **1.805 versus 1.485 VAC**. Accepted numeric Fluke is blank. A separately narrated 1.254 VAC observation is not silently merged into this frame.
- **OLD-F051**, IMG_5306 at 87.051667 s: Fluke alternatives **2.698 versus 2.609 VAC**; numeric value blank pending review.
- **OLD-F060**, IMG_5306 at 154.593333 s: Fluke alternatives **0.293 versus 0.223 VAC**; numeric value blank pending review.
- **OLD-F059**, IMG_5306 at 140.835 s: displayed maximum +0.05 V, minimum -0.05 V and RMS 0.0643 V are internally inconsistent if treated as statistics from one steady acquisition. Retained as suspect observations, not repaired values.
- Other uncertain spoken decimals, signs and meter digits remain in the master raw/candidate fields and historical ledger. The complete point inventory is linked in the references rather than selecting a guessed value. [S1, S3]

### Front stationary resistance/gear video

IMG_5298 contains stationary meter-mode/gear callouts, without a paired CSV. Selected Fluke displays were 573.5 ohms at 10.005 s, 573.7 at 15.008 s, 574.7 at 35.018 s, 574.8 at 40.022 s, 576.4 at 45.025 s, 575.2 at 47.525 s, a brief OL at 50.027 s, and 573.9 at 51.528 s. Several AC-mode samples displayed 0.000 VAC. [S3]

The engine was running and circuit isolation was not established. These are meter-display observations, **not valid isolated sensor-resistance tests**. The front-pair attribution is provisional, and exact P/R/N/D selection was not visually established at every frame. These readings must not become a resistor-network design for the emulator.

### Turbine sensor

Three observations are preserved as independent entries, not as one synchronized operating point:

| Master record | Observation | Conditions/reference | Limit |
|---|---|---|---|
| LEDGER-066 | **596 ohms** across B55-1/2 | User-reported key-off reading | Connector isolation and temperature not documented |
| LEDGER-067 | **777.2 Hz**, maximum **+9 V**, minimum **-0.73 V**, RMS **5.6 V** | User-corrected frequency; scope relative to chassis; approximately 1,200 **engine** RPM | Actual turbine RPM and precise timestamp unknown; no differential waveform calibration |
| LEDGER-068 | **2.4-2.7 VAC** across B55-1/2 | User report, engine running in Neutral | Separate observation; no paired turbine RPM/time |

The user reported that pin 1/red carried the waveform and pin 2/green was mostly flat with spikes, each relative to chassis. This does not make pin 2 a universal chassis ground. [S1, S3, S9]

### Rear sensor

- B55-26/15 is the factory rear signal/return pair; AT4-3 supplies power. [S4, S5, S7]
- The user reported no visible waveform during a short street test with orange and sky-blue scope connections. The exact speed, complete clip/tip arrangement, probe attenuation, coupling and supply state for that unsuccessful test were not established.
- **No measured rear min/max, RMS, frequency-versus-speed curve, DC offset, duty cycle or driver topology is established.**
- Rear speed in the RomRaider log is a module value and cannot substitute for the rear electrical waveform.
- No fixed key-off resistance specification across B55-26/15 was found in the factory I/O table or P1706 procedure. The front/turbine 450-650 ohm specification must not be assigned to the rear.
- The factory diagnostic checking point is approximately **2 VAC or more across B55-26/15 at 20 km/h / 12 mph**. This is a manual specification, not a measured result on this car, and not evidence that the signal only begins at that speed. [S7]
- A later proposed test used one Zoyi probe directly across 26/15, scope on battery, USB disconnected and no second connected probe. That configuration was advice; a successful capture using it has not yet been supplied. The earlier two-channel/chassis-reference captures are a different measurement arrangement. The Zoyi manual states that channel grounds are shared. [S11; current chat]

### Factory diagnostic specifications, not project measurements

| Sensor | Manual diagnostic information | Source |
|---|---|---|
| Front, B55-27/16 | 450-650 ohms; stopped 0 V; at least 1 VAC at 20 km/h or above | I/O 4AT(diag)-13 [S4] |
| Turbine, B55-1/2 | 450-650 ohms; warm idle in D: 0 VAC; warm idle in N: at least 1 VAC | Same |
| Rear, B55-26/15 | Stopped 0 V; at least approximately 2 VAC at the diagnostic speed; no pair-resistance target given | I/O 4AT(diag)-12; P1706 [S4, S7] |

No resonance or impedance-sweep test has been performed. The recorded frequencies are signal/display frequencies, not established resonant frequencies. Reluctor tooth counts, pulse counts per revolution and phase relationships are not confirmed for this particular transmission.

## 4. Video/logger alignment and interpretation

- **IMG_5306 / October 2:** 651 logger rows spanning 156.913 s. Working video-to-logger offset is approximately zero, with at least +/-0.5 s uncertainty plus instrument refresh delay. The earlier tentative 0.37 s offset was superseded. Three real gaps occur at elapsed 12.020-15.381 s, 111.605-114.967 s and 126.778-130.127 s. No measurements were invented inside them. [S3]
- **October 5 long video:** 4,538 rows. Working video time is approximately continuous logger elapsed time plus **8.25 s**. The internal estimate of 8.245 s is inferred, not millisecond synchronization. A wall-clock jump of 41,177.297 s was replaced with one nominal 0.227 s interval for continuous-time analysis; eleven genuine 3.35-3.81 s gaps remain. [S2]
- Selected October 5 still timestamps are estimated from extraction windows; native frame presentation timestamps were not retained for that extraction. Association uncertainty includes extraction bounds and at least +/-0.5 s, plus unknown LCD refresh delay. [S2]
- The user requested using speed before and after disputed frames to determine acceleration or deceleration. Those context fields exist in the master. Similar speed alone cannot resolve a blurred digit or turn interpolation into a measured frequency. [S1; current chat]
- Descriptive October 5 fits: displayed frequency versus front speed, N=50, slope approximately **14.219 Hz/mph**, R-squared **0.966**; a selected stable/non-stale subset, N=15, approximately **14.240 Hz/mph**, R-squared **0.993**; Fluke AC versus front speed, N=60, approximately **0.150 VAC/mph**, R-squared **0.993**. These are source-review comparisons, not firmware laws or certified calibration. [S2]
- The recorded waveform tracks road speed more closely than logged turbine RPM. Front-versus-rear physical identity still depends on connection provenance because the two speed columns closely track. No front curve should be reused as a rear output specification. [S2, S3]

## 5. What happened with a connector unplugged

The actual user report in archived conversation item 75 was:

1. The car was accidentally started with a connector unplugged.
2. A solenoid-related check-engine warning appeared; the exact wording and code were not retained.
3. The user **manually cleared the code**, plugged the connector back in, and reported that the following test went normally. [S9, conversation item 75]

The statement did not positively identify which connector was unplugged. The older assistant's identification of B55 was conditional. The reporting module was not confirmed.

| Requested behavior | Evidence status |
|---|---|
| Exact ECU/TCU DTC | Not recorded |
| Confirmed ECU versus TCU attribution | Not established |
| Limp mode, stuck gear or rev limit | Not documented |
| Torque limitation or ABS/VDC fallback | Not documented |
| Automatic self-clearing after reconnection | Not established; the user explicitly cleared the code |
| Transmission physically removed while running | No completed test documented |
| TCU permanently removed and vehicle behavior logged | No completed test documented |
| TCU successfully retained with emulated sensors | Not demonstrated |

**P1706** is the factory rear-speed-sensor diagnostic procedure consulted for wiring and checking conditions; it is **not a fault code reported as observed on this car**. Other hypothetical DTCs from older assistant explanations must not be relabeled as measured faults. The unplugged event alone does not establish which additional loads, solenoids, range-switch inputs or CAN functions a final swap will require.

## 6. References and file locations

Current physical project location: `A:/<user>/Documents/ChatGPT/New project`. Historical absolute C-drive paths remain inside original records; they do not establish that the original file is still there.

| Ref | Source and current location | Relevant scope |
|---|---|---|
| S1 | [TC emulation.csv](<A:/<user>/Documents/ChatGPT/New project/outputs/tcu-sensor-plots-20261009/TC emulation.csv>) | Complete 5,409-row master; source/session IDs, numeric readings, raw claims, candidates and timing/gap fields |
| S2 | [review_notes.md](<A:/<user>/Documents/ChatGPT/New project/outputs/tcu-sensor-plots-20261009/review_notes.md>), with `report_data.json` and transcription JSONs in the same folder | October 5 video review, alignment, descriptive fits and caveats |
| S3 | [TCU_project_evidence.md](<A:/<user>/Documents/ChatGPT/New project/outputs/TCU_project_evidence.md>), [front_frame_plot_points.csv](<A:/<user>/Documents/ChatGPT/New project/outputs/tcu-review-20261003/front_frame_plot_points.csv>), [measurement_ledger.csv](<A:/<user>/Documents/ChatGPT/New project/outputs/tcu-review-20261003/measurement_ledger.csv>) | Older source inventory, observations and verbal corrections; old missing-file and pin-color claims can be superseded by this summary |
| S4 | [5 Transmission Control Module TCM I-O Signal.pdf](<A:/<user>/Documents/ChatGPT/New project/outputs/tcu-review-20261003/5 Transmission Control Module TCM I-O Signal.pdf>) | Printed 4AT(diag)-12/13; PDF pages 1/2: sensor pairs, CAN polarity, power/ground and manual checks |
| S5 | [10 AT Control System.pdf](<A:/<user>/Documents/ChatGPT/New project/outputs/tcu-review-20261003/10 AT Control System.pdf>) | WI-71/72/73/74; PDF pages 4/5/6/7: connector colors, sensor routes, range inputs, CAN and power/grounds |
| S6 | [52 CAN Communication System.pdf](<A:/<user>/Documents/ChatGPT/New project/outputs/tcu-review-20261003/52 CAN Communication System.pdf>) | WI-169, PDF page 2: high-speed CAN topology and DLC B40-6/14 to TCU B55-18/17 |
| S7 | [15 Diagnostic Procedure with Diagnostic Trouble Code DTC.pdf](<A:/<user>/Documents/ChatGPT/New project/outputs/tcu-review-20261003/15 Diagnostic Procedure with Diagnostic Trouble Code DTC.pdf>) | P1706; printed 4AT(diag)-70/71, PDF pages 40/41: rear power, continuity and AC checking conditions |
| S8 | [1 Basic Diagnostic Procedure.pdf](<A:/<user>/Documents/ChatGPT/New project/outputs/tcu-review-20261003/1 Basic Diagnostic Procedure.pdf>) | WI-5, connector viewing conventions; also see preserved connector figures |
| S9 | [TCU_project_conversation_archive.md](<A:/<user>/Documents/ChatGPT/New project/outputs/TCU_project_conversation_archive.md>) and [TCU_project_handoff_prompt.md](<A:/<user>/Documents/ChatGPT/New project/outputs/TCU_project_handoff_prompt.md>) | User-versus-assistant provenance; item 75 for unplugged-connector event; OpenPort.sys discussion |
| S10 | [TCU_reference_links_needs_review.md](<A:/<user>/Documents/ChatGPT/New project/outputs/TCU_reference_links_needs_review.md>) | Historical web/parts links only; inclusion is not compatibility validation |
| S11 | [Zoyi ZT-703S user manual](https://bulcomp-eng.com/datasheet/ZOYI%20ZT-703S%20-%20User%20Manual.pdf) | Shared scope ground reference, probe attenuation, coupling, trigger and saving images; consulted earlier in this chat |
| S12 | [1 Foreword.pdf](<A:/<user>/Desktop/subie/2010/GENERAL INFORMATION SECTION/1 Foreword.pdf>) | Printed FW-2 explicitly identifies Subaru Forester, applicable model 2010 MY SH***** |

Additional preserved files:

- [tcu_sensor_review.xlsx](<A:/<user>/Documents/ChatGPT/New project/outputs/tcu-sensor-plots-20261009/tcu_sensor_review.xlsx>): existing four-sheet/four-chart review. It predates the final 5,409-row master merge; use S1 for all records.
- `outputs/5297-video`, `outputs/5298-video`, and `outputs/5306-video`: extracted images, manifests, transcripts/audio where available, and alignment material.
- `outputs/tcu-sensor-plots-20261009`: selected October 5 frames/contact sheets, tables, native workbook, QA images and processing scripts.
- `A:/<user>/Desktop/WIRING SYSTEM SECTION.zip`: complete wiring archive, 62 PDFs.
- `A:/<user>/Desktop/subie/USDM Forester FSM 2010.zip`: full Forester manual. Its Foreword identifies 2010 MY; the 2013 footer is document-production information, not proof of a 2013 model-year manual. Exact VIN/trim/installed-transmission applicability remains a separate physical check.
- `A:/<user>/Desktop/subie/USDM WRX-STI FSM 2015 (VA).zip`: full swap-reference manual, not a source of confirmed original-Forester CAN messages.
- `L:/downloads/5-60 and pull test.Mp4`: available original long driving video.

### Source availability as checked December 7

The original `IMG_5297.Mp4`, `IMG_5298.mp4`, `IMG_5306.Mp4`, `romraiderlog_20261002_193704.csv` and `romraiderlog_hhhh_20261005_060915.csv` were not found at the historical or checked relocated locations. Their preserved frames, source-tagged readings and all 5,189 logger rows remain available. Do not describe the missing standalone originals as included or newly re-read from their original files.

The exported all-available-data ZIP contains the preserved evidence folders, source histories/scripts, available long video and manual archives. Its `manifest.json` records ZIP paths, original current paths, sizes and SHA-256 hashes. `START_HERE.txt` documents the missing originals and record interpretation.

## 7. Open questions and unverified work

1. **CAN:** every ID, payload, sender, periodic rate, counter/checksum, bitrate and timeout requirement remains unknown until recorded. No active CAN emulator has been validated.
2. **Adapter:** verify exact USB-CAN hardware and driver/listen-only support before assuming SavvyCAN compatibility. Diagnostic logging success is not proof of raw passive CAN support.
3. **Car wiring:** verify actual cavities/colors and installed transmission identity. The previously suggested code `TZ1B8LBZAA` was a lookup candidate, not a confirmed vehicle label.
4. **Rear sensor:** obtain its first reliable powered waveform with documented scope connection/settings; then relate its timing and voltage to same-session speed. Do not assume a Hall element or a square wave solely from the three-wire diagram.
5. **Front waveform:** confirm cycle period manually, probe settings, differential voltage across both leads, startup/stop behavior and loading. Existing display fits are provisional.
6. **Turbine:** collect electrical waveform and actual turbine RPM simultaneously. Engine RPM is not a substitute for turbine RPM.
7. **Conflicts:** resolve blurred readings with neighboring frames and before/after speed context. The older 148.6/168.6 Hz ambiguity, three listed Fluke digit conflicts, stale automatic statistics and inconsistent RMS/extrema remain unresolved.
8. **Sensor electrical interface:** output impedance, DC bias, polarity, load behavior, exact tooth/pulse counts and final emulator output topology have not been established for every channel. An earlier suggestion to use VDC B310-33 as an independent speed reference has not been measured or validated on this car; no pulse voltage/frequency from that suggestion is accepted as measured data.
9. **Disconnected behavior:** exact DTCs, reporting modules, ECU/TCU behavior, torque/limp effects and ABS/VDC consequences of the actual proposed swap/removal have not been recorded in a controlled comparison.
10. **Other TCU duties:** required range inputs, solenoid/load diagnostics, temperature sensing and interaction with the rest of the vehicle remain to be established. Three speed signals alone have not been shown sufficient.
11. **Architecture decision:** retaining the original TCU with sensor emulation versus removing it and replacing required CAN functions remains open. Neither route has been shown to preserve every necessary function and real fault.
12. **Hardware readiness:** a validated Pico board, automotive power/protection circuit, final harness, firmware and bench acceptance results have not been produced in this chat.

For any future recording during vehicle movement, secure all equipment and let captures run without driver interaction; start, stop and inspect recordings while parked or have a passenger handle them. This is a recording constraint, not a claim that a driving test or CAN capture has already occurred.

## Corrections that must survive the handoff

- **No CAN has been recorded.** No guessed ID or rate is a project measurement.
- **B55-2 is green in the verified WI-74 drawing.** The older blue-wire correction was wrong.
- The factory diagram puts DLC B40-6/14 and TCU B55-18/17 on the same high-speed CAN network; actual vehicle continuity is unmeasured.
- The Forester manual identifies **2010 MY**; its 2013 production footer does not change that identification.
- The unplugged-connector fault was **manually cleared**; its exact DTC, connector and reporting module remain unknown.
- Rear logger speeds do not constitute rear electrical waveform measurements.
- Engine RPM does not establish turbine RPM, and displayed signal frequency is not a measured resonance.
