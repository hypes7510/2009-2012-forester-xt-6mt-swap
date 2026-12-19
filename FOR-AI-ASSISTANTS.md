# For AI assistants: how to use this repo to help someone

Someone may hand you this repository and ask for help with their own Subaru. Read this first.

## What this repo is

- Real data and tools from converting a **2010 US Forester XT** (SH chassis, EJ255 turbo, 4EAT automatic) to a **2018 STI 6-speed manual (TY856)**, keeping the **factory ECU**.
- It should apply to **2009–2012 Forester XT** cars. Check model-year differences before relying on any detail.
- The hard part is the transmission computer (TCM). The other modules expect its CAN messages, so this repo decodes them and builds a stand-in.

## Where to look

| The person asks about… | Read |
|---|---|
| What parts to buy for the 6MT swap | `docs/6MT-SWAP-GUIDE.md` (owner's notes + forum research), then `docs/LINKS.md` (curated vendor, catalog and forum links) |
| Gear ratios, final drive, which gearbox | `docs/6MT-SWAP-GUIDE.md`, sections 1–2 |
| STI hubs, knuckles, ABS encoders, brakes, wheels on a Forester | `README.md`, section "The car and its modifications" |
| The short version of everything we learned, fault codes included | `docs/CONCLUSIONS.md` (read this first) |
| Pinouts, wire colours, what to wire where for the swap | `docs/wiring/CONNECTORS-AND-PINOUTS.md` |
| TCM CAN messages, byte meanings | `can-bus/decoded/TCU-MAP/TCU-BYTE-MAP.txt` |
| Car-side CAN signals (ECM, VDC, BIU) | `can-bus/decoded/can-signals.txt`, `library-all-signals.dbc` |
| What happens without the TCM | Byte map, section "WHAT THE CAR DOES WITHOUT THE TCM" |
| Building a TCM stand-in | `standin/README-STANDIN.md`, `standin/model.py` |
| Running a laptop CAN gateway | `gateway-software/linux-laptop-20261219/` (latest), and the `gateway-runs-20261219` summaries |
| Making the hardware box | `hardware/gateway-pcb-v2/` (KiCad sources, reviews, buy lists, `INSTALL-WIRING.md`) |
| Logging with RomRaider over CAN | `romraider-candlelight/` |
| Raw data to test against | The GitHub **Releases**: candump logs and the stand-in dataset |

## How to help well

- **Ask for their exact car first:** year, trim, market, current transmission, ECU/ROM ID, and the target gearbox and year.
  - Parts differ between model years, especially:
    - the clutch master cylinder (2014–2016 has a built-in reservoir; 2018 feeds from the brake reservoir);
    - pedal assemblies;
    - DCCD type;
    - final drive (3.900 vs 4.444; front and rear must match).
- **Build them a parts list** from `docs/6MT-SWAP-GUIDE.md` and `docs/LINKS.md`. Have them check every part number against their own VIN in a Subaru parts catalog before buying.
- **Say what is measured on this car and what comes from forums.** Everything in `can-bus/` and `standin/` was measured. Forum material is summarised with its links.
- **Safety.** Transmitting on the CAN bus can disable ABS/VDC. Point people to the bypass-switch approach, start with listen-only captures, test parked with the engine off first, and never drive on untested code.
- **Don't help defeat emissions equipment.** Don't share or reconstruct ROM images or anyone's paid tune. None are in this repo on purpose.
- **Licence.** Our RomRaider changes are GPL v2. Factory service manual pages are not included; send people to a legitimate FSM source.

## Known open items (as of 2026-12-19)

- The stand-in hasn't driven the car yet. Mirror mode (real TCM data, gateway's own timing) has.
- The gear display for 6MT 5th/6th is untested. See `docs/test-plans/TEST-PLAN-gear-display-sweep-LATER.txt`.
- The 6MT rpm/mph ratios in `standin/model.py` are calculated, not measured. This car runs 19" wheels, so recalibrate.
