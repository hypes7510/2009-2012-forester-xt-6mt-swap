# JLCPCB order sheet: gateway carrier v1

**Status:** prepared only. Nothing has been uploaded, quoted, carted or ordered.
- **Upload the file only after the owner's KiCad review**, and after the laptop chats have seen the layout fix.
- The owner creates the JLCPCB account and pays. Claude never enters passwords or payment details.

## Live quote (2026-12-12)
The Gerbers were uploaded to the quote page in the owner's Chrome. No account, no cart, nothing ordered.

JLCPCB detected "2 layer board of 104x180mm". Settings: 5 boards, FR-4, 1.6 mm, green, LeadFree HASL, 1 oz, tented vias.

| Item | Price |
|---|---|
| Engineering fee | $4.00 |
| LeadFree HASL | $1.50 |
| Boards (5) | $9.10 |
| **Boards total** (2-day build) | **$14.60** (web; "from $12.60" in their desktop app) |
| 24-hour build instead | +$7.60 |
| Stencil (top only, no frame, 380×280 mm) | +$7.22, which makes it $21.82 |
| Shipping, UPS Express Saver (DDP: duties paid), 2–4 business days | $25.08 boards only; $36.20 with the stencil (the stencil is heavy) |
| **Total to the door** | **about $40** boards only; **about $58** with the stencil |

The page also offered coupons ("Save $20.00 / Save $15.00"). Their conditions weren't checked.

## File to upload
`out/gateway_carrier_gerbers_DRAFT.zip`. It holds the Gerbers for F/B copper, mask, silk and paste, the edge cuts, and separate PTH/NPTH Excellon drill files. JLCPCB reads KiCad's files directly.

## What to pick on the quote form

| Setting | Choose | Why |
|---|---|---|
| Base material | FR-4 | standard |
| Layers | 2 | the board is 2-layer |
| Dimensions | 180 × 104 mm | the form reads this from the Gerbers; check it |
| Quantity | 5 | their minimum; costs about the same as fewer |
| Product type | Industrial/Consumer electronics | standard |
| Different designs | 1 | |
| Delivery format | Single PCB | no panel needed |
| PCB thickness | 1.6 mm | standard; right for the screw terminals and sockets |
| PCB colour | Green | cheapest and fastest; other colours can add a day |
| Silkscreen | White | |
| Surface finish | **LeadFree HASL** | fine for a 0.65 mm SSOP; ENIG (flatter, gold) costs more and isn't needed |
| Outer copper weight | 1 oz | power tracks are sized for 1 oz |
| Via covering | Tented | |
| Min via hole / diameter | 0.3 / 0.6 mm (defaults are fine) | the board uses 0.3 mm drill, 0.6 mm vias |
| Board outline tolerance | ±0.2 mm (regular) | |
| Confirm production file | No (Yes adds a small fee and a day) | |
| Mark on PCB / order number | "Remove mark" costs extra; the free option prints their number somewhere small | cosmetic |
| Castellated holes, edge plating, impedance | No | |

### Optional: solder-paste stencil (about $7–10)
Recommended for hand assembly of the four SSOP-28 CAN chips.
- Order a stencil **for the top side only** (all surface-mount parts are on top), without a frame.

### Assembly
- **Don't** choose PCB assembly. The MCP251863T-E/SS isn't in LCSC/JLCPCB stock (0 on 2026-12-11), so the plan is bare boards plus hand assembly.
- Parts come from DigiKey, Mouser or Newark; see `out/gateway_carrier_bom.csv`. The BOM lists Q2 and R16–R18 as DNP: **don't buy or fit them**.

### Shipping
- **DHL or FedEx Express:** about 3–5 days after the boards are made (1–2 days), so about a week door to door.
- **Economy/Global Standard:** cheaper, 2–3 weeks.
- Import duties may apply.

## Does the board fit JLCPCB's standard 2-layer limits?
Yes, checked against the design rules used on the board:

| Rule | Board | JLCPCB standard limit |
|---|---|---|
| Track width | 0.20 mm signal, 0.40 mm power | ≥ 0.127 mm |
| Clearance | 0.22 mm | ≥ 0.127 mm |
| Smallest drill | 0.3 mm (vias) | ≥ 0.2 mm (0.3 mm free) |
| Via pad | 0.6 mm | ≥ 0.45 mm |
| Copper to board edge | pour 0.5 mm in | ≥ 0.3 mm |
| Silkscreen text | 0.9–1.5 mm labels; a few small pin labels on the Pololu socket footprint print faintly | ≥ 0.8 mm recommended |

## Before pressing "order"
1. The owner looks at the board in KiCad: `gateway_carrier.kicad_pro`.
2. Decide whether the board should **shrink**: there's empty space left and bottom. This depends on the space measured by the pedal.
3. Rename the zip without "DRAFT" once it's approved.
