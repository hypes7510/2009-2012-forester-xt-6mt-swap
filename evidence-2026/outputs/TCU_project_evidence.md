# TCU emulation project: evidence and data inventory

This is the evidence companion to the [copy-ready handoff prompt](<C:/Users/<user>/OneDrive/Documents/ChatGPT/New project/outputs/TCU_project_handoff_prompt.md>). It records what came from the user, what was read from saved files, and what remains an interpretation. The [conversation archive](<C:/Users/<user>/OneDrive/Documents/ChatGPT/New project/outputs/TCU_project_conversation_archive.md>) preserves the fuller chronology, including original verbal corrections. Values here are not an approved electrical output specification.

## Project and source identity

- Vehicle: user's 2010 Subaru Forester XT with original 4EAT. The intended swap is a 2015 STI six-speed manual transmission. The 2015 manual was shared earlier for reference, but its files are not currently present in this workspace.
- Goal: use a Raspberry Pi Pico 2 to reproduce signals the 4EAT TCU expects after the gearbox swap. The user ultimately wants a proper board able to respond during real-time driving. The immediate scope is characterizing and eventually emulating three speed-sensor inputs. Whether the original TCU stays in the vehicle, and how other TCU/solenoid/network functions are handled, remains an architecture question.
- User is new to microcontrollers and wants concrete wiring and parts only after the circuit requirements are established. A Pico 2 with headers, half-size breadboard, breakout, and micro-USB data cable were discussed. Ownership or arrival of every part has not been confirmed.
- Instruments discussed: Fluke 115 True RMS multimeter, ZOYI ZT-703S two-channel scope meter, Autel live-data scan tool, and a Hantek 1008C ordered for continuous capture. The Hantek purchase/order was stated, but no Hantek recording has been analyzed here.
- A proposed code `TZ1B8LBZAA` came from an earlier lookup, not a confirmed photo of this vehicle's transmission label.

## Circuits and provenance

Earlier review of the user's 2010 factory service manual identified these TCM connector B55 sensor pairs:

| Signal | B55 cavities | Prior chat's reported wire colors | Evidence status |
| --- | --- | --- | --- |
| Turbine speed | 1 and 2 | 1 red; 2 green | Factory-manual interpretation from prior chat; recheck the printed diagram before building hardware. |
| Front transmission vehicle speed | 27 and 16 | 27 blue; 16 red | User explicitly identified pins 16/27 as the pair used for later speed-sweep readings. |
| Rear transmission vehicle speed | 26 and 15 | 26 sky blue; 15 orange | Pair identified in prior chat; user explicitly said no rear measurements had been made at that point. No verified rear dataset is present now. |

The older chat cited printed manual pages **4AT(diag)-12/13** for TCM pin assignments and **WI-72/73/74 (AT-03/05)** for B55 connector/wiring views. Those manuals are not currently available as local files. A draft `TCM_Pinout_Quick_Reference.txt` was described as conflicting with the factory manual; do not use that draft to select cavities. B55-2 is the other turbine sensor lead/return, not an assumed chassis-ground terminal.

The factory-manual interpretation in the prior chat was that the turbine and front sensor resistance checks are **450–650 Ω**, consistent with two-wire passive magnetic pickups. This is a prior-manual reading, not a measured TCU input specification. A separate **VDC B310-33** 0–12 V vehicle-speed pulse was discussed as a possible **Pico speed reference**, not as one of the three B55 sensor inputs. The VDC pulse, wheel sensors, and B55 speed-sensor pairs are different circuits. The B310-33 output has not been measured on this car here. Candidate reluctor tooth counts from a different 4EAT were discussed historically but are **not confirmed for this transmission**.

## Raw source files and derived artifacts

