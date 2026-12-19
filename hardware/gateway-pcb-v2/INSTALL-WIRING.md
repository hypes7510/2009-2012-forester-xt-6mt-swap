# Gateway box: where it connects and how to fit it (carrier v1, DRAFT, rev 2026-12-12)

The board is not built yet. This is the plan for when it is.
- Pin facts come from `tcu_findings.md` (factory diagrams WI-71/72/74, WI-169) and the fork session's FSM check.
- Wire colours are at the TCM end and can change further along the harness. **Check every wire with a meter by cavity number, not by colour.**
- Revised after review 2 (laptop chat setup, 2026-12-12). Its items are marked [R2-n] below.

## The connections

| Box terminal | Goes to | Wire |
|---|---|---|
| **J2-1 CAR_H** | CAN-H, **harness side** (toward ECM/VDC/OBD) | B55-18, red |
| **J2-2 CAR_L** | CAN-L, **harness side** | B55-17, blue |
| **J2-3 TCM_H** | CAN-H, **TCM plug side** | B55-18, red |
| **J2-4 TCM_L** | CAN-L, **TCM plug side** | B55-17, blue |
| J2-5 | Shield drain, only with shielded cable. Connect it at the box end only. | — |
| **J1-1 +12 V** | **Preferred:** an add-a-fuse in **fuse No. 12**, the IG source of B54-1 [R2-3]. Alternative: a solder tap on B54-1 (green/blue) with a 2 A inline fuse near the tap. | 20 AWG |
| **J1-2 GND** | Its **own ring terminal on a body ground bolt**. Not the TCM's grounds, which run through the AT harness. | 18–20 AWG |
| J3 (v2f-P: **2-pole**, 1x4 header) | FORCE BYPASS. Pins **1-2** carry the relay coil supply, pins **3-4** carry the main Pico's transmit-enable. **Both pairs open = relay can't pull in (car stock) AND main channels A/B/D silent.** Use a **2-pole (DPST/DPDT) lid toggle** wired to both pairs, or two jumpers (Sullins SPC02SYAN). **Channel C (backup) is NOT silenced by J3**: it has its own pulse gate, so keep **F2 out** unless the backup is meant to run. **Open or close J3 only with the key off.** Opening pins 1-2 cuts the coil at once, skipping the relay release delay, and two jumpers or a switch may not break 3-4 at the same instant. Doing it with the key on can let the TCM rejoin the car while a main channel can still transmit (Codex final review). Closing it with the key on can enable transmit before the relay contacts settle. | box lid 2-pole toggle |
| J4 | Spare CAN D. Leave it empty. | — |
| J7 IN1 | **Reverse**, after the swap: tap the **lamp side** of the 6MT reverse switch (T3 pins 9/10 per CAR_STEPS), which is 12 V in reverse. Before the swap, leave it empty. | 22 AWG |
| J7 IN2 | Spare. **Do NOT tap the ECM's neutral wire.** It's a ground-switched ECM input with the ECM's own pull-up, so J7's divider would load it and misread it. The stand-in reads neutral from CAN instead (0x412 b5) [laptop chat]. | — |
| SW5 | "6MT FITTED". **Leave OFF while the automatic is fitted.** Turn ON only after the swap. | — |

**Board settings:** termination DIP A **off**, B **on**, C **off**, D **off**. Fuse **F2 out** until the backup Pico's program is proven on the bench.

**Why the termination is set this way:**
- The car's terminators are in the ECM and the VDC unit; the TCM has none.
- Relay off: the car bus is unchanged at 60 Ω.
- Relay on: the car side keeps its two ends, and the short TCM side gets channel B's 120 Ω.

## How it works
- **Relay off** (key off, box dead, J3 open, the main Pico stopped pulsing GP2, or the supervisor holds it off): J2-1 is joined to J2-3 and J2-2 to J2-4 through the relay's NC contacts (TE IM03TS pins 3-2 and 6-7). The TCM is wired straight to the car exactly as stock. Main channels A/B/D are hardware-silenced. Channel C can only transmit if the backup Pico is powered AND pulsing GP9 AND driving its STBY low.
- **Relay on** (main Pico pulsing GP2 at 2-5 kHz, supervisor released, J3 closed): car ↔ channel A ↔ Pico ↔ channel B ↔ TCM.

## OWNER DECISION before any work: cut or de-pin? [R2-1]
**DECIDED 2026-12-12 by the owner: option (b), cut + Deutsch DT plug + loop-back plug. This is "probably best for testing".**
- This is the owner's explicit OK to make the one CAN cut at B55, an exception to the CAR_STEPS no-cut rule for these two wires only.
- Before cutting, prove B55-18 (CAN-H) and B55-17 (CAN-L) with the meter to OBD 6/14.

