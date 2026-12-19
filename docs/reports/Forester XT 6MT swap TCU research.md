# Record the TCM's bus traffic before the swap

Research date: 2026-12-07. Car: US-market 2010 Forester XT (SH, EJ255, factory 4EAT, ROM `AZ1G601R`), being converted to a 2015 WRX STI 6-speed (TY856UW9AA).

**Bottom line.** Neither the factory manual nor any forum or vendor source shows anyone keeping a CAN-era Subaru 4EAT TCM alive with fake sensor signals, and the manual explains why that is hard. The TCM checks seven inputs and seven solenoid loads and compares its three speed signals against each other and against the gear it thinks it is in. Any fault it finds becomes an engine-computer P0700 (check-engine light) within 2.5 s, and the ABS/VDC unit has a "TCM malfunction" code (C0045) whose listed symptom is that ABS and VDC stop working. Simply unplugging the TCM is no better: the manual predicts U0101 in the engine computer (check-engine light on at once), U1222 in the body unit, and C0044/C0057 in the ABS/VDC unit, again with ABS and VDC disabled. Three SH Forester swaps that kept the automatic-car electronics ended with ABS/VDC warning lights and no cruise control. The best-supported way out is to replace the TCM with a small CAN node that sends the TCM's messages. That has worked on a 2008 Outback 3.0R, and one commercial product does it for engine conversions. The alternative is to turn the car into a manual electronically (WRX-manual ROM plus a manual-spec ABS/VDC unit). That fixes the engine side, but forum reports of the VDC side are mixed and second-hand. Every option depends on one thing nobody has yet: a recording of this car's CAN traffic. The 4EAT is still in the car (per your baseline notes), and this is the only time the TCM's real messages in every gear can be recorded. Do that first, with a listen-only adapter at 500 kbps on OBD pins 6 and 14. On the gearbox side, the 6-speed needs a 3.545 rear differential (your Forester has a 4.111), a standalone DCCD controller, three wire pairs and a driveshaft that is still unresolved.

## How to read the evidence labels

Your verified measurement baseline is [tcu_findings.md](<A:/<user>/Documents/ChatGPT/New project/tcu_findings.md>). Nothing in this report overrides it. In particular, **no CAN traffic has been recorded**, so every message ID below is an expectation, not a measurement. Each claim is tagged with one of the labels below.

| Label | Meaning | How much to trust it |
|---|---|---|
| **[FSM]** | Your own 2010 Forester or 2015 WRX/STI factory service manual PDFs (printed page given) | Primary fact for these cars |
| **[Measured]** | Your own instrument readings, as recorded in the baseline | Fact, with the caveats the baseline attaches |
| **[RE]** | Community reverse engineering (RomRaider forum and similar), read directly | Good lead; never measured on an SH Forester |
| **[Vendor]** | Manufacturer or seller documentation, read directly | Fact about that product |
| **[Forum-direct]** | A forum post or video that was read in full | First-hand anecdote |
| **[Forum-extract]** | A forum post seen **only as a search-engine summary**, because the site blocked automated reading | Second-hand; wording and context unverified |
| **[Inference]** | Reasoning or arithmetic by the researchers or this report | Hypothesis to test |

The 2010 Forester manual has no description, operation or fail-safe chapter for the 4EAT. The closest factory text is the **2005 Legacy 4AT** description, which covers the same seven-solenoid direct-control transmission family. It is labelled **[FSM-Legacy05]** wherever it is used, because it describes a different model.

## The TCM is a watched node: three modules flag its absence within seconds

### What the factory manual says the bus is and who listens

**[FSM]** The engine computer (ECM), the TCM, the VDC/ABS control module and the body integrated unit (BIU) share one high-speed CAN bus: **CAN 2.0B, 11-bit standard IDs, ISO 11898, 500 kbps** ([FSM GD(H4DOTC)-229](<X:/CARS/subie/2010/ENGINE 2 SECTION (H4DOTC)/GENERAL DESCRIPTION GDH4DOTC/2 Diagnostic Trouble Code DTC Detecting Criteria.pdf>)). The wiring figure for this bus splices **OBD port (DLC) B40 pins 6 and 14** directly onto the same twisted pair as:

- ECM B136, pins C27 and C35
- VDC B310, pins 35 and 10
- BIU B280, pins B3 and B9
- TCM B55, pins 18 and 17 (the branch marked "AT")
- yaw-rate/G sensor B230
- steering-angle sensor B231

There is **no gateway between the OBD port and the TCM** ([FSM LAN(diag)-48](<X:/CARS/subie/2010/BODY SECTION/LAN SYSTEM DIAGNOSTICS LANdiag/14 Diagnostic Procedure with Diagnostic Trouble Code DTC.pdf>)). This agrees with your baseline, which found DLC B40-6/14 wired to TCM B55-18/17 on WI-169. Continuity on the car itself is still unmeasured.

The bus-fault procedure expects **60 Ω across DLC pins 6–14**, and **120 ± 5 Ω** when only the ECM or only the VDC unit is connected. The two 120 Ω terminating resistors are therefore inside the ECM and the VDC unit, not inside the TCM ([FSM LAN(diag)-49, -53](<X:/CARS/subie/2010/BODY SECTION/LAN SYSTEM DIAGNOSTICS LANdiag/14 Diagnostic Procedure with Diagnostic Trouble Code DTC.pdf>)). Removing the TCM does not change the bus termination, and **anything you add in its place must not add a third terminator**.

The instrument cluster is **not** on this bus. It sits on a separate low-speed body bus behind the BIU (BIU i84 pins 1/9, meter i10 pins 27/26), so gear-indicator and AT OIL TEMP lamp traffic will not be visible at the OBD port ([FSM LAN(diag)-67, -68](<X:/CARS/subie/2010/BODY SECTION/LAN SYSTEM DIAGNOSTICS LANdiag/14 Diagnostic Procedure with Diagnostic Trouble Code DTC.pdf>)).

### What each module does when the TCM goes quiet or misbehaves

The manual is explicit and gives numbers ([FSM GD(H4DOTC)-163 to -165, -229 to -231](<X:/CARS/subie/2010/ENGINE 2 SECTION (H4DOTC)/GENERAL DESCRIPTION GDH4DOTC/2 Diagnostic Trouble Code DTC Detecting Criteria.pdf>); [FSM LAN(diag)-34](<X:/CARS/subie/2010/BODY SECTION/LAN SYSTEM DIAGNOSTICS LANdiag/13 List of Diagnostic Trouble Code DTC.pdf>); [FSM VDC(diag)-34, -57, -58, -60, -78](<X:/CARS/subie/2010/CHASSIS SECTION/VEHICLE DYNAMICS CONTROL VDC DIAGNOSTICS VDCdiag/12 Diagnostic Procedure with Diagnostic Trouble Code DTC.pdf>)):

