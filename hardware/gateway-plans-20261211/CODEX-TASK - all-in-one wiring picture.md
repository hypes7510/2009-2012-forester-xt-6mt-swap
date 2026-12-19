# Task for Codex: one combined wiring picture for the gateway box (one Pico, no backup)

## Goal
Make **one single wiring picture** of the whole gateway box, with **every part drawn once** in the "picture" style already used. Real wires run directly between the parts' terminals, so there are no separate panels and no "join the matching numbers" tags. The owner will build from it, so it must be exactly right.

**Write to** (this folder: `N:\subie 6speed\gateway_plans_20261211\`):
- `GATEWAY-WIRING-ALL-IN-ONE.svg`
- `GATEWAY-WIRING-ALL-IN-ONE.png`. Render it with Edge headless, for example:
  `msedge --headless=new --hide-scrollbars --window-size=W,H --screenshot=<png> file:///<svg>`

**Don't edit any other file** in this folder.

## Style to copy (read these first, same folder)
- `GATEWAY-WIRING-PICTURES-one-Pico.svg`: the look of every part to reuse.
  - Panel A: X1, K1 contacts, the CAN boards with the blue screw blocks.
  - Panel B: fuse, TVS, the green Pololu regulator, toggle switch, relay coil box, LED, resistors with colour bands, the TO-92 2N3904, the 1N4148 and 1N5817.
  - Panel C: the Pico 2 and board B drawn with their header rows.
- `GATEWAY-PARTS-PICTURES.svg`: what each part looks like.
- **Wire colours (keep them):** CAN-H `#d97706`, CAN-L `#15803d`, +12 V `#7f1d1d`, +5 V `#ef4444`, ground `#111`, relay control `#7c3aed`, SPI/logic wires blue `#2563eb`.
- Junction = filled dot. Wires that cross without joining = a small hop arc. **No unexplained crossings.**
- Drawings only. **Don't copy shop photos.**
- White background, readable at full screen (about 1600 × 1100 or similar). Include a colour legend.

## Exact wiring (the source of truth; draw every line of this, nothing more)

### Parts
| Ref | Part |
|---|---|
| X1 | 4-pin Deutsch DT connector in the cut TCM CAN wires |
| K1 | Panasonic TQ2-5V relay, DPDT. Pole 1: COM1/NC1/NO1. Pole 2: COM2/NC2/NO2. Coil+, coil−. Drawn with NO power (COM resting on NC). |
| A | CAN board A, Adafruit PiCowbell CAN #5728, "car side". Screw block H, −, L. |
| B | CAN board B, same type, "transmission computer side". Screw block H, −, L. |
| PICO | Raspberry Pi Pico 2 (main) |
| U1 | Pololu D36V28F5 regulator: VIN, GND, VOUT |
| F1 | Inline blade fuse 1 A |
| D1 | TVS 1.5KE27A |
| D3 | 1N5817 |
| S1 | Toggle switch "FORCE BYPASS" |
| Q1 | 2N3904 NPN, legs E, B, C (flat side facing you) |
| R1 | 680 Ω, blue grey brown gold |
| R2 | 2.2 kΩ, red red red gold |
| R3 | 1 kΩ, brown black red gold |
| D2 | 1N4148 |
| LED1 | Green LED |

### Nets
| Net | Connects |
|---|---|
| CAR CAN-H | X1 pin 1, board A **H**, K1 **NC1** |
| CAR CAN-L | X1 pin 2, board A **L**, K1 **NC2** |
| TCM CAN-H | X1 pin 3, K1 **COM1** |
| TCM CAN-L | X1 pin 4, K1 **COM2** |
| B CAN-H | K1 **NO1**, board B **H** |
| B CAN-L | K1 **NO2**, board B **L** |
| (none) | The "−" screw on board A and on board B stays **empty**. |
| +12 V IGN | Wire labelled "+12 V, live only with the key on (tap: transmission computer's ignition feed)" → F1 |
| +12 V fused | F1 out, D1 **band (cathode)**, U1 **VIN** |
| GROUND | Wire labelled "Ground (tap: transmission computer's ground wire)": D1 **anode**, U1 **GND**, Q1 **E**, R2's bottom end, PICO **GND pin 38** |
| +5 V | U1 **VOUT**, D3 **anode**, S1 terminal 1 |
| VSYS | D3 **band (cathode)**, PICO **VSYS pin 39** |
| COIL + | S1 terminal 2, K1 **coil+**, D2 **band (cathode)**, LED1 **anode (long leg)** |
| LED path | LED1 cathode → R3 → **COIL −** (LED1 + R3 in series across the coil) |
| COIL − | K1 **coil−**, D2 anode, R3's other end, Q1 **C** |
| BASE | Q1 **B**, R1's one end, R2's top end |
| RELAY DRIVE | R1's other end, PICO **GP15 (pin 20)** |

### Pico ↔ board A
**No wires.** Board A plugs straight onto the Pico's pins, and its CS/INT jumpers stay as supplied: CS = GP20 (pin 26), INT = GP21 (pin 27). Draw board A stacked on or beside the Pico with a note: "plugs straight onto the Pico". It uses pins 36 (3V3), 23 (GND), 24 (GP18 SCK), 25 (GP19 MOSI), 21 (GP16 MISO), 26 and 27.

### Pico ↔ board B: 7 real wires (blue), drawn as actual wires from the Pico pin to the board B hole

| Wire | From PICO | To board B |
|---|---|---|
| 1 | pin 36 (3V3) | same hole (3V3) |
| 2 | pin 23 (GND) | same hole (GND) |
| 3 | pin 24 (GP18, SCK) | same hole |
| 4 | pin 25 (GP19, MOSI) | same hole |
| 5 | pin 21 (GP16, MISO) | same hole |
| 6 | pin 22 (GP17) | board B's **CS pad** (after cutting B's CS jumper on the back) |
| 7 | pin 29 (GP22) | board B's **INT pad** (after cutting B's INT jumper on the back) |

The Pico 2 pin numbers must be correct: pin 1 is at the USB end, top left, and pins 21-40 run back along the other edge. Label each wire with its pin number and signal name.

### Notes box (put these on the drawing)
1. Relay drawn with no power. Key off, a fault, or S1 open = the TCM is joined straight to the car (stock).
2. Relay on: car ↔ board A ↔ Pico ↔ board B ↔ TCM.
3. 120 Ω TERM jumpers: board B **keeps** its jumper. Board A's is decided by the multimeter check (likely **cut**).
4. Twist each CAN-H / CAN-L pair and keep them short.
5. K1 pin numbers: take them from the TQ2 datasheet, then check with a meter (NC = joined to COM with no power).
6. D3 lets USB be plugged in while fitted. On USB alone the relay stays off.
7. Watchdog: if the program hangs, GP15 drops and the relay releases.
8. Title: "Gateway box: complete wiring, one Pico (draft, nothing built)".

## Don't
- Don't add the backup Pico, board C or anything not listed above.
- Don't change any part, value or pin.
- If anything in the tables looks wrong to you, **don't fix it silently**: write it in `CODEX-QUESTIONS.md` in this folder.

## Done when
1. The SVG and PNG exist.
2. The PNG shows every net above, with no extra joins and no unlabelled crossings.
3. You've written `GATEWAY-WIRING-ALL-IN-ONE-checklist.md`: one line per net and per Pico-to-board-B wire, each saying where it is drawn, with a tick.

Claude (main chat on the desktop) will review the result against this table before the owner uses it.