**The DT joint (4-way, matches J2's order):**

| DT pin | Wire | Box end |
|---|---|---|
| 1 | CAN-H, **harness side** (toward ECM/VDC/OBD) | J2-1 CAR_H |
| 2 | CAN-L, harness side | J2-2 CAR_L |
| 3 | CAN-H, **B55 plug side** (TCM) | J2-3 TCM_H |
| 4 | CAN-L, B55 plug side | J2-4 TCM_L |

**Parts:** look up before buying; nothing is ordered.
- Car side: **DT04-4P** receptacle with **W4P** wedgelock. Both cut pairs end here.
- Box cable: **DT06-4S** plug with **W4S** wedgelock.
- **Loop-back "stock" plug:** a second DT06-4S + W4S with two short jumpers, **1↔3 and 2↔4**. Plugged in, the car is exactly stock.
- Size 16 solid contacts (pins for the DT04, sockets for the DT06) rated for the wire gauge. The car's CAN wires are thin (about 0.35–0.5 mm²), so pick contacts that grip that size. Also: the matching crimp tool, and seal plugs for any unused cavity.
- Keep the twisted pairs short, cut 10–15 cm from B55, and stagger the two cuts.

**Before the decision, the options were:**
1. **First choice: a plug-in adapter.** It plugs between the B55 harness plug and the TCM with nothing cut or de-pinned.
   - Possible only if the in-line mating half of B55's connector can be bought, or salvaged from a junk harness or a dead TCM.
   - The **B55 photo** (CAR_STEPS item 10) gives the connector family and decides this.
2. **Fallback: cut + DT plug + loop-back plug**, option (b) below. The owner has said a cut is likely and acceptable.

**From the owner's B54/B55 photos** (2026-12-12; `photos\B54_B55_connectors_20261212\README.md`):
- Both TCM plugs are 35-way female housings. Their mating halves are PCB headers inside the TCM, which are **not sold as in-line parts**.
- So the full plug-in adapter needs a **donor TCM** (its B55 header) plus a **donor B55 harness pigtail**.
- The easier no-cut route needs **only the donor B55 pigtail**:
  - de-pin 17/18;
  - put new wires into 17/18 using the donor terminals;
  - splice the original two wires to J2-1/2 through a small plug.
- Telling them apart: **B54 has a row of 7 big cavities** (5 + gap + 2). **B55 has 6** (2 + gap + 4).
- CAN-H 18 and CAN-L 17 sit at one end of B55's third row (the factory drawing shows the TCM face, so they are mirrored on the plug). **Prove them with the meter to OBD 6/14.**

CAR_STEPS says: *"Don't cut anything on the CAR side of B11/B12, B54/B55 or the shifter plug."* The two laptop chats preferred (a) de-pin.

- **(a) No cut (keeps that rule).**
  - De-pin cavities 17 and 18 from the B55 harness plug.
  - Splice the harness wires to J2-1 and J2-2.
  - Fit new wires with matching terminals into B55-17/18 for J2-3 and J2-4.
  - To reverse it, put the original terminals back.
  - This needs the B55 terminal part number, from a **photo of B55 (CAR_STEPS item 10, not taken yet)**.
- **(b) Cut (only with your explicit OK).**
  - Cut 10–15 cm from the B55 plug.
  - A 4-pin **Deutsch DT plug in the cut and a "stock" loop-back plug (1↔3, 2↔4) are REQUIRED**, so the car can go back to stock in seconds.

## Steps

### 1. On the bench (before the car)
1. Set the DIPs as above, take F2 out and open J3.
2. With **no power**, meter:
   - J2-1 ↔ J2-3 and J2-2 ↔ J2-4 **≈ 0 Ω**: the relay's stock path.
   - J2-1 ↔ J2-2 **open (> 10 kΩ)** and J2-3 ↔ J2-4 **open (> 10 kΩ)**. That proves no terminator reaches the car bus in bypass [R2-10].
3. Power J1 from a current-limited 12 V bench supply. Check that 5 V is on the main Pololu, the main LED is alive and the relay LED is off.
   - **Reverse-polarity check (do it once, on the bench):** swap the two J1 wires with the supply limited to 50 mA. The **red LED D19 ("RED LED = 12V SWAPPED") lights**, nothing else powers up, and **both fuses stay good**. Put the wires back the right way: D19 goes dark and the board starts normally.
4. Once firmware exists: run both Picos through a **cold-crank profile** (12 → 6 V for about 20 ms, then 8 V for 1–2 s). Neither may reset or drop a frame [R2-5].
5. Until firmware is written and reviewed, the box is only ever fitted with **J3 open**: a passive box that can't change anything.

### 2. Before touching the car
1. **Measure the space** at the TCM, driver-side lower dash by the brake pedal (FSM 4AT-60). The box will be about 200 × 125 × 45 mm [R2-2].
2. **Take the B55 photo** (CAR_STEPS item 10). It confirms the location and the cavities, and gives the terminal part number if you choose de-pinning.
3. **Do not disconnect the battery.** That wipes the ECU's learned values, the same as the Reset ECU you don't want repeated. **Key off and out, plus fuse No. 12 pulled while you wire the power tap,** is enough for this work [R2-4, fork]. If a disconnect is ever planned anyway, decide that beforehand.

### 3. Prove the wires (key off and out)
1. **First in-car step:** meter **OBD pin 6 to pin 14 ≈ 60 Ω**. This baseline has not been taken yet.
2. From the back of B55 (plug fitted):
   - B55-18 ↔ OBD 6 ≈ 0 Ω: that's **CAN-H**.
   - B55-17 ↔ OBD 14 ≈ 0 Ω: that's **CAN-L**.
   - Use cavity numbers. Other wires are red or blue too.
3. Power source:
   - Fuse 12 / B54-1 must show 12 V **with the key on only**, and still be there **while cranking**.
   - After the swap, recheck it still gives IG with B11 unplugged [R2-3].

### 4. Mount and connect
1. **Mounting [R2-2]:**
   - Bolt the box down.
   - Keep it clear of pedal travel, the steering column and the driver's feet. Nothing may be able to drop behind the pedals.
   - Tie off every cable run.
   - Keep both Picos' USB and BOOTSEL reachable without opening the box, and the LEDs visible [R2-9].
2. Keep both CAN runs short (≤ 25 cm each way) and use **twisted pair** (20–22 AWG, about one twist per 25 mm).
3. Join the wires the way you chose above (de-pin or cut + DT). Harness-side red → J2-1, harness-side blue → J2-2, plug-side red → J2-3, plug-side blue → J2-4.
4. Solder and heat-shrink any splices. No Scotchlok / T-tap connectors on the CAN wires.
5. Power:
   - Fit the add-a-fuse in fuse 12 (or the B54-1 tap with its 2 A fuse) → J1-1.
   - J1-2 → a clean body bolt (bare metal, star washer).

### 5. Check before the key goes on
1. Box connected, key out. **OBD 6–14 must still read ≈ 60 Ω.**
2. **OBD 6 ↔ B55-18 ≈ 0 Ω** and **OBD 14 ↔ B55-17 ≈ 0 Ω**, measured through the box's relay.
3. Key on, engine off. Check:
   - No new warning lights.
   - The cluster shows the gear letter.
   - The box powers up and the relay LED stays **off**.

### 6. Passive-box acceptance (J3 open) [R2-8]
- Run a listen-only capture with the logger through key-on, engine start and a short drive. Expect:
  - 0 error frames except at key-off (a few at key-off are normal);
  - every ID present at its normal rate;
  - **0x601 b0 = 08** and **0x411 b7 = 04** the whole time.
- Read the TCM's own codes (TCU over SSM or a scan tool), as well as the ECU's [R2-7].
- This proves the longer TCM stub works at 500 kbps. With J3 open the car is stock, so starting the engine doesn't break the "no engine runs without the TCM" rule.

### 7. After the 6MT swap: what changes [R3-15, R3-16]
- **Relay off / J3 open no longer means "stock". It means the BACKUP Pico is the TCM:** NC joins the car to channel C, which is already sending.
- The **loop-back "stock" plug is a pre-swap tool only.** After the swap it means no TCM at all (U0101).
- **Keep B54/B55 and fuse No. 12 in the harness.** The box's key-on feed comes through B53.
- **Shorten or remove the J2-3/4 pigtail** to the now-empty TCM plug. With K1 off it is a dead-end stub on the car bus.
- Recheck that fuse 12 / B54-1 still gives IG with B11 unplugged.
- Keep both CAN runs ≤ 25 cm each way.

### 8. Later, not now
- Closing J3 (the relay can switch) only happens after: firmware tested on the bench, the three-chat review agreed, and **your go-ahead**.
- Switch K1 before cranking, never mid-drive [R2-7].
- The firmware releases K1 on purpose, between frames, as soon as the 12 V sense sees IG fall [R2-6].
- Any transmit with the engine running needs your explicit go-ahead.
- Candidate CAN signals never feed a transmitter until you and both sessions confirm them.
- After each gateway test: 0x601 b0 = 08 and 0x411 b7 = 04 all the way through, then read the TCM codes and the ECU codes [R2-7].

## 12 V input protection (added 2026-12-17)
- **Q11 (Vishay SQD40P10-40L, 100 V P-FET)** sits in the +12 V line ahead of both fuses.
  - Right way round: it is fully on (about 10 mV drop), so no cranking headroom is lost.
  - Wires swapped: it is off and nothing downstream sees the reversed voltage. **The fuses do not blow** (tested up to a reversed 24 V jump start).
- **Red LED D19** sits ahead of Q11, so it lights only when the J1 wires are swapped. Fix the wiring and it goes out; nothing needs replacing.
- **D21 (bidirectional TVS)** at the input clamps fast negative spikes from the car before they reach Q11. It does not conduct on a reversed hookup.
- Caveat (Codex): a reversed J1 is only fully protected if no other ground or 12 V path exists. J2/J4/J7 share the board ground; don't connect them to chassis or 12 V anywhere else.