| Recording/data | Role | Main files |
| --- | --- | --- |
| IMG_5306.Mp4, 159.612 s | Later drive, associated with the October 2 logger CSV | [Original video](<C:/Users/<user>/Downloads/IMG_5306.Mp4>), [639 decoded JPEGs and exact timestamps](<C:/Users/<user>/OneDrive/Documents/ChatGPT/New project/outputs/5306-video/precise_frame_manifest.csv>), [review/alignment notes](<C:/Users/<user>/OneDrive/Documents/ChatGPT/New project/outputs/5306-video/5306_alignment_notes.md>) |
| romraiderlog_20261002_193704.csv | The **only CSV** associated with these three videos | [Original 651-row CSV](<C:/Users/<user>/Downloads/romraiderlog_20261002_193704.csv>), [5306 frame-to-CSV index](<C:/Users/<user>/OneDrive/Documents/ChatGPT/New project/outputs/5306-video/5306_frames_with_csv.csv>) |
| Downloads.zip | 562 PNG pictures generated from **5306** by VLC; the `5297_` filename prefix is wrong, per user | [Original ZIP](<C:/Users/<user>/Downloads/Downloads.zip>) |
| IMG_5297.Mp4, 134.140 s | Earlier standalone driving video with **no CSV** | [Original video](<C:/Users/<user>/Downloads/IMG_5297.Mp4>), [537 JPEG timestamp index](<C:/Users/<user>/OneDrive/Documents/ChatGPT/New project/outputs/5297-video/frame_manifest.csv>), [visual reading review](<C:/Users/<user>/OneDrive/Documents/ChatGPT/New project/outputs/5297-5298_review.md>) |
| IMG_5298.mp4, 51.593 s | Earlier standalone stationary gear/meter-mode video with **no CSV** | [Original video](<C:/Users/<user>/Downloads/IMG_5298.mp4>), [207 JPEG timestamp index](<C:/Users/<user>/OneDrive/Documents/ChatGPT/New project/outputs/5298-video/frame_manifest.csv>), [draft spoken callouts](<C:/Users/<user>/OneDrive/Documents/ChatGPT/New project/outputs/5298-video/spoken_callouts_review.md>) |

Each video was decoded every 15th source frame, approximately four JPEGs per second. IMG_5297 and IMG_5298 audio was separately extracted. The automatic speech draft for 5298 captures gear and meter-mode callouts. Repeated recognition attempts on 5297 did not yield reliable measurement callouts. Do not treat the low-confidence transcript fragments as data.

## IMG_5306 logger synchronization

- The latest working event alignment is **video seconds approximately equal CSV elapsed seconds, with about ±0.5 s uncertainty**. It is not a verified shared clock. This supersedes an earlier conversational **0.37 s** tentative offset.
- User described a start announcement at video **1–2 s** and an approximate stop-button action at **2:37**. The review window is **1–157.5 s**, retaining the earlier stop, restart, and final stop. No physical video trim was made.
- Original CSV spans **19:37:04.224–19:39:41.137**, 156.913 s, with **651 samples**. It contains engine RPM, front and rear wheel speed in mph, turbine RPM, gear, and other 4AT variables. These are logged module values, not measurements of an analog sensor waveform.
- Motion and stop anchors: first turbine 32 rpm at CSV elapsed 3.175 s; first wheel 1 mph at 3.630 s; earlier trace collapse at video 135.832 s versus both CSV wheel speeds zero at 136.028 s; restart meter activity 140.835 s versus turbine 32 rpm at 140.793 s; final trace collapse 154.593 s versus CSV wheel speeds zero at 154.644 s; meter first 0.000 VAC at 155.343 s. Scope/meter display refresh can lag the event.
- Three CSV gaps of about **3.35 s** are at elapsed **12.020–15.381**, **111.605–114.967**, and **126.778–130.127**. The paired index leaves measurements blank when no close CSV sample exists. Do not interpolate those gaps as measured values.
- The signal's visible density increases with road speed and remains dense through turbine RPM reductions during shifts. This supports a road/output-speed-related signal, but the CSV's front/rear speed columns are nearly equal and do not identify which physical B55 pair the scope probe was on. Physical-pair assignment comes from the user's wiring statement and still needs independent connector confirmation.
- At the logged **37 mph** plateau around CSV 104.6–107.3 s, readable Fluke displays are about **6.0–6.2 V AC**. Scope automatic frequency readouts vary sharply while the waveform remains similarly dense. Do not calibrate an emulator from individual scope auto-frequency values.

## Front speed sensor: earlier standalone observations and verbal readings

The user said the moving measurements below were made on **B55-16/27** and had **not** switched to the rear pair. These are a mix of verbal readings and selected IMG_5297 frames. Preserve original km/h versus mph. Do not assign IMG_5297's video seconds to the 5306 CSV.

