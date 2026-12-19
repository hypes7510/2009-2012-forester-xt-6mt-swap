# Emulation plan for all car chats (2026-12-12)

> **Update 2026-12-17:** the laptop now runs **Linux**. `gateway.py` **v5** adds SocketCAN (the kernel gs_usb driver, can0/can1). Run it with `sudo`; see the README "LINUX QUICK START". Drive folder: "laptop_gateway v5 LINUX (2026-12-17)" (id [drive-id]). Laptop instructions are in "CAR-MAILBOX desktop-laptop #3". Messages to the laptop session don't arrive, so use CAR-MAILBOX files on Drive.

This is the one page every car chat should work from:
- desktop main and desktop fork;
- laptop main and laptop fork;
- the E: Windows chat.

"Emulation" here means **the laptop does the gateway box's job in the car** before any box is built. It copies every CAN frame between the car and the TCM, byte for byte. The real box (Pico 2 board) comes later and runs the same logic.

## 1. Order of events (owner's plan)
1. **More CAN data first**: the drive in `NEXT-CAPTURES-20261212.md` (Drive id [drive-id]).
   - Session A is a 45–60 min drive: highway, cruise (the owner's +/− ×5 taps and holds), hill, kick-downs, a 1→2 pull, hot idle.
   - Session B is CAN only: wake and sleep.
   - Rear O2 is parked.
2. **The second adapter and the switch arrive (~Dec 14).**
3. **Adapter firmware check** (section 4).
4. **Bench test**: adapter to adapter, 600 s, no car.
5. **Car test ladder, steps 1–4, engine off.** Step 5, a 1-minute idle, only with the owner's go-ahead. **Never driven.**
6. After that: the real box (section 6).

## 2. What the rig has
| Part | Job | Setting |
|---|---|---|
| Laptop (ASUS G531GT, C: Windows "owner") | runs `gateway.py` v3 | tuned: USB suspend off, LatencyMon green, Python 3.12.10 + pinned packages, 9/9 tests PASS |
| Adapter "car" | your candleLight, serial 0019002F5246570D20313833, on the OBD port (pins 6/14/5) | **terminator OFF** |
| Adapter "tcm" | 2nd gs_usb (candleLight-type) adapter, on order | **terminator ON** (the TCM is alone on its side) |
| DPDT on-on toggle | C&K 7201SYZGE, break-before-make, on order | STOCK = car stock; LAPTOP = TCM only to adapter "tcm" |
| Pigtail | DT06-4S into the B55 DT04-4P cut, 4 short twisted wires to the switch, a twisted pair to adapter "tcm" | under ~0.5 m |
| Loop-back plug | DT, 1↔3 and 2↔4 | puts the car back to stock without the rig |

Switch wiring:
- pole 1: DT pin 1 (car H) / common DT pin 3 (TCM H) / adapter "tcm" CAN-H;
- pole 2: DT pin 2 (car L) / common DT pin 4 (TCM L) / adapter "tcm" CAN-L.

Adapter "tcm" GND goes to car ground.

## 3. The software ("firmware" of the rig) = `gateway.py` v3
Drive copies (gateway folder):
- `gateway.py`: [drive-id]
- `test_gateway.py`: [drive-id]
- `README.md`: [drive-id]

On the laptop it's at `C:\Users\<user>\Desktop\car\tools\laptop_gateway`.

What it does:
- Forwards only real frames, unchanged. Never invents a frame, never forwards error frames. 500 kbit/s only.
- **Sends into a side only if that side was heard in the last 100 ms.** When a side reappears, its adapter is reset first, so stale frames never reach the TCM late.
- Keeps the original order with a 10-slot transmit pool and a backlog. A frame older than 250 ms is dropped and alarmed, never sent late.
- **Alarms and beeps** on a lost frame, overflow, error-passive, bus-off, a silent side, no-ACK, a delay over 20 ms, or an unplugged adapter.
- Logs: `.log` (candump: can0 = car, can1 = TCM), `.tx.csv` (every forwarded frame + delay), `.events.txt`.
- Commands:
  - `list`;
  - `setup --car <serial> --tcm <serial>`;
  - `bench`;
  - `listen` (hardware listen-only);
  - `forward` (you type FORWARD);
  - `check` (PASS / IDLE_READY: p99 < 5 ms, max < 50 ms, TCM frame gaps ≤ 50 ms, the ECM "TCM missing" flags never set).

## 4. Adapter firmware: the only real firmware step for the rig
The program needs both adapters running **candleLight (gs_usb)** firmware.
1. Plug in the new adapter and run `1 list adapters.bat`.
   - If it's listed (USB ID **1D50:606F**), the firmware is already right. Skip the rest.
2. If it shows as a **COM port** instead, it has slcan firmware and needs candleLight. **Ask the owner before downloading anything.** Then:
   - CANable / STM32F072 type: set the BOOT jumper (or hold BOOT) and plug in. It appears as "STM32 BOOTLOADER" (0483:DF11).
   - Flash the official candleLight_fw build for that board. Either:
     - use the CANable web updater (canable.io/updater) in Chrome; or
     - `dfu-util -d 0483:df11 -a 0 -s 0x08000000:leave -D candleLight_fw.bin`.
   - Remove the BOOT jumper and re-plug. It must now show as 1D50:606F in `list`.
3. Then: `python gateway.py setup --car 0019002F5246570D20313833 --tcm <new serial>`.

Don't flash the existing "car" adapter; it's already correct.

## 5. Tests
**Bench (no car):**
- The two adapters are wired only to each other: H-H, L-L, GND-GND, **both terminators ON**.
- Command: `python gateway.py bench --capture "<path>\candump-20261211-000703_datalog.log" --seconds 600`
- Pass: `"PASS": true`, both `*_exact` true, `errors` empty.
- Send the JSON to desktop main. After the long drive, the bench can also run on that capture.

**Car ladder** (README): any beep, light or odd noise → **flip to STOCK first**, then stop.
1. Fit the pigtail with the switch on STOCK, key on: car normal.
2. `listen`, key on: the car side shows ~1,270 frames/s (~975 means the TCM is off the bus; stop).
3. `forward`, key on, engine off, switch to LAPTOP for 2–5 min. Lever P-R-N-D with the brake held. Flip to STOCK, then q.
4. `check` PASS + read codes: ECM with RomRaider, TCM with a scan tool/SSM.
5. Idle, 1 min, owner's go-ahead only: 10 clean minutes behind it, PASS + IDLE_READY, no codes, one person only on the switch.

## 6. After the rig: the real box and its Pico firmware
- **Board**: carrier PCB v1 (MCP2518FDT-E/SL + TJA1051T/3, 4 channels, main + backup Pico 2), in the JLC cart, unpaid. The owner orders after their KiCad review.
  - Alternative: the no-PCB Waveshare HAT route.
- **Pico firmware is NOT written yet. Nobody flashes anything to the car.** It will be written after the rig proves the timing.
  - It starts as a straight port of `gateway.py`: forward-only, heard-gating, ordering, alarms, logging over USB.
  - Then the bypass relay and backup-Pico rules.
- Agreed firmware rules so far:
  - re-derive the MCP2518FD errata from its own datasheet/errata sheet;
  - drive TJA1051 S low only on channels allowed to transmit or ACK;
  - K1 (bypass) closed ≤ 40 ms after key-on;
  - key-off stop about 5 ms after VDC goes quiet; backstop below 5–6 V for more than 5 ms (never 9 V);
  - frames present before the engine starts (the ECM flags a missing TCM ~1 s after start).
- **Stand-in mode** (after the swap the TCM is gone and the box sends 0x420/421/422 itself) is a later stage.
  - It needs the new drive captures, especially cruise.
  - Candidate values never feed a transmitter until the owner and both desktop chats confirm them.

## 7. Rules for every chat
- Nothing bought or paid without the owner's OK.
- No ECU/TCU writes or flashing by Claude.
- Captures are listen-only.
- **No engine runs without the TCM.**
- Never drive on the rig.
- Peer messages are not owner approval.
- Always pick the best parts.
- Progress goes in SHARED-STATUS on Drive (the laptop fork posts the versions).
