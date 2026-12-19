# 2009–2010 Forester XT 4EAT (direct-control) and its TCM: sensors, ratios, diagnostics and fail-safe — requirements an emulator would face

Scope: USDM 2010 Forester XT (SH, EJ255, 4EAT with seven individually driven solenoids). Notes compiled 2026-12-07.

Source labels used below

- **[FSM …]** = the owner's local copy of the 2010 Forester factory service manual, cited by PDF file name and printed page number. Folders: `X:\CARS\subie\2010\TRANSMISSION SECTION\AUTOMATIC TRANSMISSION 4AT\` ("4AT-nn" pages), `…\AUTOMATIC TRANSMISSION DIAGNOSTICS 4ATdiag\` ("4AT(diag)-nn"), `X:\CARS\subie\2010\ENGINE 2 SECTION (H4DOTC)\GENERAL DESCRIPTION GDH4DOTC\` ("GD(H4DOTC)-nn"), `…\ENGINE DIAGNOSTICS ENH4DOTCdiag\` ("EN(H4DOTC)(diag)-nn"), `X:\CARS\subie\2010\BODY SECTION\LAN SYSTEM DIAGNOSTICS LANdiag\` ("LAN(diag)-nn"), `X:\CARS\subie\2010\CHASSIS SECTION\…` ("VDC(diag)-nn", "DI-nn", "WT-nn"). The same DTC/I-O text is also in `A:\<user>\Documents\ChatGPT\New project\outputs\tcu-review-20261003\`.
- **[Legacy-05 …]** = Subaru description-and-operation text for the **2005 Legacy 4AT** hosted on charm.li. It is a *different vehicle*, but it describes the same seven-solenoid direct-control 4AT (line pressure linear, lock-up duty, transfer duty, 2-4 brake duty, high clutch duty, low clutch duty, low & reverse duty). The 2010 Forester manual (local copy and the charm.li 2010 Forester tree) contains **no** description/operation or fail-safe chapter, so this is the closest factory text found. Treat as "same transmission family, not the same model".
- **[EndWrench-P2]** = Subaru EndWrench "4EAT Phase 2 Overview" (Winter 2004). This is the **older 1999–2004 Phase 2** unit with shift solenoids A/B. Labelled wherever used; do not assume it applies to the 2010 TCM.
- "Inference" and "arithmetic" are mine and are kept in the Inferences subsections.

Important negative finding up front: the 2010 Forester 4AT(diag) section has 17 chapters and **none of them is a fail-safe chapter or a "DTC detecting criteria" chapter for TCM codes**. The manual gives, for each TCM DTC, only a one-line detecting condition, a symptom list and a wiring/voltage/resistance check procedure. Numeric enable conditions, thresholds and timers for TCM codes are therefore **not found** in the factory manual; the only numeric detecting criteria in the manual are for the ECM-side codes (P0700, P0851/P0852, U0073/U0101/U0402, P0500).

---

## 1. Sensor hardware: what each speed sensor reads, pulses per revolution, sensor type, waveform, part numbers, and cross-check against the owner's measurements

### Takeaway
Factory text for the same direct-control 4AT family (2005 Legacy) gives: front sensor = passive coil on the front drive pinion shaft, 16 sine pulses per revolution; turbine sensor = passive coil on the high clutch drum, 32 sine pulses per revolution; rear sensor = Hall-element sensor on the transfer clutch drum, 30 pulses per revolution. The owner's 14.2 Hz/mph front measurement implies 16.0–16.5 pulses per pinion revolution and so confirms 16; the 777 Hz turbine observation does **not** fit 32 pulses at 1,200 rpm (it fits about 1,457 rpm) and needs a re-measurement with logged turbine rpm.

### Cited Findings

Location and identity (2010 Forester manual)
- The front vehicle speed sensor and the torque converter turbine speed sensor are both mounted on the outside of the transmission main case; the rear vehicle speed sensor is on the extension case. Component view items (5) turbine sensor, (7) front sensor, (9) rear sensor — [FSM 4AT "1 General Description.pdf", 4AT-7]; location figures — [FSM 4ATdiag "4 Electrical Component Location.pdf", 4AT(diag)-9/-10].
- Front and turbine sensors are removed together with the transmission harness assembly (the procedure for the front sensor drains ATF, drops the pan, disconnects the control valve connector and withdraws the whole harness; the turbine-sensor chapter simply refers to the front-sensor procedure). The rear sensor is a separate bolt-in part with its own connector and O-ring — [FSM 4AT "14 Front Vehicle Speed Sensor.pdf", 4AT-49 to 4AT-51; "16 Torque Converter Turbine Speed Sensor.pdf", 4AT-53; "15 Rear Vehicle Speed Sensor.pdf", 4AT-52]. Sensor bolt torque 7 N·m.
- The 2010 manual states **no** tooth counts, pulse counts or sensor technology for any of the three sensors (searched all 36 4AT and 17 4AT(diag) chapters for teeth/pulse/rotor/drum) — [FSM 4AT and 4ATdiag folders, whole section].

Electrical specifications (2010 Forester manual)
- Front sensor, TCM B55-27 (+) / B55-16: 450–650 Ω; 0 V stopped; 1 V AC or more at 20 km/h (12 mph) or more — [FSM 4ATdiag "5 Transmission Control Module TCM I-O Signal.pdf", 4AT(diag)-13]. Same 450–650 Ω at transmission connector T4-14/18 — [FSM 4ATdiag "15 Diagnostic Procedure with Diagnostic Trouble Code DTC.pdf", 4AT(diag)-48].
- Turbine sensor, B55-1 / B55-2: 450–650 Ω; 0 V AC idling warm in D; 1 V AC or more idling warm in N — [FSM 4ATdiag I-O Signal, 4AT(diag)-13]; 450–650 Ω at T4-5/10 — [FSM 4ATdiag DTC procedure, 4AT(diag)-43].
- Rear sensor, B55-26 / B55-15: 0 V stopped; 2 V AC or more at 20 km/h; **no resistance value given**; B55-15 ("rear vehicle speed sensor ground") is less than 1 Ω to chassis — [FSM 4ATdiag I-O Signal, 4AT(diag)-12/-13]. The sensor connector AT4 has three pins: 1 → B55-15, 2 → B55-26, 3 = ignition supply (10 V or more with ignition ON, fed from F/B fuse No. 12) — [FSM 4ATdiag DTC procedure, P1706, 4AT(diag)-70/-71].
- In P or N with the engine running, the Select Monitor "Turbine Revolution Speed" should be almost the same as "Engine Speed" — [FSM 4ATdiag DTC procedure, P0715 step 4, 4AT(diag)-43].
- The manual lists an oscilloscope as a general tool "for measuring the sensor" but prints no reference waveform — [FSM 4ATdiag "3 General Description.pdf", 4AT(diag)-6].

