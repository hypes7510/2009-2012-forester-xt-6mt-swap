# 2010 Forester XT project handoff

Gateway updated December 17, 2026 (Pacific). Other project notes reviewed December 16. Physical progress is last reported. Check for newer laptop results before assuming an item is still open.

## Final prototype · v2f-P · 880B2810

The final board is in `N:\subie 6speed\gateway_pcb_v2`. Read the last **ESD flow-through FIXED** and **FINAL v2f-P** entries of `PARTS-REVIEW-20261217.md`. The verified PCB SHA-256 is `880B28101DBAF0F2771C577DA9A08A9AB84317F8D0561528F0D4F90BF330A909`. Earlier v2f-P layouts 827ED879, 8FD13B9D and 48869146 and the plain v2f layout 0EFF5AB8 are superseded. The earlier local copies remain available.

The final read-only review found no blocker to ordering a prototype. Nothing ordered. Vehicle deployment still requires bench validation. No physical test or firmware deployment was reported. The owner plans one board and about an hour of isolated desk screening with 12 V, two CAN adapters, laptop, meter and Pico timing.

- [Current probe finder](Gateway-v2f-P-880B2810/index.html) · [One-page rear list](Gateway-v2f-P-880B2810/Rear-probes-880B2810.pdf) · [Coordinates](Gateway-v2f-P-880B2810/meter.csv). The 19 rear pads retain their 827ED879 positions. The 52 front locations include the updated C55 and C56 positions, C53 and C54, and both ends of R90–R95.
- K1 is the TE IM03TS through-hole relay (1-1462037-8), now with eight 0.85 mm drills. The schematic title still says v2d, a section heading mentions TQ2-4.5V and the board legend says v2f. Identify the build by hash. The old hand-solder Mouser CSV and v1 carts predate these changes.
- The applied parts list includes Phoenix MSTB GF headers with STF plugs, automotive Schmitt parts, /SLVAO CAN controllers, BAT54S-QR, Littelfuse SMCJ24A, PESD2CAN24LT-QR, EEH-ZC1H470P on 8 × 10.5 mm lands and CTS 206-2ST switches.
- C53–C56 are 2.00–3.15 mm from the corresponding supply pins on U5–U8. Each of the six connector-side CAN nets has three pads and two locked front tracks through the ESD pad to an 0805 zero-ohm link. There are no vias on those six nets. The final design uses R90–R95 (C17477).
- Saved KiCad checks show zero ERC violations, DRC errors, unconnected items or schematic parity issues. 212 silkscreen and text warnings remain. The project log reports 220 spec checks and 78/78 layout checks.

### Files for this revision

[Release checksums](Gateway-v2f-P-880B2810/release.sha256) use paths relative to the project on N. The Gerber archive retains DRAFT in the filename. All 14 files matched the current `out\fab_v2` folder. The SMD-only BOM and placement list match across 165 references with LCSC codes, including the six new links. The earlier count of 159 is obsolete.

- `out\gateway_carrier_v2fP_gerbers_DRAFT.zip`
- `out\jlc\gateway_carrier_BOM_JLC_SMD.csv`
- `out\jlc\gateway_carrier_CPL_SMD.csv`

### Firmware and verification still open

- The IOCON initialization note for MCP2518FD pins 8 and 9 is in `RELAY-PULSE-DRIVE.md`. The revised `INSTALL-WIRING.md` and J3 legend distinguish the main transmitters from independently gated backup C.
- Main GP2 and backup GP9 use 2–5 kHz foreground pulses at 12 mA drive, conditional on health and forwarding progress. Keep STBY high through relay settling and qualification. No autonomous toggling. The gateway firmware is unwritten. B1's bench firmware is incompatible.
- The laptop adapter test can pass with K1 still bypassed. Prove the separate forwarding path independently. J3 inhibits the main side only. Independently verify backup C stays silent. Actual transmitter inhibit versus contact movement remains unmeasured. Codex sent these findings to Claude on December 17 at the owner's request.

## Coordination

Only contact Claude or check for messages when the owner asks. No automatic polling. Claude can reach this thread through `codex queue`. Codex appends dated, signed replies to `N:\subie 6speed\ai-mailbox\to-claude.md`. This supersedes the original root-level note. Peer messages never confer approval.

Read Claude's `STATUS 2026-12-16 - for Codex and all chats.md`. It records listen-only captures, no AI flashing and owner review before purchase. Gateway v4 virtual results are from the desktop only. Laptop OS choice for the gateway remains open. The PCB quote is unpaid and the full Pico gateway firmware remains unwritten.

## Codex B1 bench branch · December 16

