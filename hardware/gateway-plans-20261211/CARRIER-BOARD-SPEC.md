# Gateway carrier board v1: spec (draft for KiCad, 2026-12-11)

One PCB that two Raspberry Pi Pico 2 boards plug into: the **main** Pico and the **backup** Pico. It carries:
- the CAN chips;
- the bypass relay;
- two independent power paths;
- the heartbeat link between the two Picos;
- one **spare CAN channel (D)** for expansion.

Nothing is ordered until the owner OKs a reviewed design.

## Channels

| Channel | Pico | Job | 120 Ω termination (jumper) |
|---|---|---|---|
| **A** | main | Car side (X1 pins 1/2) | **OFF** by default (the car bus already has its two ends) |
| **B** | main | TCM side, through K1's NO contacts | **ON** by default (the B ↔ TCM piece is its own short bus) |
| **C** | backup | Tees onto the TCM wires (K1 COM side). Listens before the swap; sends the stand-in messages after it | **OFF** by default (after the swap the meter check decides) |
| **D** | main | **Spare, for expansion** | jumper, your choice |

## Facts this design rests on (all checked against the makers' own documents, 2026-12-11)

| Part | Checked fact | Source |
|---|---|---|
| **CAN chip: Microchip MCP251863** (MCP2518FD controller + ATA6563 transceiver, one package) | SSOP-28 pinout:<br>1 VIO · 2 NC · 3 CANL · 4 CANH · 5 STBY · 6 nINT1/GPIO1 · 7 nINT0/GPIO0/XSTBY · 8 NC · 9 SCK · 10 SDI · 11 SDO · 12 NC · 13 nCS · 14 VDD · 15 TXCAN · 16 RXCAN · 17 NC · 18 CLKO/SOF · 19 nINT · 20 OSC2 · 21 OSC1 · 22 VSS · 23 TXD · 24 GND · 25 VCC · 26 NC · 27 NC · 28 RXD.<br>VDD 2.7-5.5 V, VIO 2.8-5.5 V, **VCC (transceiver) 4.5-5.5 V**. Microchip's own "3.3 V microcontroller" example: VDD = VIO = 3.3 V, VCC = 5 V, no level shifters.<br>**TXCAN→TXD and RXD→RXCAN are NOT connected inside the chip: route them on the board.**<br>Crystal 4/20/40 MHz. SPI max 17 MHz at 40 MHz. 2 KB message RAM, 31 FIFOs. **Goes passive on the bus when unpowered.** STBY has an internal pull-up, so the chip stays in standby (cannot transmit) until the Pico drives STBY low.<br>±8 kV ESD on CANH/CANL; bus pins rated −27 to +42 V DC. | Datasheet DS20006624B, p.1, 5, 6, 78-91 (Table 1-1 and Fig. 1-2 checked by eye) |
| **Raspberry Pi Pico 2** | Pinout confirmed (pin 1 GP0 … pin 20 GP15, 21 GP16 … 29 GP22, 30 RUN, 31-34 GP26/27/AGND/GP28, 35 ADC_VREF, 36 3V3 OUT, 37 3V3_EN, 38 GND, 39 VSYS, 40 VBUS; GND = 3, 8, 13, 18, 23, 28, 33, 38).<br>SPI0 = GP16/17/18/19 (RX/CSn/SCK/TX); SPI1 = GP12/13/14/15 or GP8/9/10/11. UART0 = GP0 TX / GP1 RX.<br>VSYS 1.8-5.5 V; feed external 5 V through a Schottky. Keep the 3V3 OUT load under 300 mA.<br>Erratum E9 (A2 chips only): an internal pull-down can't hold a pin low, so use an external pull-down of 8.2 kΩ or less, or pull-ups.<br>Rows 17.78 mm apart, 2.54 mm pitch, 51 × 21 mm board.<br>Don't use GP23/24/25/29. | Pico 2 datasheet RP-008299, RP2350 datasheet Table 677 + Appendix D.5.1, official Fritzing and STEP files |
| **Relay K1: Panasonic TQ2-4.5V** (changed from TQ2-5V: Panasonic says "In case of 5 V transistor drive circuit, it is recommended to use 4.5 V type relay") | **Bottom view**, unpowered: coil **1 (+)**, **10 (−)**; pole 1: **3 COM, 2 NC, 4 NO**; pole 2: **8 COM, 9 NC, 7 NO**; 5 and 6 present but unused.<br>**Footprint: 2.54 mm pitch, rows 7.62 mm apart, 10 holes Ø1.0 mm. MIRROR for the top-side footprint.**<br>14 × 9 × 5 mm, black body, pin-1 mark at the 1/10 end.<br>Coil polarised: + on pin 1.<br>Gold-clad contacts; minimum switching 10 µA / 10 mV, so a CAN signal is fine. | Panasonic TQ catalog (RS and Mouser copies) and the Panasonic ATQ209 page. Schematic and footprint checked by eye. |
| **Regulators U1/U2: Pololu D36V28F5** | 5.3-50 V in, 5 V out, reverse protection to −40 V, EN on by default.<br>**Edge pins in order: EN, VIN, GND, GND, VOUT, 0.1" pitch; PG one row inboard beside EN.**<br>17.8 × 20.3 mm, 2 × M2 holes. | pololu.com/product/3782 and its labelled pinout photo (checked by eye), drill DXF |
| **Input TVS: Vishay SMCJ24A** (changed from 1.5KE27A) | Standoff 24 V (rides through a 24 V jump start), clamps at 38.9 V max, below the regulator's 50 V. 1500 W, SMC. Unidirectional, so a fuse goes ahead of it. | Vishay SMCJ datasheet 88394; app note 88490 |
| **CAN ESD: Nexperia PESD2CAN24LT-Q** (or TI ESD2CAN24-Q1) | 24 V working, made for CANH/CANL, AEC-Q101, SOT-23 | nexperia.com, ti.com |
| **Termination** | Split: 2 × 60 Ω 1 % + 4.7 nF to GND | TI SLLA270 §4.5.2 |

