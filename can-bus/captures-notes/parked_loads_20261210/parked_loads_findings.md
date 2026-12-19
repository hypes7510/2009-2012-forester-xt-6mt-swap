# Parked-load capture: independent check (2026-12-10 16:46-17:00, laptop-led)

**Source:** `parked-loads-20261210-164655.zip`, 3 parts from Drive.
- Hash verified: 7,731,463 bytes, SHA-256 C3647893…6C41. 9 entries, no unsafe paths.
- CAN: listen-only, 1,015,402 frames, 0 error frames.
- The capture starts with the key already on (the bus was awake at the first frame), so there's no wake in it.
- Times are **s after 1796950015.9** (capture start). The typed marks lag the real events by 5-20 s, so I used CAN edges.
- Raw output: `coldan_out.txt`.

## Events from CAN

| t (s) | Event | Seen on |
|---|---|---|
| 150.7 | Engine running (0x422 b0 45 → 00) | TCM |
| 188.7-254.7, 474.6-478.4 | Driver door open | 0x620 b0 bit5 + b2 bit1 |
| 490.7-496.6 | Blower ramps to max, speed 1-7 | 0x620 b0 bits1-3 (12 → 1E) |
| 492.1-534.1 | A/C compressor in P | 0x410 b7 bit2 (C4) |
| 558.1 / 559.5-600.2 | Parking lamps / headlights | 0x514 b3 bit1 / bit2 |
| 609.5-646.5 | Rear defrost | 0x514 b3 bit0 |
| 660.7 | First steering movement | 0x511 b7 bit3 set, stays set |
| 660.8-673.4 | Steering at lock | 0x410 b7 bit3 (C8) |
| 689.39 / 689.42 | Brake on (stayed on to the end) | 0x512 b4 bit4 / 0x514 b0 bit3, +27 ms |
| 691.6-692.9 | P → R → N → D (lever passes through) | TCM |
| 736.7-769.7 | A/C in D | 0x410 b7 bit2 |
| 777.5-777.7 | D → P | TCM |

## Confirmed: the TCM ignores every load
- **0x421** did not change at all apart from its counter: b5 stayed B0 and b1 stayed 00, no torque request.
- **0x422** changed only in b0 (engine start), b2 (lever) and b5 (ATF warming, 4A → 57).
- **0x420** changed only with the lever (b1, b2, b3), turbine (b4) and **b6 after the brake** (FA → F6 from 689.7, 0.3 s after brake-on, then F7 at 774).
- It did **not** change with the A/C, lights, defrost, blower, steering or door.
- **So the stand-in needs no load inputs.**

## Corrections to my cold-start notes
- **0x420 b2 bit7 (C1) = in gear (R or D) with the engine running,** not R only. In this capture it reads C1 in R and D while running; in the cold start D was engine-off, so it stayed 41.
- **0x420 b3 with the engine running in D** passes through 35 before settling at 32, with 15 values and 92 runs. It's not a clean 2-value byte when running in gear, so the replay/design-choice note stands.

## The ECM's idle map
- SSM "Idle Speed Map Selection*" went **1 → 4 with the shift to D** (first sample in D at 693.15; SSM sampled only every ~5.5 s here). It **stayed 4 back in P** until key-off, with the brake held the whole time.
- Rpm fell from about 755 to about 650 in D.
- **Not in this log:** the Neutral Position Switch (S4) wasn't among the 145 SSM values. So this capture can't say whether the ECM takes "in D" from CAN or from its WR neutral wire. **#8 (TCM unplugged, combined mode, with S4 and the idle map logged) decides it.**

## Laptop candidates I confirmed from the raw CAN
- 0x410 b7: bit2 = A/C compressor, bit3 = steering load.
- 0x511 b7 bit3 = steering sensor initialised (latched).
- 0x514 b3: bit0 rear defrost, bit1 parking lamps, bit2 headlights.
- 0x620 b0: bits1-3 = blower speed; bit5 + b2 bit1 = driver door.
- Brake: 0x512 b4 bit4 first, then 0x514 b0 bit3 27 ms later.
- 0x620 b2 bit2 (P): it followed the TCM again (+10 to +23 ms). Still undecided until #8.

**Not checked by me:** the 0x002 steering angle and the 0x411 b0 bit7 key-off flag.
