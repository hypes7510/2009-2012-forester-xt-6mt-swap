# TCM plugs B54 / B55: owner photos 2026-12-12

24 photos (01–24) of the two white TCM harness plugs under the driver's dash. They were taken with the plugs unplugged from the TCM.

The reference is `FSM_4AT-diag-12_B54_B55_faces.png`: factory manual page 4AT(diag)-12, which draws the TCM's own connector faces "TO B54" and "TO B55".

## What the drawing says
Both are **35-way**: one row of big power terminals plus three rows of small signal terminals.

| Plug | Big-terminal row (as drawn) | Signal rows |
|---|---|---|
| **B54** (power, grounds) | **7 big**: 7 6 5 4 3, gap, 2 1 | 19–8 · 27 26 / 25 24 / 23–20 · 35 34 / 33 32 / 31–28 |
| **B55** (sensors, **CAN**) | **6 big**: 6 5, gap, 4 3 2 1 | 16–7 · 27–17 · 35–31, gap, 30 29 28 |

**Telling them apart:**
- The plug with **7 big cavities in one row** (5 + gap + 2) is **B54**. In photos 04, 05 and 13 it's the plug with the big row along one edge.
- The other one, with **6 big** (2 + gap + 4), is **B55**.

**CAN on B55 (factory: 18 = CAN-H red, 17 = CAN-L blue):**
- In the drawing, 18 and 17 are the **last two cells of the third row**, and **17 is the corner cell** that sticks out past the row above.
- The drawing shows the TCM's face. **On the harness plug's face it is mirrored**, so 17 and 18 sit at the *opposite* end of that row.
- **Never trust position or colour alone:** prove them with the meter. OBD 6 ↔ the B55 cavity ≈ 0 Ω is CAN-H (18). OBD 14 ↔ ≈ 0 Ω is CAN-L (17).

## Plug-in adapter: is it possible?
The harness plugs are female housings. Their mating halves are **PCB headers soldered inside the TCM**, which are not sold as in-line connectors. A no-cut plug-in adapter therefore needs donor parts:
1. A **donor B55 harness plug** with pigtail (junkyard SH Forester or Impreza 4EAT harness). It plugs into our TCM.
2. A **donor 4EAT TCM** (used or dead): its B55 header, cut out on a strip of its board, takes the car's B55 plug.
3. Wire 33 cavities straight through. Route 18/17 out to the box: car side → J2-1/2, TCM side → J2-3/4.

**Simpler no-cut option:**
- De-pin cavities 17/18 from the car's B55 plug.
- Use the donor pigtail's own terminals for new wires into 17/18 (J2-3/4).
- Splice the two original wires to J2-1/2 through a small connector.
- To reverse it, push the original terminals back in. This needs only the donor B55 pigtail and a terminal extraction tool, not a donor TCM.

**Fallback:** cut + DT plug + loop-back plug, as in the install guide.

No housing part number is readable in these photos. A close-up of the plug's sides and back under good light may show one.
