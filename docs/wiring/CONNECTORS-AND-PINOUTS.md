# Connectors, pinouts and wire colours: 2009–2012 Forester XT (4EAT) and the 6MT swap

Every connector we worked with, with pin numbers and wire colours.

## Harness map: what connects to what

![Harness map](diagrams/harness-map.png)

**Read this first**
- **Colours** are factory colours at the module end. They can change further along the harness.
- **Always prove a wire with a meter by cavity number**, not by colour. Several different signals use red or blue.
- **Connector faces:** the factory drawings show the *mating face*. Looking from the wire side (back-probing) is the **mirror image**.
- **Where each entry comes from:**
  - **FSM:** the 2010 Forester service manual wiring diagrams, page references given;
  - **Metered:** checked on this car;
  - **In use:** it's how our gateway is actually wired, and it works.

**Colour codes** (Subaru): R red, L blue, G green, Y yellow, W white, B black, Br brown, Or orange, P pink, V violet, Sb sky blue, Lg light green, Gr gray. Two letters means the base colour then the stripe: **GL** = green with a blue stripe.

---

## TCM connector B55: sensors, CAN, range switch

![B55](diagrams/B55-TCM-plug.png)

35-way. It has 6 big cavities in one row (2 + gap + 4), which is how you tell it from B54.

| Pin | Function | Colour | Source |
|---|---|---|---|
| **18** | **CAN-H (high-speed CAN +)** | **R red** | FSM WI-72, WI-169, 4AT(diag)-13. **In use:** cut + taps to our bypass switch |
| **17** | **CAN-L (high-speed CAN −)** | **L blue** | Same. **In use** |
| 1 | Turbine speed sensor signal | R red | FSM WI-74, 4AT(diag)-13 |
| 2 | Turbine speed sensor return | **G green** | FSM WI-74, rechecked. An older note saying "blue" was **wrong** |
| 27 | Front (output) speed sensor signal | L blue | FSM WI-74 |
| 16 | Front speed sensor return | R red | FSM WI-74 |
| 26 | Rear speed sensor signal | Sb sky blue | FSM WI-74, 4AT(diag)-12 |
| 15 | Rear speed sensor return | Or orange | FSM WI-74 |
| 23 | ATF temperature sensor | Br brown | FSM WI-74 |
| 12 | ATF temperature return | YW yellow/white | FSM WI-74 |
| 14 | Range switch: P | RG red/green | FSM WI-73 |
| 13 | Range switch: R | WG white/green | FSM WI-73 |
| 11 | Range switch: N | BG black/green | FSM WI-73 |
| 10 | Range switch: D | LG blue/green | FSM WI-73 |