## Pin map

### Main Pico (socket U3)

| Pico pin | GPIO | Net | Goes to |
|---|---|---|---|
| 1 | GP0 | UART0 TX → HB_M2B | backup GP1 (heartbeat) |
| 2 | GP1 | UART0 RX ← HB_B2M | backup GP0 |
| 4 | GP2 | RELAY_DRV | R1 680 Ω → Q1 base (R2 2.2 kΩ base → GND) |
| 5 | GP3 | LED_MAIN | status LED via 1 kΩ |
| 6 | GP4 | BACKUP_ALIVE in | backup GP4 (8.2 kΩ pull-down here) |
| 7-12 | GP5-GP9 | spare | J6 expansion header |
| 14 | GP10 | STBY_B | CAN B pin 5 |
| 15 | GP11 | INT_B | CAN B pin 19 (10 kΩ pull-up to 3V3) |
| 16 | GP12 | SPI1 MISO | CAN B pin 11 (10 kΩ pull-up) |
| 17 | GP13 | SPI1 CS_B | CAN B pin 13 (10 kΩ pull-up) |
| 19 | GP14 | SPI1 SCK | CAN B pin 9 |
| 20 | GP15 | SPI1 MOSI | CAN B pin 10 |
| 21 | GP16 | SPI0 MISO | CAN A pin 11, CAN D pin 11 (10 kΩ pull-up) |
| 22 | GP17 | SPI0 CS_A | CAN A pin 13 (10 kΩ pull-up) |
| 24 | GP18 | SPI0 SCK | CAN A pin 9, CAN D pin 9 |
| 25 | GP19 | SPI0 MOSI | CAN A pin 10, CAN D pin 10 |
| 26 | GP20 | INT_A | CAN A pin 19 (10 kΩ pull-up) |
| 27 | GP21 | STBY_A | CAN A pin 5 |
| 29 | GP22 | CS_D | CAN D pin 13 (10 kΩ pull-up) |
| 31 | GP26/ADC0 | VIN_SENSE_M | 12 V divider 100 kΩ / 15 kΩ (14.4 V → 1.9 V; 24 V jump start → 3.1 V), plus a BAT54S clamp to 3V3/GND |
| 32 | GP27 | INT_D | CAN D pin 19 (10 kΩ pull-up) |
| 34 | GP28 | STBY_D | CAN D pin 5 |
| 36 | 3V3 OUT | 3V3_M | VDD + VIO of CAN A, B, D; pull-ups |
| 39 | VSYS | ← 5V_M through Schottky D3 | |
| 3, 8, 13, 18, 23, 28, 33, 38 | GND | GND | |

