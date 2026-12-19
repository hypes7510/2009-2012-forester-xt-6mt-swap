# Forester XT gateway · Codex B1

**Isolated bench prototype · 16 December 2026**  
Open `gateway_carrier.kicad_pro` in KiCad 10.0.8. [Top view](reports/B1-top.png) · [Rear probe map](reports/B1-rear.png) · [Probe coordinates](reports/probes.csv)

The starting point is Claude's v1 carrier with MCP2518FD and TJA1051T/3. The original and its order package are separate. The B1 board below supersedes the intermediate 21:23 layout with probe shorts. No B1 fabrication files were sent to a vendor. A v1 cart will produce v1.

| Check | Result |
| --- | --- |
| Reviewed board SHA-256 | `E408DBE8F2B8890B464CC39F4B71E0DD4929E113E9590DCB8780D4F1C0DA688D` |
| [KiCad ERC](reports/erc.json) | 0 violations |
| [Refilled DRC](reports/drc.json) and [reopened board](reports/as-saved.json) | 0 violations, 0 unconnected, 0 schematic mismatches under the project rules |
| [Pin comparison](reports/net-comparison.txt) | 487 original netlist pins unchanged, 12 probe pins added |
| [Firmware](reports/firmware.txt) | Pico 2, RP2350 Arm secure, SDK 2.2.0. No hardware flashed |
| [Offline tests](reports/guard-tests.txt) | State machine and bench loop passed in Arm emulation using modeled peripherals |

### Board changes

The 1.5 mm back pads have no paste openings, assembly placements, or purchased parts. B1 keeps the original component selection, board outline, sockets, and relay circuit. No new quote has been obtained. The front legend now identifies test points. Crowded references moved to F.Fab, with clearer switch markings. The K1 reference links to [Panasonic ATQ206](https://industry.panasonic.com/global/en/products/control/relay/signal/number/atq206), the original 4.5 V part. Q2 and R16–R18 remain unpopulated.

TP01 measures the relay request. TP02 and TP03 are the two coil terminals. Neither coil pad is ground. TP04 monitors the main RUN pin, TP05 the backup-alive signal at the main processor, TP07 and TP08 the 3.3 V rails, and TP09 and TP10 the heartbeat TX lines. TP06, TP11 and TP12 are ground. The firmware exercise leaves heartbeat links unused. An internal watchdog reset need not pull the external RUN pin low.

### What recovers from a stall

R15 alone cannot override a stuck-high GP2. The standalone U3 bench image uses the [RP2350 hardware watchdog](https://www.raspberrypi.com/documentation/pico-sdk/hardware.html#hardware_watchdog) to reset the processor if the foreground loop stops reporting progress. The configured 50 ms counts from the last refresh. Contact release takes additional time. This timeout is a bench choice, not a measured system limit.

The firmware requests silent mode on all three main CAN transceivers and never initializes CAN. Each healthy bench cycle checks the silent pins and the relay GPIO readback. Failure or a late cycle drops the request and stops servicing the watchdog. An injected hard stall deliberately skips that software shutdown, leaving recovery to the timer. At every startup GP2 is commanded low. Both controls must be released for 100 ms, followed by a fresh arm request for 25 ms. A held request cannot automatically restart the relay.

**This is an isolated U3 test program.** The gateway application, backup firmware and an independent external cutoff remain unimplemented here. A blocked CAN worker with a responsive main loop, oscillator failure, a shorted driver, welded contacts, and failed power rails are outside this proof. When integrating, derive completion IDs from verified application work, including CAN service and fault status. Never refresh the timer from an interrupt or an unrelated loop. An unpowered board cannot replace a removed TCM.

### Bench acceptance still open

Keep the vehicle and its harness disconnected. The fixture uses U3 only with U4 unpowered. Start with J3 open and confirm the relay command stays low during startup. J6 pin 1 (GP5) is the active-low hold-to-arm input and pin 2 (GP6) is the active-low simulated freeze. Both are pulled up internally and use momentary contacts to J6 pin 4 (ground). Pin 3 supplies 3.3 V. Keep external voltages off these inputs.

With an isolated fixture, check normal operation, then trigger freeze while armed. Measure the command, coil differential and both relay contacts separately. Confirm the contacts actually release, record worst-case time from stall, and verify the relay stays off through reboot even with arm held. Release both inputs before trying a fresh arm request. Repeat with power interruption and reset. Stop on unexplained toggles or any failure to release. The status LED is steady while active and blinks after a detected watchdog reset while disarmed. The LED cannot prove contact position.

### Reproduction

The B1 project opens independently. The optional Python derivation scripts require the sibling `Gateway-Original-Snapshot` folder. Running `derive_b1.py` regenerates B1 and replaces local board edits. Work in another copy first. Refill zones, save, and recheck in KiCad. The hash above identifies the reviewed file only. Regeneration can assign different KiCad object IDs.

From B1, with the Pico SDK path in PICO_SDK_PATH, Arm GNU 13.2.Rel1 on PATH, CMake, Ninja and picotool available, use the following commands. Python tests require Unicorn 2.1.4. They exercise compiled Arm C with mocked peripheral functions. They do not emulate the physical watchdog.

```powershell
kicad-cli sch erc --format json -o reports/erc.json gateway_carrier.kicad_sch
kicad-cli sch export netlist -o reports/gateway_carrier.net gateway_carrier.kicad_sch
python verify_nets.py
kicad-cli pcb drc --schematic-parity --refill-zones --save-board --format json -o reports/drc.json gateway_carrier.kicad_pcb
kicad-cli pcb drc --schematic-parity --format json -o reports/as-saved.json gateway_carrier.kicad_pcb
Set-Location firmware
cmake -G Ninja -S . -B build-pico2 -DPICO_NO_PICOTOOL=1 -DPICO_BOARD=pico2 -DCMAKE_BUILD_TYPE=Release
cmake --build build-pico2
picotool uf2 convert build-pico2/b1_watchdog.elf B1-U3-BENCH-ONLY.uf2
python run_tests.py
```