| Module | Code | Trigger (manual wording, condensed) | Consequence |
|---|---|---|---|
| ECM | **U0101** "CAN (TCU) data not loaded" / **U0402** "data abnormal" | Bus-off or error flag; **no ID for 500 ms**, or **data not updated for 2000 ms**. Arms only with the engine running, battery above 10.9 V and the starter off; 2 s to diagnose; clears after 1000 ms of good reception | Check-engine light **immediately** |
| ECM | **P0700** | TCM is talking and sends a "MIL request" | Check-engine light at once; 2,500 ms |
| ECM | **P0851/P0852** (AT model) | ECM neutral pin B136-31 disagrees with the P/N state the TCM reports | Check-engine light after 2 drive cycles; symptom "improper idling" |
| BIU | **U1222** (no TCM data), U1212 (bad TCM data), U1201 (counter abnormal) | TCM data missing or wrong | Check-engine light |
| VDC/ABS | **C0044** "no CAN signal from TCM" | TCM silent | **"ABS does not operate. VDC does not operate."** |
| VDC/ABS | **C0045** "TCM malfunction" (also "incorrect VDC module specification") | First diagnostic step: "Is DTC of AT system displayed?" | Same: no ABS, no VDC |
| VDC/ABS | **C0057** "ECM cooperation control prohibited" | Listed in the dead-TCM row of the LAN table | Same; "warning lights go off if the cooperation control of ECM returns" |

Cruise control has cancel code 43, "ABS/VDC failure", so losing VDC also loses cruise ([FSM CC(diag)-13 to -15](<X:/CARS/subie/2010/BODY SECTION/CRUISE CONTROL SYSTEM DIAGNOSTICS CCdiag/8 List of Cancel Code.pdf>)).

**[Inference]** The LAN table lists C0057 (not C0044) for a dead TCM. The likely chain is: the ECM loses TCM data, stops allowing "cooperation" (torque-down) control, and the VDC unit then disables itself. If that is right, **the ECM must be kept happy for VDC to return, and the VDC unit's own TCM check must be satisfied as well**. The manual describes no engine fail-safe (such as torque limiting) tied to U0101 alone, so engine behaviour in that state is undocumented, not known to be harmless.

### What the TCM itself monitors

**[FSM]** The 2010 TCM has 21 trouble codes. Every input and every output has one ([FSM 4AT(diag)-29, -30](<X:/CARS/subie/2010/TRANSMISSION SECTION/AUTOMATIC TRANSMISSION DIAGNOSTICS 4ATdiag/14 List of Diagnostic Trouble Code DTC.pdf>); pin specifications from [FSM 4AT(diag)-12, -13](<X:/CARS/subie/2010/TRANSMISSION SECTION/AUTOMATIC TRANSMISSION DIAGNOSTICS 4ATdiag/5 Transmission Control Module TCM I-O Signal.pdf>)):

| Item | TCM pins | Factory spec | DTC |
|---|---|---|---|
| Turbine speed (red / **green**) | B55-1 / B55-2 | 450–650 Ω; 0 VAC idling warm in D; ≥1 VAC idling warm in N | P0715 |
| Front speed (blue / red) | B55-27 / B55-16 | 450–650 Ω; 0 V stopped; ≥1 VAC at 20 km/h | P0720 |
| Rear speed (sky blue / orange), powered by AT4-3 | B55-26 / B55-15 | No resistance spec; ≈2 VAC or more at 20 km/h | P1706 |
| Range switch P / R / N / D | B55-14 / -13 / -11 / -10 | Selected pin under 1 V, all others 8 V or more | P0705 (none or several active) |
| ATF temperature | B55-23 / B55-12 | 2.5–7 kΩ at 20 °C; 300–800 Ω at 80 °C | P0712 / P0713 |
| Line-pressure linear solenoid | B55-4 (+) / B55-3 (return) | 4.0–6.0 Ω | P0748 |
| Lock-up duty solenoid | B55-6 | 2.0–4.5 Ω | P0743 |
| Transfer (AWD) duty solenoid | B55-5 | 2.0–4.5 Ω | P1707 |
| 2-4 brake, high clutch, low clutch, low & reverse duty solenoids | B54-4, B54-6, B54-7, B54-5 | 2.0–4.5 Ω each | P0758, P0763, P0753, P0768 |
| SPORT switch | B54-17 | Under 1 V on, 8 V or more off | P1817 |
| FWD fuse input | B54-10 | Under 1 V with fuse fitted | — |
| CAN | B55-18 (H) / B55-17 (L) | — | P1718 |
| Gear ratios 1–4, R; lock-up | (computed) | "Gear position held by fail-safe function" | P0731–P0734, P0736, P0741 |

**[FSM]** The gear-ratio codes are attributed to the speed sensors, the turbine sensor or the valve body. The lock-up code's diagnostic path compares engine speed with turbine speed. The TCM also flags a **front/rear rotation difference of 4 % or more** ([FSM LAN(diag)-23](<X:/CARS/subie/2010/BODY SECTION/LAN SYSTEM DIAGNOSTICS LANdiag/9 Read Current Data.pdf>)).

**[FSM-Legacy05]** The same transmission family's fail-safe text says:

- Front and rear speed sensors back each other up.
- A turbine-sensor fault limits the box to 3rd.
- Each failed solenoid is switched off, with a defined gear restriction.

