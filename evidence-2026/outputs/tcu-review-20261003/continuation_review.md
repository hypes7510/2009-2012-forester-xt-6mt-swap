# Subaru TCU continuation review — 2026-10-03

This review adds to the existing project; it does not replace the archive, original measurements, or alignment notes. No vehicle wiring, firmware, or PCB has been changed.

## Source access and provenance

All four saved handoff files were opened. The conversation archive contains 158 item headings; prior assistant answers remain historical claims. The reference register remains unchanged, with its historical links marked NEEDS REVIEW.

The following original sources are accessible at their recorded locations:

- `C:/Users/<user>/Downloads/IMG_5306.Mp4`
- `C:/Users/<user>/Downloads/romraiderlog_20261002_193704.csv`: read directly, 651 rows.
- `C:/Users/<user>/Downloads/IMG_5297.Mp4`
- `C:/Users/<user>/Downloads/IMG_5298.mp4`
- `C:/Users/<user>/Downloads/Downloads.zip`: its directory was opened and inventoried; PNG contents were not visually reviewed in this pass. The images belong to 5306 per the user.
- `X:/CARS/subie/USDM Forester FSM 2010.zip`: opened; relevant PDFs extracted into this review folder, text extracted, and selected pages rendered and inspected.
- `X:/CARS/subie/USDM WRX-STI FSM 2015 (VA).zip`: accessible; its contents have not yet been analyzed in this pass.
- `C:/Users/<user>/OneDrive/Desktop/WIRING SYSTEM SECTION.zip`: accessible; the diagrams used here came from the Forester ZIP above.

**Correction:** the handoff's statement that the manuals were missing describes the previous review's access, not current access. No required named original source above is currently missing. No Hantek waveform capture has been supplied or analyzed. Videos were not re-decoded or listened through in this pass; fresh observations below come from the already saved upright JPEGs.

Archive filenames identify these as the user's manuals, but are not independent verification of VIN applicability. Extracted pages carry a 2013 production footer; preserve that detail and verify variant applicability against the car before building a harness.

## Deliverables and ledger limits

- `measurement_ledger.csv`: 92 source-tagged observation rows, including 24 fresh Fluke frame readings. Historical verbal and historical visual transcriptions remain distinct. Some rows describe the same event in different source summaries and must not be counted as independent experiments. The complete original field text is retained in `value`; uncertain signs, decimals, and RPM narration remain text.
- `5306_timepoint_recheck.csv`: 28 selected timestamps, exact nearest extracted frame, nearest original CSV sample, and wheel-speed range among samples within ±0.5 seconds. These rows are associations, not waveform measurements. The 157 s target is after the logger ends, so its CSV fields are blank.
- `5306_contact_1.jpg` through `5306_contact_4.jpg`: inspected contact sheets for those 28 timestamps.
- `zip_inventory.json`: directory inventory, retaining the misleading filename prefix without changing source identity.
- Extracted factory PDFs, their text, and rendered pages: reviewable source material.

Keep 5297 and 5298 separate from the 5306 CSV. No rear measurement rows were invented. The script is reproducible, but fresh visual transcriptions are human/model readings recorded in its `fresh` table; the script does not perform independent OCR validation.

## Manual findings and corrections

The recovered TCM I/O table, printed 4AT(diag)-12/13, confirms:

| Channel | B55 measurement pair | Factory diagnostic statement | What it establishes |
| --- | --- | --- | --- |
| Turbine | 1 positive, 2 return | Warm idle: 0 VAC in D; at least 1 VAC in N; 450–650 Ω sensor check | Pair identity and diagnostic conditions; not a complete output specification |
| Front | 27 positive, 16 return | Stopped: 0; at least 1 VAC at 20 km/h or above; 450–650 Ω sensor check | Pair identity; compatible with a passive magnetic pickup interpretation |
| Rear | 26 positive, 15 return | Stopped: 0; at least 2 VAC at 20 km/h or above | Different diagnostic threshold; no rear coil-resistance specification in this table |

The wiring diagram, printed WI-74 / AT-05, shows at the **TCM end**:

| B55 cavity | Diagram color | Correction/status |
| --- | --- | --- |
| 1 | R, red | Turbine signal |
| 2 | L, blue | **Earlier green claim is not supported at B55 by this diagram.** Colors change across some harness connections; do not identify a cavity by a remembered downstream color. |
| 27 | L, blue | Front signal |
| 16 | R, red | Front return |
| 26 | Sb, sky blue | Rear signal |
| 15 | Or, orange | Rear return |

The diagram convention, printed WI-5, views disconnected connectors from their terminal/mating face. Looking from the wire-entry/backprobe side mirrors that view. Match the housing outline, gaps and latch orientation before translating cavity numbers to a physical connector. No car connector photograph has been freshly matched here.

