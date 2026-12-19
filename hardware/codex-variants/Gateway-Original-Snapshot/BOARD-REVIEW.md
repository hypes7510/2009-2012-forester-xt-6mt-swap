# Gateway carrier board v1: DRAFT review sheet (2026-12-11)

**Status: draft for review. Do not order yet.** Nothing has been bought or sent to a fab.

## What it is
- A 180 × 104 mm, 2-layer board with a ground pour on both sides and four M3 holes.
- Both Pico 2 boards plug into female headers (socketed). The power modules also socket: two Pololu D36V28F5 boards.
- CAN channels:

  | Channel | Pico | Bus | Termination |
  |---|---|---|---|
  | A (car side) | main | SPI0 | default OFF |
  | B (TCM side, via K1 NO) | main | SPI1 | default ON |
  | C (backup) | backup | SPI0 | default OFF |
  | D (spare) | main | SPI0, shared with A | DIP |

- Each channel has its own MCP251863, 40 MHz crystal, ESD diode and termination DIP switch.
- K1 is a TQ2-4.5V bypass relay. With no power it sits in NC, which leaves the car stock.
- J2 is a 5-pin screw plug for the X1 cable: CAR_H, CAR_L, TCM_H, TCM_L, GND.
- J1 is the 12 V key-on input. J4 is CAN D (H, L, GND). All three plug openings face out through the board edge.
- **Added 2026-12-12** (three-way review, owner OK):
  - 10k STBY pull-ups on all four channels.
  - Open-drain backup→main RUN reset (Q2, R16–R18): **all DNP**.
  - **SW5 "6MT FITTED"** DIP, one pole per Pico. OFF means the automatic is fitted.
  - **J7**: two spare 12 V inputs (IN1, IN2, GND) on the bottom edge, read by both Picos.
  - J6 is now 4 pins (GP5, GP6, 3V3, GND).

## Checks that PASSED (automated, repeatable: `gen/` scripts)

| Check | Result |
|---|---|
| Schematic ERC (kicad-cli) | **0 violations** |
| Netlist round-trip: all 511 pins on the net `design.py` says (re-run 2026-12-12 after the review changes) | **pass** |
| 134 spec assertions, retyped from CARRIER-BOARD-SPEC.md (not copied from `design.py`). They include: STBY pull-ups on each channel's own rail; RUN_M touched only by the main Pico and Q2; reset parts DNP. | **pass** |
| Power-domain isolation: backup CAN on backup 3V3/5V only, main CAN on main only | **pass** |
| PCB DRC errors | **0** |
| Unrouted connections | **0** (Freerouting 2.6.0, then imported) |
| Schematic ↔ PCB parity | **0 issues** |
| Remaining DRC warnings | cosmetic only, 97 in all: 56 silk overlap, 27 silk on pads (the fab clips these), 12 small text, 2 silk near edge |
| Re-route after the review changes (2026-12-12) | 0 errors, 0 unrouted, parity 0 (DNP flags match). Freerouting used 202 vias. |

**Routing details:**
- Supply nets use 0.4 mm tracks; signals use 0.2 mm.
- Clearance is 0.22 mm and vias are 0.6/0.3 mm.
- There are 152 vias in total.

## Checked by hand
- **Pico footprint:** KiCad's `RaspberryPi_Pico_Common_THT` has rows 17.78 mm apart at a 2.54 mm pitch. Pin 1 is at the USB end.
- **TQ2 footprint:** drawn from Panasonic's bottom-view drawing, mirrored to the top view.
  - Coil: pin 1 = coil+, pin 10 = coil−.
  - Car side: 2/9 = NC (car).
  - Common: 3/8 = COM (TCM).
  - Channel B: 4/7 = NO (CAN B).
  - The silk stripe marks the pin-1 end.
- **Pololu socket:** taken from Pololu's drill DXF. Order: EN, VIN, GND, GND, VOUT, with PG inboard.
- **Screw terminals:** found the first layout pointing the plug openings inward and fixed it. All three now open at the board edge.

## Research done 2026-12-11 (read-only web; nothing ordered)
DigiKey and Mouser block automated lookups, so stock comes from LCSC and Findchips.

