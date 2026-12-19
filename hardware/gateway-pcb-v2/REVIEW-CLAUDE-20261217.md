# Claude's full review of v2f-P (2026-12-17)

The owner asked for "an actual review", beyond the rule checks. This review read `gen/design.py` line by line and checked the circuit by hand. It then measured the routed board itself with a script: track widths, CAN pairs, crystals, decoupling and holes.

## Checked and correct (no change)

| Area | What was checked | Result |
|---|---|---|
| Relay fail-safe | KiCad IM00 symbol drawing: the arm rests on pins 2 and 7. Those carry CAR_H/CAR_L, with COM 3/6 = TCM. | **Relay off = TCM straight onto the car bus (bypass).** Correct. |
| Part pinouts | AO3400A (1 G, 2 S, 3 D), BAT54S (1 A, 2 K, 3 common), 74LVC1G17 DBV, TPS3824 DBV (1 /RESET, 3 RESET, 4 WDI), TJA1051T/3 (pin 5 VIO, 8 S), MCP2518FD SOIC-14, ABM8G pads, Pico GPIO / SPI / UART / ADC pins, Pololu (EN VIN GND GND VOUT + PG) | All match the datasheets |
| Pulse drive | At 3 kHz: QG ≈ 2.5 V, against the LVC1G17 VT+ of 2.0 V max. When the pulses stop, TX goes silent after about 20 ms, then the relay drops about 11 ms later. | Correct order: silent first, then bypass |
| TX pass switches | Body diode blocks a frozen-low GPIO; S is pulled high = silent. TXEN ≈ 3.27 V, so the FET is fully on. | Correct |
| Watchdog isolation | Q9/Q10: WDI is low at 0.58 V and high via 2.2 k; WDI is held static during reset. | Correct |
| Pico removed or unpowered | VIO = 0, so the TJA1051 is off; the TJA1051 is passive on the bus when unpowered; QR = 0, so the relay is off. | Fail-safe |
| Inputs | Sense 100k/15k: 12 V → 1.57 V; a 38.9 V clamp puts only 0.35 mA into 3V3. Inputs 22k/6.8k are E9-safe. | Correct |
| Power tracks | 0.4 mm on every supply and coil net, enough for the 1 A fuse. Ground pours on both layers (12,000 and 13,000 mm²). | OK |
| Decoupling | Each MCP VDD, TJA VCC and TJA VIO has a 100 nF within 2.7–3.6 mm | OK |
| Crystal lines | OSC1/OSC2 hand-routed on F.Cu: 6–13 mm long, 0 vias | OK |

## Found and FIXED in this review

1. **CAN and supply traces ran under the crystals.**
   - On B.Cu, the router ran CAN lines under the 40 MHz crystals and their load caps: CAR_H under Y1, B_H under Y2, TCM_H/L under Y3, D_H under Y4. 5V_M ran under Y2 and Y4, and INT/STBY lines under Y1 and Y3.
   - A CAN wire from the car carries every transient on the car's bus, and here it sat right under the oscillator.
   - On F.Cu, CAR_L also ran parallel to Y1's OSC1 line for about 7 mm, 0.76 mm away.
   - Fix: keep-outs on both layers over each crystal, its load caps and the OSC run, so the area stays GND pour. The load-cap links are now hand-routed and locked, like the crystal lines.
   - New layout checks fail the build if this comes back:
     - `foreign tracks under crystal` (B.Cu): it failed 4 of 4 on the old board.
     - `F.Cu gap to crystal copper`: CAN, power, SPI-clock and pulse nets must stay >= 1.0 mm away.
   - Result: B.Cu is clear under all 4 crystals. The nearest aggressor on F.Cu is now 2.25-3.65 mm away (CAR_L was 0.76 mm).
