# Before pulling the 4EAT: full checklist (2010 Forester XT)

Everything here can only be done while the 4EAT and TCM still work. Tick each box as you go. All captures are **listen-only**; the Tactrix only reads (K-line). Nothing gets written to the car.

**Recommended order:**
1. **E: read and save all trouble codes** first. This is the "before" baseline, so codes from later steps aren't mixed in.
2. **B7, neutral switch check.** Parked, 5 minutes.
3. **B5, parked loads**, then **B8, TCM-unplugged lever walk** (engine off, last, with the key off before reconnecting). Same evening. (B6 done in the cold start.)
4. **B1, cold start**, the next morning after 8+ hours parked.
5. **B2 + B3 + B4: one long drive** that includes the hill and the cruise tests.
6. **E: ECU ROM read**, **D: photos**, and **E: zip the captures to Drive.** Send them to me now, so I can check them while the car still runs on the 4EAT.
7. **C: B12/T3 metering last.** It needs the intercooler off and can set a range-switch code. Clear the codes afterwards.

Turbine and rear-sensor scope captures: skipped (not needed for the CAN stand-in).

---

## A. Setup (every session)

- [ ] Car battery charged, or a charger connected for the parked sessions. Low voltage disarms some checks and gives odd data.
- [ ] Laptop: boot the **C: Windows** (not E:), fully charged, charger unplugged in the car.
- [ ] CAN adapter terminator **OFF**.
- [ ] First time only: key off, meter **OBD pin 6 to pin 14 = about 60 Ω**. About 120 Ω means stop and find out why.
- [ ] Wiring: CAN-H → pin 6, CAN-L → pin 14, GND → pin 5. Leads twisted, under 1 m, nothing loose near pin 16.
- [ ] Combined sessions: Tactrix and CAN adapter on a **Y-splitter**, or the CAN adapter back-probed. Tactrix on **K-line (ISO9141)**, as already set.
- [ ] Combined sessions: load the **TCU_focus** profile, not Select ALL. Add P60 Gear, S4 Neutral switch, S63 Clutch switch, PID65b/c.
- [ ] Laptop strapped down, OBD leads secured.
- [ ] Driving sessions: a passenger presses MARK (F2), or the laptop runs untouched. **Never handle the laptop while driving.** Only where it's safe and legal.
- [ ] After each session: check the file has frames (the panel shows the count) and the `.info.txt` exists.

## B. Captures still missing

| # | Session | Launcher | How | Gets us |
|---|---|---|---|---|
| 1 | **Cold start** | 3 combined | After **8+ h** parked overnight. Key on 30 s → start → idle **10 min in P** → **2 min in N** → key off. MARK each step. | Idle target (0x422 b7), the warm-up flag, cold ATF values, lamp byte at start |
| 2 | **Long drive, 30+ min** | 3 combined | Warm engine. Highway cruise 5+ min (lock-up), stop-and-go, **kick-downs at 30 / 50 / 70 mph**, **manual gate** up and down through every gear, **sport gate** a few minutes, parking-lot **reversing** (never select R while rolling forward). MARK it all. | Full driving behaviour, which gear source the ECU uses, clutch-switch input |
| 3 | **Hill** | 3 combined (can be part of 2) | One steady hill: **up** at a constant speed, turn around, **down** at the same speed. MARK "hill up" / "hill down". | Proves 0x420 b6 = road slope |
| 4 | **Cruise control** | 3 combined (part of 2) | Quiet road: set, accelerate with the + button, coast with −, **resume**, **cancel by brake**, set again, **cancel by main switch**. MARK each. | The ECU's cruise bits, needed for clutch cancel later |
| 5 | **Parked loads** | 3 combined | Engine idling, foot on brake. In **P**, then **D**: A/C on/off, headlights on/off, rear defrost on/off, steering **lock to lock**. 20 s each, MARK each. | Separates ECU idle-up reactions from TCM bytes |
| 6 | **Sleep and wake** | **1 CAN only** (Tactrix unplugged) | From engine running: key off, lock the car, record **5 min** until the bus is silent. New capture: unlock, **open the driver's door**, wait 10 s, then key on. MARK each. | Shutdown and wake order, TCM start timing |
| 8 | **TCM unplugged lever walk** | **3 combined** (the ECU still answers; log S4 and Idle Speed Map Selection) | **Ignition OFF**, unplug TCM B54 + B55. Key ON, **engine OFF** (never start it like this). Foot on the brake: P → R → N → D → back to P, 5 s each, MARK each. Use the shift-lock release slot if the lever won't leave P. Key OFF, reconnect B54/B55 with the key off, clear codes. | Whether the BIU's P bit (0x620) and the ECM's 0x412 b5 come from their own wires or from the TCM's CAN. This decides what the Pico must send for P/N. |
| 7 | **Neutral switch check** | 2 ECU logging | Engine off, key on, foot on brake: lever to **P, R, N, D, manual**, 5 s each. Watch **S4 Neutral Position Switch** and P60 Gear in RomRaider. | What the ECU's neutral input (B136-31) sees in each position, without probing the ECU plug |