**Every wire between the two Picos gets a series resistor:** 4.7 kΩ on HB_M2B and HB_B2M, and **2.2 kΩ** on BACKUP_ALIVE and RELAY_CMD. Those two lines also have an 8.2 kΩ pull-down, so 4.7 kΩ gave only 2.10 V against the RP2350's 2.0 V minimum for a high. 2.2 kΩ gives 2.6 V (changed 2026-12-11, review 1). The Picos are powered separately, and without the resistor a powered Pico could back-feed a switched-off one through its pin protection diodes. Same idea for the 12 V sense: each Pico has its own divider.

**Car and TCM on separate SPI buses** (A on SPI0, B on SPI1), so forwarding never waits on the other channel. The spare D shares SPI0 with A.

### Backup Pico (socket U4)

| Pico pin | GPIO | Net | Goes to |
|---|---|---|---|
| 1 | GP0 | UART0 TX → HB_B2M | main GP1 |
| 2 | GP1 | UART0 RX ← HB_M2B | main GP0 |
| 5 | GP3 | LED_BACKUP | LED2 via 470 Ω (lit = backup alive) |
| 6 | GP4 | BACKUP_ALIVE out | main GP4 |
| 7 | GP5 | RELAY_CMD in | main GP2 through 2.2 kΩ series, 8.2 kΩ pull-down here (low = main not commanding the relay: off, dead or bypassed) |
| 21 | GP16 | SPI0 MISO | CAN C pin 11 (10 kΩ pull-up) |
| 22 | GP17 | SPI0 CS_C | CAN C pin 13 (10 kΩ pull-up) |
| 24 | GP18 | SPI0 SCK | CAN C pin 9 |
| 25 | GP19 | SPI0 MOSI | CAN C pin 10 |
| 26 | GP20 | INT_C | CAN C pin 19 (10 kΩ pull-up) |
| 27 | GP21 | STBY_C | CAN C pin 5 |
| 31 | GP26/ADC0 | VIN_SENSE_B | its own 12 V divider |
| 36 | 3V3 OUT | 3V3_B | VDD + VIO of CAN C |
| 39 | VSYS | ← 5V_B through Schottky D5 | |

## Power: two independent paths

```
J1 +12 V key-on (B54-1 GL)  →  F1 1 A (PCB blade holder) → TVS D1 SMCJ24A → 47 µF + 1 µF → U1 D36V28F5 → 5V_M
                            ↘  F2 1 A (REMOVABLE)        → TVS D4 SMCJ24A → 47 µF + 1 µF → U2 D36V28F5 → 5V_B
J1 GND  →  own wire to a BODY ground bolt (NOT the TCM's ground pins)
```
- **5V_M:** main VSYS (via SS14/1N5817), K1 coil, VCC of CAN A, B, D.
- **5V_B:** backup VSYS (via SS14/1N5817), VCC of CAN C.
- **3.3 V for each CAN chip's VDD/VIO comes from its own Pico's 3V3 OUT.** So when a Pico is off, its CAN chips are off too, and passive on the bus.
- **Leave F2 out until the backup's program is proven on the bench.**

## Relay K1 and drive
- **K1 = TQ2-4.5V** on the footprint above.
- **Coil drive:** +: 5V_M → J3 (S1 FORCE BYPASS) → pin 1. −: pin 10 → Q1 collector.
- **Across the coil:** D2 1N4148 (band toward +), and LED1 + 1 kΩ.
- **Q1:** MMBT3904 (SOT-23) or 2N3904. R1 680 Ω, R2 2.2 kΩ.
  - Base current is about 3.5 mA for about 31 mA of coil current, so the transistor saturates hard.
