# Next captures, before the laptop-gateway car test (2026-12-12)

The owner wants more CAN data first (cruise, a long drive, and so on). Everything is captured with the **TCM plugged in, stock car, listen-only**. Nothing is sent to the car.

## Already captured (no need to repeat)
| Done | Capture |
|---|---|
| Key-on, lever walk engine off, key-off ×3 | 152757, 153026, 181920, 012603 |
| Two drives (20 and 14 min): normal shifts, sport, manual, some kick-downs, lock-up, cruise ON twice (8 s and 3 s) | 154324, 192901 |
| Cold start after a 12 h soak | 150324 |
| Parked loads (A/C, lights, defrost, steering): the TCM ignores them | 164655 |
| TCM unplugged, key on, engine off (2b); engine without TCM ×2 (not to be repeated) | 234621, 235955, 001502 |
| Normal start, engine running | 000703 |

## Still missing
1. **A long drive, 30–45 min**, with the five STEP 5b engine parameters.
   - The longest drive so far is 20 min, with no steady highway stretch.
   - It's also the best bench and test material for the gateway: real highway bus load, over a long time.
2. **Cruise control, all the ways it ends.** It has only been seen on twice, and never with a brake cancel, resume, accel/coast or the main switch. We need this to see how the ECM, TCM and VDC hand over, and for the plan to cancel cruise with the clutch after the swap.
3. **Hill, up then down.** This decides whether 0x420 byte 6 is the TCM's road-slope estimate.
4. **One hard pull (1→2 only) and one coast.** This catches torque-down requests (0x421 byte 0/1). With the engine running, they are the frames where the gateway's timing matters most. The rear O2 proof is logged separately (see the Session A laptop checks).
5. **Hot.** A long idle in D at full ATF temperature, then a heat-soak restart.
6. **Full sleep and wake**: key-off until the bus goes quiet, and door-before-key wake.
7. Optional: codes from **every** module (ABS/VDC, BIU, cluster, TCM). This needs a scan tool that reaches them.

## Session A: one drive, 45–60 min (covers 1–5)
**Setup**
- Use `3 ECU+TCU+CAN combined.bat` with the TCU_focus profile, plus:
  - Gear Position, Neutral Position Switch, Clutch Switch, AT Neutral Status, MT Neutral Status (STEP 5b);
  - battery voltage.
- Start the CAN log **before key-on**.
- **The CAN log is the must-have.** If the K-line side stalls, keep the CAN log running and don't stop to fix it.
- Adapter terminator OFF. Laptop strapped down. **Nobody touches the laptop while driving.** A passenger may press MARK (F2); otherwise I find the events in the data.
- Optional but very useful: a GPS logger app on the phone, recording for the whole drive. Its elevation track lets me check the hill result.

**Drive, in any order that is safe and legal:**
1. Start, and let it idle 1 min in P. Drive off normally.
2. **Town stop-and-go**, about 10 min.
3. **Reverse** a short way in a car park. Never select R while rolling.
4. **Highway**, steady 60–70 mph, at least 10 min (lock-up in 4th).
5. **Cruise**, on a quiet road or the highway, only where safe:
   - a. set it, hold 10 s, **cancel with the brake**;
   - b. **resume**, hold 10 s. Then (owner's plan): **tap + five times**, with a pause between taps, then **hold + for a few seconds**. Then **tap − five times**, with a pause between taps, then **hold − for a few seconds**;
   - c. **cancel with the CANCEL** stalk/button;
   - d. set again, **switch it off with the MAIN** button;
   - e. if safe: set it, then press the gas to go past the set speed and release (override).
6. **Hill**: drive the same long steady hill UP at a steady speed in D, then back DOWN at a steady speed. Remember which road and roughly when.
7. **Kick-downs** from about 30, 50 and 70 mph, only where legal and safe.
8. **One hard pull** in D, **1→2 only** (an on-ramp, for example), where legal and safe. Then **one long coast**, foot off, in 4th. (Laptop review: 3rd at full throttle is far past most limits. The 1→2 shift gives the same torque-down data.)
9. **Manual gate** up and down through every gear, then the **sport gate** for a minute.
10. Back home: **idle 5 min in D**, foot firmly on the brake, parking brake on, A/C ON (hot ATF). Then P. **Watch the coolant temperature, and stop if it keeps climbing** (laptop fork review).
11. Key OFF, log 1–2 min more, then stop. (Laptop review: RomRaider's K-line polling keeps the ECU awake, and pulling the Tactrix mid-session can hang the logger. Session B gets the full sleep instead.)

**Laptop checks for Session A (laptop chat)**
- RomRaider now auto-loads TCU_focus, which has all five STEP 5b items plus battery voltage. When it opens, check that **Gear Position** is in the list.
- Charge the laptop fully and **keep the lid open**.
  - On battery it never sleeps and USB suspend is off, so a 60-minute run is fine.
  - The screen turning off after 10 min is harmless.
- **Rear O2: PARKED by the owner (2026-12-12): "not worried about it right now".** Don't log it for now.
- (For later) Rear O2 is not in Session A. With 21 parameters and 12 switches it would slow the updates below about 2 per second. Log it on a short drive of its own, in "2 ECU logging" or "3 combined", with a small profile: rear O2, A/F #1, rpm, load and speed. It can't go in Session B: rear O2 is read over K-line, and B runs with the Tactrix unplugged.

## Session B: heat soak and wake (about 15 min, right after A, or after 10–20 min parked)
1. `1 CAN only.bat`, Tactrix unplugged. Start the CAN log.
2. Unlock and open the driver door **before** key-on. Wait 30 s.
3. Key ON 30 s, start (hot restart), idle 1 min in P.
4. Key OFF. Keep logging until the bus goes quiet, then stop.

## Optional, Session C: codes from every module
Scan tool, key on, engine off. Read stored + pending from ECM, ABS/VDC, BIU, cluster, airbag and TCM. Photo or write them down. **Don't clear anything.**

## Afterwards
- Copy the new `candump-*.log` files and the matching RomRaider csv/info/owner-marks files into `N:\subie 6speed\captures\drive_20261213\` (or the date), plus the phone's GPS file if made.
- I will:
  - decode cruise (ECM 0x411 b6 bits 1/7 vs TCM 0x421 b5 = 60, VDC, and what each cancel does);
  - test byte 6 against the hill (and GPS elevation);
  - look for 0x421 b5 = 00 again and for torque-down events;
  - find the peak bus load;
  - add the long drive to `test_gateway.py` and use it as the 10-minute `bench` capture source.

Safety: all of this is ordinary driving with the stock car. Nothing is transmitted.
- No engine runs without the TCM.
- No stunts for data: kick-downs, hard pulls and cruise only where legal and safe.
- No deliberate ABS or VDC events.
