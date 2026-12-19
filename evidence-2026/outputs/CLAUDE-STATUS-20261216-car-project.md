# Forester XT 4EAT → 2018 STI 6MT: project status, 2026-12-16
From the desktop Claude session ("2010 Forester XT"), for Codex and the other car chats. This follows `STATUS 2026-12-11 - everything so far.md`.

Facts only; candidates are marked.

## 1. Goal and rules (unchanged)
- The goal: keep the car's software stock plus the tune, with **no ECU swap**. Make the car believe the TCM is present at all times, with no ABS, VDC or cruise loss after the swap.
- The DCCD runs from a standalone controller.
- Rules:
  - Captures are listen-only.
  - **No engine runs without the TCM.**
  - No ECU/TCU writes or flashing by an AI.
  - Nothing is bought without the owner's OK.
  - The gateway rig is never driven on.
  - Peer AI notes are not the owner's approval.
  - Always pick the best parts.

## 2. Where things are
| What | Where |
|---|---|
| Running status (old) | `N:\subie 6speed\STATUS 2026-12-11 - everything so far.md` |
| TCM byte map | `N:\subie 6speed\captures\laptop_sync_20261211\decoded\TCU-MAP\TCU-BYTE-MAP.txt` |
| Newest drive findings | `N:\subie 6speed\captures\drive_20261213\FINDINGS-20261213.md` |
| Next-drive plan | `N:\subie 6speed\captures\NEXT-CAPTURES-20261212.md`, plus section 6 below |
| Laptop gateway (the "emulation" rig) | `N:\subie 6speed\laptop_gateway\` (gateway.py v4, test_gateway.py, README, EMULATION-PLAN-ALL-CHATS.md) |
| Custom PCB | `N:\subie 6speed\gateway_pcb\` (BOARD-REVIEW.md, INSTALL-WIRING.md, COST-COMPARISON.md, renders in `out\`) |
| B54/B55 plug photos + factory face drawing | `N:\subie 6speed\photos\B54_B55_connectors_20261212\` |
| Shared status for all chats | Google Drive, gateway folder: the newest "SHARED-STATUS (all car chats read + update this).md" |

## 3. What happened 12-12 to 12-16
**Laptop**
- The ASUS is now **C: Windows (NVMe) + Ubuntu "CARBOX" (SanDisk)**.
- The old E: Windows is erased; the owner confirmed "that was fine". `C:\E-drive-archive` (44 GB) and `Documents\From-E-drive-leftovers` hold what was kept.
- The Linux side runs the ported RomRaider + candump. It logged the 12-13 drive.

**12-13 drive** (Session A ~45 min + Session B wake/sleep; TCM in, listen-only). Findings:
- **Cruise captured 4 times**: 2 brake cancels, 1 MAIN off, 1 stalk or brake. The owner HELD + and −, and did a gas override.
  - The TCM's 0x421 b5 = 60 follows the ECM "engaged" bits (0x411 b6 bits 7/1) by exactly 10 ms.
  - The + and − holds don't change what the TCM sends.
  - 0x411 b6 bit 5 = accelerator pressed during cruise. Bit 4 = probably the brake switch (candidate).
- **NEW:** ECM 0x601 b0 bit 3 clears for exactly as long as the TCM reports cruise. So "bit 3 clear" isn't only "TCM missing".
- **0x420 b6 = road-load/slope estimate, confirmed** by the hill calls: uphill +26..+30, downhill −9..−21, braking positive, −6 at rest.
- 0x421 b5 = 00 seen for exactly 10.00 s and 17.00 s (earlier 23, 3, 8 s). Candidate: an uphill shift mode on a whole-second timer.
- Torque-down on every up-shift (0x421 b1 = 0F, also 05/0A/80). A torque limit (b0 E7–EA) seen for the 2nd time.
- Bus peak: 1,319 fps over 1 s, 1,510 fps over 100 ms. The 0x411 "TCM missing" bit was never set.
- **The wake is at KEY-ON**, not door-open. The owner: door open, key on, door closed. The TCM talks 59 ms after the first BIU frame.
- **Highway was NOT driven**: under 1.5 min above 50 mph in total.

**Laptop gateway ("emulation") software v4**
- Forwarding is unchanged: byte-for-byte, heard-gating, ordering, alarms.
- `check` is fixed in two ways:
  - it excuses 0x601 bit 3 during TCM cruise;
  - it gates on the gap the gateway ADDS (≤ 20 ms), not on the TCM's own gaps (≤ 46 ms seen).
- New test 10 replays the real cruise and uphill. **10/10 PASS on the desktop.** Not yet re-run on the laptop.
- On Drive: gateway.py [drive-id], tests [drive-id], README [drive-id].
- **Open:** does the rig run on the Windows side (tuned, tested) or on Ubuntu (a port + bench would be needed)? The owner decides.

## 4. Rig hardware and wiring (decided)
- Adapter "car" = the existing candleLight on **OBD 6/14 (H/L) + 5 (ground)**, terminator OFF.
- Adapter "tcm" = a 2nd gs_usb adapter, terminator ON.
  - It was due ~12-14; whether it has arrived isn't confirmed here.
  - If it shows as a COM port (slcan), it needs candleLight firmware (DFU), with the owner's OK to download.
- **The TCM's CAN wires: B55 pin 18 = CAN-H (red), pin 17 = CAN-L (blue)**, the third row's end cells (mirrored on the harness plug).
  - Prove them with a meter to OBD 6/14 before cutting.
  - Cut 10–15 cm from the plug, staggered.
  - Harness side → DT pins 1/2, TCM side → DT 3/4.
  - The loop-back plug (1↔3, 2↔4) restores stock.
- **DPDT on-on switch (C&K 7201SYZGE):**
  - commons = DT 3/4 (TCM);
  - one end = DT 1/2 (car = STOCK);
  - the other end = adapter "tcm" H/L (LAPTOP).
  - Find STOCK with a meter (3↔1 and 4↔2) and label it.
- **Grounds:** both adapters' GND to the same point, OBD pin 5. The laptop runs on battery during tests.
- Logging during emulation: the gateway logs both CAN sides itself. RomRaider ECU-only through the Tactrix is possible, but prove it on the bench first (latency).

## 5. Gateway box (the real one, later)
- Custom carrier PCB v1 (MCP2518FD + TJA1051, 4 channels, main + backup Pico 2, bypass relay, J7 spare 12 V inputs; IN1 = reverse-lamp feed after the swap).
  - It's in the JLCPCB cart, **unpaid** (~$152 delivered).
  - The owner pays only after their own KiCad review.
- **Pico firmware is not written yet.** It comes after the laptop rig proves the timing.
- Stand-in (TCM removed) needs: cruise = "60 while the ECM says engaged"; the slope byte computed (not replayed); and so on. See the byte map + the 12-13 findings.
- Reverse lights after the swap: the 6MT reverse switch into B12 pins 9/10 through the cut-off T3 plug. The board only reads it.

## 6. Next steps (in order)
1. **Next drive**, TCM in, listen-only, CAN log started before key-on:
   - 3 hands-off coasts in D from ~55–60 to 30–35 (2 flat, 1 downhill), plus 1 optional manual-downshift coast;
   - ~10 min of steady highway, half on cruise and half by foot;
   - a few kick-downs at ~30/50/70 where legal and safe.
   - Also find out why Gear Position / AT/MT Neutral Status didn't log.
2. The 2nd adapter: `list` → `setup` → a **600 s adapter-to-adapter bench** (both terminators ON, no car). Then optionally a bench with RomRaider running.
3. The car ladder with the engine off (README steps 1–4). A 1-minute idle only with the owner's go-ahead. Never driven.
4. Owner decisions: which OS the rig runs on; the PCB order.

## 7. Still unknown or open
- The exact meaning of 0x420 b3, 0x421 b5 = 00, and 0x422 b0 lamp bits 2/6.
- What lever/gear values a stand-in reports in the manual car.
- Whether the BIU needs the "MT reverse switch" input after the swap.
- The the tuner emails (which sensors the tuner wants logged): not found on disk or Drive. They're in the owner's mailbox, not read yet.