([2005 Legacy 4AT fail-safe](https://charm.li/Subaru/2005/Legacy%20F6-3.0L/Repair%20and%20Diagnosis/Transmission%20and%20Drivetrain/Description%20and%20Operation/Fail-Safe%20Function/))

**The numeric thresholds and timers for every TCM code are not in the 2010 manual or any source found.**

## Expected CAN traffic: a 0x4xx–0x6xx message family, none of it measured yet

### The ID family this generation probably uses

**[RE]** The only byte-level decoding published for this generation is one RomRaider post. It is based on disassembly of an ECU, BIU and TCU (credit to the Subaru Diesel Crew). The author's TCU work was on a **5EAT** ROM, and he does not own an automatic car ([RomRaider "Decoding CAN messages"](https://www.romraider.com/forum/viewtopic.php?p=170835)).

Other evidence points to the same family for this generation:

- A bench ECU sniff showed only 0x410, 0x411, 0x412, 0x600 and 0x601 ([RomRaider](https://www.romraider.com/forum/viewtopic.php?f=8&t=7951&start=15)).
- A 2012 WRX owner's capture confirmed 0x513 carries wheel speeds (same thread).
- Link groups 2007–2011 Subaru CAN together ([Link ECU forum](https://forums.linkecu.com/topic/13041-subaru-can-support/)), and Emtron has a "MY07-MY11" protocol group ([Emtron manual](https://cdn.shopify.com/s/files/1/0786/6659/6669/files/subaru-sti-06-15-plugin-manual-emtron.pdf)).

Frame periods are known only from a general remark: "usually sent with 20 and 100 ms periods" ([RomRaider](https://www.romraider.com/forum/viewtopic.php?p=107610)).

| ID | Sender (per source) | Key content (decoded on other cars) |
|---|---|---|
| 0x410 | ECM | Engine torque, accelerator %, rpm, torque-permission bit |
| 0x411 | ECM | "Ban of Torque Down", DTC word, throttle %, gear inferred from rpm vs speed, cruise, MIL bit |
| 0x412 | ECM | Reduced torque (the ECM's response to the TCM's request), counters |
| **0x420** | **TCM** | Next/current gear nibbles (0x00 / 0x77 / 0x88 = N / R / P), lock-up state bits, turbine speed. Marked "work in progress" |
| **0x421** | **TCM** | **Requested torque limit**, **% torque reduction**, **message counter (byte 3)**, drive-mode nibble, wheel speed × ratio |
| **0x422** | **TCM** | Lamp bits (SPORT, ATF temp, blink, tyre-diameter flags), buzzers, **shift position (D 4, N 5, R 6, P 7, manual 8)**, DTC word, ATF temperatures, idle target |
| 0x501, 0x511, 0x512, 0x513 | VDC/ABS | Torque allowed and torque-down request; steering angle and G; vehicle speed; four wheel speeds |
| 0x514 | BIU | Stop-light, reverse, park-brake and shift switches, ambient temperature |
| 0x600 | ECM | Coolant, fuel use, engine-identity bits, **byte 5 bit 5 = MT/AT (0 = AT, 1 = MT)** |
| 0x601 | ECM | Loop state, load, air-fuel learning, manifold pressure |
| 0x620 | Disputed (ECM or BIU) | Climate and fan bits |

**[FSM cross-check]** The BIU's own data list on your car says it receives these items from the TCM ([FSM LAN(diag)-20 to -23](<X:/CARS/subie/2010/BODY SECTION/LAN SYSTEM DIAGNOSTICS LANdiag/9 Read Current Data.pdf>)):

- shift position 0–7 (1, 2, 3, 4, D, N, R, P), with 8 shown in manual mode
- SPORT lamp and SPORT blink
- ATF temperature lamp and ATF blink
- the two tyre-diameter flags
- shift up/down indicators and two buzzers

That list matches the decoded 0x422 bytes almost bit for bit, which makes the 0x420–0x422 layout a strong expectation even though it came from 5EAT code.

**[Inference]** The first capture should show roughly 0x410–0x412, 0x420–0x422, 0x501, 0x511–0x514, 0x600 and 0x601, plus steering-angle and yaw-sensor frames. A clubsub.org.nz post gives 0x070/0x080 for the yaw sensor, but it is marked "still untested" ([ClubSUB NZ](https://www.clubsub.org.nz/forum/index.php?%2Ftopic%2F55783-anyone-found-a-good-canbus-resource-for-subaru%2F=)).

The 0x0D0/0x140/0x360 family in many online files was measured only on 2013+ BRZ and 2015+ cars ([opendbc](https://raw.githubusercontent.com/commaai/opendbc/master/opendbc/dbc/generator/subaru/_subaru_preglobal_2015.dbc)). If those IDs appear instead, the generation assumption is wrong. **No DBC file or raw log for any 2008–2014 Impreza or SH Forester was found, so your capture will be the first public-quality dataset for this car.**

### What a TCM replacement would have to send

**[Inference]** Combining the ECM's timeouts with the decoded frames, a replacement node would need at minimum:

- the TCM's IDs at a rate faster than the ECM's **500 ms** no-ID limit;
- a changing counter or data, faster than the **2000 ms** "not updated" limit;
- no MIL-request flag and no lamp or blink bits;
- a believable gear and shift position;
- torque-limit/reduction fields that never ask the ECM to cut power.

Exactly which bits each receiver checks for "data abnormal" is undocumented. Only 0x421 byte 3 has been identified as a counter, and **no checksum byte has been identified in 0x420–0x422**. The capture must confirm both points.

## Three ways to handle the TCM, ranked by evidence

### Option A — keep the TCM and feed it Pico-made sensor signals: no precedent, and an internal contradiction

**[Measured]** Your baseline shows a lot of careful work on the front sensor:

- Displayed frequency rises about **14.219 Hz per mph** (N = 50, R² 0.966; a stable subset of N = 15 gives 14.240, R² 0.993).
- Fluke AC rises about **0.150 VAC per mph**.
- Observed readouts range from **0.785 to 11.26 VAC** and **71.84 to 960 Hz** (the baseline calls these descriptive display ranges, not a specification).
- Turbine: **596 Ω** key-off; **777.2 Hz** at about 1,200 *engine* rpm, with the scope referenced to chassis; **2.4–2.7 VAC** in Neutral as a separate reading.
- Rear sensor: **no waveform has been captured**. ([tcu_findings.md](<A:/<user>/Documents/ChatGPT/New project/tcu_findings.md>))

**[FSM-Legacy05 + Inference]** The Legacy description gives sensor pulse counts for this transmission family:

- **Front:** 16 pulses per revolution, sine-wave coil ([Legacy-05 front sensor](https://charm.li/Subaru/2005/Legacy%20F6-3.0L/Repair%20and%20Diagnosis/Transmission%20and%20Drivetrain/Description%20and%20Operation/Sensor%20Systems/Front%20Vehicle%20Speed%20Sensor/)). With the 4.111 final drive and 225/55R17 tyres, your 14.2 Hz/mph fits 16 pulses with a normal loaded tyre radius. 15 or 17 would need an implausible tyre size. This is consistent with 16, not proof: the logger speed may be the TCM's own calculation.
- **Turbine:** 32 pulses per revolution ([Legacy-05 turbine sensor](https://charm.li/Subaru/2005/Legacy%20F6-3.0L/Repair%20and%20Diagnosis/Transmission%20and%20Drivetrain/Description%20and%20Operation/Sensor%20Systems/Torque%20Converter%20Turbine%20Speed%20Sensor/)). At 32 pulses, 777.2 Hz means about **1,457 rpm**, which cannot be true at an engine speed of 1,200 rpm in steady Neutral. Either the engine speed was higher than noted (an untimed 1,487 rpm narration exists in your records) or the tooth count differs. **Log turbine rpm and scope frequency together to settle it.**
- **Rear:** a Hall-element sensor with 30 pulses per revolution ([Legacy-05 rear sensor](https://charm.li/Subaru/2005/Legacy%20F6-3.0L/Repair%20and%20Diagnosis/Transmission%20and%20Drivetrain/Description%20and%20Operation/Sensor%20Systems/Rear%20Vehicle%20Speed%20Sensor/)). Your baseline rightly warns that this is not confirmed on your car.

**[Inference]** To keep the TCM fault-free, the emulator would have to do all of the following at once:

- **Rear speed:** keep front and rear signals within 4 %. If 30/16 is right, rear Hz ≈ 1.875 × front Hz.
- **Turbine speed:** make turbine frequency follow front frequency × 2 × the ratio of whichever 4EAT gear the TCM is commanding (1st 2.785, 2nd 1.545, 3rd 1.000, 4th 0.694, R 2.272 per [FSM 4AT-2](<X:/CARS/subie/2010/TRANSMISSION SECTION/AUTOMATIC TRANSMISSION 4AT/1 General Description.pdf>)), and ramp it believably during each imaginary shift.
- **Range switch:** pull exactly one range pin low.
- **ATF temperature:** present a sensor-like resistance.
- **Solenoids:** load all seven solenoid outputs within their spec windows. A 3 Ω resistor at 14 V draws about 4.7 A (about 65 W at full on-time) and still dissipates roughly 8–16 W at typical average voltages, so this means seven power resistors.

There is also a **structural contradiction**. When the TCM commands lock-up it expects turbine speed to equal engine speed. Engine speed arrives as real data over CAN, and with a manual gearbox "road speed × 4EAT ratio" generally will not equal it. Two untested workarounds exist:

- Derive all three fake speeds from engine rpm. The TCM then sees a fictitious road speed.
- Keep lock-up from ever engaging, for example with a cold-reading ATF-temperature resistor. The inhibition threshold is not published.

On top of that, a TCM that "shifts" will **send torque-down requests to the ECM on each imaginary shift** (0x421), which could cut power at random moments in a car whose real gearbox is doing something else.

**[Forum-extract]** Two plans for this route exist, and both concluded that speed signals alone are not enough:

- an SH Megashift project that planned to spoof the solenoid loads and was never installed ([subaruforester.org 750874](https://www.subaruforester.org/threads/2011-xt-4eat-standalone-tcu-building-a-megashift-tcu-updated.750874/));
- an SG-era post saying a TCM with no gearbox faults and takes ABS, VDC and cruise with it ([subaruforester.org 250418 p.6](https://www.subaruforester.org/threads/2006-so-you-want-to-do-a-5mt-swap.250418/page-6)).

**Verdict:** Option A carries the most unknowns and the least evidence. It also has a failure mode, any TCM code, that the manual says becomes P0700 and possibly C0045 (no ABS/VDC). Keep the sensor knowledge as insurance, but do not make this the main plan.

### Option B — a CAN node that replaces the TCM: the only route with a working precedent

**[Forum-direct + Forum-extract]** A 2008 Outback 3.0R (a different platform with a 5EAT TCM, but CAN at the OBD port from 2008) kept its automatic ROM and replaced the TCM with an Arduino-class **EVTVdue** board:

- The board replayed the TCM's messages, described as **all constants plus one counter**.
- With the TCM simply removed, the car ran but was down on power and had no ABS/VDC.
- With the board, power, ABS, VDC and cruise worked at first but dropped out after 5–15 minutes; the builder suspected his transmit timing drifting.
- A later update reports the car running and driving normally.

Sources: [YouTube, direct](https://www.youtube.com/watch?v=t0W0aJ_cv2M); [subaruoutback.org 531081, extract](https://www.subaruoutback.org/threads/peters-h6-manual-swap-outback.531081/). On LegacyGT, a 2008 3.0R owner says, in a post read in full, that he has an Arduino "pretending to be the TCM" with cruise and VDC working ([LegacyGT 130497](https://www.legacygt.com/topic/130497-5eat-to-6mt-swap/)).

**[Vendor]** AGT Engineering's "Subaru Canbus Emulator Mini" (AU$300 ex GST) states that it "emulates the automatic transaxle or CVT Gearbox", which "allows an 'Automatic' engine ECU to be operated in manual mode". It covers 2008–2018 Impreza/Forester/WRX ([AGT manual V1.3](https://e6bf02b0-4ff8-4aba-ab8f-cd0e072454c9.usrfiles.com/ugd/e6bf02_16901eccebf34ab3986f3e8b337d6440.pdf)). It is built for engine conversions, so it **also impersonates the ABS unit and contains a 120 Ω terminator**. **[Inference]** In your car that would duplicate IDs the real VDC unit already sends and drop the bus to about 40 Ω, so it is not usable as sold. A TCM-only variant would have to be requested from AGT, and nothing confirms they offer one.

**[Inference]** Option B keeps the ECM, VDC and BIU in their factory "automatic car" configuration, which is the state they were designed for. That is why it is the most likely route to keep ABS, VDC and cruise. It still has to handle three physical inputs:

- **ECM neutral pin B136-31:** the ECM compares it with the P/N state the node reports (P0851/P0852), so the node should report "N" when the STI neutral switch is closed and a drive gear otherwise.
- **Starter interlock:** this runs through the old inhibitor switch on harness connector B12 (see the 6-speed section).
- **BIU shift-lock and key-lock solenoids:** these are driven by the BIU in its AT setting. Removing the shift-lock solenoid sets BIU B1106 and blinks the AT OIL TEMP lamp ([FSM LAN(diag)-81](<X:/CARS/subie/2010/BODY SECTION/LAN SYSTEM DIAGNOSTICS LANdiag/15 General Diagnostic Table.pdf>)). How the key-lock behaves without the AT shifter's P switch is undocumented.

Your **Pico 2 is a suitable platform for this**. The can2040 software CAN library officially supports the RP2350 at up to 1 Mbit/s with a standard transceiver ([can2040](https://github.com/KevinOConnor/can2040)). The same board can first act as a hardware-silent sniffer, so the Pico investment carries over. The safety rules come from the library's own documentation and the research inferences:

- can2040 **never goes "bus-off" and retransmits failed frames indefinitely**, so a firmware bug can flood the bus ([can2040 Features](https://raw.githubusercontent.com/KevinOConnor/can2040/master/docs/Features.md)).
- Prove every transmit build on a bench bus first.
- Add a hardware way to switch the transmitter off.
- Send only IDs the capture shows the TCM owned.
- Never fit a terminator.

### Option C — convert the car electronically to a manual: fixes the engine computer, VDC is the hard part

**[RE / FSM]**

- The US turbo SH was automatic-only, so **no US manual Forester XT ROM exists** ([cars101](https://www.cars101.com/subaru/forester/forester2010.html)).
- Your ROM images read **`AZ1G601R`**. The closest same-year, same-market manual ROMs are the 2010 USDM WRX MT **`AZ1G701V` / `AZ1G710V`**. The closest same-vehicle manual ROM is the EDM 2009/10 Forester XT MT **`AZ1G101M`** ([RomRaider stock ROM list](https://www.romraider.com/forum/viewtopic.php?f=35&t=7591)).
- The community `AZ1G601R` definition was itself built from `AZ1G701V` ([RomRaider](https://www.romraider.com/forum/viewtopic.php?p=85465)).
- An experienced RomRaider member wrote (January 2026) that any USDM `AZ1` ROM, STI included, will flash. A moderator advised running an EcuFlash **test write** first. No poster reported actually doing it on an SH ([RomRaider](https://www.romraider.com/forum/viewtopic.php?p=175987)).
- The official definitions expose **P0700, P0851 and P0852 switches but no U-code switches** for these ROMs. The AT definitions also lack the MT ROMs' "Gear Determination Thresholds" tables ([SubaruDefs](https://raw.githubusercontent.com/RomRaider/SubaruDefs/Stable/RomRaider/ecu/standard/ecu_defs.xml)). Staying on `AZ1G601R` and just switching off U0101 is therefore not available off the shelf.

**[Inference]** Moving to a WRX MT base means re-entering your whole calibration (ID1050x scaling, MAF, external-wastegate boost control, VF42 timing, AVCS, idle) on a new base. It is a re-tune, not a checkbox. Reflashing your own ECM rather than fitting a donor ECM should keep the immobilizer pairing. That rests on an EcuTek statement seen only as a search extract, plus the manual's registration rule.

**[FSM]** The other modules each have their own AT/MT identity:

- **ECM:** has an **"AT/MT identification" input at B136-15** (drawn as C15). On non-turbo US Foresters it is grounded on MT cars only; the turbo harness has no wire on it ([FSM EN(H4DOTC)(diag)-18 to -21](<X:/CARS/subie/2010/ENGINE 2 SECTION (H4DOTC)/ENGINE DIAGNOSTICS ENH4DOTCdiag/5 Engine Control Module ECM I-O Signal.pdf>); [FSM WI-33/WI-45](<X:/CARS/subie/2010/WIRING SYSTEM SECTION/5 Engine Electrical System.pdf>)).
- **BIU:** has a Select Monitor **"MT/AT Setting"** and a dependent **"6MT Setting"**. The manual's only stated effect is to stop shift-lock and key-lock solenoid control ([FSM LAN(diag)-28, -29](<X:/CARS/subie/2010/BODY SECTION/LAN SYSTEM DIAGNOSTICS LANdiag/11 Registration Body Integrated Unit.pdf>)).
- **VDC unit:** the hardware itself differs, **AT "Z1" versus MT "Z2"**, and holds a 7-digit "applied model" parameter that must match the car ([FSM VDC(diag)-18](<X:/CARS/subie/2010/CHASSIS SECTION/VEHICLE DYNAMICS CONTROL VDC DIAGNOSTICS VDCdiag/6 Subaru Select Monitor.pdf>); [FSM VDC(diag)-58](<X:/CARS/subie/2010/CHASSIS SECTION/VEHICLE DYNAMICS CONTROL VDC DIAGNOSTICS VDCdiag/12 Diagnostic Procedure with Diagnostic Trouble Code DTC.pdf>)). The C0045 procedure also checks whether the ECM and TCM specifications match the vehicle.

**[Inference]** No US turbo-MT applied model exists to register, so the "correct" VDC setting for this car has no factory entry. Mixed states, such as an MT-flashed ECM with an AT VDC unit, are exactly what the manual warns "does not operate normally".

**[Forum-extract]** SH results for this route are thin:

- One swapper's ABS light cleared only after he fitted a **WRX ABS pump and had his ROM changed so the ECU identifies as a WRX**.
- Another found a WRX map "would not take".
- A 2009 XT with a **2015 STI 6MT** kept P0600, ABS/VDC lights and no cruise. Grounding B136-15 gave a flashing security light and no crank. A VIN-matched WRX ECM/BIU/cluster/key set still failed the immobilizer.

Sources: [441969 p.9](https://www.subaruforester.org/threads/2009-6-speed-transmission-swap-details.441969/page-9); [679026 p.2](https://www.subaruforester.org/threads/dailydriven-11-fxt-vf52-build.679026/page-2); [818552](https://www.subaruforester.org/threads/2009-manual-swap-gremlins-p0600-or-immobilizer-updated.818552/).

**[Forum-direct]** A 2010 XT that received a full 2008 STI ECU, cluster, body module and key set does start and run, but it had a check-engine light and a traction light at last report ([KR Motorsports video](https://www.youtube.com/watch?v=j-_hPWSNJYk)). **No SH build log reports ABS, VDC and cruise all confirmed working after any swap.**

### How the three options compare

| | A: keep TCM, emulate sensors | B: CAN node replaces TCM | C: electronic MT conversion |
|---|---|---|---|
| Precedent | None on any CAN-era Subaru | 2008 Outback 3.0R working (other platform); AGT product for the ECM side | Routine on 2005–09 Legacy (engine side); thin and mixed on the SH |
| ABS/VDC/cruise outlook | Lost on any TCM fault (P0700 → possibly C0045) | Best: all modules stay in their factory AT state | Depends on the VDC unit and parameter; unresolved |
| Hardware | Pico + 3 signal stages + 7 power loads + range/ATF stand-ins | Pico 2 + 3.3 V transceiver, fused automotive supply | Tuning time; possibly WRX/MT VDC unit; Select Monitor-class tool |
| Needs the CAN capture? | Yes, to see what the TCM reports | **Yes, absolutely**: it is the specification | Helpful (to check the 0x600 MT flag and residual faults) |
| Main risk | Random torque cuts; lock-up vs ratio conflict | A transmit bug floods the bus; timing drift | Immobilizer; re-tune; VDC mismatch |

## The 2015 STI 6-speed needs a 3.545 rear diff, a DCCD controller and three wire pairs

### Ratios, rear diff and axles

**[FSM]** The 2015 STI 6MT has:

- ratios 3.636 / 2.235 / 1.521 / 1.137 / 0.971 / 0.756, reverse 3.545
- **front final drive 3.900**, **transfer reduction 1.103**, **rear final 3.545**
- 4.1 L of GL-5 75W-90

([FSM 6MT(TY85)-2](<X:/CARS/subie/USDM WRX-STI FSM 2015 (VA)/TRANSMISSION SECTION/MANUAL TRANSMISSION AND DIFFERENTIAL 6MTTY85/1 General Description.pdf>)). Its factory partner is a T-type **R180 Torsen, code H5, 3.545 (39/11)** ([FSM DI-2, 2015](<X:/CARS/subie/USDM WRX-STI FSM 2015 (VA)/CHASSIS SECTION/DIFFERENTIALS DI/1 General Description.pdf>)). Your Forester's rear diff is **T-type code B1, 4.111, no LSD** ([FSM DI-2, 2010](<X:/CARS/subie/2010/CHASSIS SECTION/DIFFERENTIALS DI/1 General Description.pdf>)).

**[Inference]**

- The factory pairing (3.545 × 1.103 = 3.910 against 3.900 at the front) matches within about 0.3 %.
- Your 4.111 would give 4.534 against 3.900, a mismatch of about 16 % that the centre differential cannot tolerate.
- Vendors also warn against fitting a 3.90 rear diff ([Subimods](https://subimods.com/blogs/subimodsblog/sti-6-speed-swap-subaru-wrx)).
- An R180 needs STI rear axles, its own mount (vendors sell an "08-21 STI R180 crossmember") and a matching driveshaft flange ([Flatirons 11-14 kit](https://www.flatironstuning.com/flatirons-tuning-6-speed-transmission-swap-package-11-14-wrx)).
- **[Forum-extract]** One SH swapper reports an R180 fitting the original Forester subframe once the longer studs were carried over ([441969 p.7](https://www.subaruforester.org/threads/2009-6-speed-transmission-swap-details.441969/page-7)).

Your 2018 STI front axles match the 2015 gearbox's circlip-retained, 28 mm design (FSM DS-3, 2015). Only the car can tell whether your STI rear axles are currently in the 4.111 R160, and therefore whether the inner splines interchange.

### Driveshaft, clutch, mounts, shifter, starter

**[FSM]** Driveshaft joint-to-joint lengths:

| Driveshaft | Front section | Rear section | Total |
|---|---|---|---|
| 2010 Forester AT | 675.5 mm | 698 mm | 1,373.5 mm |
| 2010 Forester MT | 735.5 mm | 698 mm | 1,433.5 mm |
| 2015 STI (wheelbase 35 mm longer than the Forester) | 633.0 mm | 753.5 mm | 1,386.5 mm |

Sources: [FSM DS-2, 2010](<X:/CARS/subie/2010/CHASSIS SECTION/DRIVE SHAFT SYSTEM DS/1 General Description.pdf>); [FSM DS-2, 2015](<X:/CARS/subie/USDM WRX-STI FSM 2015 (VA)/CHASSIS SECTION/DRIVE SHAFT SYSTEM DS/1 General Description.pdf>).

**The correct SH driveshaft is unresolved.** Reported approaches:

- **[Forum-direct]** KR Motorsports used an SH manual-Forester shaft behind a Legacy GT 6MT ([video](https://www.youtube.com/watch?v=0Lfu1Bx5vZQ)).
- **[Forum-extract]** Others report that the centre (carrier) bearing position is the real problem, and that the AT shaft can be used with an R180 flange change ([158121 p.3](https://www.subaruforester.org/threads/the-6-speed-forester-thread.158121/page-3)).

Measure the installed gearbox-to-diff distance before buying a shaft.

**[FSM]** Clutch and release:

- The 2015 STI clutch is **pull-type**, 240 × 160 mm, with a solid flywheel ([FSM CL-2, CL-3](<X:/CARS/subie/USDM WRX-STI FSM 2015 (VA)/TRANSMISSION SECTION/CLUTCH SYSTEM CL/1 General Description.pdf>)).
- Vendors list clutch and flywheel as "04-21 STI" parts and the slave cylinder as "06-21 STI" ([Flatirons 08-10 kit](https://www.flatironstuning.com/flatirons-tuning-6-speed-transmission-swap-package-08-10-wrx)).
- The AT Forester also needs a clutch pedal assembly, master cylinder and hydraulics. **[Forum-extract]** The SH firewall has a covered master-cylinder opening with tack-welded studs ([441969](https://www.subaruforester.org/threads/2009-6-speed-transmission-swap-details.441969/)).

**[FSM]** Mounts and shifter:

- The 4EAT uses only a rear crossmember and cushion. The 6MT, like the Forester 5MT, uses front, centre and rear crossmembers plus a cushion rubber, so **the MT crossmember set is needed** ([FSM 6MT(TY85)-29, -30](<X:/CARS/subie/USDM WRX-STI FSM 2015 (VA)/TRANSMISSION SECTION/MANUAL TRANSMISSION AND DIFFERENTIAL 6MTTY85/5 Transmission Mounting System.pdf>); [FSM 4AT-41, -42](<X:/CARS/subie/2010/TRANSMISSION SECTION/AUTOMATIC TRANSMISSION 4AT/10 Transmission Mounting System.pdf>)).
- The STI shifter is a rod type with a **reverse check cable**. WRX cable-shift parts do not apply ([FSM CS-4](<X:/CARS/subie/USDM WRX-STI FSM 2015 (VA)/TRANSMISSION SECTION/CONTROL SYSTEMS CS/1 General Description.pdf>)).

**[FSM]** Starter: the STI starter has 9 pinion teeth, the same as the Forester turbo AT starter (M000T20175). The Forester 5MT starter has 8 ([FSM SC(STI)-2](<X:/CARS/subie/USDM WRX-STI FSM 2015 (VA)/ENGINE 1 SECTION (STI)/STARTING-CHARGING SYSTEMS SCSTI/1 General Description.pdf>)). **[Inference]** With an STI flywheel, the STI-spec starter is the safe default.

### Wiring: one 6-pin connector on the gearbox

**[FSM]** The 2015 STI gearbox has exactly three electrical items, all on grey 6-pin connector **T9** (mates to body B128). It has **no speed sensor and no oil-temperature sensor** ([FSM WI-445](<X:/CARS/subie/USDM WRX-STI FSM 2015 (VA)/WIRING SYSTEM SECTION/66 Engine Wiring Harness and Transmission Cord.pdf>); [FSM WI-156](<X:/CARS/subie/USDM WRX-STI FSM 2015 (VA)/WIRING SYSTEM SECTION/17 Drivers Control Center Differential Control System.pdf>); [FSM 6MT(TY85)-40, -41](<X:/CARS/subie/USDM WRX-STI FSM 2015 (VA)/TRANSMISSION SECTION/MANUAL TRANSMISSION AND DIFFERENTIAL 6MTTY85/12 Neutral Position Switch.pdf>)).

| T9 pins | Item | Spec | Where it goes on your Forester |
|---|---|---|---|
| 1 and 4 | DCCD coil | 1.2–2.5 Ω | New wires to a standalone DCCD controller (no Forester counterpart) |
| 2 and 5 | Neutral switch | Under 1 Ω in neutral, 1 MΩ or more in gear | ECM neutral input B136-31 (see caution below) |
| 3 and 6 | Reverse (back-up light) switch | Under 1 Ω in reverse | Old inhibitor reverse pair **B12 pin 9 (GL, fused IG) and B12 pin 10 (BrY, to lamps)** ([FSM WI-105](<X:/CARS/subie/2010/WIRING SYSTEM SECTION/24 Back-up Light System.pdf>)); on factory MT Foresters the BrY wire also feeds BIU B280 pin B18 "MT reverse switch" |

**[FSM]** Starter interlock: the AT car's starter relay (B225 pin 10) runs through the inhibitor's P/N contacts via **B12 pin 12 (WR) and B12 pin 11 (WB)** to the starter. Those two must be joined, ideally through a clutch-start switch, or the car will not crank ([FSM WI-63](<X:/CARS/subie/2010/WIRING SYSTEM SECTION/8 Starter System.pdf>)).

**[Inference] Caution:** on the AT turbo harness, ECM pin C31 (B136-31) shares the relay-side node of that loop. The STI neutral switch cannot simply be dropped onto it without deciding how the starter loop is rebuilt. The non-turbo 5MT drawing ([FSM WI-36](<X:/CARS/subie/2010/WIRING SYSTEM SECTION/5 Engine Electrical System.pdf>)) is the factory template for the MT layout. The ECM also has a clutch-switch input at B136-25 (0 V pressed, 10–13 V released).

**[FSM]** No speed sensor is needed. The 2010 Forester's speedometer is fed by a **0–12 V pulse from VDC pin B310-33**, and the ECM's vehicle speed (P0500) comes from the ABS/VDC unit over CAN ([FSM WI-144](<X:/CARS/subie/2010/WIRING SYSTEM SECTION/41 Speedometer System.pdf>); [FSM VDC(diag)-12](<X:/CARS/subie/2010/CHASSIS SECTION/VEHICLE DYNAMICS CONTROL VDC DIAGNOSTICS VDCdiag/5 Control Module I-O Signal.pdf>)). Your STI hubs already work with the factory ABS, which agrees with iWire grouping 2008–2021 STI and 2009+ Forester in the same wheel-sensor family ([iWire](https://iwireusa.com/blogs/iwire-university/subaru-hub-swaps-and-the-effects-on-abs-and-wheel-speed)).

### DCCD: the factory module cannot come along

**[FSM]** Factory DCCD drive levels: about **5.5–8.0 V and 3.6–4.0 A at full lock**, and **under 0.5 V when free** ([FSM 6MT(diag)-6, -23, -24](<X:/CARS/subie/USDM WRX-STI FSM 2015 (VA)/TRANSMISSION SECTION/MANUAL TRANSMISSION AND DIFFERENTIAL DIAGNOSTICS 6MTdiag/14 Diagnostic Procedure with Diagnostic Trouble Code DTC.pdf>)). The factory DCCD module takes all of its sensor data over CAN, and the 2015 unit belongs to a later CAN protocol group than your car, so it cannot be used.

**[Inference]** With the coil unpowered, the centre diff sits at its "free" state, a nominal 41:59 split ([Subaru press kit](https://media.subaru.com/pressrelease/575/1/2015-subaru-wrx-sti)). Vendors confirm many builders drive it unhooked at first ([Chop Shop](https://chop-shop.org/blogs/news/wrx-six-speed-swap-guide-sti-6mt-compatibility-checklist-by-chassis-year)).

**[Vendor]** Standalone controllers:

- **MAP DCCD V2** ($500): ignition feed fused at 10 A. Manual mode needs only power, grounds and the two coil wires; auto mode adds the throttle signal ([MapDCCD manual](http://mapdccd.com/media/MapDCCD_V2_installation_manual.pdf)).
- **DCCDPro Spiider** ($429; Plus $629): uses the throttle signal plus an internal G-sensor and needs the handbrake signal ([DCCDPro](https://www.dccdpro.com/product/dccdpro-universal-controller-spiider/)).
- **iWire iDCCD** ($949.99) lists no 2009–2013 Forester version ([iWire](https://iwireusa.com/products/2008-2014-wrx-idccd)).

**[FSM]** Forester tap points for those inputs:

- throttle main sensor ECM **B134-18**
- tach pulse ECM **B136-22**
- brake switch 2 ECM **B135-28**
- vehicle speed pulse **VDC B310-33**, whose pulses per mile were not found and which your baseline lists as unmeasured on this car

([FSM EN(H4DOTC)(diag)-19, -20](<X:/CARS/subie/2010/ENGINE 2 SECTION (H4DOTC)/ENGINE DIAGNOSTICS ENH4DOTCdiag/5 Engine Control Module ECM I-O Signal.pdf>)). The handbrake switch pin was not extracted.

## A safe first passive capture: listen-only hardware, 500 kbps, pins 6/14, no terminator

### Choosing the adapter

**[Vendor / RE]** The rule that matters: a node that is truly silent never drives the bus, while a normal node acknowledges ("ACKs") frames. An extra ACK at the **correct** bitrate is harmless on a bus that already has several modules ACKing. The real hazard is a non-silent adapter at the **wrong** bitrate: it throws error frames over real traffic, which can set U-codes ([CSS Electronics](https://www.csselectronics.com/pages/can-bus-errors-intro-tutorial)).

| Adapter | Listen-only evidence | Fit for your first capture |
|---|---|---|
| **GVRET device (Macchina M2/A0, EVTV ESP32)** in SavvyCAN | SavvyCAN documents true hardware listen-only only for GVRET devices ([SavvyCAN docs](https://www.savvycan.com/docs/connectionwindow.html)) | Preferred if you want to analyse in SavvyCAN |
| **PEAK PCAN-USB** in PEAK's own PCAN-View | Listen-only checkbox; PEAK staff say it does not ACK in that mode ([PEAK forum](https://forum.peak-system.com/viewtopic.php?p=14435)) | Equally safe; in SavvyCAN, listen-only was fixed only in July 2026 source |
| **CANable-class (slcan firmware)** | SavvyCAN never sends the silent command (`M1`), so it ACKs ([SavvyCAN source](https://github.com/collin80/SavvyCAN/blob/master/connections/lawicel_serial.cpp)) | Acceptable at the correct bitrate; can be forced silent from a serial terminal (`C`, `S6`, `M1`, `O`) |
| **Your Tactrix OpenPort 2.0** with Tactrix's `canlogger` sample | Tactrix's header claims SNIFF_MODE does not acknowledge, but an independent 2026 project measured firmware 1.17.4877 **ignoring the flag and still ACKing** ([openport-j2534 PROTOCOL.md](https://raw.githubusercontent.com/bisak/openport-j2534/main/docs/PROTOCOL.md)) | Fallback. Already installed as source only (`C:\Program Files (x86)\OpenECU\EcuFlash\samples\canlogger`); must be compiled as a 32-bit program; logs to the laptop only, **not to microSD** ([RomRaider](https://www.romraider.com/forum/viewtopic.php?p=156445)); a channel opened at 250 kbit/s on a 500 kbit/s bus is reported to hang the cable |
| **Pico 2 + can2040 silent mode** | Pass `gpio_tx = -1`, tie the transceiver's TXD high, and use an **SN65HVD230** (3.3 V) with its RS pin high so its driver is physically off ([can2040 API](https://github.com/KevinOConnor/can2040/blob/master/docs/API.md); [TI SN65HVD230](https://www.ti.com/product/SN65HVD230)) | Strongest guarantee, but no ready-made Pico-to-SavvyCAN firmware was found. Make it your second build, and the seed of Option B |

Your baseline says the "existing USB-to-CAN adapter" has never been identified. In Windows Device Manager, open **Details → Hardware Ids**:

- **`1D50:606F`** means candleLight/gs_usb firmware.
- A plain COM port suggests slcan, but cheap CH340-based "USB-CAN analyzers" use proprietary protocols.

Prove any unknown adapter on a two-node bench bus (a second adapter, with 120 Ω at each end) before it touches the car.

### Procedure

1. **Check the bus resistance.** Key off, modules asleep: measure **DLC pin 6 to pin 14 with the Fluke 115**. Expect about 60 Ω, which matches the FSM. About 120 Ω means a terminator is missing; that is a fault to investigate, not a reason to switch on the adapter's own terminator.
2. **Prepare the adapter.**
   - Switch **its 120 Ω terminator off**.
   - Do not connect a CANable's 5 V output ([canable.io](https://canable.io/getting-started.html)).
   - Wire **CAN-H to pin 6, CAN-L to pin 14, ground to pin 4 or 5** ([Tactrix pin header](https://github.com/jasongaunt/can-opener/blob/master/CANlogger/common/j2534_tactrix.h)).
   - Keep the lead short.
3. **Set the software before connecting to the car.** Choose **500 kbps** and **tick Listen-only**. Never try other bitrates. Run the laptop **on battery** to avoid a ground loop through the charger.
4. **Keep the bus quiet.** Connect nothing else: no RomRaider, scan tool or OBD app, because their requests pollute the log.
5. **Record these sessions as separate named files** (GVRET CSV or CRTD keep timestamps):
   1. Key on, engine off, in P, 60 s.
   2. Step slowly through P-R-N-D-3-2-1 and the manual gate, pausing 5 s in each and noting the times.
   3. Engine idling in P and in N.
   4. A short drive covering every gear, lock-up and a kick-down.
   5. Key off: note which IDs stop first.

   During the drive, secure the equipment and let a passenger start and stop recordings, as your baseline requires.
6. **Attribution capture.**
   - With the **ignition off**, unplug TCM connectors **B54 and B55**.
   - Key on, engine **off**, record 60 s, key off, then reconnect.
   - In SavvyCAN's **File Comparison**, load the normal key-on log as the "file of interest" and the unplugged log as the reference. IDs found only in the first file are the TCM's ([SavvyCAN docs](https://www.savvycan.com/docs/filecomparison.html)).
   - Expect stored U-codes and warning lights that will need clearing. **Never hot-plug with the ignition on, and do not start or drive the car with the TCM unplugged.** U0101 only arms with the engine running, so the engine-running code set is still unrecorded.
7. **Read the results.**
   - Record each TCM ID's period (SavvyCAN's frame details show it).
   - Hunt for counters and checksums.
   - Use the Sniffer window's "notch" feature to find the bytes that follow the selector ([SavvyCAN Sniffer](https://www.savvycan.com/docs/sniffer.html)).
   - Confirm **0x600 byte 5 bit 5 = 0 (AT)**.

## Recommended path forward

The research points to **Option B as the primary plan, with Option C as the fallback**. Option A is set aside except as insurance. Ordered steps:

1. **Identify and bench-test your CAN adapter now.** If it cannot be shown to work, get a GVRET device or a PCAN-USB. Keep the OpenPort `canlogger` as the fallback.
2. **Run the full passive capture (sessions 1–5) while the 4EAT is still installed.** This is the one step that cannot be repeated after the swap.
3. **Run the attribution capture** (TCM unplugged, key on only) and clear the codes afterwards.
4. **Build a small DBC file** from the RomRaider table and check it against the capture. Write down the TCM's IDs, periods, counters and any byte that changes with selector position, gear, lock-up or torque-down.
5. **Optional insurance while the 4EAT is in:**
   - Capture the rear sensor waveform (signal referenced to its return, with the battery-powered Zoyi off its charger; or two Hantek channels to chassis with ×10 probes, subtracted).
   - Log turbine rpm and turbine frequency together to settle the 777 Hz question.
6. **Mechanical swap planning:**
   - 3.545 R180 rear diff and its mount
   - driveshaft measured on the car
   - pull-type clutch and flywheel
   - MT crossmember set
   - STI rod shifter and reverse check cable
   - pedal box and clutch hydraulics
   - reverse-lamp and starter-interlock rewiring at B12 9/10 and 11/12
   - neutral switch to B136-31
   - MAP DCCD or Spiider controller (drive with the coil unplugged at first if needed)
7. **Build the Pico 2 node in stages.**
   - First make it a hardware-silent sniffer and confirm it matches the capture.
   - Then build it as a transmitter on a bench bus, with a fused, transient-protected automotive supply, a hardware transmit-disable switch, a watchdog and no terminator.
8. **First in-car transmit test** after the swap: stationary, with the real TCM unplugged and an escape plan (the transmit-disable switch). Read ECM, BIU and VDC codes before and after. Then make drives of 15 minutes or more, because the Outback precedent failed between 5 and 15 minutes.
9. **If Option B cannot satisfy the VDC unit**, move to Option C with your tuner:
   - Get a test write and read-back of a WRX MT base before any real write.
   - Plan the re-tune on that base.
   - Settle the VDC unit question (Z1/Z2 and applied model) before driving.

## Forum threads to open in your own browser

These could not be read automatically: subaruforester.org and subaruoutback.org sit behind a bot paywall, NASIOC behind a Cloudflare check, and the archive was blocked. Everything quoted from them above is a second-hand search extract.

| Thread | Why it matters |
|---|---|
| [subaruforester.org 441969 "2009 – 6 Speed Transmission swap details?"](https://www.subaruforester.org/threads/2009-6-speed-transmission-swap-details.441969/) (pages 1, 7, 9, 10) | Your bookmarked SH XT swap: wiring, R180 fit, U0101, WRX-identity ROM fix |
| [subaruforester.org 818552 "Manual swap gremlins – P0600 or Immobilizer?"](https://www.subaruforester.org/threads/2009-manual-swap-gremlins-p0600-or-immobilizer-updated.818552/) | 2009 XT with a **2015 STI 6MT**; B136-15 and immobilizer results |
| [subaruforester.org 826923 "SH Drivetrain Swap / STI 6-Speed"](https://www.subaruforester.org/threads/2013-sh-drivetrain-swap-sti-6-speed.826923/) | Codes deleted by a tuner but VDC/ABS lights remain |
| [subaruforester.org 253010 EugeneUtopia's 2010 FXT project](https://subaruforester.org/vbulletin/f115/eugeneutopia-s-2010-fxt-project-253010) | 2010 XT, 6-speed, WRX ECU and WRX ABS pump; details never retrieved |
| [subaruforester.org 750874 Megashift TCU](https://www.subaruforester.org/threads/2011-xt-4eat-standalone-tcu-building-a-megashift-tcu-updated.750874/) | The only SH plan to keep the TCM alive with spoofed loads |
| [subaruforester.org 158121 "The 6-speed Forester thread" p.3](https://www.subaruforester.org/threads/the-6-speed-forester-thread.158121/page-3) | Driveshaft and carrier-bearing options |
| [subaruforester.org 807892 "2012 – VSS location"](https://www.subaruforester.org/threads/2012-vehicle-speed-sensor-vss-location.807892/) | Your bookmark; content never retrieved |
| [subaruoutback.org 531081 "Peter's H6 manual swap Outback"](https://www.subaruoutback.org/threads/peters-h6-manual-swap-outback.531081/) (incl. p.3) | The working TCM-replacement CAN node; message list and timing lessons |
| [NASIOC t=1863125 "Converting your 4EAT to 5MT"](https://forums.nasioc.com/forums/showthread.php?t=1863125) | Reports on removing the TCU and on ABS/cruise |
| [NASIOC t=1771875](https://forums.nasioc.com/forums/showthread.php?t=1771875) and [t=1412230](https://forums.nasioc.com/forums/showthread.php?t=1412230) | Driving with the DCCD unpowered |
| [Subaru Diesel Crew CAN page (archive)](https://web.archive.org/web/20151220002254/https://subdiesel.wordpress.com/ecu-analysis/can-messages/) | Original source of the 0x4xx–0x6xx decode; may list periods |

## Conclusion

This changes what the project is. The original plan treated the problem as faking three speed signals into the TCM. The factory manual shows the TCM is itself watched: losing it or upsetting it is what costs ABS, VDC and cruise. The thing the other modules actually depend on is a handful of CAN frames, not the transmission's sensors. That moves the hard work from analogue signal synthesis, where the rear waveform is still unknown and lock-up checks conflict with ratio checks, to digital replay of frames whose layout is already largely decoded. It also suits the Pico 2 better.

The catch is timing. The specification for that replacement exists only while the 4EAT and its TCM are still talking on the bus. A careful listen-only recording this week is worth more than any further sensor characterisation. It will also be the first public dataset for an SH Forester, settling questions that years of forum swaps have left open.