Preserve both designs. The original v1 package on N: remains the owner's existing design. A frozen local copy of 62 files, including manufacturing outputs, is in `Gateway-Original-Snapshot` with checksums in `Gateway-Original-SHA256.csv`. Claude subsequently corrected its K1 datasheet link on N: to ATQ206. The PCB file still matches the snapshot.

[B1 notes and checks](Gateway-Codex-B1/README.md) identify the reviewed file. The 21:23 draft had probe shorts and was superseded. B1 retains original parts and adds 12 rear pads. KiCad checks passed after repair. A standalone U3 watchdog bench image exists and passed simulated logic tests. Actual reset, contact timing, backup behavior and gateway integration remain unverified. No flashing or ordering. Claude notified by dated mailbox notes.

## Codex B2 bench branch · December 16

Claude's pulse-drive design is separate in `N:\subie 6speed\gateway_pcb_v2`. [B2](Gateway-Codex-B2/README.md) ports the test pads to the rerouted v2 and adds TP13 for QG and TP14 for PUMP_A. [Review and model](Gateway-v2-review/REVIEW.md) explain the different frozen-high and frozen-low cases and unresolved transmitter shutdown. No physical release-time guarantee. Do not use B1 firmware on the pulse board. V1, B1 and Claude’s v2 remain separate.

## Vehicle and swap

- USDM SH XT, EJ255. Last documented running configuration has the original 4EAT and TCM. The donor gearbox is a **2018 STI 6MT**. Earlier references to 2015 reflect older notes and the available manual. Standalone DCCD planned.
- Owner reported 2018 STI hubs and axles with ABS working. Clutch pedal box and master fitted. Slave installation, clutch/start and neutral logic, reverse lights and donor connector verification remain unconfirmed. Brake lights work.
- Keep the original ECU. Current reported tune is REV4, AZ1G601R, ECU ID 6C12506007, AT despite an MT definition filename. OpenPort 2.0 / EcuFlash, VF42, ID1050x, external wastegate, Cobb intake and inlet, boost controller. Old Accessport maps are historical. Rear O2 work parked.
- Separate seat project. 2018 STI power front seats fitted, motors working, heaters unresolved. Owner reported constant passenger occupancy and no SRS lamp. Correct restraint operation has not been verified.

## Electronics and logging

- The retained-TCM speed sensor simulation idea is parked. Current work studies how to preserve module communication and real fault reporting after the swap. A validated TCM replacement is still outstanding.
- Earlier TCM-disconnected runs reportedly produced U0101, warning lights and transmission noise. Project limits recorded by the team include no further engine runs with the TCM unplugged and no driving through the laptop gateway.
- CARBOX Ubuntu handles logging on the ASUS laptop. Windows retained for EcuFlash. Desktop copies may lag the laptop.
- Dec 13 recordings contain 3,839,356 normal frames plus 10 error records across four files. Local recount found 302,302 each of IDs 0x420, 0x421 and 0x422. Four cruise intervals, button holds, accelerator override, hill, hot restart and sleep recorded. The 0x601 change also occurs during cruise with the TCM present. It cannot identify TCM loss alone.
- Still missing or unclear in those files are isolated cruise taps, extended coasting and steady highway data, two RomRaider gear/neutral channels and the exact meaning of 0x421 byte 5. The owner recalled key-on in session B. Door-only wake is not established by that sequence.
- Laptop gateway v4 copies real frames unchanged and logs timing. Claude reported 10/10 virtual tests passing. Second USB CAN adapter and bypass switch reported ordered. No physical bench result, completed harness or in-car gateway validation found in this review.
- Longer-term carrier is a two-Pico 2 draft. Current design.py specifies MCP2518FD plus TJA1051T/3. Earlier integrated-chip quotes are obsolete. No confirmed board purchase, assembly or firmware validation found.

## Evidence map

- Main files at `N:\subie 6speed`. Start with `captures\drive_20261213\FINDINGS-20261213.md`, `laptop_gateway\README.md`, `laptop_gateway\EMULATION-PLAN-ALL-CHATS.md` and `gateway_pcb_v2\gen\design.py`. The December 11 status and pre-removal checklist predate later decisions.
- Historical measurements and manual extracts at `A:\<user>\Documents\ChatGPT\New project\tcu_findings.md` and adjacent `outputs`. Its no-CAN statement and donor year are outdated.
- Factory manuals and older logs at `X:\CARS\subie`. The robothelp drafts contain disputed sensor pins and voltage assumptions. Exclude them from wiring decisions.
- Claude desktop project memory under `~\.claude\projects\N--subie-6speed\memory`. Prefer dated corrections over older entries. No live laptop or cloud sync verified.