- **CAN contacts:**

| Net | K1 pin |
|---|---|
| CAR_H | NC1 (2) |
| CAR_L | NC2 (9) |
| TCM_H | COM1 (3) |
| TCM_L | COM2 (8) |
| CAN B H | NO1 (4) |
| CAN B L | NO2 (7) |

## Each CAN channel (A, B, C, D): same circuit
- **Supplies:** MCP251863-E/SS. VDD (14) and VIO (1) on its Pico's 3V3; VCC (25) on its 5 V rail. 100 nF on each supply pin, plus 10 µF on VCC.
- **Grounds:** VSS (22) and GND (24) both to the ground plane.
- **On-board links:** TXCAN (15) → TXD (23); RXD (28) → RXCAN (16).
- **Clock:** 40 MHz crystal on OSC1 (21) / OSC2 (20). Load caps from Microchip's FRM; they're not in the datasheet. **Open item.**
- **SPI:** nCS (13), SCK (9), SDI (10) ← MOSI, SDO (11) → MISO.
  - MISO gets a 10 kΩ pull-up, because SDO must not float in sleep. Pull-ups are E9-safe.
- **Control lines:** nINT (19) → GPIO with a 10 kΩ pull-up; STBY (5) → GPIO.
- **Unused pins:** CLKO (18), nINT0 (7) and nINT1 (6) go to test pads.
- **Bus side:** CANH (4) / CANL (3) → PESD2CAN24LT-Q → split termination with a jumper → screw terminal or the relay.

## Connectors
| Ref | What |
|---|---|
| J1 | Power in: +12 V key-on, GND. 5.08 mm pluggable terminal |
| J2 | X1 cable: 1 CAR_H, 2 CAR_L, 3 TCM_H, 4 TCM_L, 5 shield/GND. 5.08 mm pluggable |
| J3 | S1 FORCE BYPASS switch (2-pin) |
| J4 | CAN D expansion: H, L, GND (3-pin terminal) |
| J5 | Panel LEDs (optional): LED1, LED2 repeaters |
| J6 | Main spare GPIO: GP5-GP9, 3V3, GND |
| U3, U4 | 2 × 20 female headers, one set per Pico (drop-in) |
| U1, U2 | 1 × 5 female headers + 1 PG hole, one set per Pololu module (drop-in) |
| H1-H4 | M3 mounting holes |

## Board
- 2 layers, 1.6 mm, full ground pour.
- Roughly 120 × 90 mm; final size comes from the layout.
- Route each CAN pair as a tight differential pair.
- Keep the relay contacts and CAN pairs away from the switching regulators.
- Silkscreen: channel names, termination jumper states, "F2 OUT until backup proven", K1 pin-1 mark, "Ground → BODY bolt".

## Open items before anything is ordered
1. **MCP251863 silicon errata DS80000984A:** read it (mostly SPI items) before the layout is final.
2. **Crystal:** the 40 MHz part and load-cap values, from Microchip's MCP2518FD Family Reference Manual.
3. **Pico 2 stepping** (A2 vs A3/A4): only decides whether internal pull-downs can be trusted. The design already avoids them.
4. **Pololu D36V28F5:** $31.95 each and "rationed" at Pololu right now. Consider a substitute if stock is short.
5. **TQ2-4.5V:** stock at DigiKey/Mouser/LCSC.
6. ✔ **Shared SPI0 (A + D) is OK.** Datasheet p.70, Note 2: SDO "must not be left floating", so it is high-impedance when the chip isn't selected. The 10 kΩ MISO pull-up covers sleep.
7. **Firmware:** sets the MCP251863 to listen-only on C until after the swap, and keeps STBY high until each chip is configured.
8. **Review:**
   - Claude checks the schematic (ERC) and layout (DRC + 3D).
   - The laptop fork session checks the netlist.
   - The owner gives the OK.
   - Only then: JLCPCB / PCBWay order, SMD parts assembled, sockets / relay / terminals hand-soldered.