Already done, no need to repeat: key-on P, selector walk, two drives (20 and 14 min), idle P/N, TCM-unplugged test, key-offs.
**Done in the cold-start session (laptop clock 2026-12-10 15:03):** #1 cold start, #6 sleep and wake (key-off order captured; doors, key out and locking don't wake the bus), #7 neutral switch (S4 = 1 in P/N, 0 in R/D/manual, 0 for about 1 s while cranking). See `captures\coldstart_20261210\cold_start_findings.md`. **Still to do:** #2-#5, then C, D and E.
**Done 2026-12-10 16:46-17:00 (laptop-led, capture 20261210-164655_datalog):** #5 parked loads. The TCM reacted to none of them, only to the lever, the brake and ATF temperature. "Read codes" (ECU/TCU) = no codes set. **Still to do:** #2-#4 drive, #8 TCM-unplugged walk, C, D, ROM read, and codes from the ABS/VDC and BIU with a scan tool.

## C. Metering B12 / T3 (the range-switch plug)

Where: on top of the transmission at the firewall, under the **top-mount intercooler**. Remove the intercooler: battery negative off first, BPV recirc hose, couplers, two 12 mm bracket bolts. Pages: `manual_pages\B12 location 1-3`.

- [ ] Ignition **OFF**, key out. Unplug **B12 (gray) from T3 (black)** by the latch, not the wires.
- [ ] Meter on the **black T3 half** (transmission side). Go by **wire colour**, because the faces are mirror images.
- [ ] To move the lever: use the shift-lock release if there is one. Otherwise key ON, engine OFF, foot on brake. That logs a range-switch code; clear it later.
- [ ] Fill in, < 1 Ω = closed:

| T3 pins (wire colours) | Meaning | P | R | N | D | Manual |
|---|---|---|---|---|---|---|
| 11–12 (BW–BY) | Starter allowed | | | | | |
| 9–10 (LW–L) | Reverse lights | | | | | |
| 4–3 (YR–GW) | TCM "P" | | | | | |
| 4–2 (YR–WR) | TCM "R" | | | | | |
| 4–1 (YR–WL) | TCM "N" | | | | | |
| 4–8 (YR–W) | TCM "D" | | | | | |

Expected: 11–12 closed in P and N only, 9–10 in R only, 4–3/2/1/8 one each in P/R/N/D, manual = same as D.
- [ ] Reconnect B12/T3 with the ignition off, and make sure it clicks.

## D. Photos (good light, close and wide, wire colours readable)

- [ ] B12/T3 and B11/T4 on their bracket, plugged in and unplugged (both faces).
- [ ] The whole transmission cord routing and its ground strap(s) on the transmission.
- [ ] The automatic shifter's 10-pin plug, both halves, with wire colours. This is where the key-release and OBD-ignition jumpers go.
- [ ] TCM B54/B55 under the dash, plugged in.
- [ ] Inhibitor switch on the side of the transmission, and the select cable end.
- [ ] ATF cooler lines at the radiator. You'll need to loop or cap them.
- [ ] Odometer reading, and the tyre size on the sidewall (for the speedo check later).

## E. Save and back up

- [ ] **Read all trouble codes and save them:** ECU, TCU, ABS/VDC, BIU (whatever your scan tool reaches). Screenshot or export. This is the "before" baseline.
- [ ] **ECU ROM:** EcuFlash **Read** (read only, never write), and save the file next to your tune `.bin` files. Also keep the `.bin` you last flashed.
- [ ] Copy **all** captures (`logs\can`, `decoded\`, `can-signals.txt`, `CAR_STEPS.txt`) into a new zip → Google Drive folder → tell me, and I'll check it like the last one.
- [ ] Optional, any time: GPS vs speedo at a steady 60 mph. Write down both. This decides whether you need the speedo calibrator.

## F. When the 4EAT comes out: keep these parts

- [ ] **The TCM box (B54/B55).** It can be bench-powered later for testing.
- [ ] **Cut the T3 (black 12-pin) and T4 (gray 20-pin) plugs off the old transmission cord with 15–20 cm of wire.** T3 plugs straight into the car's **B12**, so you can wire the **clutch-start switch (pins 11/12)** and **reverse lights (pins 9/10)** into it **without cutting the car's harness**.
- [ ] Old shifter's 10-pin plug pigtail, same idea, for the jumper plug.
- [ ] Don't cut anything on the car side of B11/B12, B54/B55 or the shifter plug.

## G. When the 2018 6-speed is on the bench (before it goes in)

- [ ] Meter the gearbox plug: the **neutral switch** pair (< 1 Ω in neutral only), the **reverse switch** pair (< 1 Ω in reverse only), and the **DCCD coil** pair (about 1–3 Ω). The 2015 manual says pins 2/5, 3/6 and 1/4; use what the 2018 box actually reads.
- [ ] Photograph the plug with pin numbers.
