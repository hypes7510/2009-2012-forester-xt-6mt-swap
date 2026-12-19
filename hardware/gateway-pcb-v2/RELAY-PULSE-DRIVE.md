# v2: pulse relay drive + automatic CAN transmit inhibit (2026-12-16, rev **v2c**)

**Owner's requests:**
- "add the relay pulse drive to the board and work with Codex on it";
- then "yes add it [transmitter silencing] and work with codex on it… all should be automatic".

**Review history (Codex):**
- v1: a hung main with GP2 high holds K1.
- v2: a hung main can leave U20 transmitting on CAR; the stray-edge pickup; the 17 ms claim was wrong.
- v2b: "approve for bench only". Inhibit-before-release isn't guaranteed; J3 bypass doesn't silence TX; channel C isn't gated.
- The reviews are in `A:\<user>\Documents\ChatGPT\2010 forester\Gateway-v2-review\REVIEW.md` and in Codex's v2b verdict (Claude chat 2026-12-16 22:35).

## What v2c does in hardware (no software, no manual step)
**Main domain.** While the main Pico keeps toggling GP2:
- the pump holds QG up;
- the Schmitt buffer U5 outputs TXOK_M = HIGH;
- through J3 pole 2 that becomes TXEN_M;
- the pass switches Q3/Q4/Q5 let the Pico control the S pins of A (car), B and D;
- after the R73/C52 delay, Q1 holds K1 in gateway mode.

When the toggling stops for any reason, QG decays. When it crosses U5's falling threshold, TXOK_M drops cleanly:
1. **Q3–Q5 turn off at once**, so A, B and D go **silent** (the 4.7k pull-ups force S high, whatever the Pico drives);
2. **only then**, with τ = 10 ms, does Q1's gate (QR) fall and **K1 release to STOCK**.

**Silence always comes before release**, because the switches see a fast logic edge while Q1 sees a slow RC.

**Forced bypass (J3, now 2-pole).** Opening pins 1–2 cuts the coil. Opening pins 3–4 pulls TXEN_M low (R72), so the main transmitters go silent and Q1 is released too. Use a 2-pole switch, or remove both jumpers.

**Backup domain, channel C (on the TCM side).** The same idea from the backup Pico's own pulse:
- backup GP9 (pin 12, CPULSE_B) → R70 470 Ω → C50 22 nF → D16 BAT54S → QG_B (C51 100 nF, R71 220k);
- → Schmitt U6 → TXEN_B → Q6 pass switch on STBY_C.
- If the backup doesn't toggle GP9, channel C is silent. Takeover needs the backup to pulse **and** drive STBY low.

## Circuit (main)
```
GP2 ─R14 470Ω─ C48 22nF ─ PUMP_A ─ D15 BAT54S (1 GND, 3 PUMP_A, 2 QG) ─ QG ─┬─ C49 100nF ─ GND
                                                                         ├─ R15 220k ─ GND
                                                                         └─ U5 74LVC1G17 (VCC 3V3_M, C53 100nF) ─ TXOK_M
TXOK_M ─ J3.3 / J3.4 ─ TXEN_M ─┬─ R72 100k ─ GND
                               ├─ Q3/Q4/Q5 gates (AO3400A): source = Pico STBYG_A/B/D, drain = TJA1051 S (STBY_A/B/D, 4.7k pull-up)
                               └─ R73 100k ─ QR ─┬─ C52 100nF ─ GND
                                                 └─ Q1 gate (AO3400A) → K1 coil (5V_M via J3.1/J3.2), D2 flyback, D10 LED
```
- The **TJA1051 S pin** per NXP datasheet Table 7 (via Codex): VIL max 0.99 V, VIH min 2.31 V at VIO 3.3 V, high-level input current 1–10 µA. The 4.7k pull-up drops ≤ 47 mV, so the level is solid.
- **Pump:**
  - a stray edge lifts QG only ~0.5 V, well under U5's rising threshold, so it needs a sustained burst;
  - QG settles about 2.3 V at 1 kHz and 2.6–2.7 V at 2–5 kHz. **Firmware toggles at 2–5 kHz.**
