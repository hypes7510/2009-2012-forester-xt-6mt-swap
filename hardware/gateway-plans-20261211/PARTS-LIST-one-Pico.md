# Gateway box parts list: ONE Pico (no backup)

For GATEWAY-WIRING-ALL-IN-ONE and GATEWAY-CAR-CONNECTIONS (2026-12-11). Nothing has been bought yet; you order.

> **Read first:** the CAN board choice is still OPEN.
> - The PiCowbell (MCP2515) may be too slow for a two-way gateway. The other options are MCP2518FD/MCP251863 boards, or can2040 on the Pico with plain transceivers.
> - Everything else on this list stays the same whichever CAN board wins. If you want to buy now, **hold the 2 CAN boards** until the bench test decides.
> - Links marked "search" open the distributor's search for that exact part number. Pick any listing of that exact part.

## Electronics

| Qty | Part | Exact part / spec | Link | Note |
|---|---|---|---|---|
| ✔ have | Raspberry Pi Pico 2 | RP2350, with header pins | (no need to buy) | **You already have it**, plus a breadboard with a breakout board. Board A stacks onto its header pins. |
| 2 | CAN board | Adafruit PiCowbell CAN Bus for Pico, #5728 (MCP2515 + TJA1051T/3) | [adafruit.com/product/5728](https://www.adafruit.com/product/5728) | **HOLD: board choice open.** About $12.50 each. Board A stacks on the Pico; board B is wired. |
| 1 | 5 V regulator U1 | Pololu D36V28F5 (5.3-50 V in, reverse protection) | [pololu.com/product/3782](https://www.pololu.com/product/3782) | $31.95 at Pololu (2026-12-11, "rationed" stock). NOT the D36V6F5 (no reverse protection). |
| 2 | Relay K1 (+1 spare) | Panasonic **TQ2-4.5V**: DPDT, 4.5 V coil (144.6 Ω, 31.1 mA), through-hole, non-latching | [DigiKey search TQ2-4.5V](https://www.digikey.com/en/products/result?keywords=TQ2-4.5V) | Panasonic: "In case of 5 V transistor drive circuit, it is recommended to use 4.5 V type relay." NOT TQ2-L (latching) or TQ2SA/SS (SMD). Black body, 10 legs. TQ2-5V works too, but with less margin. |
| 1 (buy 5) | Transistor Q1 | 2N3904 NPN, TO-92 | [DigiKey search](https://www.digikey.com/en/products/result?keywords=2N3904) | |
| 1 (buy 5) | Diode D2 | 1N4148 | [DigiKey search](https://www.digikey.com/en/products/result?keywords=1N4148) | Across the relay coil |
| 1 (buy 4) | Schottky D3 | 1N5817 | [DigiKey search](https://www.digikey.com/en/products/result?keywords=1N5817) | 5 V → Pico VSYS |
| 1 (buy 3) | TVS D1 | **SMCJ24A**, unidirectional (24 V standoff, 38.9 V clamp, 1500 W) | [Vishay SMCJ datasheet](https://www.vishay.com/docs/88394/smcj.pdf) · [DigiKey search](https://www.digikey.com/en/products/result?keywords=SMCJ24A) | Changed from 1.5KE27A: its 23.1 V standoff is below the 24 V of a jump start. SMD (SMC) part, fine to hand-solder. |
| 1 (buy 5) | R1 | 680 Ω, ¼ W | [DigiKey search](https://www.digikey.com/en/products/result?keywords=680%20ohm%201%2F4W%20resistor) | blue grey brown gold |
| 1 (buy 5) | R2 | 2.2 kΩ, ¼ W | [DigiKey search](https://www.digikey.com/en/products/result?keywords=2.2k%20ohm%201%2F4W%20resistor) | red red red gold |
| 1 (buy 5) | R3 | 1 kΩ, ¼ W | [DigiKey search](https://www.digikey.com/en/products/result?keywords=1k%20ohm%201%2F4W%20resistor) | brown black red gold |
| 1 (buy 5) | LED1 | Green 5 mm (or 3 mm) LED | [DigiKey search](https://www.digikey.com/en/products/result?keywords=green%205mm%20LED) | Lit = Pico in charge |
| 1 | S1 FORCE BYPASS | Small SPST toggle switch (any; low current) | [DigiKey search](https://www.digikey.com/en/products/result?keywords=SPST%20toggle%20switch%20panel%20mount) | Open = relay can't pull in (stock) |

A resistor and LED assortment kit is often cheaper than single parts, if you don't already have one.

## Car wiring and box

| Qty | Part | Spec | Link | Note |
|---|---|---|---|---|
| ✔ have | Deutsch DT 4-pin | **You already have these.** Needed: one DT04-4P/DT06-4S pair (X1 car half + box half) and one more box-half plug for the **jumper plug** (1↔3, 2↔4 = stock) | (no need to buy) | Check the contacts suit 20-22 AWG CAN wire (size 16 contacts take 14-20 AWG). |
| 1 | Inline blade fuse holder + 1 A fuses | Mini or ATO blade, 18-20 AWG leads | [DigiKey search](https://www.digikey.com/en/products/result?keywords=inline%20blade%20fuse%20holder) | F1, close to the B54-1 GL splice |
| ~3 m | Twisted-pair wire | 22 AWG, two colours (or twist your own) | | CAN: X1 ↔ box, and the cut B55 wires |
| ~3 m | Hook-up wire | 20 AWG red + black | | +12 V from B54-1 GL, ground to the body bolt |
| 1 | Ring terminal | Sized for a body ground bolt (6 or 8 mm) | | Box ground: own wire, 0 Ω to battery − |
| 1 pack | Solder-seal splices / heat-shrink | Assorted | | Splicing B54-1 GL without cutting it, and the B55 cuts |
| ✔ have | Breadboard + breakout board | | (no need to buy) | **Use it for the bench test** (replay checker, relay check). Not for the car: breadboard contacts shake loose. |
| 1 | Perfboard | About 70 × 90 mm | | The car version gets soldered onto this. |
| 1 | Project box | ABS, about 120 × 80 × 40 mm, with a cable gland | | Mount it dry, under the dash |
| 1 set | Header pins / jumper wires | Male headers, 22 AWG solid for the 7 board-B wires | | |

## Only if you add the backup Pico later
1 more Pico 2, 1 more CAN board (board C), 1 more D36V28F5, 1 more SMCJ24A, 1 more 1N5817, a second fuse holder (F2), 1 green LED + 470 Ω (R4). That's about $45 more.

## Before soldering
- **K1 legs:** check with a meter, relay unpowered. COM 3↔NC 2 and COM 8↔NC 9 = 0 Ω; 3↔4 and 8↔7 open; coil 1↔10 ≈ 145 Ω (TQ2-4.5V). Leg numbers confirmed on Panasonic's datasheet, which draws them from the BOTTOM: mirror them for the top side.
- **Car:** with the TCM unplugged, B55-18 ↔ OBD 6 and B55-17 ↔ OBD 14 should beep. With the key on, B54-1 GL should read 12 V.

Sources:
- [Adafruit PiCowbell CAN #5728](https://www.adafruit.com/product/5728)
- [Pololu D36V28F5 #3782](https://www.pololu.com/product/3782)
- [Raspberry Pi Pico 2](https://www.raspberrypi.com/products/raspberry-pi-pico-2/)
- [LCSC TQ2-5V](https://www.lcsc.com/product-detail/C46047.html)
- [DigiKey TQ2-5V](https://www.digikey.co.za/en/products/detail/panasonic-industry/TQ2-5V/251773)
- [Vishay SMCJ datasheet](https://www.vishay.com/docs/88394/smcj.pdf)
- [Buy Deutsch DT kit](https://www.buydeutsch.com/collections/all/products/dt04gy)
- [RS DT06-4S kit](https://uk.rs-online.com/web/p/automotive-connectors/0843178)
