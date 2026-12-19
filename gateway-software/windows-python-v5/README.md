# Laptop gateway: the laptop does the gateway box's job

> **SUPERSEDED for the laptop (2026-12-17 ~19:05):** the laptop already has its own, more complete Linux gateway, `~/car/tools/laptop_gateway_linux`: the "Forester Laptop Gateway" app, the forester-can helper, TxBusy handling, adapters restored to listen-only on exit, and vcan tests. **Run that one.** A copy is in `A:\<user>\Desktop\subie\AI\laptop-uploads-20261218\gateway-and-tools\tools\laptop_gateway_linux`. v5 below stays only as a reference.

## LINUX QUICK START (v5, 2026-12-17): the laptop now runs Linux
On Linux the two candleLight adapters are run by the kernel's gs_usb driver and show up as `can0` and `can1` (SocketCAN), the same way the capture tools use them. v5 adds that; everything else (rules, alarms, logs, `check`) is unchanged. It needs only Python 3 and `ip` (iproute2), with no extra packages. Run it with **sudo**, because it sets the interfaces' bitrate and listen-only mode itself.

1. **Close the capture/logging scripts** so nothing else reconfigures can0/can1. RomRaider on the Tactrix (K-line) is fine to leave closed too.
2. Plug in both adapters. Run `./1-list.sh` and note the two serial numbers. The car adapter is `0019002F5246570D20313833`. If nothing is listed: `sudo modprobe gs_usb`.
3. `sudo python3 gateway.py setup --car 0019002F5246570D20313833 --tcm <other serial>`. It goes by serial, so a can0/can1 swap can't mix up the sides.
4. **Bench first, no car:** wire the two adapters to each other only (H-H, L-L, GND-GND), **both terminators ON**. Run `./bench.sh <a TCM-in capture .log>`, e.g. tonight's `candump-20261217-233623_datalog.log`. Pass = `"PASS": true`.
5. **Car ladder** (below, steps 1–4, engine OFF): `./2-listen.sh`, then `./3-forward.sh`. `check` afterwards: `python3 gateway.py check logs/gw-...-forward`.
- Keys: **q** stops (asks "switch on STOCK?" first in forward mode). Ctrl+C stops at once: flip to STOCK.
- Beeps: the terminal bell, plus a sound through the speakers if `paplay`/`pw-play` exists. Keep the volume up.
- Tested on the desktop without hardware (2026-12-17): `test_socketcan.py` 8/8 (fake SocketCAN incl. a full gateway run), `test_gateway.py` 10/10, plus tonight's Session C kick-down-from-70 and reverse ×2 replayed through the gateway: nothing lost, every TCM frame delivered, `check` PASS and IDLE_READY. **Not yet run on the real adapters**: the bench is the first real test.

The laptop sits between the car and the TCM with two USB CAN adapters. It copies every message both ways, unchanged. It's a test rig to prove the idea in the car before the real box exists. **It's never driven on**: it has no relay that falls back to stock on its own if something fails.

```
OBD port (car bus: ECM, ABS, cluster) ── adapter "car" (your candleLight) ──┐
                                                                             LAPTOP  gateway.py
TCM ── B55 cut ── DT plug ── DPDT switch ── LAPTOP side ── adapter "tcm" ───┘
                                       └── STOCK side ─── back to the car wires (stock)
```

## What it does and never does
- It forwards only real frames, byte-for-byte. It never makes up or changes a frame, and never forwards error frames.
- It runs at 500 kbit/s only. There's no setting to change it.
- In `listen` mode both adapters are in hardware listen-only and can't send anything, not even an acknowledge.
- **No stale frames:** nothing is sent into a side until that side has been heard within the last 100 ms. Each time a side is heard again, that adapter is reset first, so anything left queued from while the switch was on STOCK is thrown away and never reaches the TCM late.
- It keeps the original order. Frames wait in a short queue for a free transmit slot, and any frame that waits over 250 ms is dropped and alarmed rather than sent late.
- **It alarms and beeps on:**
  - any lost frame;
  - an adapter overflow, error-passive or bus-off;
  - a side going silent;
  - a side not acknowledging;
  - a delay over 20 ms;
  - an adapter unplugged. Forwarding then stops, so flip to STOCK.
