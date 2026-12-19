# Cold-start capture: findings (2026-12-10, laptop clock)

**Source:** `coldstart-20261210-150324.zip` from Drive, extracted to `extracted\`.
- Hash verified: 10,088,277 bytes, SHA-256 7D3A37B5…9FF1. 13 entries, no unsafe paths.
- CAN capture: candleLight, 500k, listen-only, 1,340,333 frames, 2 error frames (both at bus shutdown).
- SSM: RomRaider over K-line. The same 18 IDs as every earlier capture, and no 0x7E0-0x7EF on CAN.
- Car parked about 12 h. Coolant 57 °F, ATF 55 °F at key-on.

All times below are **seconds after the "key on" MARK** (epoch 1796943899.775).
- **The MARKs lag the real events by up to ~15 s.** They were typed after the fact. The times here come from the CAN data itself.
- Script: `coldan.py` / `coldwin.py` / `ssmchg.py` in the scratchpad. Raw output: `coldan_out.txt`.

## Timeline from the CAN bus

| t (s) | Event |
|---|---|
| 4.80 | Bus wakes (first frame is 0x514) |
| 156.8 | P → R |
| 171.0-171.8 | R → N → **D, 0.6 s (the accidental D)** → N |
| 201.0 | N → D |
| 226.8-251.6 | Manual/sport gate |
| 251.7-251.9 | D → N → P |
| 283.55 | Cranking (first rpm frame); running at 283.85 |
| 327.3 | Foot off the brake (owner gets out) |
| 909.6 | Foot on the brake |
| 915.2 | P → N |
| 1047.0 | N → (R, 130 ms) → P |
| 1060.05 | Key off. TCM, VDC and BIU stop together; the ECM stops 225 ms later. The bus stayed silent to the end (1563 s). |

## Confirmed this session

1. **Wake order:** same as before, and timing repeats.
   - 0x514 + 0x620 (BIU side) at 0 ms, 0x002 at +12 ms, 0x070/0x576 at +47 ms.
   - **TCM 0x420/421/422 at +55 ms**, ECM at +71 ms, VDC at +86 ms, 0x600 at +112 ms.
2. **Shutdown order:** all IG-powered modules stop within about 10 ms of each other at key-off. The ECM (main-relay hold) runs on for **225 ms**. Then 2 error frames as the bus powers down.
   - **Door open/close, key removal and locking with the remote did NOT wake the CAN bus.**
   - So checklist session **#6, sleep and wake, is effectively done.** No separate session is needed.
3. **TCM start-up:**
   - 0x421 b3 counter starts at **01**.
   - The **first 2 frames** carry defaults (0x420 b2 = 41, 0x421 b5 = B0). On the 3rd frame, after the ECM's first 0x410, the TCM switches to the ECM's flag state (0x420 b2 = **01**, 0x421 b5 = **80**).
4. **The 123 s flag is an ECM timer from key-on, NOT engine-related.**
   - ECM 0x410 b7 goes E0 → C0 at 127.857, which is **123.0 s after the ECM's first frame**, with the engine still off.
   - The TCM follows **11 ms later**: 0x420 b2 01 → 41 and 0x421 b5 80 → B0.
   - **The flag does NOT run after a short key-off.** Found by the laptop and re-verified by me on capture 012603: after 14.4 s and 40.2 s off, 0x410 b7 = C0 from the ECM's first frame, and the TCM sent 41 / B0 throughout. After 4 min, 15 min or hours off it ran the full 122.99 s. The threshold is somewhere between 40 s and 4 min.
   - **Stand-in rule:** copy the ECM's bit frame by frame, never a fixed timer. While 0x410 b7 bit5 = 1, send 0x420 b2 = 01 and 0x421 b5 = 80; otherwise 41 / B0. Refinement (laptop, explains 010017 where the ECM spoke first):
     - 0x420 b2 follows the latest 0x410 seen, with no lag. Use 41 if none has been seen yet.
     - 0x421 b5 = B0 for TCM frames 1-2 whatever the ECM says, then follows the flag.
     - This matches the cold start: ECM first frame at 4.867, between TCM frames 2 and 3.
   - **Key-off order** (laptop, 8 key-offs; matches mine): VDC group → TCM 2-15 ms later → BIU → ECM 170-220 ms later. The stand-in should stop with the IG-powered modules, never after the ECM.
5. **0x422 b0 = 45 → 00 at 285.87**, i.e. **2.3 s after the first rpm frame** (2.0 s after rpm > 600). This matches yesterday's "about 2.2 s".
   - Rule: 45 while the engine isn't running, then 00 once rpm has been above about 500 for 2 s.
6. **0x422 b5 = ATF °C + 50, confirmed:**
   - 3E = 12 °C = 54 °F; SSM said 55.4 °F.
   - 52 = 32 °C = 90 °F; SSM said 89.6 °F.
7. **0x422 b7 = 7D the whole time,** including the cold idle at 1550 rpm. It is **not** an idle target: it's a constant.
8. **0x420 b4 = turbine speed, about 8 rpm/count.** Example: BC = 188 → about 1500 while rpm was 1536.
9. **0x421 b1 = 00 and b0 = FF the whole time.** No torque-down request, even through every lever move with the engine running.
10. **Range bytes:**

    | Lever | 0x420 b1 | 0x422 b2 | 0x420 b3 |
    |---|---|---|---|
    | P | 88 | 07 | 40 |
    | R | 77 | 06 | 32 |
    | N | 00 | 05 | 40 |
    | D | 11 | 04 | 32 |
    | Manual/sport gate | 11 | 04 | 32 |
    | **Between detents (10-140 ms)** | **00** | **08** | (unchanged) |

    - **0x422 b2 = 08 has two meanings** (corrected after the laptop's cross-check, which I re-verified on the raw logs):
      - (a) a 10-140 ms flash between detents on every lever move;
      - (b) **manual mode after a +/- tap.** It is held for 2.8-235 s in captures [2], [3] and [5], always with 0x421 b5 = 40 and the held gear in 0x420 b1 (11/21/12/22/23/34/43…).
    - **Sport/manual gate with no tap** reads 04, like D, and shows only as **0x421 b5 = 10** and **0x420 b2 = 09**.
    - 0x420 b2 bit7 is set (C1) in R **or D** with the engine running (corrected from the parked-load capture). Engine-off D stays 41.
11. **The neutral switch (SSM S4) = 1 in P and N, 0 in R, D and the manual gate.**
    - **During cranking it reads 0 for about 1.1 s** (283.48-284.57). This matches WI-63: the starter-relay output drives the same WR node (ECM C31 = B12-12) high while cranking.
    - So S4 = 1 means "node pulled low through the inhibitor switch and the starter solenoid".
12. **0x620 b2 bit2 = "in P". Source still undecided.**
    - In all 12 P transitions across captures [2], [3], [5] and the cold start, it changed **+10 to +28 ms after** the first TCM frame that left or entered P (0x420 b1 = 88).
    - That fits either a BIU echo of CAN, or a BIU reading its own shifter P switch with ≥10 ms debounce.
    - The laptop reports the BIU leading by up to 130 ms, measured against a different TCM reference (probably the settled range code, not the first frame that left 88).
    - **The TCM-unplugged lever walk (checklist #8) decides it.**
    - 0x620 is not a TCM ID: it's present with the TCM unplugged.
13. **Brake pedal** shows in three messages at once: 0x514 b0 bit3, 0x512 b4 bit4, 0x411 b6 bit4. 0x511 b4 tracks with it and looks like brake pressure.
14. **0x620 b0 bit5 / b2 bit1** were set at 62-96 s, 345-351 s and 773-789 s, which matches the driver's door being open (candidate).
15. **Battery:** 11.84 V at key-on, 11.68-11.76 V while the key was on with the engine off for about 4.5 min, **10.0 V minimum while cranking**, 14.2-14.5 V running. Acceptable, but on the low side at rest.
16. **Idle:** about 1550 rpm cold, falling to about 850 by 900 s. It dropped to about 700 at around 914 s and **stayed there after returning to P**, so that's warm-up idle control, not P vs N.

## 0x420 b6 (gradient candidate): still open

At rest it reads FA, as before.
- It **ramps from 00** over the first 5 s after key-on, like a filter settling.
- It moves **F7-FA with brake on/off** and with idle changes.
- It **swung to 1B for about 2 s during the engine start.**
- Still consistent with a filtered slope/longitudinal-G estimate, but it isn't proven. **Hill capture #3 is still needed.**

## Not available
- PID65b/c: not supported by ECU 6C12506007.
- Gear Position (P60): one sample with value 256, so not supported on this ROM.
- Clutch Switch (S63) = 0 all the time, as expected on an automatic.
- **RomRaider CSV:** the extra columns came from a **Select ALL click at 15:19:37** (t ≈ 877 s), not from a profile reload. RomRaider writes a new "Time,..." header line each time the list changes. Parse each row with the latest header line above it, or use the `.ssm.csv`.
  - From 877 s to the end, the SSM poll rate is lower (132 parameters). That covers the N phase and the key-off. The CAN data is unaffected.
  - The laptop now asks before Select ALL while a file log is running.

## Answered by test 2b (TCM unplugged lever walk, laptop, 2026-12-10 23:46, capture 234621)
- The ECU neutral switch, the BIU's 0x620 b2 bit2 (P only) and the ECM's 0x412 b5 (17 in P/N, 18 in R/D) **all still followed the lever with the TCM unplugged**. Each comes from its own wire, so the stand-in doesn't need to supply them.
- The cluster gear letter disappeared, so it comes from the TCM's CAN.
- The shift lock never released, so the TCM drives it.
- After the swap, the BIU's P input (the shifter's P switch wire) needs a jumper decision.

## Open question this raised for the stand-in design (later, not now)
- What range should the stand-in report on a manual car?
  - 0x620 echoes P from the TCM's CAN range, which suggests the BIU or meter uses it. It could be the key interlock or the dash "P" lamp.
  - The ECM reads neutral from the WR wire, not from CAN.
- Candidate: report **P (88/07/40) when the WR node is low (neutral or clutch-start) and the car isn't moving**, D otherwise.
- Decide at design time. Find out what the dash gear display and the key release do with each value.

## Checklist status after this session
- [x] #1 Cold start
- [x] #6 Sleep and wake (covered above)
- [x] #7 Neutral switch check (S4 in every position, plus during cranking)
- [ ] #2 long drive, #3 hill, #4 cruise, #5 parked loads; C metering, D photos, E DTCs/ROM read
