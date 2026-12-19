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
| 14 | Range switch: P | **WG white/green** | FSM WI-73 (corrected: an older table said RG) |
| 13 | Range switch: R | **RG red/green** | FSM WI-73 (corrected: an older table said WG) |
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

## Every pin on every plug: drawings

These drawings show **every cavity** in the manual's face layout. Each cell gives the pin number, the wire colour (code and swatch) and the job; cell colour shows the type of circuit. Unused cavities are marked "not used". The functions come from the TCM and ECM I/O tables, and the colours from wiring pages WI-63/70/71/72/73/74.

### TCM B55, all 35 pins
![B55 every pin](diagrams/B55-TCM-plug.png)

Every used pin:
- **CAN:** 18 R CAN-H, 17 L CAN-L.
- **Turbine speed sensor:** 1 R, return 2 G.
- **Line pressure solenoid:** 4 LR (+), 3 RW (−).
- **Solenoids:** 5 YG transfer (AWD) duty, 6 RY lock-up duty.
- **Range switch:** 14 WG = P, 13 RG = R, 11 BG = N, 10 LG = D.
- **ATF temperature sensor:** 23 Br, return 12 YW.
- **Rear speed sensor:** 26 Sb, return 15 Or.
- **Front speed sensor:** 27 L, return 16 R.

Not used: 7, 8, 9, 19–22, 24, 25, 28–35.

### TCM B54, all 35 pins
![B54 every pin](diagrams/B54-TCM-plug.png)

Every used pin:
- **Ignition power:** 1 GL and 2 GW (fuse 12).
- **Battery backup:** 25 YG, 26 YW, 27 YB.
- **Grounds:** 20 Or, 21 OrG, 22 PW, 23 PL.
- **Duty solenoids:** 4 WL 2-4 brake, 5 YL low & reverse, 6 BrY high clutch, 7 BW low clutch.
- **Diagnostics:** 8 VR SSM K-line.
- **FWD fuse switch:** 10 BG.
- **Sport-shift switch:** 17 OrB sport mode, 18 Sb shift down (−), 19 W shift up (+).

Not used: 3, 9, 11–16, 24, 28–35.

### Range-switch plug B12 (car side) and T3 (gearbox side)
![B12 every pin](diagrams/B12-T3-range-switch-plug.png)
![T3 every pin](diagrams/T3-range-switch-plug-gearbox-side.png)

**B12** (car side):
- 1 BG → TCM N;
- 2 RG → TCM R;
- 3 WG → TCM P;
- 4 B → ground;
- 8 LG → TCM D;
- 9 GL → reverse lamp feed;
- 10 BrY → reverse lamps;
- 11 WB → starter;
- 12 WR → starter and ECU neutral input.

Pins 5–7 aren't on the range-switch page.

**T3** (gearbox side):
- 1 WL = N;
- 2 WR = R;
- 3 GW = P;
- 4 YR = common;
- 8 W = D;
- 9 LW / 10 L = reverse;
- 11 BW / 12 BY = starter.

### Inhibitor switch T7
![T7 every pin](diagrams/T7-inhibitor-switch-plug.png)

### Gearbox main plug B11 (car side) / T4 (gearbox side), 20-pin
![B11 every pin](diagrams/B11-T4-gearbox-main-plug.png)

It carries the 4EAT's solenoids and speed sensors (T4 gearbox-side colours are in the drawing). After the swap it isn't used.

### Rear speed sensor AT4, and the automatic shifter plug B117

**B117 is the AT shifter's 10-pin plug.**

Shift lock and P switch, both to the body module (WI-75):
- 3 R: shift-lock solenoid feed from BIU D12;
- 4 B: solenoid ground;
- 1 LY: P-range switch to BIU C4;
- 2 BY: P switch ground.

Sport-shift switch, to the TCM (WI-73):
- 7 OrB: sport mode;
- 5 W: shift up (+);
- 9 Sb: shift down (−);
- 6, 8, 10 BY: grounds.

**After the shifter comes out**, on the harness side:
- keep a load across **3–4** in place of the shift-lock solenoid;
- **1–2** closed means the body module sees P.
![AT4](diagrams/AT4-rear-speed-sensor.png)
![B117](diagrams/B117-sport-shift-switch.png)

### ECU plug C (B136), all 35 pins
![ECU plug C every pin](diagrams/ECU-plug-C-B136.png)

**Pins that matter for the swap:**
- **25:** clutch switch input (0 V with the pedal down).
- **31 WR:** neutral input (0 V in P/N).
- **15:** AT/MT identification. Leave it alone.
- **27 R / 35 L:** the ECU's CAN-H / CAN-L.
- **16 VR:** SSM K-line.
- **20 BL:** starter relay drive.
- **32 WB:** key START.

Colours for 28 of the 35 pins come from the turbo engine wiring pages (WI-44 to WI-59). They were matched by position and spot-checked by eye on WI-49. Pins 5, 10, 13, 14, 15, 19 and 30 have no wire on those pages.

### OBD port B40, every pin
- 6 R CAN-H;
- 14 L CAN-L;
- 4 BW chassis ground;
- 5 B signal ground;
- 7 VR K-line;
- 8 GY ignition (F/B fuse 4);
- 16 W +12 V battery (M/B fuse 13).

The others aren't used.

### How a factory manual car does it (2015 STI manual)

![6MT switches](diagrams/6MT-gearbox-switches.png)

**The 6MT gearbox plug T9 / B128:**
- **2–5:** neutral switch, under 1 Ω in neutral only. It's the brown plug on the gearbox.
- **3–6:** back-up light switch, through the gray T1 plug (pins 1 G/W and 2 G). Car side, pin 3 V is ignition from F/B fuse 18 and pin 6 Br goes to the lamps.
- **1–4:** DCCD coil.

**The STI clutch-start switch (B106)** breaks the starter relay coil feed. On our 2010 Forester the same job is done by a clutch switch across **T3 pins 11/12**, in the starter solenoid feed. Because that's the same WR wire as the ECU neutral input (B136-31), the ECU reads "neutral" whenever the clutch is pressed.
