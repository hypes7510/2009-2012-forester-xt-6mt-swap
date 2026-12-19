# Gateway fork session summary (received 2026-12-11)

Received by main chat from the laptop fork "Forester XT chat setup (fork)". It records everything not already in GATEWAY-PLAN.txt (the 13,050-byte version).

## Files
The fork made only five files, all in Drive "Forester TCM gateway plans 2026-12-11":
- GATEWAY-PLAN.txt
- GATEWAY-WIRING.svg
- GATEWAY-WIRING-PICTURES.svg
- GATEWAY-PARTS-PICTURES.svg
- GATEWAY-WIRING-DRAFT1-ONE-PICO.svg

There are no other notes, no parts-list file and no firmware.

## Owner decisions
- **A full transmission controller on a Pico:** no. A gateway instead, and the owner accepted.
- **Keep the TCM's information flowing:** this is why there are 3 modes plus the bypass relay. The owner approved the relay ("fantastic").
- **Controller:** Pico 2 (the owner already has one, plus a Pi 5). The owner asked about Micro Center; stock is not confirmed.
- **Failsafe after the swap:** the owner raised it. Decision: **one box with a backup Pico inside.** One Pico alone can't be its own failsafe.
- **Not decided:** budget (about $18 for Pico + one CAN board; the backup adds about $45), where the box mounts, and the X1 splice (adapter harness vs splicing).
- **Nothing bought.** Every purchase needs the owner's OK.

## Rejected options and why
| Option | Why rejected |
|---|---|
| Full transmission controller on the Pico | The real TCM must keep running the automatic. Without it: noise, U0101, ABS/VDC/cruise lost. |
| Pi 5 in the box | Boots in seconds, but the box must be ready ~50 ms after key-on. Also SD-card corruption risk. Kept for the bench. |
| 2N7000 | Only specified at 4.5 V / 10 V on the gate, and the Pico gives 3.3 V. Replaced by 2N3904 + 680 Ω + 2.2 kΩ. |
| D36V6F5 regulator | No reverse protection. D36V28F5 chosen. |
| TQ2SA/SS (SMD) or latching TQ2 | A latching relay doesn't fall back to bypass when power goes. |
| Separate 120 Ω resistors | The CAN boards already carry one. |
| Watchdog alone as the after-swap failsafe | Can't cover a dead Pico, regulator, fuse or joint. |
| A separate second box | The owner chose one box. |
| MicroPython / CircuitPython | Too slow for ~1,100 frames/s each way. Must be C (pico-sdk). |
| PiCowbell (MCP2515) | **On hold, not rejected:** the board choice is OPEN. |

## Sources
- Adafruit 5728 (PiCowbell CAN)
- Pololu 3782 (D36V28F5)
- Pololu forum threads on reverse polarity
- DigiKey TQ2 listings
- Raspberry Pi Pico 2 product page

## Not verified against a source
- 2N3904 leg order E-B-C (flat side toward you)
- Diode band = cathode
- Resistor colour codes
- Pico 2 pin numbers. **Checked by main chat against the Pico pinout: GP15 = 20, GP16 = 21, GP17 = 22, GND = 23, GP18 = 24, GP19 = 25, GP20 = 26, GP21 = 27, GP22 = 29, 3V3(OUT) = 36, GND = 38, VSYS = 39, VBUS = 40 are correct.**
- RP2350 erratum E9: a pin can leak about 120 µA (from memory; check the datasheet errata).
- **TQ2-5V leg numbers:** recalled as COM 3/8, NC 2/9, NO 4/7, coil 1+/10−. Unconfirmed: take them from the datasheet and check with a meter.
- D36V28F5 pad order
- Where the PiCowbell's CS/INT pads sit
- Micro Center stock
- can2040 on RP2350 with several instances

## Open questions
- **CAN board choice:** MCP2515 vs MCP2518FD/MCP251863 vs can2040 + SN65HVD230. The gate is a bench replay with zero drops for 30+ min.
- **Meter checks at the TCM plug:** CAN pins, power, ground, and the end resistor. With the TCM unplugged, OBD pins 6-14 should read about 60 Ω.
- How fast U0101 sets, and whether the relay switching over or a counter jump sets anything.
- What gear/lever values the stand-in sends with the manual.
- **The heartbeat between the main and backup Pico isn't designed yet.**
- LEDs on the box vs a dash lamp. Box mounting, budget, harness.
- **The first transmit in pass-through with the engine running needs the owner's own go-ahead at that step.**

## The fork's next steps (none started; each needs the owner's OK)
1. Compare the CAN boards.
2. Redraw the wiring for the chosen board.
3. Firmware outline in C: pass-through first.
4. Spec for the bench replay checker.
5. The stand-in spec and replay checker after the drive. The owner declined them on 2026-12-10; this belongs to main chat.