2. **The Picos were held only by socket friction.**
   - The KiCad Pico footprint has no mounting holes. Under a dash, vibration can walk a socketed module out.
   - Fix: 8 holes, H5–H12 (2.2 mm, for M2), sit under each Pico's own four mounting holes (11.4 × 47 mm pattern). Fit M2 standoffs whose height matches the socket stack: measure it, about 11 mm.
   - TP05 moved 1.6 mm to clear a standoff.
   - DRC: a project rule allows the holes under the Pico outline. The Pico footprint's antenna keep-out (a Pico W feature; the Pico 2 has no radio) may now hold those NPTH holes, but it still keeps copper out.

## Firmware rules added by this review

- **SPI:**
  - Pads at 4 mA with slow slew, and SCK ≤ 10 MHz.
  - Reason: the SPI traces run up to 147 mm with 4–5 vias, and SPI0 is shared by two chips.
  - 10 MHz is still about 15× what 2 × 1,500 frames/s needs.
- **Use the MCP2518FD's CRC SPI commands** (WRITE_CRC / READ_CRC) and its RAM ECC. Read the configuration back before the first GP2 pulse, since the GP2 pulses are what enable TX.
  - Reason: a bad socket contact must never turn into a corrupted frame on the car bus.
- (Existing) Set MCP pins 8/9 through IOCON at init, and toggle GP2/GP9 from the foreground loop only.

## Known, deliberately not changed (owner already deferred to v3)

- **Suppressed load dump (35 V for up to 400 ms):**
  - SMCJ24A starts conducting at 26.7 V and can't absorb that energy. It would fail short and blow the 1 A fuse.
  - The relay then drops, so the TCM goes straight onto the car (bypass), and the car keeps working.
  - The proper fix is the LM74930-Q1 front end already listed for v3. Load dump needs the battery to disconnect while the alternator is charging, which is rare.
- **Crystal load caps:**
  - 18 pF + 18 pF gives about 12–14 pF of load against the crystal's 18 pF CL. That runs about 50–100 ppm fast.
  - CAN tolerates about 0.5 %, roughly 50× that, and the smaller caps give more start-up margin. No change.
- **CAN H/L length mismatch:** about 20 mm on the CAR and D pairs. That's about 0.1 ns, against a 2 µs bit at 500 kbit/s. Electrically irrelevant.
- **Back-feed with F2 out:** about 1 mA from R1/R5 into the unpowered backup 3V3 rail. This was already accepted in review 1; it is limited by 2.2 k/4.7 k.

## Result
ERC 0, 220 spec checks, DRC 0 errors / 0 unconnected / 0 parity, layout 86/86. The ESD flow-through is unchanged (3 pads, 2 tracks, 0 vias per line).

---
## Codex's independent full review (same day) and what was done

Codex read design.py and measured the routed board in KiCad 10 itself. It confirmed every pinout, including the IM03TS (NC 2/7, so relay off = bypass). It also confirmed the H5-H12 holes sit exactly on the 11.4 x 47 mm Pico pattern, the K1 0.85 mm drills and the ESD paths. Its verdict: **YES, order as an isolated bench prototype. No vehicle install until the fail-safe and transient items are resolved.**