| Source/condition | Speed | Engine RPM | Scope frequency | Scope envelope/RMS as reported | Fluke across pair | Status |
| --- | ---: | ---: | ---: | --- | ---: | --- |
| Earlier verbal, idle | Stationary | About 800-900 | Unavailable; separate 55.8 field unclear | +1.25/-1.25 V; RMS unclear | Resistance spoken "5.80, 0.7", possibly 580.7 ohms | Ambiguous narration; preserve raw. |
| Earlier verbal | 9 km/h | 1487 | 105.9 Hz | Max +3.2 V; min spoken +1.4 V; RMS 1.7 V | — | Min sign unclear. |
| Earlier verbal | 14 km/h | 1487 | Spoken “1.64, 0.3,” interpreted earlier as 164.3 Hz | Max +4.3 V; min spoken +2.5 V; RMS 2.4 V | Spoken “2.3 to 9,” likely ~2.39 V | Frequency decimal and min sign need review. |
| Earlier verbal | 21 km/h | 1626 | 169.9 Hz | +4.3/−2.6 V; RMS 2.5 V | 2.451 V | Reported. |
| Earlier verbal | 22 km/h | 1620 | 209.3 Hz | About +3.3/−3.0 V | 2.751 V | Envelope partly unclear. |
| Earlier verbal | 25 km/h | RPM spoken “6.49” | 174 Hz, decimal unclear | +4.4/−2.7 V; RMS 2.6 V | 1.729 V | Do not invent RPM. |
| Earlier verbal | 26 km/h | 1260 | 203.6 Hz | About +3.3/−3.3 V; likely RMS ~2.9 V | — | Partly unclear. |
| Earlier verbal | 32 km/h | 1850 | 280.2 Hz | — | 3.663 V | Reported. |
| Earlier verbal | 40 km/h | 2452 | “13.6” Hz as spoken | +7.1/−7.2 V; RMS 5.5 V | ~5.39 V | Frequency inconsistent with nearby readings; keep raw. |
| Earlier verbal | 56 km/h | 2936 | Unknown | +7.1/−7.4 V; RMS 5.8 V | Possibly 5.18 or 5.78 V | Meter digits uncertain. |
| Earlier verbal | 59 km/h | 2284 | 281.4 Hz | +7.1 V max; “7.5” min polarity unclear; RMS 5.9 V | About 5.83 V | Several digits uncertain. |
| Earlier **mph** callout | About 14 mph | — | **168.3 Hz** after user's correction | About +3.3/−3.2 V; RMS 2.2 V | Separate “203.8” reading, field/unit unclear | Distinct from 14 km/h. |
| Earlier **mph** callout | About 14 mph | — | **187.5 Hz** after user's correction | +3.8/+3.6 V as spoken; RMS 2.4 V | — | Min sign unclear; speed may have been ~12–14 mph. |

Direct IMG_5297 screen observations add: at 0.000 s, **26 km/h, 1413 RPM, 2.902 V AC**; at 40.023 s, **9 km/h, 1143 RPM, 1.463 V AC, scope 105.9 Hz**; at 45.025 s, **22 km/h, 1620 RPM, 2.813 V AC, scope 209.3 Hz**; at 70.038 s, **27 km/h, 1538 RPM, 2.985 V AC**; at 100.055 s, **56 km/h, 2936 RPM, meter about 5.745 V AC with glare**. Near stop, Autel reads **0 km/h, 669 RPM** at 132.823 s, with Fluke **0.025 V AC**; at 133.073 s Fluke is **0.000 V AC**. The older verbal 9 km/h/1487 RPM and visual 9 km/h/1143 RPM are separate observations; do not combine them into one row.

## Front speed sensor: user-reported IMG_5306 timed readings

These verbal points were discussed after the user provided the 5306 video and logger CSV. Scope values are readouts reported by the user, often wire-to-chassis; Fluke readings were described as AC across the two sensor wires. Earlier chat paired video seconds to CSV speed/RPM using a provisional offset. Re-query the saved frame-to-CSV index for precise work under the later approximately zero offset and ±0.5 s uncertainty.

