# 2009–2012 Subaru Forester XT (SH): 4EAT to 2018 STI 6MT swap, TCM CAN stand-in

**Applies to the 2009–2012 Forester XT (SH chassis, EJ255 turbo, 4EAT automatic).** Everything here was built and measured on a 2010 US-market car.

This repo has all our data, tools and findings from converting a **2010 US Forester XT (SH, EJ255, factory 4EAT automatic)** to a **2018 WRX STI 6-speed manual**, **without swapping the ECU**. The hard part is the automatic's transmission computer (TCM). Pull it, and the ECU, ABS/VDC module, body module and instrument cluster all complain: U0101, ABS and VDC lights, no gear letter, cruise disabled. The fix built here is a **CAN stand-in** that talks for the TCM.

Everything here is a work in progress, written up as we went: status files, test results, AI-assisted analysis notes. Read the dated status files in `docs/` for the latest state.

> **Safety and legal.** Every capture in this repo was **listen-only** unless a note says otherwise. Transmitting on a car's CAN bus can disable ABS/VDC and airbags or cause other faults; do it only on your own car, parked, with a way back to stock (we use a bypass switch). Nothing here is a product. There is no warranty; you use it at your own risk. Factory service manual pages are **not** included (copyright); our own pinout notes and drawings are.

---

## The car and its modifications

**Engine, boost, exhaust**
- VF52 turbo
- Perrin turbo inlet, Cobb Stage 1 (SF) air intake
- Aftermarket top-mount intercooler
- Perrin recirculation valve
- Boost controller
- External wastegate, recirculated into the downpipe
- Equal-length headers, catted up-pipe, catted downpipe
- 3" custom cat-back (modified from an Invidia)
- STI radiator
- Cylinder 4 cooling mod
- TGV deletes (with ~3 mm spacers)
- IAG Performance engine mounts (Street series, black bushings) and IAG pitch stop (dog-bone mount)

**Fuel**
- ID1050x injectors
- Upgraded fuel pump in a Radium Engineering fuel pump hanger
- -8 AN fuel lines
- Torque Solution fuel rails
- Fuel pressure regulator

**Tune**
- Open-source tune on the factory ECU, flashed with a Tactrix OpenPort 2.0 (EcuFlash / RomRaider). The ECU stays the factory AT ECU (ROM AZ1G601R).
- Before that: Cobb Accessport maps (the `tune-maps-cobb-accessport/` folder, plus the data logs in `tune-logs/`).
- The current tune file itself is **not** published.

**Running gear: 2018 STI parts on a 2010 Forester**
- 2018 STI **hubs, axles, knuckles and wheel bearings**.
- **The 2018 STI wheel bearings' magnetic ABS encoders work with the 2010 Forester's ABS.** Same encoder type: the ABS works with the STI bearings on the stock 4EAT car.
- **The STI knuckles bolt to the Forester without modification only if you use STI struts.** We kept the 2010 Forester struts, so the knuckles were modified: the strut-to-knuckle **bolt spacing and width are different** between the two.
- STI Brembo brakes.
- **BC Racing coilovers (Extreme Low version)**, Forester fitment.
- **Polyurethane bushings** in the front control arms.
- **Whiteline rear control arms.**
- New wheels and tyres: **5×114.3, 19-inch, about 8.5" wide**. The STI hubs bring the 5×114.3 bolt pattern; the Forester's own is 5×100.
- Independent transmission cooler for the automatic, for now: a generic oil cooler used as the ATF cooler.

**Interior**
- 2018 STI front seats, fitted by **cutting the STI seat rails and welding them to the Forester's seat rails**.
- Power adjustment works, but **the seat motors' polarity had to be reversed** for them to move the right way.
- **Seat heaters not working yet.** There's a rewiring plan, but it isn't done.
- Airbags work, with no SRS light. In the passenger seat, the Forester's **occupant sensor was slipped into the bottom cushion of the STI seat** so the airbag system is happy. It always reads "occupied", so the passenger airbag stays armed.