## CAN chip change (owner, 2026-12-12): MCP2518FD + TJA1051T/3 replaces the MCP251863
**Why:** the MCP251863 had too little stock (0, or 4 of the VAO version). The MCP2518FD is the same CAN-FD controller as a separate chip, with 10k+ at JLC/LCSC. The transceiver is separate. Both are easy-to-solder SOIC parts.

**Per channel:**
- **Controller U10–U13 = MCP2518FDT-E/SL, SOIC-14** (DS20006027B Table 1-1):

  | Pin | Net |
  |---|---|
  | 1 TXCAN | TX_x |
  | 2 RXCAN | RX_x |
  | 3 CLKO | not connected |
  | 4 nINT | INT_x |
  | 5 OSC2, 6 OSC1 | crystal |
  | 7 VSS | GND |
  | 8, 9 INT1/INT0 | not connected |
  | 10 SCK, 11 SDI, 12 SDO | SPI |
  | 13 nCS | CS_x |
  | 14 VDD | 3V3 of its domain |

  SDO goes high-Z when nCS is high (DS timing "SDO High Z: nCS↑ to SDO Z"), so A and D can share SPI0.
- **Transceiver U20–U23 = NXP TJA1051T/3, SO8:**

  | Pin | Net |
  |---|---|
  | 1 TXD | TX_x |
  | 2 GND | GND |
  | 3 VCC | 5V of its domain |
  | 4 RXD | RX_x |
  | 5 VIO | 3V3 of its domain |
  | 6 CANL / 7 CANH | the channel's bus pair |
  | 8 S | STBY_x (HIGH = silent; internal pull-down, so the 10k pull-up to 3V3 makes a floating pin silent) |

- **Decoupling:** 100 nF at VDD, 100 nF at VIO, 100 nF + 10 µF at VCC.
- **Unchanged:** crystal (ABM8G 40 MHz, 18 pF), pull-ups, ESD, termination and all Pico pins.
- **Firmware:** the MCP2518FD has its own errata sheet. Check it before writing the firmware (expected to be close to the MCP251863's).

## Changes from the three-way review (agreed by all three chats, owner OK 2026-12-12)

**A. STBY pull-ups.** One 10 kΩ from each STBY pin to that channel's own 3V3:
- STBY_A → 3V3_M
- STBY_B → 3V3_M
- STBY_C → 3V3_B
- STBY_D → 3V3_M

A Pico in reset then leaves its transceivers in standby (silent).

**B. Backup → main reset: open-drain, ALL DNP on v1** (pads only; fit all four parts or none):
- Backup GP2 (pin 4) = RSTCMD_B, with 8.2 kΩ to GND (E9).
- 4.7 kΩ from RSTCMD_B to the base of Q2 (MMBT3904), with 10 kΩ from base to GND.
- Q2 emitter to GND, Q2 collector to **main RUN (pin 30)**.
- **Never a direct GPIO → RUN.**
- Firmware: pull only after the heartbeat has been missing > 100 ms; hold until the next key-on.

**C. "6MT FITTED" strap.** A 2-pole DIP, one pole per Pico, each pole to GND.

| Pico | Pin | Pull-up | Series 1 kΩ to |
|---|---|---|---|
| Main | GP7 (pin 10) | 10 kΩ to 3V3_M | pole 1 |
| Backup | GP6 (pin 9) | 10 kΩ to 3V3_B | pole 2 |

OFF (open, high) = **automatic fitted**: the backup must never send stand-in frames.

**D. Two spare 12 V inputs** on a 3-pin terminal J7 (IN1, IN2, GND) at the bottom edge. Each input feeds both Picos through its own 22 kΩ / 6.8 kΩ divider, 100 nF and BAT54S clamp:

| Input | Main | Backup |
|---|---|---|
| IN1 | GP8 (pin 11) | GP7 (pin 10) |
| IN2 | GP9 (pin 12) | GP8 (pin 11) |

**J6 spare header** is now 4 pins: GP5, GP6, 3V3_M, GND. GP7–9 are used above.