**Rear is a powered three-wire sensor circuit.** P1706, printed 4AT(diag)-70, checks at least 10 V at AT4-3 to transmission ground with ignition on and the sensor disconnected; AT4-1 routes to B55-15, and AT4-2 to B55-26. WI-74 agrees. This defeats any assumption that all three sensors can be characterized as identical unpowered VR coils. It does not, by itself, prove a Hall sensing element, output voltage, duty cycle, or push-pull/open-collector topology.

B55-2 remains a sensor return, not permission to connect chassis ground. The diagnostic harness short checks on printed 4AT(diag)-43 expect at least 1 MΩ to chassis with the specified connectors disconnected. That is a **disconnected harness test**, not proof of the powered TCM's internal impedance. Similarly, rear B55-15 is described as grounded in the connected I/O table, while the disconnected harness short test expects isolation. Preserve the test configurations rather than declaring a contradiction or universal grounding rule.

The 5298 resistance readings were recorded with the engine running and isolation unconfirmed. They are display observations, not valid isolated coil-resistance measurements. The separate user-reported turbine 596 Ω key-off reading remains separate; confirm disconnection/isolation before comparing it formally with the sensor-only diagnostic test.

## 5306 timing and fresh frame review

The working alignment remains video elapsed ≈ CSV elapsed, ±0.5 s. No new global offset was established. Instrument LCD refresh adds uncertainty beyond CSV timing. Integer-second verbal labels cannot uniquely identify a changing display.

Examples from the fresh review:

| Frame time, s | Fluke visually observed VAC | Nearest CSV at target time | Historical verbal record |
| ---: | ---: | --- | --- |
| 40.023 | 3.465 | 19 mph, 892 engine rpm at 39.897 s | 3.074 attributed to 40 s |
| 41.025 | 3.074 | 16 mph, 774 rpm at 41.032 s | 2.683 attributed to 41 s |
| 42.025 | 2.490 | 12 mph, 701 rpm at 41.941 s | 1.805 attributed to 42 s |
| 43.027 | 1.805 | 5 mph, 686 rpm at 43.075 s | 1.254 attributed to 43 s |
| 105.063 | 6.000 | 37 mph, 1509 rpm at 105.026 s | 6.161 attributed to 105 s |
| 106.063 | 6.181 | 37 mph, 1808 rpm at 105.934 s | 6.192 attributed to 106 s |
| 107.065 | 6.153 | 36 mph, 1208 rpm at 107.068 s | 6.135 attributed to 107 s |

These are separate observations. A verbal reading may refer to another frame within or around the stated second; it is not necessarily a misread. **Do not carry forward the old approximate speed/RPM pairs as exact under the current alignment.** At 105 s, for example, the new nearest sample is 1509 engine rpm, not the historical ~2173 rpm. At 107 s, the ±0.5 s wheel-speed window includes 36–37 mph.

Fresh stop/restart checks: the trace is nearly flat at 135.832 s while the Fluke still reads 0.308 VAC; small activity is present at 140.835 s; the final trace is nearly flat at 154.593 s while the meter reads 0.293 VAC; at 155.343 s the meter reads 0.000 VAC. This supports distinguishing trace transitions from LCD settling. It does not independently establish the start/stop speech timing.

The unknown fractional timestamp `1:23.x` stays unknown. Its historical reading is retained in the ledger but is not assigned a fabricated exact frame. The three original ~3.35 s CSV gaps remain missing samples. The 28 target times do not fall inside those gaps. No interpolation was performed.

## What front evidence supports

The user identified the moving probe pair as B55-16/27, and the recovered manual confirms that is the front input pair. The saved frames show a repeating signal during motion, declining meter readings during slowing, and near-zero readings at stops. Roughly 6.0–6.2 VAC at approximately 37 mph is supported by fresh frames as well as prior review.

This supports an output/road-speed-related front signal. It does not prove tooth count, a frequency-per-mph calibration, differential peak voltage, polarity, input impedance, or the amplitude required for reliable TCM decoding. The scope's wire-to-chassis statistics and the Fluke's across-pair AC readings are different quantities. Rear/front logger fields cannot identify the physical probes. Scope auto-frequency values remain unsuitable for calibrating the emulator without saved waveform cycle counts.

## Minimum additional capture set

This is a proposed characterization set, not a factory requirement or a guarantee that every operating condition is covered.

First confirm the capture hardware's common-ground, differential-input and voltage limits from its exact manual. The Hantek manual URL could not be retrieved in this pass; no safe differential capability was established. A differential measurement means recording the voltage **between** the two sensor leads. It does not mean putting an ordinary scope ground clip on the return lead. A rated differential probe is one route. Two synchronous channels measuring each lead against the same verified chassis reference, followed by A−B subtraction, is another only after input limits, loading, grounding and export capability are confirmed. Preserve both raw channels as well as the subtraction.