**The swap (in progress)**
- Gearbox: **2018 STI 6MT**. Its DCCD centre diff runs from a **standalone DCCD controller**, off the CAN bus.
- The 4EAT's own centre coupling is a TCM-controlled transfer clutch; it goes away with the automatic.
- Done: clutch pedal box (stock master cylinder) and brake lights.
- Still to do: slave cylinder, reverse lights, the neutral/clutch interlock wiring, and the TCM stand-in.

---

## What's in here

**The most important outside reference:**
The subaruforester.org thread **[2009 - 6 Speed Transmission swap details](https://www.subaruforester.org/threads/2009-6-speed-transmission-swap-details.441969/)**, and member **Superacerc's** step-by-step write-up of the 4EAT to STI 6MT swap on an SH Forester XT. Read it first. Our summary is in the swap guide.

**Start here:**
- **[docs/CONCLUSIONS.md](docs/CONCLUSIONS.md):** what we figured out. How the TCM's CAN messages work, what each byte and fault code means, what the car does without the TCM, the gateway lessons and the hardware findings.
- **[docs/wiring/CONNECTORS-AND-PINOUTS.md](docs/wiring/CONNECTORS-AND-PINOUTS.md):** every connector we worked with, with pins and wire colours. TCM B54/B55, OBD, B12/T3 inhibitor (starter and reverse pairs), ECU neutral input, BIU/shifter, 6MT switches, our Deutsch DT joint and the bypass switch.
- **[hardware/README.md](hardware/README.md):** our **Gen 1** and **Gen 2** gateway boards. KiCad sources, Gerbers, BOMs, renders and reviews.
- **[docs/6MT-SWAP-GUIDE.md](docs/6MT-SWAP-GUIDE.md):** parts, ratios, a step-by-step SH swap, and our own notes.
- **[docs/LINKS.md](docs/LINKS.md):** curated parts-catalog, wiring, vendor and forum links.
- **[FOR-AI-ASSISTANTS.md](FOR-AI-ASSISTANTS.md):** hand this repo to an AI assistant and it'll know how to help you plan your own build.

| Folder | What |
|---|---|
| `docs/` | Status reports, checklists (before pulling the 4EAT, CAN capture), research notes (ECU patch vs stand-in, TCU ROM read plan), test plans and results, wiring drawings |
| `can-bus/decoded/` | **The TCM byte map** (`TCU-MAP/TCU-BYTE-MAP.txt`): every byte of 0x420/0x421/0x422. Plus the car-side signal library (`can-signals.txt`, `.dbc`), per-capture decode tables, findings |
| `can-bus/captures-notes/` | Notes, info files and decoder outputs for each capture session (the raw candump logs are in the Releases) |
| `can-bus/gateway-runs-20261219/` | Summaries, codes and self-tests from the night the laptop gateway first drove the car |
| `standin/` | **The TCM stand-in model.** It works out all 24 TCM bytes live from the car's CAN signals, and is scored byte by byte against 1.77 M real TCM frames. Start with `README-STANDIN.md` |
| `gateway-software/` | Laptop CAN gateway, the man-in-the-middle between car and TCM: two candleLight/gs_usb adapters plus a bypass switch. Forward, mirror and listen modes, bench test, run checker, live viewer, DTC read/clear helpers. Windows (python) and Linux (SocketCAN) versions |
| `romraider-candlelight/` | Our **changes to RomRaider**: a listen-only candleLight CAN plugin, CAN log capture with markers, a decoder that matches CAN bytes against logged SSM values, and the Linux port. RomRaider is GPL v2; these changes are under the same licence |
| `can-bus/tools-laptop-20261211/` | Offline Java analysis tools used to build the byte map (`tcumap`) |
| `hardware/` | **Pico 2 gateway board** (KiCad): dual RP2350 with MCP2518FD + TJA1051, relay bypass with pulse-drive hold, hardware TX inhibit, supervisors, reverse-polarity protection. Includes reviews, buy lists, install wiring, the Codex design variants and firmware sources |
| `photos/` | TCM harness plugs B54/B55 (metadata stripped) |
| `evidence-2026/` | The earlier evidence package from Oct–Dec 2026: sensor measurements, TCU review, analysis scripts |
| `tune-logs/` | RomRaider / Accessport data logs |
| `tune-maps-cobb-accessport/` | The old Cobb Accessport maps (`.ptm`) |

**Raw data (Releases):**
- raw CAN captures (candump format) from 2026-12-09 to 12-17;
- gateway and mirror run logs from 2026-12-19;
- the stand-in scoring dataset;
- sensor plots.

---

## Key findings (short)

**The TCM's three messages**
- **0x420, 0x421, 0x422**: 8 bytes each, every 10 ms, no checksum.
- Two counters: 0x421 byte 3 (+1 per frame), and 0x422 byte 4 top bits (0, 1, 2).
- Gear, lever, lock-up, turbine speed, torque-down request, shift mode, lamps, manual-mode display and ATF temperature are all decoded. See the byte map.

**What the car does without the TCM**
- Engine off: no warning lights, but the gear letter is blank and the shift lock won't release.
- Engine running: within about 1 s,
  - the ECM sets U0101, check engine, ABS and VDC lights;
  - cruise flashes;
  - the VDC sets C0044, "ABS does not operate";
  - the body module sets U1222.

**The torque-down request is real.** 0x421 byte 1 asks the ECM for a torque cut in 1/255 steps during shifts, and the ECM obeys. A manual stand-in sends 00.

**The 123 s flag.** The ECM sends a 123-second key-on flag (0x410 byte 7 bit 5). The TCM copies it into its own mode bytes, so a stand-in must follow the ECM's bit, not run its own timer.

**0x420 byte 6** is a calculated road-load / gradient estimate: wheel torque against actual acceleration. Fitted with r = 0.79.

**The laptop gateway works on the car** (2026-12-19).
- Forward mode passed engine-off, idle and a drive.
- Mirror mode passed engine-off, idle and a 48 mph drive. In mirror mode the gateway sends the TCM's frames on its own clock and counters, with data copied from the real TCM.
- 0 frames lost, p99 delay about 1.7 ms. The torque path was proven: 28 torque requests, slowest 0.88 ms.
- **Start order:** key OFF, switch to LAPTOP, start the gateway, then key on.
- **Stop order:** key off first, then flip to stock.

**The stand-in model**, scored against every capture:
- 16 of 24 bytes match 99.4–100 % exactly;
- gear 95.8 %;
- the analogue-style bytes are within a few counts.

---

## Status (2026-12-19)

- [x] Listen-only captures: key-on/off, drives, cruise, parked loads, cold start, TCM unplugged
- [x] TCM byte map
- [x] Laptop gateway: bench test and car tests (forward, mirror, drive)
- [x] Stand-in model v4, scored offline
- [ ] Live shadow test: model beside mirror, nothing sent
- [ ] Byte-by-byte handover to the model
- [ ] Gear-display sweep test (what the dash can show for 5th/6th)
- [ ] Read-only TCU ROM dump (FastECU)
- [ ] Pico 2 gateway board: built and bench-tested
- [ ] The swap itself

## Questions and help

If you're doing a similar swap or want more information, **I'm happy to help.** Open an Issue or a Discussion on this repo and ask away: parts fitment, the CAN decoding, the gateway, logs, anything in here.

## Licence

Our own code, docs and data are **MIT** (see [LICENSE](LICENSE)). The modified RomRaider code stays **GPL v2**, like RomRaider; the Cobb Accessport maps belong to their authors.

## Credits

- Built by the car's owner, with AI assistants: Claude (Anthropic) on the desktop and the laptop, and Codex (OpenAI).
- Thanks to the RomRaider project and the Subaru community's CAN decoding threads.