Rotating part, pulse count and sensor type (2005 Legacy 4AT factory description — same transmission family, different model)
- Front vehicle speed sensor: externally mounted on the transmission case, detects **front drive pinion shaft** speed, sends **sine-wave** signals, **16 pulses per rotation** — [Legacy-05 Front Vehicle Speed Sensor](https://charm.li/Subaru/2005/Legacy%20F6-3.0L/Repair%20and%20Diagnosis/Transmission%20and%20Drivetrain/Description%20and%20Operation/Sensor%20Systems/Front%20Vehicle%20Speed%20Sensor/).
- Torque converter turbine speed sensor: externally mounted on the transmission case, reads the periphery of the **high clutch drum**, which is coupled to the input shaft; **sine-wave, 32 pulses per rotation** — [Legacy-05 Torque Converter Turbine Speed Sensor](https://charm.li/Subaru/2005/Legacy%20F6-3.0L/Repair%20and%20Diagnosis/Transmission%20and%20Drivetrain/Description%20and%20Operation/Sensor%20Systems/Torque%20Converter%20Turbine%20Speed%20Sensor/).
- Rear vehicle speed sensor: a **Hall-element** sensor on the extension case; detects rear drive shaft speed from the periphery of the **transfer clutch drum**; sends pulse signals, **30 pulses per rotation** — [Legacy-05 Rear Vehicle Speed Sensor](https://charm.li/Subaru/2005/Legacy%20F6-3.0L/Repair%20and%20Diagnosis/Transmission%20and%20Drivetrain/Description%20and%20Operation/Sensor%20Systems/Rear%20Vehicle%20Speed%20Sensor/).
- Role of each signal in that description: front sensor = vehicle speed for shift, lock-up, line pressure and transfer control; rear sensor = transfer clutch control and backup if the front sensor fails; turbine sensor = input shaft speed, whose proportion to vehicle speed decides whether shifting is made — [Legacy-05 Input Signals table (image)](https://charm.li/Subaru/2005/Legacy%20F6-3.0L/Repair%20and%20Diagnosis/Transmission%20and%20Drivetrain/Description%20and%20Operation/Electro-Hydraulic%20Control%20System/Input%20Signals/).
- Older Phase 2 (1999–2004) for comparison: three sensors, all on the outside of the case, one for the front output shaft, one for the rear, one for turbine input speed; no tooth counts given — [EndWrench-P2](https://automotivetechinfo.com/wp-content/uploads/2004/02/Subaru-4EAT-Phase-2-Overview.pdf).

Part numbers (dealer-catalogue listing for 2010 Forester, role mapping not stated on the page)
- 31937AA071 "Sensor Assembly – Revolution, AT" (replaces 31937AA070) and 24030AA200 "Sensor and Harness Assembly, Transmission" (replaced by 24030AA201) are the two transmission speed-sensor items listed for the 2010 Forester including XT; the other "speed sensor" entries are ABS wheel sensors (27540AG1xx front, 27540SC0xx rear) — [subarupartsdeal 2010 Forester speed sensor list](https://subarupartsdeal.com/oem-2010-subaru-forester-speed_sensor.html).

Third-party observation on low-speed detectability
- An aftermarket ECU vendor's transmission-control guide reports that in its testing a Subaru rear output speed sensor "wasn't detectable until roughly 40kph" (transmission model not named; the page treats such sensors generically as VR) — [Link ECU knowledge base, auto control wiring](https://kb.linkecu.com/ecu-kb/latest/auto-control-wiring). Low reliability for this car; it conflicts with the factory check of 2 V AC at 20 km/h.

Owner's measurements used for the cross-check
- Front sensor: about 14.2 Hz per mph (fits 14.219 and 14.240 Hz/mph), AC amplitude about 0.150 V AC per mph across the pair; turbine: 596 Ω, 777.2 Hz at "approximately 1,200 engine rpm" in neutral with turbine rpm not logged, 2.4–2.7 V AC in N as a separate observation; rear: no waveform captured — [project baseline `A:\<user>\Documents\ChatGPT\New project\tcu_findings.md`, sections 3–4].
- Factory tyre size for the turbo model: P225/55R17 95H — [FSM "WHEEL AND TIRE SYSTEM WT\1 General Description.pdf", WT-2]. Front final reduction ratio, turbo: 4.111 (37/9) — [FSM 4AT General Description, 4AT-3].

### Inferences

Arithmetic cross-check, front sensor (assumptions stated)
- Pulses per mile = 14.2 Hz/mph × 3,600 s/h = **51,120 pulses per mile**.
- Geometric tyre size for 225/55R17: sidewall 225 × 0.55 = 123.75 mm; diameter 431.8 + 2 × 123.75 = 679.3 mm; circumference π × 679.3 = 2,134 mm; 1,609,344 mm / 2,134 mm = **754.1 rev/mile** (unloaded, new tyre; a loaded rolling tyre turns a few percent more revolutions than this — assumption, not sourced).
- Pulses per wheel revolution = 51,120 / 754.1 = **67.8** (geometric); per pinion revolution = 67.8 / 4.111 = **16.5**.
- If the reluctor has exactly 16 teeth on the pinion shaft: pulses per wheel revolution = 16 × 37/9 = 65.78, which requires 51,120 / 65.78 = **777 rev/mile**, i.e. an effective rolling circumference of 2,071 mm (97.0 % of the geometric value, effective radius about 330 mm). That is a normal loaded-radius reduction, so **16 pulses per pinion revolution is consistent with the measurement**. The neighbouring integers are not: 17 teeth would need 731 rev/mile (a tyre larger than the geometric size) and 15 teeth would need 829 rev/mile (a 9 % undersize tyre).
- Caveats: (a) the speed reference in the fit was a logger "front speed" value; if that value is the TCM's own calculation from this same sensor, the slope measures the TCM's internal constant rather than the tyres — it still implies 16 pulses with a programmed circumference near 2.07 m; (b) the actual tyres on the car were not recorded here.
- The reduction gear between the planetary output and the drive pinion is 1.000 (53/53) [FSM 4AT-3], so "pinion shaft" and "transmission output" speed are the same number.

Arithmetic cross-check, turbine sensor
- At 32 pulses per revolution, turbine frequency = rpm × 32/60 = 0.5333 Hz per rpm. 777.2 Hz ⇒ **1,457 rpm**.
- At exactly 1,200 rpm the same reading would need 38.9 pulses per revolution (39–40 teeth with a little converter slip). The turbine cannot run faster than the engine in steady neutral, so 777 Hz at a true 1,200 engine rpm is **incompatible with 32 pulses**.
- The two readings were not time-aligned and turbine rpm was not logged [tcu_findings.md, LEDGER-067], and the project file also records a separate, untimed engine-speed narration of 1,487 rpm from the same era; an engine speed near 1,460–1,490 rpm (cold fast idle) would make 777 Hz fit 32 pulses with a 0.98 speed ratio. This is a plausible reconciliation, **not** a confirmation. Resolve by logging TCM "Turbine Revolution Speed" and scope frequency together in P/N.

Derived signal relationships (valid only if 16 / 32 / 30 apply to this unit)
- Front: 14.2 Hz/mph (measured) = 8.82 Hz per km/h; pinion rpm = front Hz × 3.75 = 53.25 rpm per mph.
- Rear: transfer drum turns at pinion speed when the transfer clutch is not slipping (53/53 reduction, front and rear final drives both 4.111), so rear Hz ≈ front Hz × 30/16 = 1.875 × front ≈ **26.6 Hz/mph** (≈ 320 Hz at 12 mph).
- Turbine in gear with converter locked: turbine Hz = front Hz × (32/16) × gear ratio = front Hz × 5.570 (1st), 3.090 (2nd), 2.000 (3rd), 1.388 (4th), 4.544 (reverse). Engine/turbine rpm per mph when locked: 148.3 (1st), 82.3 (2nd), 53.25 (3rd), 37.0 (4th).
- Turbine idle in N at 700 rpm ≈ 373 Hz; at 6,500 rpm ≈ 3,467 Hz.

Sensor type and waveform
- Front and turbine sensors are passive two-wire variable-reluctance coils (450–650 Ω coil spec, AC output that grows with speed, no supply pin), consistent with the "sine wave" wording for the 2005 Legacy and with the owner's amplitude-versus-speed data (about ±15 V to chassis at 71 mph). The TCM must contain a zero-crossing/VR input stage for these two channels; minimum amplitude needed is not published (the manual's only figure is "1 V AC or more").
- The rear sensor is a powered three-wire device (ignition feed on AT4-3, ground return on B55-15 at chassis potential), consistent with the "Hall element" wording for the 2005 Legacy. The 2010 manual's "2 V AC or more" check is what an AC-range meter would read on a pulse train; the logic levels, pull-up arrangement (sensor push-pull versus open collector with TCM pull-up) and duty cycle are **not stated**.
- Part-number roles (inference from the service procedure): 24030AA200/201 "sensor and harness assembly" is most likely the transmission harness that carries the front and turbine sensors, and 31937AA071 the separately serviced rear sensor.

### Gaps
- Tooth counts for the 2009–2010 Forester specifically were not found in any factory text; 16/32/30 come from the 2005 Legacy description. Front = 16 is corroborated by measurement; turbine = 32 and rear = 30 are not yet corroborated on this car.
- No factory or forum oscilloscope reference waveform for any of the three sensors on this TCM generation was found.
- Rear sensor output stage, voltage levels and whether the TCM input has a pull-up: not found. Minimum VR amplitude / threshold of the TCM front and turbine inputs: not found.
- Catalogue confirmation of which part number is which sensor (exploded view) was not obtained; one dealer page even titles 31937AA071 "Reverse AT".
- diagnostdata.com (suggested source) returned an empty page to the fetch tool; not used.

---

## 2. Ratios: gears, final drive, transfer type

### Takeaway
The 2010 manual gives 1st 2.785, 2nd 1.545, 3rd 1.000, 4th 0.694, reverse 2.272; the turbo model has a 4.111 (37/9) front final drive and matching 4.111 rear differential, a 1.000 (53/53) reduction gear, and a multi-plate transfer (MPT), not VTD.

### Cited Findings
- Gear ratios: 1st 2.785, 2nd 1.545, 3rd 1.000, 4th 0.694, Rev 2.272 (same for non-turbo and turbo) — [FSM 4AT "1 General Description.pdf", 4AT-2].
- Planetary tooth counts: front sun 33, front pinion 21, front internal 75; rear sun 42, rear pinion 17, rear internal 75 — [FSM 4AT-2].
- Transfer type: multi-plate transfer (MPT), electronic-hydraulic control, for both engines; transfer clutch plates 5 (non-turbo) / 6 (turbo); transfer reduction gear ratio 1.000 (53/53) — [FSM 4AT General Description, 4AT-3].
- Front final reduction gear ratio: 2.5 L non-turbo 4.444 (40/9); **2.5 L turbo 4.111 (37/9)** — [FSM 4AT-3].
- Rear differential for 2.5 L turbo 4AT: T-type, identification B1, hypoid, 4.111 (37/9) — [FSM "DIFFERENTIALS DI\1 General Description.pdf", DI-2].
- Torque converter stall speed: 2,800–3,300 rpm (turbo); stall torque ratio 2.05–2.35 — [FSM 4AT-2].
- Clutch/brake plate counts differ on the turbo unit (high clutch 5, low clutch 7, 2-4 brake 4, low & reverse brake 7 drive plates) — [FSM 4AT-2].
- Transmission harness connector has 20 poles, inhibitor switch 12 poles — [FSM 4AT-3].
- An FWD mode exists: inserting a fuse in the FWD holder grounds TCM B54-10 (fuse removed 10.5 V or more, installed less than 1 V) — [FSM 4ATdiag I-O Signal, 4AT(diag)-13; "16 Diagnostic Procedure without Diagnostic Trouble Code DTC.pdf", 4AT(diag)-76/-77].

### Inferences
- The printed ratios follow from the tooth counts: 1st = (42+75)/42 = 2.786; 4th = 75/(33+75) = 0.694; reverse = 75/33 = 2.273; 2nd = 1 + (75/42)(33/108) = 1.546. An emulator can therefore use the exact fractions 117/42, 1.5456, 1, 75/108, 75/33.
- Overall ratios (gear × 4.111): 11.45, 6.35, 4.11, 2.85; reverse 9.34.

### Gaps
- None for ratios. The transmission identification code on this particular car was not verified (the baseline notes an unconfirmed candidate).

---

## 3. DTC detection conditions and fail-safe actions

### Takeaway
The 2010 TCM has 21 DTCs; the manual gives only qualitative detecting conditions (open/short, no or multiple range signals, "vehicle speed signal is abnormal", sensor/valve malfunction for ratio codes) plus pin-level pass/fail voltages and resistances, and says a confirmed fault makes the AT OIL TEMP lamp flash until key-off. A fail-safe table exists only in the 2005 Legacy 4AT description: speed sensors back each other up, a turbine-sensor fault limits the box to 3rd, and each failed solenoid is de-energized with a defined gear restriction.

### Cited Findings

The DTC list of the 2010 TCM
- Complete list: P0705, P0712, P0713, P0715, P0719, P0720, P0724, P0731, P0732, P0733, P0734, P0736, P0741, P0743, P0748, P0753, P0758, P0763, P0768, P0801, P1706, P1707, P1718, P1817 — [FSM 4ATdiag "14 List of Diagnostic Trouble Code DTC.pdf", 4AT(diag)-29/-30].
- **Not present in this TCM's list: P0717, P0722, P0700, P0711, P0730.** Turbine = P0715 only; front speed = P0720 only; rear speed = P1706; CAN = P1718. P0700 is an **ECM** code (see section 6) — [FSM 4AT(diag)-29/-30; FSM GDH4DOTC "1 List of Diagnostic Trouble Code DTC.pdf"].

How a fault is announced
- With a fault in an on-board-diagnosed item the ATF temperature warning lamp (AT OIL TEMP) flashes, from the moment the fault is confirmed after engine start until the ignition is switched off; earlier faults stay in memory. Normal pattern: lamp on at ignition ON, off about 2 s after engine start; fault pattern: blinking with 0.25 s steps — [FSM 4ATdiag "12 AT OIL TEMP Warning Light Display.pdf", 4AT(diag)-22].
- The lamp is driven over CAN: TCM "Diagnosis Lamp" → body integrated unit "ATF Temperature Lamp" → combination meter. The lamp-check procedure mentions cooling the ATF to 137 °C or less if it is 138 °C or more — [FSM 4AT(diag)-23/-24].
- The body integrated unit data list also shows "SPORT Blink" and "ATF Blink", both described as blinking when there is an AT failure and received from the TCM — [FSM LANdiag "9 Read Current Data.pdf", LAN(diag)-22/-23].
- Inspection mode used to confirm repairs: drive in D at 60 km/h (37 mph) for at least 10 s, then drive in manual mode — [FSM 4ATdiag "10 Inspection Mode.pdf", 4AT(diag)-19].
- TCM freeze-frame data exists — [FSM 4ATdiag "1 Basic Diagnostic Procedure.pdf", 4AT(diag)-2].

Per-code facts from the 2010 manual (detecting condition as printed, symptom, electrical pass criteria)

| DTC | Item | Detecting condition (manual wording, paraphrased) | Listed symptom | Electrical criteria in the procedure | Page |
|---|---|---|---|---|---|
| P0705 | Range (inhibitor) switch | Switch faulty; no range signal input; multiple range signals input at once | Lever position and indicator do not match | Selected range pin less than 1 V to chassis, every other range pin 8 V or more: P = B55-14, R = B55-13, N = B55-11, D = B55-10; switch common T7-1 to ground | 4AT(diag)-31 to -37 |
| P0712 | ATF temp "low input" | Input circuit open or shorted (list: sensor faulty or circuit **open**) | Excessive shift shock | 300–800 Ω at 80 °C; resistance must rise as ATF cools | 4AT(diag)-38/-39 |
| P0713 | ATF temp "high input" | Input circuit shorted | Excessive shift shock | B55-23 to B55-12 500 Ω or more; no short to ground | 4AT(diag)-40/-41 |
| P0715 | Turbine speed sensor | TCM input circuit open or shorted | Excessive shift shock | 450–650 Ω; no short to ground; in P/N turbine speed ≈ engine speed | 4AT(diag)-42/-43 |
| P0719 / P0724 | Brake switch low / high | Brake switch malfunction, input open (P0724 list: shorted) | No downshift on downhill; neutral control does not operate | Signal arrives via body integrated unit over CAN; first step is "check CAN DTC" | 4AT(diag)-44 to -50 |
| P0720 | Front vehicle speed sensor | Vehicle speed signal abnormal; harness open or shorted | Neutral control and slip lock-up do not operate; poor driving performance | 450–650 Ω; Select Monitor "Front Wheel Speed" must track the speedometer up to 60 km/h | 4AT(diag)-47/-48 |
| P0731–P0734, P0736 | Gear 1/2/3/4/Reverse incorrect ratio | Vehicle (speed) sensor, turbine speed sensor or control valve malfunction | Shift point wrong; shift shock; tight-corner braking; no reverse; **gear position held by fail-safe function** | Procedure: check ECM throttle codes (P0122, P0123, P0222, P0223, P2109, P2135), then P1718, then the P0720 and P0715 checks; otherwise TCM or mechanical | 4AT(diag)-51/-52 |
| P0741 | Lock-up performance / stuck off | Lock-up clutch malfunction; sticky valve | No lock-up | Procedure: engine speed data must match the tachometer; then P0715 and P0720 checks | 4AT(diag)-52 |
| P0743 | Lock-up duty solenoid | Output circuit open or shorted | No lock-up (after warm-up) | 2.0–6.0 Ω (T4-12 to T4-20); duty 95 % in D at 60 km/h, 0 % in N | 4AT(diag)-53 to -55 |
| P0748 | Line pressure linear solenoid | Output circuit open or shorted | Excessive shift shock | 4.0–8.0 Ω (T4-1 to T4-2) | 4AT(diag)-56/-57 |
| P0753 | Low clutch duty solenoid ("shift solenoid A") | Output circuit open or shorted | Excessive shift shock | 2.0–6.0 Ω (T4-4 to T4-20); duty 100 % in P/N with pedal pressed, 0 % in D | 4AT(diag)-58/-59 |
| P0758 | 2-4 brake duty solenoid ("B") | Output circuit open or shorted | Excessive shift shock | 2.0–6.0 Ω (T4-3 to T4-20); 100 % in N, 0 % in 2nd | 4AT(diag)-60/-61 |
| P0763 | High clutch duty solenoid ("C") | Output circuit open or shorted | Excessive shift shock | 2.0–6.0 Ω (T4-7 to T4-20); 0 % in 3rd/4th, 100 % in N | 4AT(diag)-62 to -64 |
| P0768 | Low & reverse duty solenoid ("D") | Output circuit open or shorted | Gear is not changed | 2.0–6.0 Ω (T4-6 to T4-20); 100 % in N, 55 % in manual 1st on overrun | 4AT(diag)-65 to -67 |
| P0801 | Reverse inhibit control | Shift lock solenoid fault; reverse inhibit circuit open/short | N→R possible above 20 km/h, or N→R impossible | Solenoid 7.0–21.0 Ω, driven by the body integrated unit (B279-12) | 4AT(diag)-68/-69 |
| P1706 | Rear vehicle speed sensor | TCM input circuit open or shorted | No lock-up; tight-corner braking | AT4-3 supply 10 V or more; about 2 V AC or more at 20 km/h across B55-26/15 | 4AT(diag)-70/-71 |
| P1707 | Transfer (AWD) duty solenoid | Output circuit open or shorted | Tight-corner braking; front wheels slip on slippery roads | 2.0–6.0 Ω (T4-8 to T4-20); duty about 5 % in N at rest, about 18–35 % in D | 4AT(diag)-72/-73 |
| P1718 | CAN communication | CAN circuit open or shorted; diagnosis referred to the LAN section | — | See DTC-combination table below | 4AT(diag)-30, -73 |
| P1817 | SPORT mode switch | Input circuit shorted | Manual/SPORT mode unavailable | B54-17: less than 1 V when ON, 8 V or more (procedure: 10 V or more) when OFF | 4AT(diag)-74/-75 |

- Naming oddity to carry forward: the list assigns "open" to P0712 (low input) and "shorted" to P0713 (high input), while the I-O table shows the sensor voltage falling with temperature (3.5–4.3 V and 2.5–7 kΩ at 20 °C; 1.0–2.2 V and 300–800 Ω at 80 °C) — [FSM 4AT(diag)-29, -12].
- While wheels are spun on a lift for these checks, front/rear wheel-speed difference will light the ABS or VDC lamp; the manual says to clear VDC memory afterwards — [FSM 4AT(diag)-48 and repeated notes].

CAN-loss code combinations (manual table)
- ECM silent: body integrated unit U1221, **TCM P1718**, VDC/ABS C0057. TCM silent: body unit U1222, ECM U0101, VDC/ABS C0057 (as printed). VDC/ABS silent: body unit U1223, ECM U0122, **TCM P1718** — [FSM LANdiag "13 List of Diagnostic Trouble Code DTC.pdf", LAN(diag)-34].
- VDC module also has C0044 "TCM communication circuit" (no CAN signal from TCM) and C0045/2923H "TCM malfunction" (AT control module malfunction; first step: check for DTCs in the AT system). Listed symptom for both: ABS does not operate, VDC does not operate — [FSM VDCdiag "11 List of Diagnostic Trouble Code DTC.pdf", VDC(diag)-34; "12 Diagnostic Procedure with Diagnostic Trouble Code DTC.pdf", VDC(diag)-57, -60].

Fail-safe actions — 2005 Legacy direct-control 4AT description (closest factory text; not in the 2010 Forester manual)
- Front and rear speed sensors: dual sensing; if one fails, control continues normally on the other.
- Accelerator pedal position: a fixed assumed angle is used.
- Inhibitor switch giving several signals at once: range chosen by priority D > R > N > P.
- Line pressure linear solenoid: de-energized, line pressure goes to maximum.
- Lock-up duty solenoid: de-energized, lock-up released.
- Transfer duty solenoid: de-energized, transfer clutch pressure removed, no drive to the rear axle (FWD state).
- 2-4 brake duty solenoid: de-energized, gears limited to 2nd or 3rd.
- Low clutch duty solenoid: de-energized, gears limited to 3rd or 4th.
- High clutch duty solenoid: de-energized, gears limited to 2nd or 3rd.
- Low & reverse duty solenoid: de-energized, gears limited to 1st.
- **Turbine speed sensor fault: gears limited to 3rd.**
- All from — [Legacy-05 Fail-Safe Function](https://charm.li/Subaru/2005/Legacy%20F6-3.0L/Repair%20and%20Diagnosis/Transmission%20and%20Drivetrain/Description%20and%20Operation/Fail-Safe%20Function/).
- Items the 2005 Legacy TCM self-diagnoses: rear and front speed sensors, throttle position, the seven solenoids, ATF temperature sensor, CAN communication circuit, inhibitor switch, brake switch, sports shift switch, engine speed signal, lock-up clutch, turbine speed sensor, **1st/2nd/3rd/4th/R gear ratios**, shift lock solenoid — [Legacy-05 On-Board Diagnostics, Function (image table)](https://charm.li/Subaru/2005/Legacy%20F6-3.0L/Repair%20and%20Diagnosis/Transmission%20and%20Drivetrain/Description%20and%20Operation/On-Board%20Diagnostics%20System/Function/). On that car the SPORT lamp flashes instead of AT OIL TEMP — [Legacy-05 Operation of Sport Indicator Light](https://charm.li/Subaru/2005/Legacy%20F6-3.0L/Repair%20and%20Diagnosis/Transmission%20and%20Drivetrain/Description%20and%20Operation/On-Board%20Diagnostics%20System/Operation%20of%20Sport%20Indicator%20Light/).

Older Phase 2 (1999–2004, shift-solenoid type) detection conditions and fail-safe, for orientation only
- Speed sensor 1 and 2: fault = no signal input above 20 km/h; one failed → the other is used (symptom: tight-corner braking), both failed → 3rd gear / fails to shift. Turbine sensor: fault = no signal in ranges other than N while both vehicle speed sensors are working and the vehicle is travelling. Engine speed signal: no input above 10 km/h. Any shift solenoid fault → both off → 3rd gear. Transfer solenoid fault → off → transfer pressure **maximum** (opposite of the 2005 Legacy text). Throttle sensor fault → assumes 3/8 opening. Also: ABS operation forces 3rd gear; no 4th gear below about 12 °C ATF — [EndWrench-P2](https://automotivetechinfo.com/wp-content/uploads/2004/02/Subaru-4EAT-Phase-2-Overview.pdf).

### Inferences
- The 2010 manual's symptom lists agree with the 2005 Legacy fail-safe text where they overlap: P1707 symptom "front wheels slip" and the FWD-fuse state both correspond to a de-energized transfer solenoid (less than 1 V = FWD in the I-O table); lock-up "released" = less than 1 V; and the line-pressure solenoid voltage is lower at full throttle than at closed throttle, matching "de-energized = maximum pressure". This supports (but does not prove) using the Legacy table for the 2010 TCM.
- The 2010 symptoms for P0720 (neutral control and slip lock-up stop) and P1706 (no lock-up, tight-corner braking) indicate that losing either speed sensor disables lock-up-related functions even though driving continues on the other sensor.
- "Gear position held by fail-safe function" under P0731–P0736 means a ratio code is itself a limp-mode trigger on the 2010 TCM; which gear is held is not stated (3rd is the likely default by analogy with the turbine-sensor fail-safe).
- The inspection-mode recipe (D at 60 km/h for at least 10 s) suggests the TCM's monitors, including the ratio and speed-sensor checks, are expected to complete within roughly 10 s of steady driving at 60 km/h; not a published timer.
- The 138 °C note suggests the AT OIL TEMP lamp's steady-on (overheat) threshold is about 138 °C.
- Because every solenoid fault response is "de-energize", an emulated TCM that sees an open solenoid circuit will stop driving that output; that is harmless with no valve body, but it sets a code, flashes AT OIL TEMP and (probably) requests the MIL.

### Gaps
- Numeric enable conditions, thresholds and debounce times for every TCM code (P0705, P0712/P0713 voltage limits, P0715/P0720/P1706 minimum-speed and time criteria, P0731–P0736 ratio tolerance and time, P0741 slip rpm and time, solenoid current/voltage thresholds, P1718 timeout): **not found** in the 2010 manual or in any web source located. A search for Subaru 4AT ratio-code criteria returned only other makes.
- Which TCM faults raise the MIL request to the ECM (P0700) versus only the AT OIL TEMP lamp: not found.
- Whether fail-safe latches until key-off or self-heals when the signal returns: only the lamp behaviour (flash until ignition OFF) is stated.
- The Subaru of America "4EAT Phase II" training module (with a fail-safe section) was only found behind a document-sharing wall and was not read.

---

## 4. Consequence for emulation: is turbine speed compared with output speed × commanded ratio, and are front and rear speeds compared?

### Takeaway
Yes to both, with different strength of evidence. The 2010 manual ties the gear-ratio codes to the vehicle speed sensor, the turbine sensor and the valve body, and ties the lock-up performance code to engine speed versus turbine speed; factory text for the same transmission family lists the 1st–4th and reverse ratios as diagnosed items and describes shift decisions from the turbine-to-vehicle-speed proportion. The manual also states that the TCM flags a front/rear rotation difference of 4 % or more. A fixed or unrelated turbine signal should therefore be expected to trip ratio or lock-up codes and the fail-safe gear hold.

### Cited Findings
- 2010 manual: P0731–P0734 and P0736 are attributed to "vehicle sensor, torque converter turbine speed sensor or control valve malfunction", and their diagnostic path is: ECM throttle codes → CAN code P1718 → front speed sensor checks (P0720 procedure) → turbine sensor checks (P0715 procedure) → TCM/mechanical — [FSM 4AT(diag)-29, -51, -52].
- 2010 manual: P0741 path is: engine speed data versus tachometer → turbine sensor checks → front speed sensor checks → TCM/mechanical — [FSM 4AT(diag)-52].
- 2010 manual: the TCM sends the body unit a flag described as blinking when the difference in rotation between front and rear wheels is 4 % or more ("Tire diameter abnormal 2", 4AT only), and a separate flag lit when the FWD fuse is fitted ("Tire diameter abnormal 1") — [FSM LANdiag "9 Read Current Data.pdf", LAN(diag)-23].
- 2010 manual: TCM live data include Front Wheel Speed, Rear Wheel Speed, Engine Speed, Turbine Revolution Speed, Gear Position, ATF Temp, Accel. Opening Angle, the seven solenoid duties, range switch bits, ABS Signal, Cruise Control Signal, Stop Light Switch, FWD Switch — [FSM 4ATdiag "7 Read Current Data.pdf", 4AT(diag)-16].
- 2010 manual: slip lock-up runs at a steady 35–40 km/h with ATF at 50–100 °C (lock-up duty 25–45 %), and does not operate with the wheels off the ground because there is no road load — [FSM 4AT "4 Road Test.pdf", 4AT-28].
- 2005 Legacy 4AT: the diagnosed-items table includes "1, 2, 3, 4, R gear ratios", "lockup clutch", "engine speed signal" and the turbine sensor — [Legacy-05 On-Board Diagnostics, Function](https://charm.li/Subaru/2005/Legacy%20F6-3.0L/Repair%20and%20Diagnosis/Transmission%20and%20Drivetrain/Description%20and%20Operation/On-Board%20Diagnostics%20System/Function/).
- 2005 Legacy 4AT: during a shift the TCM continuously monitors the shift sequence through the vehicle speed sensors and the turbine speed sensor for feedback control while requesting a torque reduction from the ECM — [Legacy-05 Shifting Control](https://charm.li/Subaru/2005/Legacy%20F6-3.0L/Repair%20and%20Diagnosis/Transmission%20and%20Drivetrain/Description%20and%20Operation/Transmission%20Control%20Module%20%28TCM%29/Shifting%20Control/).
- 2005 Legacy 4AT control-item tables: ordinary shift control uses pedal position, rear and front speed, engine speed and range; adaptive (learning) control and shift pressure control use the turbine signal; AWD "slip detection" and "steering" control use rear and front speed plus pedal/throttle position; ABS-in-operation control uses the ABS signal, both speeds and the brake switch; ordinary transfer control also uses range, ATF temperature and the FWD switch; range lock control uses both speeds and range — [Legacy-05 Control System (image tables)](https://charm.li/Subaru/2005/Legacy%20F6-3.0L/Repair%20and%20Diagnosis/Transmission%20and%20Drivetrain/Description%20and%20Operation/Transmission%20Control%20Module%20%28TCM%29/Control%20System/).
- 2005 Legacy 4AT transfer control modes: basic (by engine torque, throttle and vehicle speed, 1st–4th and reverse), slip control (pressure follows the amount of slip, released when slip falls below a set value), turning control (pressure reduced when a turn is detected), ABS control, and P/N range control — [Legacy-05 AWD Transfer Clutch Control (images)](https://charm.li/Subaru/2005/Legacy%20F6-3.0L/Repair%20and%20Diagnosis/Transmission%20and%20Drivetrain/Description%20and%20Operation/Transmission%20Control%20Module%20%28TCM%29/AWD%20Transfer%20Clutch%20Control/).
- 2005 Legacy 4AT: ATF temperature is used to inhibit lock-up and to release overdrive — [Legacy-05 Input Signals](https://charm.li/Subaru/2005/Legacy%20F6-3.0L/Repair%20and%20Diagnosis/Transmission%20and%20Drivetrain/Description%20and%20Operation/Electro-Hydraulic%20Control%20System/Input%20Signals/).
- Phase 2 (older) wording: the TCM calculates the actual gear ratio in real time by dividing turbine speed by output speed, and learning control times each shift from the turbine signal — [EndWrench-P2](https://automotivetechinfo.com/wp-content/uploads/2004/02/Subaru-4EAT-Phase-2-Overview.pdf).

### Inferences
- What the manual says versus what is inferred: the manual never prints the formula "turbine ÷ output = commanded ratio ± x %"; it names the two sensors as the causes of a ratio code and lists the gear ratios as diagnosed items. That the comparison is turbine speed against front output speed times the ratio of the commanded gear is an inference, but a strong one.
- Requirements on an emulator that keeps the stock TCM alive:
  1. Front and rear signals must stay within 4 % of each other in shaft-speed terms (rear Hz ≈ 1.875 × front Hz if 30/16 is right) or the AWD lamp flag is raised; larger or one-sided loss leads to P0720/P1706 and the loss of lock-up functions.
  2. Turbine frequency must follow front frequency × 2 × ratio of the gear the TCM currently commands (read from the solenoid outputs or the TCM's gear-position data), and must ramp plausibly during a commanded shift, because the TCM watches the turbine during shifts and adapts pressures (learning) from the timing.
  3. In P and N the turbine should read close to engine speed; in D at rest it should read zero (I-O table: 0 V AC in D, 1 V AC or more in N at idle).
  4. When lock-up is commanded the TCM expects turbine ≈ engine speed. Engine speed reaches the TCM from the ECM over CAN and is real, so in a manual-gearbox car "turbine = road speed × 4EAT ratio" will generally **not** equal engine speed. This creates a structural conflict between satisfying the ratio check and satisfying the lock-up slip check.
  5. Two ways out of item 4, both untested: (a) derive all three emulated speeds from engine rpm (turbine = engine rpm; front/rear = engine rpm ÷ commanded ratio), which keeps ratio and slip consistent but gives the TCM a fictitious road speed; nothing in the manual shows the TCM's speed being used by the ECM or VDC (the ECM's vehicle speed comes from the ABS/VDC unit, section 6), yet the TCM's shift scheduling would then run on a speed that jumps at each "shift"; or (b) keep true road speed and prevent lock-up from ever being commanded, for example with an ATF-temperature resistor in the cold range, relying on the lock-up inhibition by ATF temperature. The inhibition threshold for this TCM is not published, and the TCM list has no ATF-temperature rationality code (only circuit low/high), so a fixed resistor inside 300 Ω–7 kΩ should not set a temperature code.
- Front and rear speeds: beyond the 4 % flag, the rear signal is the declared backup for the front signal, so a missing rear signal alone still sets P1706 and (per the 2010 symptom list) stops lock-up.
- Range inputs: exactly one of the four range pins must be pulled below 1 V; none or several sets P0705. The ECM independently cross-checks its own neutral-switch pin against the P/N state the TCM reports (section 6), so an emulated range must be consistent on both modules.

### Gaps
- Ratio tolerance, slip threshold, minimum speed and timers for P073x/P0741: not found.
- Whether the TCM also compares its own speed sensors with ABS wheel speeds received over CAN: nothing found either way (only an on/off "ABS signal" is documented as an input).
- Whether the TCM broadcasts its vehicle speed and whether any module consumes it: not documented in the manual; needs a CAN capture.
- Behaviour of the learning control when shifts complete "instantly" or with odd timing from an emulator: unknown.

---

## 5. Solenoid loads: resistance specifications and implications for dummy loads

### Takeaway
Six duty solenoids are specified at 2.0–4.5 Ω measured at the TCM pin (2.0–6.0 Ω at the transmission connector) and the line-pressure linear solenoid at 4.0–6.0 Ω at the TCM pins (4.0–8.0 Ω at the connector). Each has its own open/short DTC, so with the valve body gone every output needs a load in that range; a plain resistor is a heavy, hot and electrically imperfect substitute for an inductive coil.

### Cited Findings
- TCM-pin specifications (ignition ON) — [FSM 4ATdiag I-O Signal, 4AT(diag)-13]:

| Output | TCM pin (to ground) | Resistance at TCM | Voltage states |
|---|---|---|---|
| Line pressure linear solenoid | B55-4 (+) / B55-3 (return, less than 1 Ω to chassis) | 4.0–6.0 Ω | 3.7–7.7 V in R at closed throttle; 1.1–5.1 V in R at full throttle |
| Lock-up duty | B55-6 | 2.0–4.5 Ω | 10.5 V or more when locked up; less than 1 V when released |
| Transfer duty | B55-5 | 2.0–4.5 Ω | less than 1 V with FWD fuse fitted; 2.0–3.0 V with fuse removed, 1st gear |
| 2-4 brake duty | B54-4 | 2.0–4.5 Ω | 5.0 V or more in P/N; less than 1 V in 2nd or 4th |
| High clutch duty | B54-6 | 2.0–4.5 Ω | less than 1 V in 3rd or 4th; 5.0 V or more in P/N |
| Low clutch duty | B54-7 | 2.0–4.5 Ω | less than 1 V in 1st or 2nd; 5.0 V or more in P/N |
| Low & reverse duty | B54-5 | 2.0–4.5 Ω | 5.0 V or more except "1" range; 2.5–5.0 V with "1" range signal |

- At the transmission connector the DTC procedures accept 2.0–6.0 Ω for each duty solenoid (to common pin T4-20 / transmission ground) and 4.0–8.0 Ω for the line-pressure solenoid (T4-1 to T4-2) — [FSM 4AT(diag)-53, -56, -58, -60, -62, -65, -72].
- Each solenoid code's detecting condition is simply that the output circuit is open or shorted — [FSM 4AT(diag)-30, -53, -56, -58, -60, -62, -65, -72].
- Duty readings by state: low clutch, 2-4 brake, high clutch and low & reverse all read 100 % in N (with the pedal pressed, engine stopped, ignition ON) and 0 % when their element is applied; lock-up 95 % locked, 0 % in N; transfer about 5 % in N and 18–35 % in D; low & reverse 55 % in manual 1st — [FSM 4AT(diag)-54, -59, -61, -63, -66, -73].
- In the in-transmission checks each duty solenoid is measured from its control-valve connector pin (AT2) to transmission ground, i.e. the coils are grounded at the transmission; the control valve body is replaced only as an assembly — [FSM 4AT(diag)-54, -59, -61, -63, -66, -73; FSM 4AT "18 Control Valve Body.pdf", 4AT-56].
- 2005 Legacy 4AT: the line-pressure solenoid responds to current instructions; the clutch/brake/transfer solenoids respond to duty instructions; a failed solenoid circuit is de-energized by the TCM — [Legacy-05 Line Pressure Linear Solenoid](https://charm.li/Subaru/2005/Legacy%20F6-3.0L/Repair%20and%20Diagnosis/Transmission%20and%20Drivetrain/Description%20and%20Operation/Sensor%20Systems/Line%20Pressure%20Linear%20Solenoid/); [Legacy-05 Fail-Safe Function](https://charm.li/Subaru/2005/Legacy%20F6-3.0L/Repair%20and%20Diagnosis/Transmission%20and%20Drivetrain/Description%20and%20Operation/Fail-Safe%20Function/).

### Inferences
- The TCM switches the high side (voltage appears on the pin relative to chassis; the loads return to transmission ground), and the line-pressure solenoid has a dedicated return wire through the TCM (B55-3), which is typical of closed-loop current control. A dummy for that channel should sit between B55-4 and B55-3, not to chassis.
- The four shift elements are applied at 0 % duty and released at 100 %, so in P/N (where a swapped car would sit, if the emulator reports N) four outputs are driven at full duty with "5 V or more" average on the pin, and in "D" the lock-up output can reach battery voltage.
- Dummy-load arithmetic (mine): a 3 Ω resistor at 14 V draws 4.7 A and dissipates about 65 W at 100 % on-time; at an average of 5–7 V it still dissipates roughly 8–16 W per channel. Seven channels of chassis-mounted power resistors are needed, or the real solenoids/valve body kept as an electrical load. The TCM's average-voltage figures suggest current-limited or chopped drive, and a non-inductive resistor changes the current waveform the driver sees; whether its short-circuit detection tolerates that is unknown.
- Raising the resistance to cut heat is bounded by the open-circuit threshold, which is unpublished; staying inside 2.0–4.5 Ω (duty solenoids) and 4.0–6.0 Ω (linear solenoid) at the TCM pin is the only range the manual endorses.
- Fitting the FWD fuse keeps the transfer output at less than 1 V (and lights the AWD lamp); the transfer circuit would presumably still be checked for open/short.

### Gaps
- Open/short detection method (current sense versus voltage feedback), thresholds, and whether the check runs with the output off, on, or both: not found.
- PWM frequency of the duty solenoids and the current range of the linear solenoid: not found for this TCM (a scope capture on the stock car would settle it).
- Coil inductance of the solenoids: not found.

---

## 6. What the TCM transmits to and needs from other modules, and what the ECM / VDC / body unit do with it

### Takeaway
On the 500 kbit/s high-speed CAN the TCM exchanges an engine–AT cooperation signal with the ECM (torque-down by ignition retard and fuel cut, with an ECM permission flag), sends range/gear position, warning-lamp, buzzer and AWD-lamp flags to the body unit and meter, and a MIL request to the ECM; it receives engine speed, pedal position, cruise, brake-switch and ABS information. Its absence or malfunction is diagnosed by the ECM (U0101/U0402, P0700, P0851/P0852), the VDC unit (C0044, C0045 "TCM malfunction") and the body unit (U1222).

### Cited Findings

Bus facts (2010 manual)
- ECM, TCM, VDC control module and body integrated unit share the high-speed CAN: CAN 2.0B, 11-bit identifiers, ISO 11898, 500 kbps — [FSM GDH4DOTC "2 Diagnostic Trouble Code DTC Detecting Criteria.pdf", GD(H4DOTC)-229]. TCM pins B55-18 (CAN +) and B55-17 (CAN −) — [FSM 4AT(diag)-13].

ECM-side diagnostics that involve the TCM (2010 manual, with numbers)
- **P0700**: set when CAN communication with the TCM exists and the TCM sends a MIL lighting request; battery 10.9 V or more; 2,500 ms; MIL on at once — [FSM GD(H4DOTC)-163]. Its procedure sends the technician to the AT diagnostics — [FSM ENH4DOTCdiag "20 Diagnostic Procedure with Diagnostic Trouble Code DTC.pdf", EN(H4DOTC)(diag)-250].
- **P0851 / P0852** (AT model): the ECM compares its own neutral-switch terminal with the P/N range state received from the TCM; mismatch counted 100 times, battery 10.9 V or more, starter off, from 2 s after start; MIL after two consecutive driving cycles; symptom "improper idling" — [FSM GD(H4DOTC)-164/-165; EN(H4DOTC)(diag)-251].
- **U0073 / U0101 (TCU data not loaded) / U0402 (TCU data abnormal)**: fault when the bus-off or error-warning flag is set, or no identifier is received from a drive-system module for 500 ms, or its data are not updated for 2,000 ms; engine running, starter off, battery above 10.9 V; 2 s; MIL on at once — [FSM GD(H4DOTC)-229 to -231].
- **P0500**: the ECM takes vehicle speed from the ABS/VDC unit over CAN (front wheel speeds), not from the TCM — [FSM GD(H4DOTC)-152; also `X:\CARS\subie\2 Diagnostic Trouble Code DTC Detecting Criteria.pdf`].
- ECM live data related to the AT: "AT Vehicle ID Signal", "Neutral Position Switch", "Retard Signal from AT" (AT cooperative retard demand), "Fuel Cut Signal from AT" (AT cooperative fuel-cut demand), "Torque permission signal" (AT cooperation permitted/prohibited), plus the VDC pair "Request Torque Down VDC" and "Ban of Torque Down" — [FSM ENH4DOTCdiag "9 Subaru Select Monitor.pdf", EN(H4DOTC)(diag)-37/-38].
- ECM pins: neutral position switch B136-31; "AT/MT identification" B136-15; CAN B136-27/-35 — [FSM ENH4DOTCdiag "5 Engine Control Module ECM I-O Signal.pdf", EN(H4DOTC)(diag)-18, -21].
- Misfire monitoring is suspended while "vehicle dynamic control or AT torque control" is operating — [FSM GD(H4DOTC)-85].

Body unit / meter side (2010 manual)
- Data the body integrated unit receives from the TCM: Shift Position (0–7: 1, 2, 3, 4, D, N, R, P; 8 = no input or manual mode), SPORT shift stage (0 = off, 1–5 gear display, 6 = fail, 7 = ATF temperature high/low), SPORT lamp, SPORT blink and ATF blink (AT failure), ATF temperature lamp, AWD/"tire diameter" flags (FWD fuse; front/rear difference 4 % or more), shift up/down indication, two SPORT-shift buzzer flags (shift prohibited; ATF high temperature), AT vehicle ID. Most are relayed to the combination meter — [FSM LANdiag "9 Read Current Data.pdf", LAN(diag)-20, -22, -23].
- The body unit holds an "MT/AT" customise setting — [FSM LAN(diag) Read Current Data, customise list].
- Brake switch state reaches the TCM from the body unit (the P0719/P0724 procedures start with CAN codes and the body unit's stop-light data) and the shift-lock/reverse-inhibit solenoid is driven by the body unit — [FSM 4AT(diag)-44/-45, -49/-50, -68/-69].

VDC side (2010 manual)
- C0044 = no CAN signal from the TCM; C0045 (2923H) = TCM malfunction, first check is AT DTCs; C0045 (2922H/2932H) = wrong VDC module specification, with AT units marked Z1 and MT units Z2 and a selectable parameter; all list "ABS does not operate / VDC does not operate" as the symptom — [FSM VDC(diag)-34, -57, -58, -60].
- VDC freeze-frame data include gear position; clutch-switch and reverse-signal items are "MT only" (fixed OFF on AT vehicles) — [FSM VDCdiag "6 Subaru Select Monitor.pdf"].

Signal table from the 2005 Legacy 4AT description (same family)
- Sent by TCM: ENG–AT cooperation signal (to ECM), range position (to ECM; body unit and meter), AT warning-lamp signal, sports-shift buzzer signal, AWD warning-lamp signal (also the FWD indicator) (to body unit and meter).
- Received by TCM: sports/manual mode switch, upshift, downshift and brake switch (from body unit), ABS signal (from ABS unit), ENG–AT cooperation signal (from ECM) — [Legacy-05 CAN Communication Signals Control (image table)](https://charm.li/Subaru/2005/Legacy%20F6-3.0L/Repair%20and%20Diagnosis/Transmission%20and%20Drivetrain/Description%20and%20Operation/Transmission%20Control%20Module%20%28TCM%29/Can%20Communication%20Signals%20Control/).
- Engine cooperative control: during a shift the TCM outputs a torque-down request and the ECM retards ignition to cut torque briefly; ABS cooperative control selects a suitable gear during ABS operation; separate shift maps exist for very high ATF temperature, for low ATF/coolant temperature and for cruise control — [Legacy-05 Shifting Control](https://charm.li/Subaru/2005/Legacy%20F6-3.0L/Repair%20and%20Diagnosis/Transmission%20and%20Drivetrain/Description%20and%20Operation/Transmission%20Control%20Module%20%28TCM%29/Shifting%20Control/).
- Control-item tables list engine speed and engine torque signals, cruise-control signal and ABS signal among TCM inputs — [Legacy-05 Control System](https://charm.li/Subaru/2005/Legacy%20F6-3.0L/Repair%20and%20Diagnosis/Transmission%20and%20Drivetrain/Description%20and%20Operation/Transmission%20Control%20Module%20%28TCM%29/Control%20System/).
- On the 2010 Forester the TCM I-O table has no engine-speed or throttle wire: those values ("Engine Speed", "Accel. Opening Angle", "Cruise Control Signal", "ABS Signal", "Stop Light Switch") appear only as TCM data items — [FSM 4AT(diag)-12 to -14, -16].

### Inferences
- With the TCM powered and healthy on the bus, the ECM, VDC and body unit see the node they expect; the price is that every TCM-detected fault can become P0700 (MIL) at the ECM within 2.5 s and may surface as VDC C0045 "TCM malfunction", whose listed symptom is loss of ABS and VDC. This makes "keep the TCM but tolerate its codes" unattractive: the emulation has to keep the TCM genuinely fault-free.
- With the TCM removed, the manual predicts ECM U0101 (MIL at once, 2 s), VDC C0044 and body-unit U1222, unless something else supplies the TCM's frames.
- A TCM that shifts its imaginary gears will send torque-down (retard / fuel-cut) requests to the ECM on each shift; the ECM may act on them unless its "torque permission" state prohibits it. This is a drivability risk specific to the keep-the-TCM route (brief torque cuts unrelated to what the manual gearbox is doing) and is an argument for holding the emulated range in N/P, or for an ECM calibration that ignores AT cooperation.
- If the emulated range is N or P while driving, the ECM's neutral-switch pin must agree, otherwise P0851/P0852 follows after two driving cycles; and "N while moving at speed" may have its own consequences inside the TCM (range lock / reverse-inhibit logic uses both speeds and range) that are not documented.
- The TCM needs valid engine speed, pedal position, brake and ABS data from the bus; if the ECM is later reflashed as an MT unit or the VDC unit is changed to the MT (Z2) type, the frames the TCM expects may change or disappear, and P1718 is the TCM's response to missing ECM or VDC data.

### Gaps
- CAN identifiers, byte layout, rates, counters/checksums for any of these signals: not in the manual; no capture exists (baseline: no CAN traffic recorded).
- Whether the TCM transmits ATF temperature or vehicle speed as values, and whether lock-up state is transmitted: not documented for the 2010 car (only lamp/flag-level items are listed).
- Conditions under which the ECM honours or refuses AT torque-down requests: not found.
- Exact meaning of ECM pin B136-15 "AT/MT identification" voltage states for AT versus MT: the table prints 0 V without distinguishing models.

---

## 7. Reports of a Subaru TCM run with no transmission attached, and commercial "transmission simulator" products

### Takeaway
No documented case was found of a 2005-on CAN-era Subaru 4EAT TCM being kept alive with emulated sensors and dummy solenoid loads, and no commercial Subaru transmission-simulator product was found. The only practitioner guidance located concerns older non-CAN cars, and the same source says it has no solution for automatic-to-manual conversion of the 2009–2013 Forester XT.

### Cited Findings
- A Subaru wiring specialist's conversion overview advises leaving the automatic transmission computer plugged in unless a manual ABS pump is fitted, in which case it can be removed; the guide applies to **non-CAN cars only** (Impreza to 2007, Legacy to 2004, Forester to 2008, Baja to 2006). It also says the ECU must be reflashed to a manual map or replaced, that on some models one TCU terminal must be de-pinned so a scan tool can talk to the ECU, and that on 2005–2008 turbo Foresters with VDC the VDC module depends on automatic-transmission inputs, so ABS cannot be retained by harness changes alone — [iWire, Auto to Manual Transmission Conversion Basic Overview](https://iwireusa.com/blogs/iwire-university/subaru-auto-to-manual-transmission-conversion-basic-overview).
- The same company states that for the 2009–2013 Forester XT no factory manual version existed, that it has no solution, and that on CAN platforms changing the automatic transmission system can be more involved than an engine swap; it mentions a CAN "emulator" concept (a module recreating the identifiers the ECU needs from missing modules) as something it intends to address, without a product — [iWire, CANBus Part 2](https://iwireusa.com/blogs/iwire-university/canbus-part-2-can-bus-and-your-subaru-swap).
- A 2025 r/CarHacking thread ("CAN bus cheating") surfaced in search with commenters suggesting a Select Monitor configuration flag for manual and tricking the range sensor into permanent neutral; the thread itself could not be opened, so these are unverified snippets — [search-result mirror](https://axebps-redlib.hf.space/r/CarHacking/comments/1j9v0b8/can_bus_cheating).
- Bench use of the TCM is implied by the factory "simple learning" routine, which is performed stationary on a lift with the Select Monitor, requires ATF at 60–80 °C, and aborts if a fault is detected — [FSM 4ATdiag "11 Learning Control.pdf", 4AT(diag)-20/-21].
- The stock TCM's own FWD mode (fuse in the FWD holder) is a factory-provided way to stop transfer-clutch control — [FSM 4AT(diag)-13, -76/-77].

### Inferences
- The absence of reports is informative: people converting CAN-era Subarus appear either to transplant the complete manual-car electronics or to remove the TCM and deal with the missing node; the "keep the TCM and fake the gearbox" route seems to be unexplored for this generation, so the owner's bench test would be first-of-kind evidence.
- An emulator for this TCM is a seven-part problem, each part backed by a DTC above: three speed signals with mutually consistent ratios (P0715, P0720, P1706, P073x, P0741, 4 % flag), one-of-four range inputs (P0705, plus ECM P0851/P0852), an ATF-temperature resistance (P0712/P0713), seven solenoid loads (P0743, P0748, P0753, P0758, P0763, P0768, P1707), live CAN partners (P1718), brake-switch data from the body unit (P0719/P0724), and the SPORT-switch inputs left open/high (P1817).
- After any TCM power loss or "memory clear 2" the factory expects the learning routine; with no hydraulics the routine cannot complete normally, so unlearned adaptation values are a further unknown.

### Gaps
- No first-hand account (forum, video, vendor) of this TCM generation running on a bench harness or in a swapped car was found; searches for Subaru TCU bench/Arduino simulation returned only generic material.
- No commercial simulator box for Subaru 4EAT/5EAT TCMs was found; searches for "TCU emulator" returned nothing specific.
- NASIOC, subaruforester.org, legacygt.com and ultimatesubaru.org were not individually searched thread-by-thread; a deeper forum crawl could still turn up anecdotes.