| Channel | Smallest useful new set | Reference needed |
| --- | --- | --- |
| Front 27−16 | Connected-TCM stationary baseline; steady low, medium and highest intended speed captures; start-to-motion and final-stop transitions | Synchronized independently checked vehicle speed; engine and logged turbine RPM recorded separately |
| Turbine 1−2 | Warm stationary N idle, another controlled N operating point, stationary D idle under proper restraint/procedure; one moving shift/coast sequence | Logged turbine RPM plus engine RPM and range; engine RPM alone is not turbine RPM |
| Rear 26−15 | Key-on stationary powered baseline; same speed plateaus and start/stop transitions as front, ideally simultaneous | Independently checked vehicle speed and verified AT4 power/return wiring |

For each steady capture save at least 20 readable cycles without clipping; for transitions save enough continuous waveform to show onset and settling. Choose the sampling rate after a short exploratory recording: target at least 20 samples per shortest cycle of interest, confirm by increasing it once, and retain sample interval, probe attenuation and raw data. Hantek bandwidth/sample rate sufficiency has not been verified here.

Record differential minimum/maximum, Vpp, DC mean, shape, cycle-count frequency, RMS with method specified, and individual-lead common-mode voltage if available. Record range, actual gear, speed with units, engine/turbine RPM, connector state, scope connection, channel scale/coupling, and a common event marker. Keep the sensor connected to the TCM for normal loaded captures. Sensor-only resistance tests require an unpowered, isolated sensor circuit.

A separate speed reference needs its own validation. A timestamped GNSS speed trace can cross-check steady road speed, but should not be treated as instantaneously accurate at launch/stop. A calibrated roller/dynamometer reference is another route. The proposed B310-33 pulse remains a candidate until its actual circuit, waveform and pulses-per-distance are verified. ABS/CAN speed may be useful operationally but should be cross-checked against the independent reference. Do not touch brake sensor circuits merely to obtain a pulse.

## Architecture decision and dependencies

Keep the original TCM as the **first bench research target**, because it lets us measure whether one generated input is decoded. This is a reversible engineering choice, not a conclusion that retaining it will satisfy the manual swap.

The manual establishes additional dependencies: P/R/N/D range inputs, ATF temperature input, seven solenoid outputs, CAN communication, and warnings/indicators. Reproducing three speeds cannot by itself demonstrate correct torque requests, cruise/VDC behavior or absence of DTCs. The retained TCM also expects automatic-transmission speed ratios and shift behavior; feeding it the real manual input-shaft speed without a validated strategy could violate those expectations. Neither a made-up turbine curve nor permanently forcing a range is justified by current evidence.

Before selecting the road architecture:

1. Document original-car DTCs and normal ranges/temperature/solenoid/network behavior while the original system is intact.
2. Build a dependency matrix: function, originating module, signal/pin or CAN message, recipient, timing, and consequence of loss. Include starting interlock, reverse lamps, neutral/clutch, cruise cancellation, VDC/ECM torque coordination, instrument indications and separate STI DCCD control requirements. These require comparison with the 2015 manual and the actual swap parts.
3. Characterize retained-TCM behavior on a powered bench harness with representative loads and measured inputs. Solenoid substitutes require current/thermal/diagnostic characterization; diagnostic coil resistance alone is not a resistor-load design.
4. Compare retaining TCM against a manual-compatible vehicle configuration and, if needed, a replacement communication controller. CAN pins in a wiring diagram do not provide message IDs, payload definitions or torque semantics.

Architecture therefore remains unresolved on evidence. No road-ready retained-TCM design is claimed.

## One-channel Pico development plan

After the waveform and TCM input requirements are established, start with the front channel: independent speed source → protected input interface → Pico timing generator → analog output interface → isolated bench TCM input pair.

The Pico computes timing; a separate output circuit makes the electrical signal the TCM sees. Select its voltage swing, common-mode behavior, output impedance, current limit and protection from measurements. A DAC with an amplifier is one candidate; a switching/current-output approach is another. Do not select the topology or component values from the present AC RMS points alone. Do not connect Pico GPIO directly to B55.

Firmware requirements to define before implementation: calibrated input-to-frequency mapping, continuous timing without phase resets on each speed update, defined zero-speed output, bounded slew/latency, startup disabled until valid inputs, stale-reference handling, watchdog behavior and a diagnostic log. Validate timing and waveform on a dummy load before the TCM; then sweep frequency/amplitude and compare TCM decoding, dropout and DTCs. Only extend to turbine and rear after each channel has its own electrical specification and acceptance results.

Automotive power, reverse-polarity/transient protection, grounding, connector harness and PCB remain separate uncompleted design tasks. The breadboard phase should stay on the bench.

## External claim checked in this pass

Analog Devices' [MAX9926 product documentation](https://www.analog.com/en/products/max9926.html) confirms it conditions VR inputs into timing pulses. It is not the analog sensor-output generator for this project. The historical reference register was intentionally left unchanged; this narrowly reviewed claim does not validate the other linked products or prior advice.