- **Logs, in `logs\`:**
  - `.log`: everything received, in the same candump format as your captures (`can0` = car, `can1` = TCM).
  - `.tx.csv`: every forwarded frame with its delay.
  - `.events.txt`: the status every second, plus alarms.
- `check` gives a pass/fail for a run (see below).

## Parts
| Part | Notes |
|---|---|
| Adapter "car" | Your candleLight (serial 0019002F5246570D20313833) on the OBD port. **Terminator OFF.** |
| Adapter "tcm" | A second candleLight-type (gs_usb) adapter. **Terminator ON** (120 Ω), because the TCM is alone on its side. Without a jumper, put a 120 Ω resistor across its H and L. |
| DPDT on-on toggle | C&K 7201SYZGE (gold contacts, break-before-make). On-on, so there's no middle position that cuts the TCM off. |
| Pigtail | A DT06-4S plug mating with the car-side DT04-4P from the B55 cut, 4 short twisted wires to the switch, and a twisted pair to adapter "tcm". Keep it short (under about 0.5 m): in STOCK position it's part of the TCM's own wiring. |

## Switch wiring (6 terminals, 2 rows of 3)
```
            STOCK side      common          LAPTOP side
pole 1:     DT pin 1        DT pin 3        adapter "tcm" CAN-H
            (car H)         (TCM H)
pole 2:     DT pin 2        DT pin 4        adapter "tcm" CAN-L
            (car L)         (TCM L)
