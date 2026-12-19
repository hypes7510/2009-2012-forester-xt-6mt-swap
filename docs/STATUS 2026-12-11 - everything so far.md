# 2010 Forester XT → 2018 STI 6MT: status as of 2026-12-11 (main chat)

Combined from:
- my own analysis;
- the laptop sync zip (`captures\laptop_sync_20261211\`, 152 files, hash verified);
- the gateway fork's report (`gateway_plans_20261211\FORK-SUMMARY-20261211.md`).

## Goal (the owner's words)
Keep the car's software mostly stock, with just the tune. Make the car believe the TCM is fine at all times, with no ABS or speed loss after the swap. No ECU swap.

## Recordings and tests done (all with the 4EAT still in)

| When | What | Result |
|---|---|---|
| 12-09/10 | Key-on, selector walk, 2 drives, idle, key-offs, TCM-unplugged key-on | TCM = 0x420/421/422; byte map built |
| 12-10 15:03 | Cold start (12 h soak) + neutral check + sleep | Wake/sleep order, the 123 s flag, ATF = b5−50, neutral switch S4 |
| 12-10 16:46 | Parked loads | The TCM ignores every load |
| 12-10 18:18 | 2a: lever walk, TCM in | ECU neutral matches the lever; 0x422 b2 = 08 between positions |
| 12-10 23:46 | 2b: lever walk, TCM unplugged | The ECU neutral switch, BIU 0x620 P and ECM 0x412 b5 all still follow the lever, so each has its own wire. No gear letter on the dash. The shift lock is driven by the TCM. No codes. |
| 12-11 00:01 | Engine 89 s WITHOUT the TCM | CEL, ABS, VDC lamps, cruise lamp flashing, a noise from the automatic. U0101 stored + pending, then cleared. |
| 12-11 00:07 | Normal start with the TCM | No noise, no lamps |
| 12-11 00:15 | Engine 74 s WITHOUT the TCM (round 2) | Noise again. U0101 again, cleared. |

The checklist items still to do are the long drive (one cold-start drive: hill, cruise cancelled with the brake, 20-30 min), the B12 metering, the photos, the ROM read, and the ABS/VDC/BIU codes (these need a scan tool).

## NEW from the engine-without-TCM runs (main chat, checked on both runs)
In both runs (235955 and 001502), **at the moment the engine started**, two ECM bits changed together:
- 0x411 b7 04 → 05 (bit0 set)
- 0x601 b0 08 → 00 (bit3 cleared)

This happened about 1 s after cranking began.
- In every capture **with** the TCM (cold start, parked loads, 000703), 0x601 b0 stays 08 and 0x411 b7 bit0 never sets.
- With the TCM missing and the key on but **engine off** (2b, 7 min), nothing is flagged and no code is set.
- **Candidate:** the ECM's "TCM missing" detection runs only with the engine running and flags it within about 1 s of start. That fits U0101 appearing only after the engine runs.
- **Consequence for the stand-in/gateway:** its frames must be present before the engine starts. In practice, from key-on, which the plan already requires (ready within about 50 ms).
- In the same runs, BIU 0x514 b1 = 20 and VDC 0x512 b0 = C0 mark the missing TCM from key-on, as seen on 12-10.

## Decisions in force
- **No more engine runs without the TCM.**
- Captures are listen-only at 500k.
- No ECU/TCU writes or flashing by Claude.
- The only transmits are the owner-pressed Read codes and Clear codes. Clear codes needs a Yes, and it reaches only the ECU, via OBD service 04 to 0x7E0.
- Candidate signals never feed a transmitter until the owner and both sessions confirm them.
- Nothing is bought without the owner's OK.
- **The gateway box is design only.**
  - Pico 2, bypass relay, one box with a backup Pico for after the swap.
  - **The CAN board choice is OPEN. Don't order the PiCowbells.** The gate is a bench replay with zero drops for 30+ min.
- The first pass-through transmit with the engine running needs the owner's own go-ahead.

## Open questions
- TCM plug B54/B55 pins (CAN, power, ground). Meter OBD 6-14 with the TCM unplugged: about 60 Ω expected.
- What gear/lever values the stand-in sends with the manual.
- After the swap:
  - what feeds the BIU's P wire (key release, and what else the BIU does with P);
  - what feeds the ECM's neutral wire (the clutch/neutral switch plan, B12 11/12).
- The heartbeat between the main and backup Pico.
- Box mounting, budget, adapter harness vs splice.
- 0x420 b6 (the "slope" byte) still needs the hill drive.
- Logger: the K-line logging stall is still open.
- The rear O2 proof drive: one hard pull and one coast.

## Where things are
- **Desktop `N:\subie 6speed\`:**
  - `captures\` (all recordings)
  - `captures\coldstart_20261210\cold_start_findings.md`
  - `captures\parked_loads_20261210\parked_loads_findings.md`
  - `captures\laptop_sync_20261211\` (the laptop's byte map, CAR_STEPS, tools, the 6 newest captures, code reads)
  - `gateway_plans_20261211\` (gateway drawings, plan, fork summary)
  - `BEFORE PULLING THE 4EAT - full checklist.md`
- **Drive:**
  - "Forester TCM captures 2026-12-10"
  - "Forester TCM gateway plans 2026-12-11"
- **Laptop `C:\Users\<user>\Desktop\car\`:** the v2 logger, logs, decoded\TCU-MAP.
