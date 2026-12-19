# v2f / v2f-P parts review: Claude + Codex (2026-12-17)

**Owner's request:** "Between the two of you, look online at availability on those 185 parts and see if any of them need to be changed for any reason. They don't need to be preserved." The owner wants the best part every time. The board to build is **v2f-P**.

**Sources:**
- live JLC/LCSC stock (Claude helper, 2026-12-17; raw data in the scratchpad `parts\`);
- Codex's engineering review (2026-12-17);
- the hand-solder (DigiKey/Mouser) stock check: **still running; add its results when it's in.**

## A. Must change (stock or wrong part): same footprint, no layout change
| Ref | Now | Problem | Change to |
|---|---|---|---|
| U5, U6 | TI SN74LVC1G17DBVR (C7836) | **Out of stock** (JLC 4, LCSC 0) | **TI SN74LVC1G17QDBVRQ1, C202202**: automotive AEC-Q100, −40…125 °C, ~10.6k stock, same SOT-23-5 (Claude + Codex agree) |
| E1–E4 | listed as TI ESD2CAN24QDBZRQ1 | C41956256 is actually **Nexperia PESD2CAN24LT-QR**. The real TI part (C5736151) has 1 in stock. | **Keep the Nexperia PESD2CAN24LT-QR (C41956256)**: automotive CAN ESD, −55…150 °C, 32.6k stock, same pinout (1 CANH, 2 CANL, 3 GND). Fix the BOM text. |
| D1, D4 | "Vishay SMCJ24A" | C4154615 is **TWGMC**, not Vishay | **Littelfuse SMCJ24A, C224045** (1,740 stock, −65…150 °C; top brand). Alternative: Vishay SMCJ24A-E3/57T, C1974568 (868 stock). Same SMC footprint. |

## B. Recommended upgrades: same footprint, small change, best parts
| Ref | Now | Change to | Why |
|---|---|---|---|
| U10–U13 | MCP2518FDT-E/SL | **MCP2518FDT-E/SLVAO** (automotive) | Codex. Same die and package. **Check JLC stock first.** |
| C1, C4 47 µF | SamYoung BLA (5,000 h at 105 °C) | **Panasonic EEH-ZC1H470P** (automotive hybrid polymer, 50 V, 4,000 h at 125 °C, 8 mm) | Codex. Lifetime under a hot dash. Verify the pad fit (8 × 10.2). |
| D8–D9, D11–D17 | BAT54S (no-name, no temperature rating) | **Nexperia BAT54S-Q** (AEC-Q101) | Codex. Known leakage and temperature specs matter for the pump and clamp. Check LCSC stock. |
| SW1–SW5 | generic 2-pole DIP | **CTS 206-2ST** (gold contacts) | Codex. Hand-soldered. |
| Y1–Y4 load caps | 18 pF C0G | **Keep 18 pF for now** | The stock helper flags that an 18 pF-load crystal normally wants ~27–30 pF per side; 18 pF runs the 40 MHz slightly fast (tens of ppm, harmless for CAN). Codex: keep 18 pF and verify start-up and frequency on the desk test. |
| C6119932 (10 µF X7R) | keep | don't switch to the Basic X5R alternative (85 °C) | |

## C. Bigger items Codex flags for permanent car use (redesign; owner decides)
| Item | Codex's concern | Options |
|---|---|---|
| **Pico 2** | Rated 70 °C ambient (85 °C absolute). An under-dash box in summer can get close. | Codex: an automotive MCU (NXP S32K144). **That's a full firmware and board redesign.** Claude: keep the Pico 2 for the first car tests; measure the box temperature in summer; mount away from heater ducts; revisit only if it runs hot. |
| **Relay K1 TQ2-4.5V** | Rated 70 °C; held on continuously at 5 V | TE **IM03GR** (gold, 85 °C). New footprint, small layout change. |
| **TPS3824 supervisors** | 85 °C max | TPS3850G33-Q1 (watchdog redesign). Claude: keep for now; the automotive TPS3824-Q1 has no stock. |
| **Pololu D36V28F5** | Not automotive-qualified | A TI LM5164-Q1 buck designed onto the board. Bigger change. |
| **Load-dump / reverse protection** | The SMCJ24A alone doesn't prove load-dump survival | A TI LM74930-Q1 ideal-diode front end with surge stopper. Bigger change. |
| **Phoenix MSTBA** | Plugs can vibrate loose | **Screw-flange** MSTB 2,5/x-GF-5,08 headers (1776508 / 1776511 / 1776537) and plugs (1777989 / 1777992 / 1778014). Footprint change at the board edge. |
| Fuses F1/F2 | OK | Eaton ATM-1 (1 A mini) |

## D. Everything else is in stock and fine
- **Stock:** resistors (UNI-ROYAL 1 %, all Basic), 100 nF / 1 µF / 4.7 nF / 22 nF / 18 pF / 10 µF X7R caps, 1N4148W, SS14, green LEDs (85 °C), AO3400A ×9, TJA1051T/3/1J ×4 (AEC-Q100), crystals ABM8G (3,678), TPS3824-33 (3,632).
- **Lifecycle:** none NRND or EOL.

## Claude's recommendation
1. **Do section A now.** It's required: one part is out of stock and two BOM entries are wrong. Same footprints.
2. **Do section B** (best parts, same footprints) if JLC has stock.
3. **Section C:** for the first car tests, keep the Pico 2 / Pololu / TPS3824. The relay swap (IM03GR) and the screw-flange connectors are worthwhile, modest layout changes. The automotive supply and load-dump front end are a bigger v3 job.
4. Then rebuild v2f → re-derive v2f-P → full checks → Codex re-review.

---
## APPLIED 2026-12-17 (owner: "A + B + relay/connectors"; owner: build v2f-P)
| Change | Now in the design |
|---|---|
| A: U5/U6 | TI **SN74LVC1G17QDBVRQ1** (C202202) |
| A: E1–E4 | **Nexperia PESD2CAN24LT-QR** (C41956256), parts list corrected |
| A: D1/D4 | **Littelfuse SMCJ24A** (C224045) |
| B: U10–U13 | **MCP2518FDT-E/SLVAO** (C5122743; JLC stock ~95 on 12-17, so recheck before ordering) |
| B: C1/C4 | **Panasonic EEH-ZC1H470P** hybrid (C454346). Footprint now **CP_Elec_8x10.5** (Panasonic size F land). |
| B: all BAT54S | **Nexperia BAT54S-QR** (C7507573) |
| B: SW1–SW5 | **CTS 206-2ST** (gold, sealed; DigiKey CT2062ST-ND), same footprint |
| Relay K1 | **TE Axicom IM03TS** (1-1462037-8, THT standard; **not IM03GR**, which is the SMT version). 5 V / 178 Ω, gold-covered contacts, −40…85 °C. Pinout per TE 108-98001: coil 1(+)/8(−); A 3 COM, 2 NC, 4 NO; B 6 COM, 7 NC, 5 NO. Footprint Relay_DPDT_AXICOM_IMSeries_Pitch5.08mm, turned 270°. D2 sits 3.1 mm from both coil pins. |
| Connectors | **Phoenix MSTB 2,5/x-GF-5,08** screw-flange headers (1776508 / 1776511 / 1776537) and **STF** plugs (1777989 / 1777992 / 1778014). J4 moved up 4 mm and J7 left 3 mm so the flanges clear H4 and CAN C. |
| **v2f-P test points** | TP01–TP19 are now **real footprints** (bare 1.5 mm pads, mask opening, no paste, not in BOM/CPL), on the **back** at Codex's Gateway-v2f-Probe positions. TP02 moved to (120.6, 11.0) to clear the new relay. The router wires them; every rebuild keeps them. Labels are on the back silkscreen. |

**Build (2026-12-17 01:10):**
- ERC 0. checks.py ALL PASS (TP01/04/13/16 allowed on their nets).
- Freerouting complete. DRC **0 errors, 0 unconnected, 0 schematic parity** (174 silk warnings, cosmetic). Layout 74/74.
- 204 footprints. Every SMD line has an LCSC number; test points aren't in the JLC files.
- **Board SHA-256 827ED87932CC7745A87BF34D980130F9CEC3F999E13182B46032ED066C5C18DF.**
- Gerbers: out\gateway_carrier_v2fP_gerbers_DRAFT.zip.

**Still for the owner (hand-solder buying list):**
- Eaton **ATM-1** fuses (Mouser 504-ATM-1; DigiKey has none);
- Sullins **SPC02SYAN** jumpers ×2 for J3;
- gold female headers for the Picos / Pololus (Sullins PPPC201LFBN-RC, PPPC051LFBN-RC; Samtec SSW-101-01-G-S).
- The old DigiKey hand-solder cart is from v1 and **needs redoing for v2f-P**. Nothing ordered.
---
## FINAL REVIEW by both (2026-12-17, owner: "have both of you review it one more time")
Claude's independent checks and Codex's fresh whole-board review **both found the same blocker**: K1's KiCad footprint drills 0.70 mm, but TE requires ≥ 0.75 mm.

| Finding | Status |
|---|---|
| K1 holes 0.70 mm (blocker) | **FIXED**: project footprint gateway:Relay_IM_THT_Std_D0.85 (0.85 mm drill, 1.5 mm pad), generated in build_libs.py |
| U7/U8 decoupling 9–23 mm away | **FIXED**: C53–C56 within 2.0–3.1 mm of U5–U8 pin 5 (new layout check, limit 4 mm) |
| J3/channel-C legend and install doc | **FIXED**: legend "J3 both pairs open=bypass, main TX off"; INSTALL-WIRING.md rewritten (2-pole, C not silenced by J3, F2 out, close J3 with the key off) |
| JLC SMD-only files | **FIXED**: out\jlc\gateway_carrier_BOM_JLC_SMD.csv + CPL_SMD.csv (159 placements; Codex verified the reference match) |
| MCP2518FD pins 8/9 float | **FIRMWARE NOTE** added (configure via IOCON at init) |
| CAN lines branch ~5 mm to the ESD diodes instead of passing through them | **OPEN**. The autorouter can't force flow-through. Codex: prefer a manual touch-up before ordering. Fix option: net ties at E1/E3/E4 so each line must pass the ESD pad. |

**Final board:**
- SHA-256 **8FD13B9D55AE7AD87B523D1C496083CC992ACD9B11D7A3A00D0A5EE895E8F8E0**.
- ERC 0, 208 spec checks, DRC 0 errors / 0 unconnected / 0 parity, layout 78/78.

**Codex's verdict:**
- **GO for prototype ordering.**
- OK for desk testing and a controlled, stationary, passive car trial (both J3 pairs open, F2 out).
- Active road use is not approved.
---
## ESD flow-through FIXED (owner: "yes, fix ESD", 2026-12-17)
- Each line leaving the board (J2-1/2 car, J2-3/4 TCM, J4-1/2 CAN D) now runs **connector → ESD pad → 0 Ω link (R90–R95, 0805, LCSC C17477)**, on two locked F.Cu tracks. The connector-side net (*J) holds only those 3 pads (enforced in checks.py).
- A KiCad net tie was tried first; the router put vias against its internal copper, so 0 Ω links were used instead.
- **Verified:** each *J net has 3 pads, 2 tracks, 0 vias. Codex verified it on the copper and the Gerbers.

**FINAL v2f-P:**
- **SHA-256 880B28101DBAF0F2771C577DA9A08A9AB84317F8D0561528F0D4F90BF330A909.**
- ERC 0, 220 spec checks, DRC 0 errors / 0 unconnected / 0 parity, layout 78/78.
- JLC SMD files: 165 placements, all with LCSC numbers.

**Codex: "GO for ordering v2f-P as a prototype. No ordering blocker."** Vehicle deployment still needs bench validation.
---
## Full review (Claude + Codex independent), 2026-12-17
See REVIEW-CLAUDE-20261217.md. Changes:
- Crystal keep-outs on both layers; CAN, power and clock lines are now 2.25 mm or more from crystal copper.
- Pico hold-down holes H5-H12 (M2).
- Q9/Q10 are now BSS138BK, for the WDI edge rate.
- J3 must be switched with the key off.
- Firmware TX-flush and SPI rules.

**Board SHA-256 8F78491B7EF4EA1C9D4F40A3235B0AF869AC1A3B01B6B5A8D6A7B5389428A9AB.** ERC 0, 220 checks, DRC 0/0/0, layout 86/86.

Codex verdict: order as a bench prototype; no vehicle install until the crank, load-dump and reverse-battery bench tests pass.

---
## Reverse-polarity light + protection (owner, 2026-12-17)
Added: Q11 SQD40P10-40L 100 V P-FET (C141570); R85 47k; D20 BZT52C15Q; D21 SMCJ33CA bidirectional input TVS (C224050); and the red light D19 with R84 4.7k 1206, D18 and D22 1N4148W.
- A swapped J1 lights D19 and blows no fuses.
- Codex reviewed twice: its 3 findings plus the TVS-clamp/FET-rating catch are all fixed.
- **Codex: GO for bench prototype ordering.**

**Board SHA-256 78F7574B05F13FCF8DFFD4AEE46FE743478987EC96218688AF2DFF3466DE228E.** ERC 0, 237 checks, DRC 0/0/0, layout 86/86. JLC SMD files: 173 placements, all with LCSC numbers.