- **Timing, all to be measured on the bench:**
  - QG τ ≈ 22 ms (GP2 low) / 27 ms (GP2 high) down to U5's falling threshold, at which point TX goes silent;
  - then QR (τ 10 ms) down to Q1's Vth, then the relay releases;
  - expect a few tens of ms in total. **No guaranteed number until measured.**

## Firmware rules
Main; the backup does the same for GP9 and channel C.
1. Toggle the pulse pin at 2–5 kHz **only from the foreground loop**, each edge after a fresh health assessment (Codex's list: per-direction progress, matched TX completions, deadlines, no overflow, bus-off or SPI fault).
2. **Never** from PWM, PIO, DMA, an IRQ, the other core or a background task. No catch-up bursts.
3. **Startup:** stay bypassed and silent. Use a separate, strictly time-limited qualification state, because B can't hear the TCM until K1 moves. A failure latches bypass until a deliberate re-arm.
4. Going to STOCK on purpose: stop pulsing, set GP2 low, set the STBY pins high.
5. Keep the RP2350 watchdog, fed from verified progress.
6. The backup reads GP2 through R5 as a waveform. It doesn't prove K1 moved.
7. B1's bench firmware (steady GP2) is incompatible.

## Still open
- **An external timeout** (supervisor or monostable) as an extra layer is optional now that U5 gives a defined threshold. Codex may still prefer one.
- **Bench fixture tests** (Codex's decision gate): single edges, frozen high/low, high-Z, rail interruptions, dead forwarding with the loop alive, S levels, coil, both contacts, on one time base.
- Verify LCSC **C51574** (22 nF) and **C7836** (74LVC1G17, Extended) stock before any order.
- Codex's B2 test-pad port is from v2 (pre-v2b), so it needs re-porting. Suggested extra pads: TXEN_M, QR, QG_B, TXEN_B.

## v2c build results (2026-12-16 22:41, KiCad 10.0.8, full regenerate from `gen\`)
| Check | Result |
|---|---|
| ERC | 0 |
| `checks.py` | ALL PASS: 539 pins round-trip, 183 spec assertions. Plus rules: QG only U5/D15/C49/R15; RELAY_DRV only U3/R14/R5; each S net (A/B/C/D) only its transceiver, pull-up and pass switch. |
| Freerouting | 0 unrouted, 0 clearance violations |
| DRC + parity, zones refilled | **0 errors, 0 unconnected, 0 parity.** 150 silk warnings, cosmetic (v1 has 124). |
| `layout_checks.py` | 74/74 (pump: C49 3.5 mm, R15 5.4 mm, U5 5.6 mm, PUMP_A 5.7 mm) |
| Parts | 166 footprints (v1 147). Every new SMD part has an LCSC number in `out\jlc\gateway_carrier_BOM_JLC.csv`. |

- **Board SHA-256:** 53CF8603B92EC85CEC4A73777CF594C2174AE5151652CC3292FAF48322EDAA41
- **Outputs:** `out\` (fab_v2 + `gateway_carrier_v2_gerbers_DRAFT.zip`, BOM, positions, PDFs, 3D renders, jlc BOM/CPL). `STALE_v1_*` files are leftovers.
- **v1 (`gateway_pcb\`, in the JLC cart) is unchanged. Nothing ordered. Not tested on hardware.**

---
## v2d changes (after Codex's v2c review, 2026-12-16 22:45)
| Codex v2c finding | v2d fix |
|---|---|
| Opening J3 3–4 let charged C52 back-feed TXEN_M (~1.65 V, ~20 ms). The TX switches could stay on while the coil was already cut. | **D17 (1N4148W)** isolates the delay. Path: TXEN_M → D17 → R73 10k → QR. QR discharges only through R75 100k (τ 10 ms). TXEN_M sees only U5 (via R77 1k), R72 and Q7, so it falls at once. |
| TXEN_B had no pull-down | **R74 100k** on TXEN_B (U6 output via R79 1k). |
| U5/U6 aren't specified below 1.65 V during ramps; Codex wants an independent supply-supervised watchdog for the car. | **U7 / U8 TPS3824-33** (LCSC C85018), one per domain. Its active-high RESET (R78/R80 100k pull-up) drives clamp **Q7 / Q8** (AO3400A), which pulls TXEN_M / TXEN_B low: |
| | • while 3V3 < 2.93 V (0.9 V and up = valid output; TJA1051's VIO undervoltage covers below that); |
| | • for ~200 ms after 3V3 comes up (TX and K1 held off through boot); |
| | • if GP2 / GP9 has had no edge for ~1.6 s (WDI via R76/R81 1k), as a long backstop to the passive pump. |
| Startup: TX permission came before relay pull-in | Hardware now holds everything off for the first ~200 ms. **Firmware must still keep STBY high until K1 has settled and qualification passes.** |

**v2d build (22:49):**
- ERC 0 (schematic moved to an A0 sheet).
- checks.py ALL PASS: 577 pins, 200 spec assertions. New rule: QR only Q1/R73/R75/C52.
- Freerouting complete. DRC **0 errors, 0 unconnected, 0 parity** (186 silk warnings, cosmetic). Layout 74/74.
- 181 footprints. Every SMD line has an LCSC number.
- **Board SHA-256 AA6455A431233A8FBB3C4F79F5ABF7229DAD4711038DAD2A638E46A449B1DD26.**
- Trade-off: gateway mode now starts ≥ ~200 ms after power-up (the supervisor delay). That's fine before the swap. Recheck the old "K1 ≤ 40 ms after key-on" rule for the post-swap stand-in.
---
## v2e changes (after Codex's v2d review, 2026-12-16 23:05)
**Codex's v2d verdict:** approved for an isolated bench build, no wiring errors. TPS3824 pinout confirmed. D17, R74 and supervision closed.

| Codex v2d finding | v2e fix |
|---|---|
| Non-A TPS382x **latch reset** if WDI toggles while RESET is asserted (TI SLVS165 §7.3.4), and there's no TPS3824A. A floating WDI also disables the watchdog. | TI's own fix: **Q9 / Q10 (AO3400A) in series with WDI**, gate = the supervisor's active-low RESET (pin 1, RSTN_M / RSTN_B). During reset the FET is off and **R82 / R83 100k hold WDI static high**, so no latch and never floating. Outside reset it works as a level shifter (GP2 low pulls WDI low; high = pull-up). |
| QR 2.45 V was below the AO3400A's 2.5 V R_DS(on) spec | **R73 10k → 4.7k**: QR ≈ (3.3 − 0.6) × 100 / 104.7 ≈ **2.58 V** |

**v2e build:**
- ERC 0. checks.py ALL PASS, 208 spec assertions.
- Freerouting complete (8.5 min, denser board). DRC **0 errors, 0 unconnected, 0 parity** (186 silk warnings, cosmetic). Layout 74/74.
- 185 footprints. Every SMD line has an LCSC number.
- **Board SHA-256 E222003B7829F509F81692513CB71E7FCF45478DB07BACA9BF193824FFDBD9D9.**
- **Still firmware / bench (Codex):**
  - keep STBY high until K1 has settled and qualification passes;
  - scope TX inhibit vs contact movement under brown-outs, heartbeat loss, asymmetric supplies and restarts;
  - low-voltage clamp effectiveness, temperature extremes, automotive transients.
- **Vehicle approval is withheld until the bench data exists.**
---
## v2f changes (after Codex's v2e review, 2026-12-16 23:20)
**Codex's v2e verdict:** approved for an isolated bench build. Q9/Q10 orientation correct. Two margins open:

| Codex v2e finding | v2f fix |
|---|---|
| WDI pull-up 100k is too weak: TPS382x WDI high-input current can reach 190 µA (TI), so static high isn't proven | **R82/R83 → 2.2k** (~450 µA at VIH 2.31 V). **R76/R81 → 470 Ω**, so GP2 LOW still gives WDI ≈ 3.3 × 0.47 / 2.67 ≈ 0.58 V < VIL 0.99 V. GP2 sinks ≤ 1.3 mA. |
| QR ≈ 2.52 V, still thin vs the AO3400A 2.5 V spec point | **D17 → Schottky** (one diode of a BAT54S, pin 1 TXEN_M → pin 3 QRA, pin 2 unused). **R73 → 1k**. QR ≈ (3.27 − 0.25) × 100 / 101 ≈ **3.0 V**. Release is unchanged: R75/C52, τ 10 ms. |

**v2f build:**
- ERC 0. checks.py ALL PASS, 208 assertions.
- Freerouting complete. DRC **0 errors, 0 unconnected, 0 parity** (210 silk warnings, cosmetic). Layout 74/74.
- 185 footprints. Every SMD line has an LCSC number.
- **Board SHA-256 4647FFF222B7DFF7FDCD8BBF005715CB75E476C14033D8DCD22EA725F9B8476F.**
**Codex's v2f verdict (2026-12-16 23:25): "YES, build v2f for the isolated bench."**
- SHA-256 matches; source and netlist agree. Both margins are closed for the bench.
- WDI high ≥ 2.88 V at the 190 µA worst case. WDI low ≈ 0.58–0.65 V: **measure that it stays < 0.99 V.**
- QR ≈ 2.96 V. BAT54S pin use correct. **No new bench-build blocker.**
- **Firmware:** set GP2 / GP9 to **12 mA drive strength**. Sustained load ≈ 1.4 mA, transients ≈ 8 mA.
- **Before vehicle use (vehicle approval withheld until then):**
  - watchdog recovery;
  - Schottky reverse leakage at temperature;
  - TX inhibit before relay movement;
  - brown-outs, asymmetric supplies and restarts;
  - automotive transients;
  - firmware STBY sequencing.

**v2f label fix (2026-12-16 23:45):** the backup pulse parts moved above the legend (region y 66-83.5); J6 is beside the links rows; the legend is smaller and lower, with shorter lines. Re-routed. DRC 0 errors / 0 unconnected / 0 parity; layout 74/74; no overlaps. **New board SHA-256 0EFF5AB87AD0E6012DA3F7B5FA5B276A5B90088157A043FE9F58D173DF6503E7** (the netlist is unchanged; only placement, routing and silkscreen changed, so Codex's v2f circuit approval still applies).


**Firmware note (Codex, v2f-P final review):** each MCP2518FD's pins 8/9 (nINT1/GPIO1, nINT0/GPIO0/XSTBY) are unconnected and default to GPIO inputs. At init, configure them as outputs (or interrupt functions) via IOCON so they don't float (DS20006027B §3).

**Firmware rules added by the full review (2026-12-17, Claude + Codex):**
- **Silence lag.** A frozen Pico keeps the MCP2518FDs configured with frames queued, and TX is only cut 14–32 ms after the pulses stop.
  - Use a limited retransmission count (TXAT), not unlimited.
  - Queue only the frame due now.
  - Abort pending TX (TXREQ clear / ABAT) whenever the gateway decides to drop out.
  - On restart, start with ABAT set and the queues flushed before the first GP2 pulse.
- **SPI:**
  - Pads at 4 mA with slow slew, and SCK ≤ 10 MHz (traces up to 147 mm, two chips on SPI0).
  - Use the MCP2518FD's CRC SPI commands and RAM ECC.
  - Read the configuration back before the first GP2 pulse.
- **Bench measurements to make** (these are not shown by DRC):
  - Scope both WDI rising edges: they must be faster than 100 ns/V. Q9/Q10 are now BSS138BK, about 35 ns RC.
  - Measure the backup 3V3 with F2 out, J7 inputs at 12 V and either Pico absent. Back-feed via R1/R5 and the D12/D14 clamps is about 0.5 mA per source.
  - Run a crank profile, and do reverse-battery and load-dump tests before the car (Codex: vehicle blocker).