### Changes made to the board
- **CAN chip part number:** MCP251863-E/SS does not exist. SSOP-28 is sold only as a tape-and-reel part, so the board now calls for **MCP251863T-E/SS** (datasheet DS20006624B). Footprint and pins are unchanged.
- **Crystal:** now the **Abracon ABM8G-40.000MHZ-18-D2Y-T** (3.2 × 2.5 mm, CL 18 pF) with **18 pF C0G** caps. That is the combination Microchip used on its own boards (app note AN4560). Pads 1 and 3 are the crystal, 2 and 4 are ground, which matches the footprint.
  - The usual formula would give about 30 pF instead. 18 pF runs the crystal slightly fast but well inside the chip's ±0.5 % limit.
  - The helper flagged possible low start-up margin with a CL 18 pF crystal. On the first board, confirm all four oscillators start (OSCRDY bit) from cold.

### Stock and price (2026-12-11)

| Part | Stock and price |
|---|---|
| TQ2-4.5V relay | LCSC has only 2 ($3.73). Newark ~211 and Sager ~1000 (~$1.5–2.3) per Findchips. Coil 144.6 Ω, ~31 mA (distributor data). |
| Pololu D36V28F5 (#3782) | Pololu $31.95 each, stock "Rationed", backorders allowed. Order early. |
| MCP251863T-E/SS | LCSC has 0. Microchip Direct ~1650 and Newark ~1800–2000 (~$1.2–2.3). |
| Pico 2 | Plenty in stock (Newark ~888, TME ~2266). |

### Pico 2 stepping
- Raspberry Pi notice PCN 32 moves the Pico 2 to RP2350 **A4**, which fixes erratum E9. Some A2 stock may still be shipping, so check the chip marking (it ends in A4).
- The design is safe either way: every input the Picos read has an external pull resistor (INT, CS, MISO, sense), so nothing depends on the internal pull-downs that E9 breaks.

### MCP251863 errata DS80000984B: firmware rules (no board changes needed)
1. Read registers with **READ_CRC only**, retry on a CRC error, and avoid FIFOs 7/15/23/31.
2. Enable **SECIE and DEDIE**. Treat any ECC flag as a corrupted RAM word.
3. **SPI clock ≤ 17 MHz.** That is 0.85 × SYSCLK/2 with the 40 MHz crystal.
4. Write IOCON **one byte at a time**.
5. Read **FIFOCI** more than once.
6. Don't burst-read across 0x3FF/0x400 or 0xFFF/0x000.
7. If sleep is used: wait at least 50 SYSCLK after clearing OSCDIS, and require OSCRDY to read 1 twice in a row.

There are no errata for the crystal, CLKO, TXCAN/RXCAN, the interrupt pins or the STBY pin.

## Three-way review (2026-12-11)
The same request went to "Forester XT chat setup" and its fork on the laptop. Both were offline, so the messages are queued. Their findings get added below when they reply.

### Review 1: desktop session (independent pass)

| # | Mark | Finding | Proposed fix |
|---|---|---|---|
| 1 | **FIXED 2026-12-11** | The ALIVE (R3 into R4) and relay-command (R5 into R6) links reached only 3.3 × 8.2/12.9 ≈ **2.10 V** at the receiving Pico. The RP2350 needs 2.0 V minimum for a logic high, so the margin was only 0.1 V. | R3 and R5 are now **2.2k**, giving ≈ 2.6 V. Back-feed into a powered-off Pico stays ≤ 1.5 mA. Changed in `design.py`, the spec and the board (value only: same footprints, layout and routing). Re-checked: ERC 0, all checks pass, DRC 0 errors, 0 unrouted, parity 0. Fab files, BOM and PDFs re-exported. |
| 2 | SHOULD (install) | With K1 off, the TCM's stub runs splice → box → TCM. CAN at 500 kbps wants short stubs. | Mount the box near the TCM, splice close to the TCM plug, and use a short twisted pair for X1. |
| 3 | QUESTION (for the fork) | There is no reset path between the Picos. The backup can see that the main is dead (ALIVE) but cannot reset it. The main's own watchdog is the only recovery. | Optional: backup GPIO → 1k → main RUN pin. Not needed if the main dying should simply mean bypass. |
| 4 | Firmware | GP26 (12 V sense) carries a 15k divider. On RP2350 A2 silicon, erratum E9 needs the digital input buffer off on that pin. | The standard ADC setup turns it off. Add it to the firmware rule list. |
| 5 | OK | **Termination is right in both relay states.** The factory manual puts the terminators in the ECM and the VDC unit; the TCM has none. K1 off: car bus 60 Ω, with A and C off and B isolated. K1 on: car side still 60 Ω (A off); TCM side has B's 120 Ω and a short cable. | Still do the meter check: TCM unplugged, OBD 6–14 ≈ 60 Ω. |
| 6 | OK | **K1 fail-safe.** Only the main Pico drives K1. If it crashes or resets, R15 pulls Q1 off, K1 drops and the car goes back to stock. The J3 jumper forces bypass. *Corrected by review 2:* the logged cranking minimum is 10.0–10.4 V, far above the Pololu's ~5.3 V, so don't count on a crank dropping K1. | — |
| 7 | OK | **Relay drive.** Base current ≈ 3.5 mA for ~31 mA of coil current, so Q1 saturates. The coil sees ≈ 4.8 V, 107 % of its 4.5 V rating. D2 is the flyback diode. | — |
| 8 | OK | **SPI pins.** SPI1 = GP12–15 (B). SPI0 = GP16–19 (A and D, separate CS on GP17/GP22). The backup's SPI0 = GP16–19 (C). | — |
| 9 | OK | **Input protection.** Reverse polarity: the TVS conducts and the 1 A fuse blows; the Pololu itself is reverse-protected to −40 V. Load dump: SMCJ24A clamps at ~39 V, under the Pololu's 50 V maximum. A 24 V jump start is at the TVS stand-off voltage. | — |
| 10 | OK | **Power domains.** The backup's CAN C runs only from the backup supply. F2 stays out until the backup is proven. | — |

### Review 2: chat setup (laptop, car side), received 2026-12-12
The reviewer read the sheet, schematic, BOM and install guide and checked them against the captures and CAR_STEPS. Review only.

| # | Mark | Finding | Action |
|---|---|---|---|
| 1 | **DECIDED: cut + DT + loop-back plug (owner, 2026-12-12)** | The guide's cut at B55 breaks a CAR_STEPS rule: "Don't cut anything on the CAR side of B11/B12, B54/B55 or the shifter plug." | Owner picks one. **(a) No cut:** de-pin B55-17/18, splice the harness wires to J2-1/2, and fit new terminals into B55-17/18 for J2-3/4. This needs the terminal part number from a B55 photo (CAR_STEPS item 10). **(b) Cut, with the owner's OK:** the DT plug and the loop-back "stock" plug become required. |
| 2 | **MUST** | The box sits near the brake pedal. | Install guide now says: bolt it down; keep it clear of pedal travel, the column and the driver's feet; tie off every cable. The enclosure will be about 200 × 125 × 45 mm, so measure the space before ordering. If it's tight, shrink the board by dropping or moving CAN D/J4/J6. |
| 3 | SHOULD | Power tap | Prefer an add-a-fuse in fuse No. 12 (the IG source of B54-1): no harness cut and no battery disconnect. Meter it for 12 V with the key on only, and check it stays up while cranking. After the swap, check it still gives IG with B11 unplugged. The B54-1 tap remains the alternative. *Guide updated.* |
| 4 | SHOULD | Disconnecting the battery wipes the ECU's learned values. | Guide now says key off and out, with no disconnect (none is needed with an add-a-fuse). If one is planned anyway, warn the owner first. *Guide updated.* |
| 5 | SHOULD | Cranking minimum logged at 10.0–10.4 V | Review 1 item 6 corrected. Bench-test both Picos through a cold-crank profile (12 → 6 V for 20 ms, then 8 V for 1–2 s): no reset and no dropped frame. Added to the firmware/bench list. |
| 6 | SHOULD (firmware) | At key-off, IG drops and K1 releases mid-traffic. | The firmware uses the GP26 12 V sense to release K1 deliberately, between frames, as soon as IG falls. Key-off order from the captures: VDC, TCM (+2–15 ms), BIU, ECM (+170–220 ms). Some error frames at key-off are normal. |
| 7 | SHOULD (test rule) | The ECM checks for the TCM only with the engine running (0x411 b7 bit0 / 0x601 b0). | Switch K1 before cranking. Both bits must stay 04/08 through every gateway test. Add a TCM code read (SSM or scan tool) after each test. |
| 8 | SHOULD (acceptance) | Passive-box test after fitting with J3 open | Listen-only capture through key-on, start and a short drive. Expect: 0 error frames outside key-off, all IDs at normal rates, 0x601 b0 = 08. That proves the longer stub is fine. *Guide updated.* |
| 9 | SHOULD (enclosure) | Access with the box fitted | Both Picos' USB and BOOTSEL reachable without opening the box (cut-outs or panel USB leads). LEDs D6, D7 and D10 visible through the lid. |
| 10 | SHOULD | Bench meter checks | With the relay off, J2-1 ↔ J2-2 must read open (> 10 k), and so must J2-3 ↔ J2-4. That proves no terminator reaches the car bus in bypass. *Guide updated.* |
| 11 | Answer to Q3 | Reset link from the backup to the main | Leave it out (or DNP pads only). With the AT fitted, the main dying should mean bypass, and a reset line would let a backup bug keep resetting the main. Waiting on the fork's view. |
| 12–18 | OK | All confirmed: J2 pinout and relay poles; channel C on TCM_H/L at K1 COM; termination A off / B on / C off / D off (TCM unplugged 7 min gave 0 error frames); own body ground; J3 open = stock; input protection; TCM location. | Desktop confirmed item 13 in the netlist: TCM_H = J2.3, K1.3 (COM), SW3, U12.4 (CAN C CANH); TCM_L = J2.4, K1.8, SW3, U12.3. **The OBD 6–14 ≈ 60 Ω meter check is still not done and stays the first in-car step.** |

### Review 3: fork (laptop, gateway modes), received 2026-12-12
**How the backup takes over, from GATEWAY-PLAN "FAILSAFE AFTER THE SWAP":**
- After the swap, while the main is healthy: K1 is on. The backup is always sending its stand-in frames onto the isolated COM/NO side, where B hears them.
- When the main fails, K1 drops and NC joins COM to the car. The backup is already sending, so **K1 dropping is the takeover.**
- Before the swap, K1 dropping means the car is stock.

| # | Mark | Finding | Action |
|---|---|---|---|
| 1 | OK | Modes: pass-through, mirror, stand-in and backup takeover are all covered. | — |
| 2 | OK | **The main alone drives K1.** The backup must never energise K1, because holding K1 on would cut the backup itself off behind NO. | No change. |
| 3 | **Board change: owner decides** | A main that freezes with RELAY_DRV stuck high and no working watchdog keeps K1 on. Before the swap, that cuts the TCM off the car. After the swap, the backup is stranded behind NO and U0101 sets. Review 1's "GPIO → 1k → RUN" is **wrong**: while F2 is out the unpowered backup's pin clamps RUN low and holds the main in reset. | Proposed: **open-drain reset.** Backup GPIO → 4.7k → MMBT3904 base, 10k base to GND, collector to main RUN, emitter to GND. An unpowered backup leaves the main alone. A main held in reset lets R15 drop K1. Firmware rule: pull RUN only after the heartbeat has been missing > 100 ms, and hold it until the next key-on. *Review 2 preferred leaving it out or fitting DNP pads.* |
| 4 | OK | SPI throughput: about 1,100 frames/s × about 40 µs at 15 MHz (150 MHz/10) is about 5 % of SPI0. One core per bus, interrupt-driven. | Firmware note. |
| 5 | **SHOULD-FIX (board)** | STBY_A/B/C/D have no external pull-up. The RP2350's default pull-down at reset can beat the MCP251863's internal STBY pull-up and put the transceiver in **normal** mode. The CAN controller does not reset with the Pico, so a reset Pico could leave queued frames going out. | Add **4 × 10k pull-ups, STBY to its own 3V3.** A Pico in reset then leaves its transceivers silent. (The 11 × 10k on the board now are 4 CS + 4 INT + 3 MISO.) |
| 6 | **Board change: owner decides** | A **"6MT FITTED" jumper strap** read by both Picos. The backup must never send stand-in frames while the automatic's TCM is on the bus. A physical strap is safer than a flashed setting. | One 2-pin jumper to GND. Each Pico reads it through its own 1k series resistor, with its own pull-up. |
| 7 | **SHOULD (sheet fix)** | Crystal fallback was worded backwards. Smaller load caps give MORE start-up margin, so 27–30 pF would make it worse. | Fallback corrected to "a low-CL crystal (10–12 pF) with matching caps". Keep the OSCRDY-from-cold check. |
| 8 | SHOULD (firmware) | The TCM's first frame arrives about 54 ms after the bus wakes. | K1 closed within about 40 ms of key-on (TQ2 operates in ≤ 5 ms). Bench-measure key-on → K1 closed before J3 is ever closed. |
| 9 | SHOULD (firmware) | Stop all transmitting when SENSE (GP26) falls below about 9 V. | The main keeps UART TX and RLYCMD low until it sees ALIVE_B, so it doesn't back-feed an unpowered backup. |
| 10 | OK (confirmed) | Channel C sits on TCM_H/L at K1 COM. | Desktop confirmed it in the netlist (U12.3/4). |
| 11–12 | OK | R3/R5 fix, K1 drive, D2, J3, termination before and after the swap, SMCJ24A + fuses, keep the D36V28F5 (50 V rating), ESD2CAN24, F2 out, power domains. | — |
| 13 | **Board change: owner decides** | **2 spare 12 V-tolerant inputs** (divider + clamp, like SENSE) that both Picos can read. They'd carry the 6MT reverse/neutral switches if the stand-in ever has to report gear. | Cheap now; adding them later means a new board. |
| 14 | OK | Install guide: pins, metering, fuse, ground, DIPs, F2, J3 open first, DT + loop-back plug. | — |
| 15 | SHOULD (guide) | Add what changes **after the swap**: | *Guide updated.* |
| | | • Relay off / J3 open then means the **backup is the TCM**, not "stock". | |
| | | • The loop-back plug is a pre-swap tool only. | |
| | | • Keep B54/B55 and fuse 12. | |
| | | • Trim the J2-3/4 pigtail. | |
| 16 | SHOULD | Box at the TCM, ≤ 25 cm each way. | *Guide updated.* |

## Merged result (2026-12-12)
**Agreed by all three: sheet, guide and firmware rules (no board change).**
- Termination, the K1 fail-safe, main-only K1 drive, channel C on COM, and the protection parts are all OK.
- Crystal fallback wording corrected.
- Install guide revised.
- Firmware rules, added to the errata list:
  - release K1 between frames when IG falls;
  - K1 closed ≤ 40 ms after key-on. If 40 ms is missed, stay in bypass for that key cycle, unless a test has shown the TCM stores no code for a later switch;
  - key-off: stop transmitting **about 5 ms after the VDC group's frames stop** (copying the real TCM). Backstop: SENSE below **5–6 V for more than 5 ms**. Never 9 V, because the real crank dip is below the logged 10.0 V. All three agreed after the fork dropped 9 V;
  - no back-feed before ALIVE_B;
  - GP26 digital input off;
  - cold-crank bench test;
  - TCM code read after every test;
  - 0x601 b0 = 08 and 0x411 b7 = 04 throughout.

**Board changes for the owner to approve:**

| Change | Desktop | Chat setup | Fork |
|---|---|---|---|
| A. 4 × 10k STBY pull-ups | yes | yes | yes |
| B. Open-drain backup → main RUN reset (pull only after the heartbeat has been missing > 100 ms; hold until the next key-on). **Never a direct GPIO → RUN.** | yes: DNP pads | yes: DNP pads (withdrew "fit it") | yes: **DNP pads on v1**, fit only if the bench tests show it's needed |
| C. "6MT FITTED" strap read by both Picos | yes | yes | yes |
| D. 2 spare 12 V-tolerant inputs read by both Picos | yes | yes (consider) | yes |

**All three agree on A–D.** B: both laptop chats are fine with fitting it or leaving it DNP, so **the owner picks fit or DNP**. The pads go on the board either way. A direct GPIO → RUN link is never allowed. Chat setup rates C and D as optional. The STBY nets have no pull-up today: the 10k parts R30–R46 are INT, CS and MISO only, so A is needed. These change the board, so they need the owner's OK. After that, the board is regenerated and re-routed, and every check runs again.

**Chat setup's check of the built changes (2026-12-12):** A, B, C, D and J6 are all OK.
- C: R19 and R21 (10k) give each strap pin its own external pull-up, so it's E9-safe. Open or broken = "AT fitted" = the backup never sends.
- D (install note, added to the guide):
  - IN1 = reverse, from the lamp side of the 6MT reverse switch.
  - **Never tap the ECM's neutral wire.** It's a ground-switched ECM input, so the divider would load it and misread it.
  - Neutral comes from CAN (0x412 b5). IN2 stays spare.

**Fork's pin check of the built board (2026-12-12):** the pin numbers, SW5 polarity, R16 (which also covers BOOTSEL/flashing) and the STBY and SW5 domains are all OK.
- J7 confirmed:
  - **each Pico has its own 22k/6.8k divider, 100 nF and BAT54S clamp to its own 3V3** (R60–R67, C9–C12, D11–D14);
  - there is no shared node, so an unpowered backup can't pull the main's reading low;
  - the clamp covers 15–16 V charging.
- J7 install: wire it only to stiff 12 V-driven circuits, such as the reverse-lamp feed. Never the ECM's neutral wire (already in the guide).
- Firmware rules added:
  - read SW5 once at boot and ignore changes while running;
  - the main sends its SW5 reading to the backup over the UART. **If they disagree, the main stays in bypass and the backup stays listen-only**;
  - debounce J7 inputs for at least 20 ms.

**Pico pin table** (generated from `design.py`, the same source the checks use):

| Pin | GPIO | Main Pico (U3) | Backup Pico (U4) |
|---|---|---|---|
| 1 | GP0 | HBTX_M (UART TX) | HBTX_B (UART TX) |
| 2 | GP1 | HBRX_M (UART RX) | HBRX_B (UART RX) |
| 4 | GP2 | RELAY_DRV | RSTCMD_B (DNP reset) |
| 5 | GP3 | LED_M | LED_B |
| 6 | GP4 | ALIVE_M (in) | ALIVE_B (out) |
| 7 | GP5 | GP5_M (J6) | RLYCMD_B (in) |
| 9 | GP6 | GP6_M (J6) | STRAP_B |
| 10 | GP7 | STRAP_M | IN1_B |
| 11 | GP8 | IN1_M | IN2_B |
| 12 | GP9 | IN2_M | – |
| 14 | GP10 | STBY_B | – |
| 15 | GP11 | INT_B | – |
| 16 | GP12 | MISO1_M | – |
| 17 | GP13 | CS_B | – |
| 19 | GP14 | SCK1_M | – |
| 20 | GP15 | MOSI1_M | – |
| 21 | GP16 | MISO0_M (A+D) | MISO0_B (C) |
| 22 | GP17 | CS_A | CS_C |
| 24 | GP18 | SCK0_M | SCK0_B |
| 25 | GP19 | MOSI0_M | MOSI0_B |
| 26 | GP20 | INT_A | INT_C |
| 27 | GP21 | STBY_A | STBY_C |
| 29 | GP22 | CS_D | – |
| 30 | RUN | RUN_M (only Q2, DNP) | – |
| 31 | GP26/ADC0 | SENSE_M | SENSE_B |
| 32 | GP27 | INT_D | – |
| 34 | GP28 | STBY_D | – |

**OWNER DECISIONS (2026-12-12):**
- **Board changes A, B (DNP pads), C and D: all approved.** Applied in `design.py` and the spec; the board was regenerated and re-routed.
- **B55, FINAL (later 2026-12-12):** after seeing that a plug-in adapter needs donor parts, the owner chose **cut + Deutsch DT (DT04-4P car side, DT06-4S box side) + loop-back plug (1↔3, 2↔4)**, as best for testing. This is explicit OK for the one CAN cut. Details are in INSTALL-WIRING.md.
- **B55 (earlier):** the owner's first choice was a **plug-in adapter** (no cut, no de-pin). That works only if the mating half of the B55 connector can be bought; the B55 photo tells us the connector family. **Fallback: cut + Deutsch DT plug + loop-back "stock" plug.** The owner said a cut is likely and acceptable.

**Earlier list, install:**
- Cut or de-pin at B55 (review 2 item 1). ~~All three prefer de-pin and re-terminate~~ **Superseded 2026-12-12: the owner chose cut + DT + loop-back plug** (see 6a below).
- Measure the mounting space at the TCM.

## CAN CHIP CHANGE (owner, 2026-12-12, latest): MCP2518FD + TJA1051T/3
Replaces the MCP251863: 0 stock for the plain part, 4 of the VAO version.

**Each channel now has two chips:**
- **U10–U13 MCP2518FDT-E/SL** (SOIC-14), the same CAN-FD controller core. JLC stock about 10,000, $1.40 each.
- **U20–U23 NXP TJA1051T/3** (SO8). JLC stock about 139,000, $0.54 each.

**Pinouts checked against the makers' data sheets:**
- MCP2518FD: Microchip DS20006027B Table 1-1. It matches KiCad's MCP2517FD-xSL symbol.
  - The data sheet's SPI timing gives "SDO High Z: nCS↑ to SDO Z", so A and D can share SPI0.
- TJA1051T/3: NXP data sheet pin table.
  - Pin 5 is VIO (3.3 V logic); VCC is 5 V.
  - S HIGH means Silent. S has an internal *pull-down*, so the existing 10k pull-up is what keeps a reset Pico's transceiver silent.

**Rebuilt and re-checked:**
- ERC 0.
- 487 pins round-trip; **147** spec assertions, including every new pin.
- DRC 0 errors, 0 unrouted, parity 0, 0 label conflicts.
- **70/70** layout checks: crystal to OSC pins, controller TX/RX to transceiver, decoupling at VDD, VIO and VCC.
- Both OSC lines hand-routed again and locked: F.Cu, 0 vias, OSC2 6.0 mm, OSC1 about 12.1–12.7 mm including the load-cap branch.
- The router clearance was raised to 0.25 mm after the first route left two tracks 0.1 mm too close.

**Not yet done:**
- The MCP2518FD has its own errata sheet; check it before writing the firmware.
- **The quotes below were for the old chip.** The PCBWay cart item has the old files. Re-quote with the new files before ordering.

## Earlier part change (2026-12-12): CAN chip MCP251863T-E/SSVAO (superseded)
- **Why:** the owner chose the automotive-grade (AEC-Q100) version of the same chip because it's in stock. JLC/LCSC had 4 on 2026-12-11 (LCSC C5226886, about $3.13); the plain T-E/SS had 0.
- **What's the same:** same die, same SSOP-28 package and pinout, same datasheet (DS20006624B) and errata rules. Only the value and part number changed; the board layout is unchanged.
- **Re-checked after the change:** ERC 0, 134 spec checks pass, DRC 0 errors, parity 0, 62/62 layout checks.
- **Assembly files:** `out/jlc/gateway_carrier_BOM_JLC.csv` and `out/jlc/gateway_carrier_CPL_JLC.csv`.
  - LCSC numbers are filled in for all surface-mount lines, from `gen/lcsc_map.csv`.
  - The through-hole lines are left blank, to hand-solder.
- **Stock warning:** 4 chips cover exactly one board. JLCPCB's assembly minimum is 2 boards; PCBWay and NextPCB can do 1.

## Layout review (desktop, 2026-12-12): MUST-FIX found
No reviewer had looked at the physical layout yet: the automated checks prove connections, not placement quality. Measured on the routed board:

| Item | Measured | Should be |
|---|---|---|
| Crystal Y1–Y4 to the MCP251863 OSC1/OSC2 pins | **22–25 mm** | ≤ 5 mm, with its load caps right beside it |
| 100 nF decoupling to VDD/VIO/VCC pins | **10–15 mm** | ≤ 3 mm, one per supply pin |
| 10 µF bulk on VCC | 17 mm | within about 10 mm |

The cause: the script shelf-packs each channel's parts into a box, so the crystal and caps end up wherever they fit. With 25 mm oscillator traces the crystal may not start reliably, and it radiates noise.

**FIXED 2026-12-12:** the board is re-placed by hand where it matters and re-routed. `gen/layout_checks.py` now measures it on every rebuild, with **62 checks, all passing**:

| Item | Before | Now |
|---|---|---|
| Crystal to OSC pins | 22–25 mm | 3.5–6.3 mm |
| Load caps to their crystal pad | 4–8 mm | 2.7–2.8 mm |
| 100 nF to VIO/VDD/VCC | 10–15 mm | 2.6–2.7 mm |
| 10 µF to VCC | 17 mm | 5.4 mm |
| OSC lines | OSC1 13–19 mm **through 2 vias** | hand-routed and locked on the top layer, **0 vias** (OSC1 about 8 mm chip→crystal, 12.4 mm with the load-cap branch; OSC2 6.2 mm) |
| ESD diode to its connector pins | 20–40 mm | 4.8 mm, at J2 (CAR, TCM) and J4 (D) |
| Regulator input caps to VIN | 26–28 mm | 2.5–9.2 mm (regulator turned so VIN faces its input parts) |
| TVS to VIN | 36 mm | 15 mm |
| Relay flyback diode to coil | 13 mm | 4.9 mm |

**Also found and fixed in the same sweep:**
- **Relay silkscreen** ran through its own pins (custom footprint); it now clears them by 0.45 mm.
- **Dangling track stub** left by the router on one OSC line; the finish step now removes such stubs automatically.
- **No labels on the board.** Added:
  - a **wiring legend** on top saying which car wire lands on each terminal (DT pin, colour, B55 side);
  - **MAIN / BACKUP** under the Picos;
  - **pin names beside every terminal pin** on the top and bottom (mirrored);
  - J2/J4 reference marks moved clear of the labels.

**Checked and left as is (not problems):**
- **CAN pair lengths** differ by up to 15 mm on the board. At 500 kbps that's about 0.1 ns, irrelevant.
- **Power tracks** are all at least 0.4 mm and signals 0.2 mm.
- **Test points:** none added. Every rail can be probed at a socket pin (Pico VSYS/3V3, Pololu VIN/VOUT), plus J1, the fuse clips and J6.
- **About 129 DRC warnings**, all silkscreen: reference text overlapping on tight passives, or text on pads, which the fab clips. Same kind as before.

**Possible later:** the board has empty space on the left and bottom, so it could shrink once you've measured the space by the pedal.

## OPEN before ordering

| # | Item | Notes |
|---|---|---|
| 1 | Crystal start-up margin | Confirm on the first board (see above). The fallback is a **low-CL crystal (10–12 pF) with matching caps**. Bigger caps would *reduce* the start-up margin (review 3 item 7). |
| 2 | Errata rules | Write them into the firmware (see above). **Re-derive them from the MCP2518FD's own errata sheet**; don't carry over the MCP251863 list blindly (fork, 2026-12-12). **Firmware rule (fork):** drive TJA1051 S low (normal) only on channels allowed to transmit or ACK in the current mode. Keep A and C silent while they're listen-only, giving a hardware listen-only on top of the controller's. |
| 3 | Stock | TQ2-4.5V and Pololu #3782 are the tight ones (see above) |
| 4 | Owner review in KiCad | open `gateway_carrier.kicad_pro` and look at placement and labels |
| 5 | Fork/laptop chat review | send them this sheet + schematic PDF |
| 6 | Enclosure size | The 180 × 104 mm board needs a box of about 200 × 125 × 45 mm. **Measure the space at the TCM first.** If it's tight, shrink the board by dropping or moving CAN D/J4/J6. Leave USB and BOOTSEL reachable and the LEDs visible. |
| 6a | ~~Cut or de-pin at B55~~ **CLOSED 2026-12-12** | The owner decided, after the B55/B54 photos: **cut + Deutsch DT (DT04-4P car side, DT06-4S box side) + loop-back "stock" plug (1↔3, 2↔4)**, "best for testing". See INSTALL-WIRING.md. |
| 7 | Silkscreen tidy-up | reference text overlaps on some passives; cosmetic |

## Files (`N:\subie 6speed\gateway_pcb\`)

| What | Where |
|---|---|
| Project | `gateway_carrier.kicad_pro` / `.kicad_sch` / `.kicad_pcb` |
| Custom footprints | `gateway.pretty/` |
| Custom symbols | `gateway.kicad_sym` |
| Schematic PDF | `out/gateway_carrier_schematic.pdf` |
| Board PDFs | `out/pcb_top.pdf`, `out/pcb_bottom.pdf` |
| 3D pictures | `out/board_*_3d.png` |
| Fab files | `out/gateway_carrier_gerbers_DRAFT.zip` (Gerbers + drill) |
| Bill of materials | `out/gateway_carrier_bom.csv` |
| Pick-and-place | `out/gateway_carrier_pos.csv` |
| Check reports | `out/erc.json`, `out/drc.json` |

**To regenerate everything** from `gen/`:
1. `python -I build_libs.py`
2. `python -I build_sch.py`
3. Run kicad-cli ERC and netlist export.
4. `python -I checks.py`
5. Using KiCad's own python: `build_pcb.py place`, then `build_pcb.py route`, then `build_pcb.py finish`.
   - Then `layout_checks.py` (KiCad's python) for the physical distances and the oscillator routing.
   - **Value-only change** (same footprint and nets): run `set_values.py` with KiCad's python instead of step 5. It copies values from `design.py` onto the routed board and keeps the layout. Then run DRC with `--schematic-parity`.

**Tools:**
- KiCad 10.0.8 and Freerouting CLI 2.6.0 are under `A:\AI-AppStorage-owner\Tools\`. Both download hashes matched the published values.
- Temurin JRE 21 is installed but not needed: the Freerouting CLI is self-contained.