**Prove the CAN wires before cutting:** key off, then measure:
- B55-18 ↔ OBD pin 6 ≈ 0 Ω (CAN-H);
- B55-17 ↔ OBD pin 14 ≈ 0 Ω (CAN-L);
- OBD 6 ↔ 14 ≈ 60 Ω (the bus's two terminators).

**Sensor specs from the manual** (not our measurements):
- front and turbine sensors: 450–650 Ω;
- the rear sensor gives about 2 VAC or more at 12 mph (20 km/h).

## TCM connector B54: power, grounds, diagnostics

![B54](diagrams/B54-TCM-plug.png)

35-way. It has 7 big cavities in one row (5 + gap + 2).

| Pin | Function | Colour | Source |
|---|---|---|---|
| 1 | Ignition (IG) supply. Fuse **No. 12** | GL green/blue | FSM WI-71. **Our gateway box takes its key-on power here** (add-a-fuse in fuse 12, or a tap with a 2 A fuse) |
| 2 | Ignition (IG) supply | GW green/white | FSM WI-71 |
| 25 | Battery backup supply | YG yellow/green | FSM WI-71 |
| 26 | Battery backup supply | YB yellow/black | FSM WI-71 |
| 27 | Battery backup supply | YW yellow/white | FSM WI-71 |
| 20 | Ground | Or orange | FSM WI-74 |
| 21 | Ground | OrG orange/green | FSM WI-74 |
| 22 | Ground | PW pink/white | FSM WI-74 |
| 23 | Ground | PL pink/blue | FSM WI-74 |
| 8 | Subaru Select Monitor (K-line) diagnostic signal. **Not CAN** | VR violet/red | FSM WI-71 |

Photos of both plugs, with notes on telling them apart: `photos/B54_B55_connectors_20261212/`.

## Rear speed sensor connector AT4 (on the gearbox)

| Pin | Function |
|---|---|
| 1 | Return, to B55-15 |
| 2 | Signal, to B55-26 |
| 3 | Ignition supply. The manual's check: ≥ 10 V to transmission ground, key on, sensor unplugged |

## OBD port (DLC) B40: where we tap the CAN bus

![OBD](diagrams/B40-OBD-port.png)

| Pin | Function | Colour | Source |
|---|---|---|---|
| **6** | **CAN-H** | R red | FSM WI-169. **In use:** car-side CAN adapter's 3-pin terminal |
| **14** | **CAN-L** | L blue | FSM WI-169. **In use** |

The ECU, ABS/VDC and TCM are all on this same 500 kbit/s high-speed CAN bus.

## Range-switch plug B12 / T3, on top of the bell housing

![B12/T3](diagrams/B12-T3-range-switch-plug.png)

- **B12** is gray, 12-pin, on the car side.
- **T3** is black, 12-pin, on the gearbox side. It sits next to the bigger 20-pin B11/T4.
- **To reach it** on the turbo model, the top-mount intercooler has to come off.
- **Meter it on the black T3 half.** The two faces are mirror images, so go by colour as well as pin number.

| T3 pins | Colours | Function | Closed in |
|---|---|---|---|
| **11 – 12** | BW – BY | **Starter interlock** (P/N contacts) | P and N only |
| **9 – 10** | LW – L | **Reverse lights** | R only |
| 4 – 3 | YR – GW | TCM "P" | P |
| 4 – 2 | YR – WR | TCM "R" | R |
| 4 – 1 | YR – WL | TCM "N" | N |
| 4 – 8 | YR – W | TCM "D" | D, and the sport gate and +/− (those are a separate switch on the lever) |

Source: FSM 4AT-9 and the 4AT-45 switch test. On the car-side plug, **B12-9 = GL** (fused ignition) and **B12-10 = BrY** (to the reverse lamps).

**For the 6MT swap: keep the old T3 plug.** Cut T3 off the old gearbox cord with 15–20 cm of wire. It plugs straight back into the car's B12, so you can wire in:
- the **clutch-start switch** across **pins 11/12**;
- the **6MT reverse switch** across **pins 9/10**;

without cutting the car's harness. Do the same with T4 (gray 20-pin) if you need it.

## Inhibitor switch's own plug T7 (side of the gearbox, the harder way in)

![T7](diagrams/T7-inhibitor-switch-plug.png)

| T7 pin | Function |
|---|---|
| 1 | Common (YR) |
| 2 | P |
| 5 | R |
| 3 | N |
| 4 | D |
| 9 – 6 | Starter interlock |
| 8 – 7 | Reverse lights |

## ECU (ECM) neutral input: B136 pin 31

![ECU neutral input](diagrams/ECU-neutral-input-B136.png)

- **B136-31 is the WR (white/red) wire.**
- It's the **same wire as B12-12**. The circuit runs: starter relay output → ECM C31, and → B12-12 → the inhibitor's P/N contacts → B12-11 (WB) → starter solenoid. Source: FSM WI-63.
- **In P/N** it's pulled to ground through the starter solenoid, so about **0 V**.
- **In R/D** it's open, and the ECM pulls it high (5–12 V).
- **For the 6MT:** a clutch-start switch across B12-11/12 makes the ECU see "neutral" whenever the clutch is pressed. The TCM stand-in should then report N on CAN, to keep P0851/P0852 quiet.
- **Leave B136-15 alone.** It's the AT/MT identification pin.
- **Check it without probing:** log RomRaider **S4 "Neutral Position Switch"** with the key on, engine off, foot on the brake. Move through P/R/N/D for 5 s each.

## Body module (BIU) and automatic shifter

![BIU and shifter](diagrams/BIU-shifter-and-shift-lock.png)

- The automatic shifter has a **10-pin plug**. It carries the key-release interlock and the BIU's own "P" signal.
- **After removing the AT shifter:** in the shifter plug, **join red to red and black to blue** (per the swap notes). That keeps the BIU happy, so you don't get a "not in P" key interlock.
- **Keep a load on the shift-lock solenoid wire**, using the old solenoid or a resistor. Otherwise the BIU sets **B1106** and the AT OIL TEMP light blinks.
- **Keep the shifter plug pigtail** too, the same idea as T3.

## 2018 STI 6MT gearbox switches (T9 on the 2015 manual)

![6MT switches](diagrams/6MT-gearbox-switches.png)

| Pins (2015 manual) | Function | Check |
|---|---|---|
| 2 – 5 | Neutral switch | < 1 Ω in neutral only |
| 3 – 6 | Reverse switch | < 1 Ω in reverse only |
| 1 – 4 | DCCD coil | about 1–3 Ω |

**Meter the actual 2018 box before wiring.** Go by what it reads, not the older manual.

## Our rig: CAN wires cut at B55, taps, bypass switch

![Rig wiring](diagrams/rig-wiring-cut-taps-switch.png)

- **The cut:** B55-18 (red, CAN-H) and B55-17 (blue, CAN-L) are cut near the TCM plug and joined with **wire taps / splices**. **There is no Deutsch connector on the car today.**
- **Harness-side ends** go to the bypass switch's **STOCK** side.
- **TCM-side ends** go to the switch's **COMMON (middle)** contacts.
- **The switch's LAPTOP side** goes to the TCM-side CAN adapter's **3-pin terminal** (CAN-H, CAN-L, GND).
- **The car-side adapter's 3-pin terminal** goes to OBD pin 6 (CAN-H), pin 14 (CAN-L) and ground.
- **Before cutting:** key off. Prove B55-18 ↔ OBD 6 and B55-17 ↔ OBD 14 ≈ 0 Ω, and OBD 6–14 ≈ 60 Ω. **Cut one wire at a time.**

**Future Pico box (optional):** the same cut can end in a Deutsch DT plug instead of loose taps:
- DT04-4P + W4P on the car, DT06-4S + W4S on the box cable, size 16 solid contacts for 0.35–0.5 mm² wire;
- pins 1/2 = harness H/L, 3/4 = TCM H/L. These match the box's J2-1…4 (J2-5 = shield drain, box end only);
- a loop-back DT06-4S with jumpers **1↔3, 2↔4** puts the car back to stock.
## Laptop test rig: DPDT bypass switch

The switch is a C&K 7201SYZGE, on-on.

| Switch position | Middle (COMMON) contacts, the TCM-side ends of the cut, connect to |
|---|---|
| **STOCK** | The harness-side ends (the car bus): the TCM is straight on the car, exactly stock |
| **LAPTOP** | The TCM-side CAN adapter's 3-pin terminal (H, L, GND): the TCM only talks through the laptop |

**CAN adapters on the rig**
- **Car side:** at the OBD port, pins 6/14. Its built-in 120 Ω terminator is **OFF**, because the car bus already has both.
- **TCM side:** on the switch's LAPTOP contacts. Its terminator is **ON**, because it's the far end of the short TCM stub.
- **Check:** with the switch on STOCK and the key off, OBD 6–14 should still read **about 60 Ω**. About 40 Ω means a terminator is wrongly ON on the car side.

**Order of use:** key OFF → LAPTOP → start the gateway → key ON. To finish, key OFF first, then STOCK.

Drawing: `docs/wiring/TCM-CAN-tap-wiring.svg` / `.png`.
