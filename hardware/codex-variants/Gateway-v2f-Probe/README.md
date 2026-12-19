# Forester XT · v2f desk reference

> **Archived December 17.** The final prototype is [v2f-P 880B2810](../Gateway-v2f-P-880B2810/index.html). Both layouts below predate its parts and relay changes. Use this folder only for historical comparison.

**Use the [front pad finder](meter/index.html) with the owner's current v2f board.** It identifies 38 existing locations. The [CSV](meter/meter.csv) gives part, pin, pad size and front-view coordinates. TP01–TP14 in this guide cross-reference signals from B2. The original v2f has no dedicated TP footprints. Assembly can cover parts of a land. The guide does not certify physical probe clearance.

The owner plans one board. The optional v2f-P design here is a separate CAD copy for review. Nothing has been manufactured, ordered, flashed or tested on hardware. The older v1 cart and B1/B2 copies remain separate.

## Identifying the board

| File | SHA-256 |
|---|---|
| [Frozen v2f after the label change](baseline/gateway_carrier.kicad_pcb) | `0EFF5AB87AD0E6012DA3F7B5FA5B276A5B90088157A043FE9F58D173DF6503E7` |
| [Optional v2f-P with probes](gateway_carrier.kicad_pcb) | `4886914680CE293FD10D7F6F9265C7727A49FAC1DEAE4E083E7869F45586EA39` |

The source schematic title still reads v2d. Use the board hash. The v2f-P title identifies the derivative. The drawing and parts list still need normal assembly review. In the source exports, J3 and J6 appear in the board BOM and are absent from the Mouser hand-solder CSV. J6 is spare. J3 is the two-pole bypass connection. Check whether its header and links or switch are already on hand before relying on that CSV.

## What a desk test can establish

- **The original laptop test can give a false positive for forwarding.** In `laptop_gateway/gateway.py` near lines 585–636, the adapter test checks the received ID and data lists. A closed stock bypass can satisfy both comparisons with zero forwarded frames. Error frames are skipped and the check has no per-frame receive deadline.
- **Separate bypass and split-path evidence.** On an isolated fixture, the bypass result is a baseline. A later firmware test should demonstrate that delivery depends on the gateway in each direction. For example, a uniquely tagged test stream should disappear during an intentional forwarding pause with the paths still split, then resume. Check actual successful transmit completions, errors and timing separately. Count attempted sends separately from completed sends. A fault or a stall must still drop the relay. This test capability has yet to be implemented.
- **Account for termination in both states.** With a 120 Ω terminator in each adapter, the v2f legend's A off, B on, C off arrangement can give the joined bypass two end terminations while leaving split A with only one. Check the actual fixture topology. [TI's standard CAN termination diagram](https://software-dl.ti.com/jacinto7/esd/processor-sdk-rtos-j721s2/11_02_00_06/exports/docs/pdk_j721s2_11_02_00_15/docs/userguide/j721s2/faq/faq_can.html) explains the two ends.
- **J3 does not disable backup channel C.** Pins 1–2 interrupt the coil supply. Pins 3–4 interrupt main transmit permission. U6, R79 and Q6 independently control access to U22 pin 8. A powered backup with valid pulses and a low standby command can transmit on the TCM side even in bypass. Keep the F2-out condition in context and account for any other backup power. An open J3 alone is insufficient evidence of silence.
- **Timing is unresolved.** The meter can show a stable level. A reading on a toggling WDI input cannot establish its low level. Pico output timestamps cannot establish the levels at U20–U23 pin 8 or when the relay contacts moved. [NXP TJA1051 §7.1.2](https://www.nxp.com/docs/en/data-sheet/TJA1051.pdf#page=5) identifies high S as silent. Loss of coil power at J3 or the main 5 V supply bypasses the QR delay. Inhibit before contact motion, contact bounce, autonomous recovery, supply faults and thermal behavior remain unverified. A one-hour screen cannot provide vehicle approval.

## Optional v2f-P

[Rear view](reports/rear.png) · [Front view](reports/front.png) · [Rear pad coordinates](reports/probes.csv) · [Comparison](reports/net-comparison.txt) · [Reopened DRC](reports/as-saved.json) · [ERC](reports/erc.json)

All 19 rear pads are 1.5 mm, with no paste, BOM or pick-and-place entries. TP01–TP14 retain B2 signal numbering. TP15–TP19 are TXEN_M, QR, QG_B, TXEN_B and RSTH_M in that order. PA means PUMP_A. EN M and EN B mark transmit permission. These are upstream of the actual transceiver S pins. The rear view is mirrored horizontally relative to KiCad top coordinates. The CSV includes both X values.

KiCad 10.0.8 found 0 ERC issues, 0 DRC errors, 0 unconnected items and 0 schematic mismatches after refill and reopen. All 175 source silkscreen and text warnings remain, matched by type and affected item. Some reference labels can be clipped or overlap. All 185 original footprint blocks, 588 original pin assignments and 2,284 original tracks and vias are preserved. The variant adds 19 probe pads, two vias on QG and PUMP_A, and four short tracks. Ground pours were refilled. Extra copper can change parasitics. The physical behavior of this derivative has not been validated.

### Reproducibility

Run in a working copy with KiCad 10.0.8 and Python 3.10 or newer. The generator replaces the derivative files and uses only the frozen source here. The generated PCB must be refilled. KiCad may assign fresh internal IDs on regeneration.

```powershell
python meter/generate.py
python derive_v2f.py
kicad-cli pcb drc --schematic-parity --refill-zones --save-board --format json -o reports/drc.json gateway_carrier.kicad_pcb
kicad-cli pcb drc --schematic-parity --format json -o reports/as-saved.json gateway_carrier.kicad_pcb
kicad-cli sch erc --format json -o reports/erc.json gateway_carrier.kicad_sch
kicad-cli sch export netlist -o reports/gateway_carrier.net gateway_carrier.kicad_sch
python verify_nets.py
```