| # | Codex finding | Claude's assessment | Action |
|---|---|---|---|
| 1 | BLOCKER: the relay runs from 5V_M but the supervisor watches 3V3_M, so the relay could drop while the Pico is still alive | **Disagree it's a blocker.** The TJA1051 turns its transmitter off when VCC (5V_M) falls below its 3.5–4.5 V undervoltage threshold. The relay only releases far lower (IM drop-out ≥ 0.5 V, typically 1–2 V). On a 5 V collapse, A/B/D are silent long before the TCM can rejoin the car. With USB only, 5V_M stays at 0 (SS14 blocks back-feed), so A/B/D can't transmit at all. | Bench-verify on the crank profile |
| 2 | BLOCKER: opening J3 cuts the coil at once (no release delay), and its two poles may not break together | **Agree on the mechanism.** J3 is a service jumper, not a running control. | INSTALL-WIRING: **open or close J3 only with the key off** |
| 3 | WDI rising edge: 2.2k with the AO3400A's 75 pF Coss gives about 165 ns RC, outside TPS3824's 100 ns/V | **Agree.** I had only checked the DC levels. | **Q9/Q10 changed to Nexperia BSS138BK (AEC-Q101, C282529).** Coss about 6 pF gives about 35 ns RC. Same footprint, no re-route. |
| 4 | A frozen Pico leaves queued frames that can go out for 14–32 ms | Agree | Firmware rules: limited TXAT, abort and flush pending TX |
| 5 | J7 inputs also back-feed the unpowered backup via D12/D14 (about 0.5 mA each) | Agree, same class as R1/R5. Channel C still can't transmit with 5V_B = 0. | Bench measurement added |
| 6 | Load-dump, reverse-battery and crank survival not proven | Agree, for the vehicle (already v3 scope: LM74930-Q1) | Bench tests before car |
| 8 | TJA VCC decoupling copper paths are 5.9–7.5 mm (placement is 3.6 mm) | Note: about 7 nH, irrelevant at CAN edge rates. Fine for a prototype. | None |
| 9 | CAR pair 92/103 mm through the relay, 5 vs 2 vias | Agree it's EMC-only, with skew negligible | None |

**Board after all fixes:** SHA-256 in PARTS-REVIEW. ERC 0, 220 spec checks, DRC 0 errors / 0 unconnected / 0 parity, layout 86/86.
---
## Owner additions: reverse-polarity light and protection (2026-12-17)

| Part | What it does |
|---|---|
| Q11, Vishay SQD40P10-40L (AEC-Q101, **-100 V**, 48 mOhm, DPAK, C141570) | P-FET in +12 V ahead of F1/F2: drain = J1 side (VIN12), source = fuses (VIN12P). Correct hookup: on, about 10 mV drop. Reversed: off, so the fuses don't blow. |
| R85 47k + D20 BZT52C15Q (AEC-Q101) | Gate to GND, with a 15 V zener from gate to source keeping Vgs within +/-20 V up to the 38.9 V clamp |
| D21, Littelfuse SMCJ33CA (bidirectional, 1500 W, C224050; the TPSMC33CA-VR had 0 stock, same ratings) | Input TVS ahead of Q11. Clamps ISO 7637 pulse 1 at 53.3 V max. Worst case across Q11: 53.3 + 14.4 = 67.7 V, under its 100 V rating. Standoff 33 V, so it does not conduct on a reversed 12 V or 24 V hookup. |
| D19 red LED, R84 4.7k 1206, D18 1N4148W, D22 1N4148W | Reverse light ahead of Q11: about 2 mA at -12 V, 95 mW in R84 at -24 V. D18 blocks normal polarity; D22 clamps the LED's reverse voltage. |

**How it was reviewed:**
- Codex reviewed the first version independently. It found the negative-transient gap, which I had found at the same time and was already fixing with D21. It also found R84 overheating at -24 V (2.2k 0805, 204 mW) and that the LED needed a reverse clamp. All three are fixed.
- **Router note:** one route put CAR_L 0.70 mm from Y1's oscillator line through a keep-out. The new layout check caught it; the board was re-routed and passes.- **Codex's second check (same day):**
  - It caught that I'd used the wrong TVS series' figures: the TPSMC33CA-VR clamps at 53.3 V, which can put 67.7 V across a 60 V FET. **Fixed: Q11 is now the 100 V SQD40P10-40L** (same footprint).
  - It confirmed R84 (about 97 mW at -24 V in a 250 mW 1206) and D22's orientation.
  - Its routing note: D21 sits 6.9 mm past Q11's drain on VIN12, not right at J1. With 32 V of margin on Q11 and about 0.2 V of trace inductance at pulse-1 edge rates, that's acceptable for the prototype.