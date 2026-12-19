# Gateway hardware: Gen 1 and Gen 2 boards

The box this project is building sits in the CAN line between the car and the TCM. It does in hardware what the laptop gateway does today: pass frames through, mirror the TCM, or stand in for it. A relay bypass drops it back to stock wiring whenever it's off or faulty.

Both boards are **KiCad** projects. Every board is generated from Python scripts in `gen/`, then checked: ERC, DRC, a spec checklist and layout distance checks.

**Neither board has been built yet. They're drafts: review them before ordering.**

---

## Gen 1: `gateway-pcb-v1/`

![Gen 1 board, top](gateway-pcb-v1/out/board_top_3d.png)

**What it is**
- The first carrier board (2026-12-11/12).
- **180 × 104 mm, 2 layers.**
- **Two drop-in Raspberry Pi Pico 2 boards:** a main one and a backup.
- **Four CAN channels:** A = car, B = TCM, C = backup, D = spare.
- **CAN parts:** Microchip **MCP2518FD** controllers and NXP **TJA1051T/3** transceivers.
- **Relay bypass:** Panasonic TQ2 relay.
- **Power:** a Pololu D36V28F5 regulator socket, input TVS protection, and its own ground wire to a body bolt.
- **Extras:** STBY pull-ups, a "6MT fitted" DIP strap, and spare 12 V inputs.

**Files**
- KiCad project: `gateway_carrier.kicad_pro`, `.kicad_sch`, `.kicad_pcb`.
- Generator scripts: `gen/`.
- Manufacturing outputs, all in `out/`:
  - Gerbers and drill files (`out/fab/`, `gateway_carrier_gerbers_DRAFT.zip`);
  - JLCPCB BOM and CPL (`out/jlc/`);
  - schematic PDF;
  - 3D renders.
- Notes: `BOARD-REVIEW.md`, `INSTALL-WIRING.md` (how it goes in the car), `COST-COMPARISON.md`, `JLCPCB-ORDER.md`.

**Status:** routed, ERC/DRC clean, reviewed. Replaced by Gen 2 before ordering.

---

## Gen 2: `gateway-pcb-v2/` (v2f-P+RP, current design)

![Gen 2 board, top](gateway-pcb-v2/out/board_top_3d.png)

**Same core as Gen 1:** two Pico 2s, MCP2518FD + TJA1051. Changes after a long three-way review:

- **Relay pulse-drive hold.** The bypass relay only stays closed while the main Pico keeps toggling a pin. If the firmware hangs, the relay drops and the car goes back to stock wiring.
- **Hardware CAN-transmit inhibit.** The transceivers can't transmit unless that same "alive" signal is present.
- **Supervisor chips** (TPS3824) on both Picos.
- **Reverse-polarity protection** (P-FET ahead of the fuses) with a red warning LED, plus a 33 V input TVS.
- **ESD protection** on every connector, with flow-through routing.
- **19 rear test pads** for bench testing with a meter.
- **Automotive-grade parts** where available. Crystal keep-outs and Pico hold-down holes.

**Files:** the same layout as Gen 1. The reviews and buy lists are in this folder:
- `REVIEW-CLAUDE-20261217.md`, `PARTS-REVIEW-20261217.md`, `RELAY-PULSE-DRIVE.md`;
- `BUY-LIST-v2fP-RP-20261217.md`.

**Status:** passed review for a **bench prototype**. Not cleared for the car until crank, load-dump and reverse-battery tests pass. Not ordered yet: the laptop gateway is being proven first.

---

## Other folders

- `gateway-plans-20261211/`: the first drawings and the concept, wiring and parts pictures.
- `codex-variants/`: design variants and reviews from the second AI (Codex):
  - test-pad version `Gateway-v2f-Probe`;
  - B1/B2 bench variants with firmware sources;
  - the original snapshot;
  - review copies.

## Wiring it into the car

The TCM's CAN pair is cut at connector **B55** at the TCM: pin 18 is CAN-H (red), pin 17 is CAN-L (blue).

- **The laptop rig today:** the cut ends are joined with wire taps into a DPDT bypass switch.
  - Harness ends go to STOCK.
  - TCM ends go to COMMON.
  - The LAPTOP side goes to the TCM-side CAN adapter's 3-pin terminal.
- **For the box,** the same cut can optionally end in a Deutsch DT plug: 1/2 harness, 3/4 TCM, with a 1↔3 / 2↔4 loop-back plug.

See `../docs/wiring/CONNECTORS-AND-PINOUTS.md` (with drawings) and `gateway-pcb-v1/INSTALL-WIRING.md`.
