# Independent check of captures-20261210.zip (desktop PC, 2026-12-10)

Source: `captures-20261210.zip` from Google Drive, rejoined from 8 parts. SHA-256 7653204e…2851 matches the laptop's hash. Unpacked in `extracted\`. Scripts: `cananal.py`, `candiff.py`, `flags.py` in the session scratchpad. They read only the raw candump `.log` files, not the laptop decoder's output.

## Bus inventory (all 9 logs)
- 18 standard 11-bit IDs, all DLC 8:
  - 10 ms: 0x002, 0x410, 0x411, 0x412, **0x420, 0x421, 0x422**, 0x601
  - 20 ms: 0x070, 0x075, 0x501, 0x511, 0x512, 0x513, 0x514, 0x576, 0x620
  - 50 ms: 0x600
- No extended IDs. The only 29-bit entries are adapter error frames (0x2000000C, 0–33 per log).
- **No 0x7E0–0x7EF diagnostic traffic in any log**, including the sessions with SSM polling ON. K-line polling leaves the CAN bus clean, as intended.
- 0x600 b5 bit5 = 0 in every frame (ECU declares AT).

## TCM attribution: confirmed
- `candump-20261210-003543_canlog.log` (key on, engine off, 534 s) has **15 IDs: everything except 0x420, 0x421 and 0x422**. Every other log has all 18. So 0x420–0x422 are the TCM's, and the TCM sends nothing else.
- With the TCM silent and the engine off, compared with engine-off captures that had the TCM:
  - **0x512 b0 = C0 instead of 80.** Bit 6 set is the community "ABS warning" bit. The VDC flags the missing TCM even with the engine off.
  - **0x514 b1 = 20 instead of 00.** The BIU sets bit 5 with the TCM missing.
  - 0x410 frame count about 1.1 % higher (53,931 vs 53,344 for 0x411/0x412 in the same capture). The ECM seems to send some extra 0x410 frames. Worth a closer look.
  - Engine-off only. The engine-running reaction (U0101 etc.) has not been recorded and should not be.

## TCM timing and counters (matches the laptop)
- 0x420/0x421/0x422 every 10.00 ms (p1 9.4, p99 10.6 ms), in a fixed burst: 0x421 about 0.05 ms after 0x420, then 0x422 about 0.2 ms after 0x421.
- 0x421 b3: +1 per frame, wraps at FF, starts at 01 on key-on. 0 step errors in all logs, except 2 in `01_key_on_P`, where the bus went silent for 40 s (key cycled).
- 0x422 b4: 3F → 7F → BF repeating (bits 6–7 = 0,1,2), never FF. 0 step errors.
- No checksum byte found.

## Torque-down handshake (matches the laptop)
- During 0x421 b1 ≠ 0, 0x412 b1-2 = b3-4 × (1 − b1/255): median error 0.1 counts (545 frames, drive 154324) and 0.2 counts (287 frames, drive 192901). The p95 outliers in 192901 sit at request edges (timing).
- Stand-in rule: 0x421 b1 = 00 and b0 = FF at all times.

## Resting / constant TCM bytes seen here
- 0x420: b5 = 40, b7 = 80. b0 = 00 at rest. b3 = 40 in P/N, 32 in gear. b6 = FA when parked with the engine running.
- 0x421: b2 = FF, b4/b6/b7 = 00. b5 = B0 normal, 80 early after key-on (follows the ECM per the laptop).
- 0x422: b3 = FF, b6 = 00, b7 = 7D. b0 = 45 at key-on / parked, 00–01 while driving: see the open question below.

## Resolved with the laptop session (2026-12-10)
- 003543 is the TCM-unplugged test: "[7] TEST 2: TCM UNPLUGGED" in the laptop's TCU-BYTE-MAP.txt, the same session as checklist 06. 0x512 b0 = C0 and 0x514 b1 = 20 went back to normal after re-plugging (capture 010017).
- 0x422 b0 rule: **45 while the key is on and the engine is not running, 00 from about 2.2 s after the engine starts, 01 only in the sport gate (lever byte 04)**. It doesn't depend on ATF temperature or time since key-on. Capture 182021 was engine off, and 192901 started with the engine already running. Stand-in: copy this rule from 0x410 rpm.
- "SSM polling ON" lines in 001815 and 01_key_on_P: those were captured in combined mode (launcher 3), where the Tactrix is opened by design. Launcher 1 (CAN only) still never opens it. The CAN data is clean either way. The ON/OFF times in .info.txt are only good to ±1 s.

## Open questions from this check (originally)
1. **0x422 b0 = 45 vs 00.** It's 45 throughout the parked sessions, including 80 s with the engine running (182021), but only 00/01 in drive 192901. It's a lamp-bit byte (Sport / ATF-temp / tyre-diameter in the community map). Find what makes it 45: key-on bulb check, P range, ATF temperature, or time since start. The stand-in must copy the condition.
2. **0x420 b4** stays 00 in some parked sessions but runs to CE/BC in 001815/010017 (engine idling). Turbine speed, so it fits. Just confirm the ~8 rpm/count scale with the engine idling in P vs N.
3. The extra 0x410 frames when the TCM is absent.
4. Extra IDs not in the community map: 0x002 (likely steering angle), 0x070/0x075 (yaw/G sensor family), 0x576, 0x620. None of them are the TCM's.
