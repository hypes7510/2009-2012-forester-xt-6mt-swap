# B2 · Forester pulse relay bench board

Open `Gateway-Codex-B2/gateway_carrier.kicad_pro` in KiCad 10.0.8. The sibling folder Gateway-v2-review contains the [circuit review](../Gateway-v2-review/REVIEW.md), the gate model and the source snapshot for reproducibility. The **source-r2** folder is the input, not the 14-pad board. No production outputs or firmware are included. **The B1 constant-level test program is incompatible with B2.**

[Front](reports/B2-top.png) · [Back](reports/B2-rear.png) · [Coordinates](reports/probes.csv) · [Net comparison](reports/net-comparison.txt) · [ERC](reports/erc.json) · [DRC with refill](reports/drc.json) · [DRC after reopening](reports/as-saved.json)

### Scope

Claude's rerouted v2 with the closely grouped pump components is the baseline. All 150 original footprints retain their placement, rotation, values and pad nets. The 1,736 original track segments and vias are preserved. B2 adds 11 short track segments and 14 unpopulated copper probe pads. There are no new vias, paste openings or parts to solder. Crowded references are on F.Fab. Refilled and reopened checks reported zero violations, unconnected items or schematic parity issues under the project settings.

| Side | Points | Signals |
|---|---|---|
| Rear | TP01–03 | GP2 pulse command, K1 coil positive and negative |
| Rear | TP04–05 | Main RUN and backup ALIVE at main |
| Rear | TP06, TP11, TP12 | Ground |
| Rear | TP07–08 | Main and backup 3.3 V |
| Rear | TP09–10 | Main and backup heartbeat TX |
| Front | TP13 · 1.5 mm | QG, the MOSFET gate, with a 2.63 mm connection from R15 |
| Front | TP14 · 0.9 mm | PUMP_A, labeled PA, directly on the existing C48 to D15 trace |

Use a high-impedance probe on the pump. A 1 MΩ input in parallel with R15 reduces the nominal resistance by about 9%. Neither coil terminal is a ground reference. Physical testing is still required for timing, pickup and both relay contacts. The independent transmitter inhibit discussed in the review has not been implemented. Keep testing on an isolated fixture.

### Identification and regeneration

- Source PCB SHA-256 `C5621EEF16401C28BDDBCB74063CDE2F81FB53FE52D846686467657341121544`
- B2 PCB SHA-256 `B1807662A1B89AE1D5399AFB84D0B381D71F766EFEB1E7A4F3E960060C6FB3B0`

The optional Python script derive_b2.py rebuilds from the frozen sibling snapshot and overwrites B2 board and schematic edits. Use a fresh copy. Regeneration may assign fresh object IDs. After rebuilding, run the following in B2. The v2 isolation rules intentionally exclude probes. B2's verify_nets.py checks every baseline netlist pin and explicitly allows only the intended probe pins on the four pulse nodes.

```powershell
kicad-cli sch erc --format json -o reports/erc.json gateway_carrier.kicad_sch
kicad-cli sch export netlist -o reports/gateway_carrier.net gateway_carrier.kicad_sch
python verify_nets.py
kicad-cli pcb drc --schematic-parity --refill-zones --save-board --format json -o reports/drc.json gateway_carrier.kicad_pcb
kicad-cli pcb drc --schematic-parity --format json -o reports/as-saved.json gateway_carrier.kicad_pcb
```