| Video time | Earlier approximate CSV speed/RPM | Scope readout as reported | Fluke V AC across | Review status |
| --- | --- | --- | ---: | --- |
| 0:06 | ~6–7 mph / ~1617–1661 RPM | 102 Hz; +2.5/−2.3 V; RMS 1.5 V | 1.745 | User verbal. |
| 0:19 | ~25 mph / ~1218 RPM | Frequency unavailable; +3.6/−5.2 V; RMS 3.6 V | 4.031 | 16–21 s changing quickly. |
| 0:40 | ~19 mph / ~893 RPM | Frequency unavailable; +3.6/−4.4 V; RMS 3.3 V | 3.074 | User verbal. |
| 0:41 | ~17 mph / ~797 RPM | 74.63 Hz; +3.6/−4.4 V; RMS 2.9 V | 2.683 | Auto frequency suspect. |
| 0:42 | ~13 mph / ~712 RPM | 74.63 Hz; +3.6/−4.4 V; RMS 2.9 V | 1.805 | Display may be stale. |
| 0:43 | ~8 mph / ~811 RPM | 120.2 Hz; +2.7/−2.5 V; RMS 1.4 V | 1.254 | Inconsistent auto frequency. |
| 0:58 | ~17 mph / ~822 RPM | No frequency; +3.6/−4.6 V; RMS 3.0 V | ~2.9, final digits unclear | Leave digits unresolved. |
| 0:59 | ~15 mph / ~759 RPM | No frequency; +3.6/−4.6 V; RMS 3.0 V | 2.577 | User verbal. |
| 1:00 | ~14 mph / ~738 RPM | 195.7 Hz; +3.6/−4.0 V; RMS 2.6 V | Spoken “2.3, 4.1” | 2.341 V was an earlier interpretation. |
| 1:01 | ~12 mph / ~817 RPM | 195.7 Hz; +3.6/−4.0 V; RMS 2.6 V | Spoken “2.06, 4” | 2.064 V was an earlier interpretation. |
| 1:02 | ~9 mph / ~691 RPM | 152.8 Hz; +3.2/−3.2 V; RMS 2.0 V | — | User verbal. |
| 1:03 | ~9 mph / ~916 RPM | 130.9 Hz; +2.8/−2.8 V; RMS 1.8 V | — | User verbal. |
| 1:22 | ~19 mph / ~881 RPM | Frequency unavailable; +3.6/−4.4 V; RMS 3.4 V | 3.308 | User verbal. |
| 1:23 | ~18 mph / ~862 RPM | Spoken “2.53.2”; +3.6/−4.8 V; RMS 3.2 V | 3.216 | Decimal uncertain; earlier interpreted 253.2 Hz. |
| 1:23.x | ~16 mph / ~775 RPM | Spoken “2.53.2”; +3.6/−4.8 V; RMS 3.2 V | 3.049 | Distinct within same second. |
| 1:25 | ~15 mph / ~781 RPM | Spoken “1.68.5”; +3.6/−4.6 V; RMS 2.9 V | 2.638 | Earlier interpreted 168.5 Hz. |
| 1:26 | ~14 mph / ~832 RPM | Spoken “2.02.7”; +3.6/−4.1 V; RMS 2.7 V | Spoken “2.61.9” | Both decimal placements uncertain. |
| 1:27 | ~14 mph / ~1462 RPM | Spoken “2.02.7”; +3.6/−4.1 V; RMS 2.7 V | 2.706 | RPM differs at similar wheel speed. |
| 1:30 | ~16 mph / ~1398 RPM | Spoken “2.220.8”; +3.6/−4.4 V; RMS 2.9 V | **2.996**, user's correction | Earlier interpreted 220.8 Hz. |
| 1:45 | ~37 mph / ~2173 RPM | Spoken “2.10.6”; +3.6/−4.4 V; RMS 4.0 V | 6.161 | Frequency suspect. |
| 1:46 | ~37 mph / ~1890 RPM | Spoken “5.555.6”; +3.6/−4.4 V; RMS 4.0 V | 6.192 | Frequency suspect. |
| 1:47 | ~37 mph / ~1395 RPM | Spoken “5.56”; +3.6/−4.4 V; RMS 4.0 V | 6.135 | Frequency unclear. |
| 1:48 | ~36 mph / ~1074 RPM | Spoken “2.01.6”; +3.6/−4.4 V; RMS 4.0 V | 5.969 | Frequency suspect. |
| 1:49 | ~35 mph / ~1140 RPM | Spoken “5.26.3”; +3.6/−5.2 V; RMS ~4.0 V | 5.799 | Frequency suspect. |

The 5306 visual review independently confirms roughly **6.0–6.2 V AC** around the 37 mph plateau. It does not validate each spoken scope statistic. The Fluke and scope may also be reading different electrical quantities because the meter was across the sensor pair while the scope channel could be relative to chassis. Do not reconcile them by altering measured numbers.

## IMG_5298 stationary resistance and spoken gear callouts