```
- **STOCK:** 3↔1 and 4↔2, same as the loop-back plug, so the car is stock.
- **LAPTOP:** the TCM goes only to adapter "tcm".
- Connect adapter "tcm" GND to car ground. Check with a meter which side is STOCK, and label it.

## One-time laptop setup
1. Install Python 3.11 or newer from python.org, with "Add to PATH" ticked.
2. In this folder, run: `python -m pip install -r requirements.txt`
3. Close RomRaider and the capture tools. Only one program can use an adapter at a time, so there's no K-line logging during gateway runs. The CAN log covers it.
4. Plug in both adapters and double-click **`1 list adapters.bat`**.
   - If the new adapter shows as a COM port in Device Manager instead, it has "slcan" firmware. Tell me.
5. Run: `python gateway.py setup --car 0019002F5246570D20313833 --tcm <new serial>`
6. Turn off sleep, hibernate and USB selective suspend. Keep the laptop on mains or charged.
7. Optional: **`run tests (no hardware).bat`** runs 10 tests on virtual buses with real TCM-in captures. Test 10 needs the 2026-12-13 drive capture (`captures\drive_20261213\...050816_datalog.log`).

## Bench test FIRST, before the car (both laptop chats asked for this)
This proves the two real adapters can pass every frame at the real rate.
- Wire the two adapters **only to each other**: H-H, L-L, GND-GND, **both terminators ON**. No car.
- Run: `python gateway.py bench --capture "<path>\candump-20261211-000703_datalog.log" --seconds 600`
  - The "car" adapter replays the car's frames (about 1,170 a second) while the "tcm" adapter replays 0x420/421/422 (300 a second), both at once, for 10 minutes. Each side must receive exactly what the other sent.
  - It refuses to run if it hears any traffic it didn't send, which would mean it's on a real bus.
- **Pass:** `"PASS": true`, `car_to_tcm_exact` and `tcm_to_car_exact` both true, `errors` empty.
- If it fails, send me the output. It shows whether the adapters return our message IDs, or whether USB can't keep up at this rate.

## Test ladder in the car (one step at a time; stop at anything odd)
**Abort rule for every step:** any beep, any new dash light, or any odd noise → **flip the switch to STOCK first**, then stop the program. Ctrl+C stops at once and beeps long: flip to STOCK.

1. **Fit, key off.** Plug the pigtail into the B55 DT plug, with the switch on STOCK. Key on: the car must be normal, with no new lights and the gear letter showing.
2. **Listen check, key on, engine off.** Run **`2 listen only.bat`**.
   - The CAR side should show about **1,270 messages a second**. That includes the TCM's 0x420/421/422 at 100 a second each, because with the switch on STOCK the TCM is on the car bus.
   - If it shows about 975, the TCM isn't on the bus. Stop and check the wiring.
   - The TCM side shows 0. Press q.
3. **Forward, key on, engine off.**
   - Run **`3 FORWARD (switch on LAPTOP).bat`**, go through the checklist, and type FORWARD. Then flip the switch to LAPTOP.
   - Watch for 2–5 minutes:
     - both directions have traffic;
     - `lost 0`, `stale 0`, no alarms;
     - delay p99 under 5 ms;
     - the gear letter shows, with no ABS/VDC/check-engine lights.
   - Move the lever P-R-N-D with the brake held: the gear letter follows.
   - Flip to STOCK, then press q. At most one TCM frame can be duplicated at that moment; this is harmless and expected.
4. **Check the run and read codes** (switch on STOCK):
   - `python gateway.py check logs\gw-<date>-forward`. It must say `"PASS": true`:
     - the ECM's "TCM missing" flags never set: 0x411 byte 7 bit 0 clear, and 0x601 byte 0 bit 3 set.
       - Exception, from the 2026-12-13 drive: the ECM clears 0x601 bit 3 for exactly as long as the TCM reports cruise (0x421 b5 = 60). That's counted as normal.
     - every 0x420/421/422 delivered to the car, and the gateway **added** no more than 20 ms to any gap. The TCM's own gaps (up to ~46 ms seen in stock logs) aren't counted against us. Any delivered gap over 30 ms is still flagged.
     - nothing lost.
   - **ECM codes:** RomRaider Read codes.
   - **TCM codes:** RomRaider reaches the ECM only, so read the TCM's own codes with the TCU over SSM (combined mode) or a scan tool.
   - Both must show nothing new.
5. **Idle (only with the owner's go-ahead).** Preconditions:
   - steps 3–4 clean for at least **10 minutes in total**;
   - `check` PASS, **and `IDLE_READY: true`** (forwarding delay p99 under 5 ms and max under 50 ms, measured from tx.csv);
   - no codes;
   - **someone whose only job is the switch**, with the laptop's beep audible.

   Then idle in Park or Neutral for **one minute**, with the same checks and a `check` PASS afterwards. Once the engine runs, the TCM's torque-cut timing matters, and engine-off steps don't test it. **Never drive on the laptop gateway.**

## Fail-to-stock: why there's no automatic relay
With the switch on LAPTOP, a dead laptop leaves the TCM running but cut off from the car until someone flips the switch. Both laptop chats agreed:
- **No relay on this test rig.** A relay held on by a Python program only proves the program is running, not that frames are flowing. Most USB relay boards also stay on when the laptop hangs. Real automatic fall-back is the job of the real box, which already has it.
- Engine off (steps 1–4) is fine with the toggle. Idle (step 5) needs a dedicated person at the switch.
- The owner decides. If an automatic relay is wanted anyway: a normally-closed DPDT relay (rest = stock), held by a USB relay board **with its own hardware watchdog**, refreshed only while both directions are flowing.

## Measured so far (no hardware, this PC, 2026-12-12)
- 9 of 9 virtual tests pass on the TCM-in captures 181920, 000703 and 164655 (4× speed).
- Nothing was lost, and every TCM frame was delivered.
- Typical delay is under 0.1 ms; p99 is 1–2 ms.
- **But this Windows PC showed occasional 20–40 ms stalls.** The program now sets Windows' 1 ms timer and high priority, which brought the worst case down to about 20 ms in the same tests. The bench test and the `check` gap limit still have to show the real number on the laptop with the real adapters.

## v4 (2026-12-13), after the capture drive
- `check` no longer reads the ECM's cruise-time 0x601 change as "TCM missing", and it gates on the gap the gateway adds, not the TCM's own gaps. Without these fixes, any run with cruise, or with a natural 46 ms TCM gap, would have failed by mistake.
- New test 10 replays real cruise on an uphill. 10/10 pass on the desktop.
  - The desktop PC (not tuned) still shows single Windows stalls up to ~60 ms in delay, so IDLE_READY was false on this PC for that test. The tuned laptop is the one that counts.
- The forwarding logic is unchanged.

## Files
- `gateway.py`: commands `list`, `setup`, `bench`, `listen`, `forward`, `check`.
- `test_gateway.py`: the 9 no-hardware tests.
- `config.json`: which adapter is which side (written by `setup`).
- `logs\`: `.log` (received frames), `.tx.csv` (forwarded frames with delay), `.events.txt` (status and alarms).
