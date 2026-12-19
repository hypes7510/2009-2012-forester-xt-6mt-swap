# Patch the ECU to stop looking for the TCM, instead of a TCM stand-in? (2026-12-17)

The owner asked: can the ECU be changed so it doesn't look for the TCU, so the car runs with the TCM unplugged and needs no emulation circuit?
Sources: `research_notes/Forester XT 6MT swap TCU research/ecu_rom_and_module_configuration.md` (2026-12-07, FSM-based), our own TCM-unplugged captures (TCU-BYTE-MAP.txt, 2026-12-10/11), and a fresh search today.

## Short answer
An ECU change alone is **not enough**. Three modules notice the missing TCM, and only one of them (the ECM) can be reflashed with our tools.

| Module | What it does without the TCM | Fixable how |
|---|---|---|
| **ECM** | U0101 + check-engine light ~1 s after start; sets its "TCM missing" bits (0x411 b7 bit0, 0x601 b0 bit3). | **Yes.** Port the tune to an **MT ROM**: 2010 USDM WRX MT `AZ1G701V`/`AZ1G710V`, same AZ1 SH7058 family (the community `AZ1G601R` definition was built from `AZ1G701V`). That is the tuner's job, a re-tune on a new base. U-code switches are not defined for these ROMs, so "just untick U0101" on the current ROM isn't available off the shelf. |
| **VDC/ABS unit** | Listens for the TCM **itself**: C0044 "No CAN signal from TCM" → **"ABS does not operate. VDC does not operate."** The unit is AT-spec (stamped Z1); MT units are Z2. | **Not by flashing.** Community reports: the fix was swapping to a **manual ABS/VDC unit** (Z2), plus a VDC "applied model" write with Subaru Select Monitor/SSM. The VDC also wants MT inputs (clutch, reverse, longitudinal-G). |
| **BIU (body unit)** | U1222 "no TCM data"; forwards the gear letter/AT lamps to the cluster. | Set "MT/AT Setting" = MT (and "6MT") with Select Monitor/SSM. Documented effect: shift-lock/key-lock only. |
| **Cluster** | Gear letter blank; AT tell-tales have no data. | Cosmetic. |

Also seen in our own test (engine running, TCM unplugged): check engine + ABS + VDC lights, flashing cruise, U0101, and a strange noise from the 4EAT (no more engine runs without the TCM).

## The three ways to run with no TCM
1. **Stand-in / gateway (current plan):** the box sends 0x420/421/422. Nothing in the car is reprogrammed; it keeps the AT ECM tune and AT VDC unit. Risk: the stand-in must be right (gear, counters, from key-on).
2. **"Make it a real manual" (option C):**
   - the ECM re-tuned on a WRX MT base;
   - **plus** an MT (Z2) ABS/VDC unit, with the applied model written by SSM;
   - **plus** the BIU set to MT;
   - **plus** MT wiring: clutch switch to B136-25, neutral to B136-31, B136-15 MT-ID ground, reverse to BIU B18 and the VDC.
   No emulation box, but parts, a dealer-grade scan tool, and a full re-tune. Nobody was found documenting the whole thing start to finish on an SH Forester XT.
3. **ECM MT ROM only, keep the AT VDC:** likely leaves ABS/VDC dead (C0044). Not recommended.

## What would need confirming before choosing 2
- the tuner: will he port the REV4 calibration to `AZ1G701V`/`AZ1G710V`, and has he done it on an SH?
- Source a 2008-2014 WRX/STI **MT** ABS/VDC unit (Z2) that fits the SH lines and connector; check the part numbers.
- A tool that can write the VDC applied model and BIU settings (Subaru SSM4/SSM-III at a dealer or indie; FastECU's BIU page is untested).
- Do a test write and compare in EcuFlash before any real flash, and back up the current ROM. Only the owner flashes.