- At inspected points, Autel displayed **0 km/h**. The user described a sequence through reverse, park, neutral and drive. Automatic word timestamps are approximate, and the selected shifter position is **not visually confirmed** in the sampled frames.
- Fluke in resistance mode: **573.5 Ω at 10.005 s**, **573.7 Ω at 15.008 s**, **574.7 Ω at 35.018 s**, **574.8 Ω at 40.022 s**, **576.4 Ω at 45.025 s**, **575.2 Ω at 47.525 s**, a brief **OL** at 50.027 s, and **573.9 Ω at 51.528 s**. Do not call the clip an ending OL fault.
- Fluke displayed **0.000 V AC** at sampled 0, 5.003, 20.010, 25.013 and 30.017 s. Meter mode switches occurred approximately 7–8, 17–20 and 32–34 s. The scope's early horizontal level was approximately 0.8–0.9 V DC; a zero AC reading does not prove there was no DC or no signal in all modes.
- The exact front-pair connection is based on conversational context, not a view of the probes in this clip. Keep these measurements associated with the front sensor **provisionally** until connection provenance is confirmed.

## Separate turbine and rear data status

- **Turbine B55-1/2:** user measured **596 Ω directly between pins 1 and 2 with the key off**, which falls within the 450–650 Ω diagnostic range quoted from the earlier manual review. The user explicitly corrected the single-channel frequency to **777.2 Hz** (conversation item 41); it was measured relative to chassis near warm-up/roughly 1200 RPM, not established as differential frequency. Earlier reported scope values were max 9 V, min -0.73 V and RMS 5.6 V. Separately, the user reported **2.4-2.7 V AC across pins 1 and 2 with the engine running in Neutral**. These are different measurement configurations. No reliable differential, speed-indexed turbine waveform has been established. Pin 2 looking nearly flat to chassis is not proof it is chassis ground.
- **Rear B55-26/15:** **no verified measured dataset** in this conversation. Do not populate a rear output curve from front data, from CSV “Rear Wheel Speed,” or from a different Subaru transmission.

## Conflicts, limits, and next evidence

1. **Source separation:** 5297/5298 are older videos without CSV; 5306 is the later video paired with the only logger CSV. ZIP images have a misleading `5297_` prefix but belong to 5306.
2. **Pair identification:** user says the measured moving pair was front B55-16/27. Video alone does not show an independently traceable connector-to-probe path.
3. **Time alignment:** newer 5306 event alignment is approximately 0 s offset ±0.5 s; older 0.37 s language is superseded. Logger gaps and instrument display latency matter.
4. **Units:** early Autel images display km/h, while the CSV speed fields are mph. A **14 km/h** point is not a **14 mph** point.
5. **Frequency:** several scope auto readouts are inconsistent at similar speeds or have uncertain decimals. No tooth count, complete frequency-versus-speed curve or waveform phase/polarity has been proven.
6. **Voltage:** Fluke AC across-pair and scope wire-to-chassis or auto-RMS may differ. Several digits are blurred or dictated ambiguously. A reliable differential capture with known probe setup is needed before selecting an output topology or amplitude table.
7. **Emulator design:** no validated Pico firmware, final output circuit, automotive power supply, protection, connector harness, bench acceptance criteria, or on-road board has been produced. Do not treat the Pico's GPIO as an analog VR sensor replacement.
8. **Additional TCU functions:** an open-connector solenoid code appeared once and cleared after reconnection, but its exact DTC was not recorded. Fixed loads or other emulation for missing solenoids, range switches, or CAN communication remain unproven possibilities for later architecture work.

The next useful work is to convert these observations into one source-tagged measurement ledger; inspect 5306's selected JPEGs against the verbal entries; obtain synchronized, saved differential waveform recordings of each B55 pair and a separate verified speed reference; then use those measurements to design and bench-validate one emulated channel before extending to three. Any in-car driving validation should follow a reviewed circuit and controlled instrumentation plan.

## Reference register and transfer note

All unique historical web links are preserved with NEEDS REVIEW status in TCU_reference_links_needs_review.md in this outputs folder. Local paths identify files on this computer; pasting this text into another chat does not upload the underlying files. Verify access in the destination chat. The original factory manuals remain missing from the currently located files.

The resistance readings in IMG_5298 were taken while the engine was running; connection/isolation is not established. Do not treat them as an isolated, unpowered coil-resistance test.
