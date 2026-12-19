# Plan: read-only dump of the stock 4EAT TCU (FastECU)

Status: **planned, not started.** The owner decided on 2026-12-17: "Plan a careful read. However, let's do this on a later session." Do it after the gateway testing and after the tuner's REV4 logs.

## Why
A dump of the stock TCU program (ROM) would show exactly how the TCU builds its CAN frames (0x420/0x421/0x422 etc.). That makes the gateway's TCU emulation match the real unit, not only the logs. **We are NOT changing shift points and NOT writing anything.** No editable shift tables exist for this TCU, and a write could brick it.

## What we know (research 2026-12-17)
- TCU ID from RomRaider is **98FE603000**. ECU ID is 6C12506007.
- FastECU (open source; Miika Syvänen, github.com/miikasyvanen/FastECU; fork RcusStackwalker/FastECU) lists **TCU → "Forester XT 4EAT" (2009)**, protocol `sub_tcu_denso_sh7055_can`. It reads over CAN (iso15765, IDs 7E1/7E9, 500k) and logs over K-line SSM.
- The read uploads a small RAM kernel (`ssmk_tcu_can_tp_sh7055.bin`) after seed/key. **A read does not erase flash.** The worst case is a hung TCU mid-read.
- **Not proven:**
  - Nobody has publicly reported reading a 2009–2013 Forester 4EAT TCU.
  - That code was added around 2026-10-20 with no note of a car test.
  - Nothing ties ID 98FE603000 to the SH7055 chip.
  - The researcher flagged a possible `&&`/`||` bug in the session check, so a rejected session may not be caught. This is unverified: re-check the source before running.
- On Windows, FastECU can switch the Tactrix to the WinUSB driver, which can break EcuFlash/RomRaider. **Use the Linux laptop.**

## Preconditions (all must be true)
1. The gateway testing and the tuner's logs are finished, so the car isn't needed soon after.
2. A calm day with plenty of time, at home, never before a drive you need.
3. A battery charger is connected; FastECU refuses to read below 12.0 V.
4. The car is stock: gateway/CAN rig unplugged, Tactrix on the OBD port only. Key on, engine off.
5. Check the latest FastECU release/commits first: has the TCU path changed, has anyone reported this TCU, and is the session-check bug fixed?
6. Save the existing logs/captures first, so we have a baseline in case the TCU behaves differently afterwards.

## Steps
1. On the Linux laptop, build or run the current FastECU and pick **Model: TCU → Forester XT 4EAT (2009)**.
2. **Read only.** Never press Write or Test write. Test write does a real erase and flash on some paths.
3. Save the dump with the date and TCU ID in its name. Copy it to Drive (gateway folder) and to `A:\<user>\Desktop\subie\AI`.
4. Afterwards, key off for 30 s, start the car, and confirm normal traffic and no new codes, using a short listen-only capture.
5. If the read stalls: **don't cycle the key.** Note the screen and log, keep the charger on, and get the FastECU docs/forum before doing anything else.

## After a good read
- Checksum it, then disassemble/look up how the TCU builds its CAN messages, and compare with our decoded 0x42x frames.
- Optionally, send FastECU a short test report (TCU ID, car, result), which helps the project. Ask the owner first.
