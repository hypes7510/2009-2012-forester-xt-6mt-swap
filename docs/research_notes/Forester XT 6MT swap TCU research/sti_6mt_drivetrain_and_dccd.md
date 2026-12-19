# 2015 WRX STI 6MT (TY856UW9AA, DCCD) into a 2010 Forester XT (SH, factory 4EAT): drivetrain parts, DCCD control and transmission-side wiring

Source classes used below, and how to weight them:

- **FSM** = the owner's own factory service manuals on disk (2015 WRX/STI "15WRX_STI_US_EN" and 2010 Forester "SH"). Primary source. Text was machine-extracted from the PDFs; every wiring pinout quoted from a diagram was also rendered and read visually. Printed page numbers (e.g. WI-156) are given so each item can be re-checked.
- **Vendor** = Rallispec, Flatirons Tuning, iWire, DCCDPro, MapDCCD, Subimods, Subaru press kits.
- **Forum/anecdote** = only reached through search-engine summaries; the threads themselves could not be opened (see Gaps). Treat as leads, not facts.
- **Inference** = mine; kept in the Inferences sections only.

Two premises in the brief need correcting up front: (1) the rear differential must be **3.545 (3.54)**, not 3.90, because the 2015 STI gearbox has a 1.103:1 transfer reduction; (2) the 2015 STI clutch is **pull-type**.

---

## 1. Owner's bookmarked guides: what each one concretely requires

### Takeaway
The bookmarked guides agree on the shape of the job (STI clutch/flywheel, matched 3.54 rear diff, correct driveshaft, STI shifter and mount, standalone DCCD controller) but none is written for an SH Forester or for an automatic donor chassis, and three of the nine links could not be read (bot/pay walls). Flatirons' kits are explicitly built around the 2007 gearbox, though they sell the 15-17 gearbox as an option in the same kits.

### Cited Findings
- **DCCDPro "2008 STi 6-speed swap guide"** (written for putting a 2008 box in a 2002-2007 WRX): front diff 3.90, rear diff 3.54, "center ratio 1.1", gear ratios same as 2007; 6-speed clutch, flywheel and fork required (5-speed clutch/flywheel will not work); 2008 trans mount and support work unmodified; slave cylinder and starter reusable; "the 2008 transmission has no speed sensor" and a VSS replicator wired to an ABS sensor is needed on that older chassis; Spiider controller recommended. Part numbers given for converting the front diff to stub axles: 805329010 circlips x2, 38415AA110 stubs x2, 806730041 / 806730042 oil seals, 633046020 spring pin x2 (the page and Subimods disagree on which seal is left/right, see section 3). — [DCCDPro](https://www.dccdpro.com/technical-post/2008-sti-6-speed-trans-swap-guide/)
- Same guide: the 2008 shifter linkage and brace are too long for a 2002-2007 car (console cutout moved rearward in 2008); 2008 driveshaft must be shortened for the older car (front half 3 in, rear half 0.5 in) because the 2008 wheelbase grew from 100 to 103.3 in; an automatic Impreza driveshaft or 2004-2007 STI shaft fits a 2008 box in the older chassis. — [DCCDPro](https://www.dccdpro.com/technical-post/2008-sti-6-speed-trans-swap-guide/)
- **Flatirons 08-10 WRX swap package**: basic kit ($637.65) = "shift linkage, seals, gaskets & mounts"; not included: transmission, driveshaft, shift knob, clutch, flywheel, slave cylinder, rear differential. Options list: "6-Speed-USDM 15-17 STI Transmission"; "Subaru OEM Clutch Slave Cylinder (06-21 STI)"; clutch kits and flywheels all labelled "(04-21 STI)"; MAP DCCD controller ($500); **R160 path**: "Subaru OEM Driveshaft (08-11 WRX Auto)" + "Subaru OEM Axles - Rear Pair (08-10 WRX)"; **R180 path**: "Subaru OEM Driveshaft (08-14 STI)" or DSS carbon shaft, "Subaru OEM R180 Crossmember (08-21 STI)", DSS "Direct Fit Axle (08-14 WRX w/ R180)". — [Flatirons 08-10 kit](https://www.flatironstuning.com/flatirons-tuning-6-speed-transmission-swap-package-08-10-wrx)
- Same page, vendor statements: "we do base our swap kits on the 2007 STI transmission ... if you do have another model year transmission please make sure they are compatible"; for an R160 "you will need to get a R160 from 2002 - 2005 WRX to match"; "the OEM 2008 - 2010 WRX driveshaft will be too long with the 6-Speed"; for R180 "the WRX driveshaft is too long ... and does not have the matching flange for the r180", rear axles differ in "length and ... inner and outer splines", and the R180 needs its own rear differential bracket. — [Flatirons 08-10 kit](https://www.flatironstuning.com/flatirons-tuning-6-speed-transmission-swap-package-08-10-wrx)
- Flatirons 11-14 WRX kit is the same structure; R180 rear axles there are "Subaru OEM Axles - Rear Pair (11-21 STI)". Flatirons 15-21 WRX kit: basic kit adds a starter; "you will have to use the R180 that matches the transmission"; needs "2011+ STI Front and Rear Axles" and "2015+ STI Driveshaft"; front axle option "Subaru OEM Axle - Front (10-21 STI)". — [Flatirons 11-14 kit](https://www.flatironstuning.com/flatirons-tuning-6-speed-transmission-swap-package-11-14-wrx); [Flatirons 15-21 kit](https://www.flatironstuning.com/flatirons-tuning-6-speed-transmission-swap-package-15-21-wrx-1)
- **MAP DCCD product page**: $500, SKU MAP-DCCD, all units since 2016 are Version 2; manual mode, automatic mode (throttle + built-in 3-axis accelerometer), four mappable modes; inputs available for handbrake, ABS, steering angle, external 0-5 V. Vendor warning: fitting it to a factory STI in place of the OEM controller loses ABS/traction control because the OEM DCCD unit is on CAN, "for that reason, we only recommend using this controller when swapping an STI transmission into another chassis". — [Flatirons MAP DCCD](https://www.flatironstuning.com/map-dccd-center-differential-controller)
- **Flatirons wiring-guide blog** is a video page; its text only says: a 6-speed swap "will most likely need" a controller; a 2008-2021 box in an older car that takes vehicle speed from the transmission also needs "something like a MAP VSSP to convert the Tone Ring signal to vehicle speed", tapped at the ABS unit; parts shown are MAP DCCD, MAP VSSP and the iWire DCCD adapter harness. No pin numbers or wire colours are in the page text. — [Flatirons blog](https://www.flatironstuning.com/blog/wiring-guide-for-map-dccd-controller-and-map-vssp-wheel-speed-adapter)
- **iWire hub-swap article**: two wheel-speed families. Older/non-CAN: 1998-2008 Forester, 2002-2007 WRX, 2004-2007 STI etc. Newer/CAN: 2008-current Impreza/WRX, **2008-2021 STI, 2009-current Forester**, 2005+ Legacy. Hubs must come from the same family as the chassis or "the output waveform is not what your ABS module expects"; on CAN cars losing wheel speed loses ABS and vehicle speed. On newer cars vehicle speed "comes from the wheel speed sensors through the ABS module over CANbus". — [iWire hubs](https://iwireusa.com/blogs/iwire-university/subaru-hub-swaps-and-the-effects-on-abs-and-wheel-speed)
- **iWire iVSS** ($399.99): replicates a transmission VSS from a wheel-speed sensor for chassis that expect a gearbox speed sensor. Compatible chassis list stops at 1999-2008 Forester / 2002-2007 WRX / 2004-2007 STI. "Fitment Note: Does not work with wheel speed sensors from CANBus-equipped vehicles." Also: "not a replacement for the wiring changes required when converting an automatic chassis to manual". — [iWire iVSS](https://iwireusa.com/collections/idccd-iwire-dccd-controller/products/ivss-vehicle-speed-sensor-replicator-module)
- **Rallispec transmission ID chart**: rows relevant here are in section 3. — [Rallispec chart](https://www.rallispec.com/downloads/Transmission%20ID%20Chart_Public.pdf)

### Inferences
- The iVSS / MAP VSSP / DCCDPro VSSPro family of speed replicators is aimed at pre-CAN chassis. On a 2010 SH Forester they are not needed for the speedometer or ECM (section 6), and iWire states its unit does not work with CAN-era wheel-speed sensors.
- The Flatirons 08-14 WRX kits are the closest vendor analogue to the SH Forester, but the "mounts" and "shift linkage" in the basic kit are chosen for a factory-manual WRX; nothing on the page says they fit an SH Forester or an automatic body.

### Gaps
- `iwsti.com/threads/driveshaft-compatibility.282193` and all `subaruforester.org` threads return HTTP 402 behind a TollBit paywall for automated clients; `forums.nasioc.com/...t=678591` is behind a Cloudflare bot check. Not read. web.archive.org was not available to the fetch tools. The thread contents are therefore **not found**.
- Flatirons' actual wiring detail is in a video, not text; not transcribed.

---

## 2. DCCD: what the 2015 centre differential needs, controllers, inputs, unpowered behaviour

### Takeaway
Electrically the 2015 STI centre diff is one two-wire coil of 1.2-2.5 ohm that the factory module drives to roughly 3.6-4.0 A (5.5-8.0 V) at full lock and to under 0.5 V when free. The factory DCCD module gets every sensor input over CAN and cannot be transplanted, so a standalone controller is required for any lock; the three realistic options are MAP DCCD, DCCDPro Spiider and iWire iDCCD, and only the first two are wiring-agnostic enough for an SH Forester.

### Cited Findings

**Factory electrical facts (2015 STI FSM)**
- Centre differential type: planetary gear "(internal gear: 1, pinion gear: 6, sun gear: 1, and solenoid compression variable control multiplate clutch)". — [FSM 6MT(TY85)-2](<X:/CARS/subie/USDM WRX-STI FSM 2015 (VA)/TRANSMISSION SECTION/MANUAL TRANSMISSION AND DIFFERENTIAL 6MTTY85/1 General Description.pdf>)
- Coil resistance check: "(T9) No. 1 — No. 4 ... Is the resistance 1.2 — 2.5 ohm?" (if not, replace the centre differential). Same 1.2-2.5 ohm is listed for the module output pair B380-15/B380-32. — [FSM 6MT(diag)-24](<X:/CARS/subie/USDM WRX-STI FSM 2015 (VA)/TRANSMISSION SECTION/MANUAL TRANSMISSION AND DIFFERENTIAL DIAGNOSTICS 6MTdiag/14 Diagnostic Procedure with Diagnostic Trouble Code DTC.pdf>); [FSM 6MT(diag)-6](<X:/CARS/subie/USDM WRX-STI FSM 2015 (VA)/TRANSMISSION SECTION/MANUAL TRANSMISSION AND DIFFERENTIAL DIAGNOSTICS 6MTdiag/5 Drivers Control Center Differential DCCD Control Module I-O Signal.pdf>)
- Drive levels: DCCD output B380-15(+) to B380-32(-) is 5.5-8.0 V "when differential is locked (when DCCD manual mode display is locked)" and less than 0.5 V "when differential is free (when the parking brake is pulled)"; the voltage "drops in stages" as the manual setting goes from lock to free. — [FSM 6MT(diag)-6](<X:/CARS/subie/USDM WRX-STI FSM 2015 (VA)/TRANSMISSION SECTION/MANUAL TRANSMISSION AND DIFFERENTIAL DIAGNOSTICS 6MTdiag/5 Drivers Control Center Differential DCCD Control Module I-O Signal.pdf>); [FSM 6MT(diag)-24](<X:/CARS/subie/USDM WRX-STI FSM 2015 (VA)/TRANSMISSION SECTION/MANUAL TRANSMISSION AND DIFFERENTIAL DIAGNOSTICS 6MTdiag/14 Diagnostic Procedure with Diagnostic Trouble Code DTC.pdf>)
- Current: at manual LOCK both "C-Diff. Indicate Current" and "C-Diff. Real Current" should read "approximately 3.6 — 4.0 A"; a mid-point test uses 1.6 A. Open-circuit detection is armed when commanded current is 0.48 A or more. — [FSM 6MT(diag)-23, -26](<X:/CARS/subie/USDM WRX-STI FSM 2015 (VA)/TRANSMISSION SECTION/MANUAL TRANSMISSION AND DIFFERENTIAL DIAGNOSTICS 6MTdiag/14 Diagnostic Procedure with Diagnostic Trouble Code DTC.pdf>)
- Factory supply: coil power path is M/B fuse No. 12 (battery) through the DCCD relay to module pins B380-13/14; ignition feed F/B fuse No. 12 to B380-11; backup B380-12; relay drive B380-7; grounds B380-28/29/30/31 and 17. — [FSM WI-156](<X:/CARS/subie/USDM WRX-STI FSM 2015 (VA)/WIRING SYSTEM SECTION/17 Drivers Control Center Differential Control System.pdf>); [FSM 6MT(diag)-6](<X:/CARS/subie/USDM WRX-STI FSM 2015 (VA)/TRANSMISSION SECTION/MANUAL TRANSMISSION AND DIFFERENTIAL DIAGNOSTICS 6MTdiag/5 Drivers Control Center Differential DCCD Control Module I-O Signal.pdf>)
- Factory module inputs: the only hard-wired inputs are the console switches (mode B380-6, C.DIFF+ B380-22, C.DIFF- B380-4) and CAN (B380-2 +, B380-18 -). Its Select Monitor data list shows what it consumes over CAN: four wheel speeds, steering angle, yaw rate, lateral G, stop-light switch, parking switch, accelerator opening, engine speed, neutral switch, rear-diff oil temperature lamp. — [FSM 6MT(diag)-6](<X:/CARS/subie/USDM WRX-STI FSM 2015 (VA)/TRANSMISSION SECTION/MANUAL TRANSMISSION AND DIFFERENTIAL DIAGNOSTICS 6MTdiag/5 Drivers Control Center Differential DCCD Control Module I-O Signal.pdf>); [FSM 6MT(diag)-7](<X:/CARS/subie/USDM WRX-STI FSM 2015 (VA)/TRANSMISSION SECTION/MANUAL TRANSMISSION AND DIFFERENTIAL DIAGNOSTICS 6MTdiag/6 Subaru Select Monitor.pdf>)
- Factory module DTC set is CAN-dependent: U0100 (ECM), U0122 (VDC), U0140 (body unit), U0155 (cluster), U0401/U0416/U0422/U0423 invalid data, U1201 counter, plus P176A when VDC reports sensor failure for 0.1 s; each disables the centre diff. — [FSM 6MT(diag)-18](<X:/CARS/subie/USDM WRX-STI FSM 2015 (VA)/TRANSMISSION SECTION/MANUAL TRANSMISSION AND DIFFERENTIAL DIAGNOSTICS 6MTdiag/13 List of Diagnostic Trouble Code DTC.pdf>); [FSM 6MT(diag)-22](<X:/CARS/subie/USDM WRX-STI FSM 2015 (VA)/TRANSMISSION SECTION/MANUAL TRANSMISSION AND DIFFERENTIAL DIAGNOSTICS 6MTdiag/14 Diagnostic Procedure with Diagnostic Trouble Code DTC.pdf>)
- Manual mode has six steps, "1 (Free) ... 6 (LOCK)"; Auto has Auto-, Auto, Auto+. — [FSM 6MT(diag)-7](<X:/CARS/subie/USDM WRX-STI FSM 2015 (VA)/TRANSMISSION SECTION/MANUAL TRANSMISSION AND DIFFERENTIAL DIAGNOSTICS 6MTdiag/6 Subaru Select Monitor.pdf>)
- Subaru press kit, 2015 STI: "planetary-type center differential gears with a nominal 41:59 torque split"; "A mechanical limited-slip type center differential augments an electronically controlled center differential"; manual mode offers six locking levels "up to 50:50". — [Subaru 2015 STI press kit](https://media.subaru.com/pressrelease/575/1/2015-subaru-wrx-sti)

**Behaviour with the coil unpowered**
- FSM trouble symptoms when the coil circuit or module fails: "Center differential does not operate", "An oversteer tendency will become apparent"; the parking-brake state that commands "differential free" corresponds to under 0.5 V on the coil. — [FSM 6MT(diag)-23](<X:/CARS/subie/USDM WRX-STI FSM 2015 (VA)/TRANSMISSION SECTION/MANUAL TRANSMISSION AND DIFFERENTIAL DIAGNOSTICS 6MTdiag/14 Diagnostic Procedure with Diagnostic Trouble Code DTC.pdf>); [FSM 6MT(diag)-6](<X:/CARS/subie/USDM WRX-STI FSM 2015 (VA)/TRANSMISSION SECTION/MANUAL TRANSMISSION AND DIFFERENTIAL DIAGNOSTICS 6MTdiag/5 Drivers Control Center Differential DCCD Control Module I-O Signal.pdf>)
- Vendor/secondary: "The DCCD defaults to open mode which is a 35% front/65% rear power routing in 04-05 and 41/59 in 06-07"; locking beyond the open split needs a controller. — [subaruidiots.com](https://subaruidiots.com/transmission-sti-6-speed-swap-into-a-wrx/2/); [Subimods blog](https://subimods.com/blogs/subimodsblog/sti-6-speed-swap-subaru-wrx)
- Vendor: "most builders leave it unhooked at first, which leaves the center differential 'open'". — [Chop Shop guide](https://chop-shop.org/blogs/news/wrx-six-speed-swap-guide-sti-6mt-compatibility-checklist-by-chassis-year)
- Forum anecdote (via search summary only, threads not opened): owners report driving and tracking for months with no controller; others report poor wet/slippery traction; posters disagree on whether a mechanical ("Torsen") centre LSD still acts with the coil off. — [NASIOC t=1771875 (not opened)](https://forums.nasioc.com/forums/showthread.php?t=1771875); [NASIOC t=1412230 (not opened)](https://forums.nasioc.com/forums/showthread.php?t=1412230)

**Standalone controllers**
- OEM module is not an option: "OEM DCCD Controllers will not work outside of the STi they came from"; on CAN cars such as an 08+ WRX the OEM DCCD "wouldn't even be an option" because of the VDC differences between DCCD and non-DCCD models. — [iWire adapter page](https://iwireusa.com/products/dccd-transmission-adapter); [iWire OEM vs aftermarket](https://iwireusa.com/blogs/iwire-university/oem-vs-aftermarket-dccd-in-your-subaru-swap)
- **MapDCCD V2** (installation manual). 4-pin power plug: pins 1 and 3 DCCD output (thick white, high-current PWM, "the order of the wires does not matter"), pin 2 power ground (thick black), pin 4 ignition-switched +12-15 V (thick red). 24-pin signal plug: 1 sensor ground (thin black), 3 TPS 0-5 V (purple), 4 "4D" 0-5 V (brown), 5 thumbwheel 0-5 V (aqua), 7 dash dimmer (orange), 14 RPM pulses (green), 15 analog log output 0-5 V (thin white), 16 speed pulses (blue), 17 brake (pink), 18 handbrake (yellow), 19 AUX/ABS (grey). — [MapDCCD V2 manual](http://mapdccd.com/media/MapDCCD_V2_installation_manual.pdf)
- MapDCCD minimum wiring by mode: Manual = power, two grounds, two coil wires. Auto = those plus TPS. Maps 1-4 = those plus RPM; speed, brake, external 0-5 V and thumbwheel are optional; handbrake and ABS inputs are optional overrides that unlock the diff. Feed fused at 10 A. Digital inputs switch at about 2.5 V and accept 5 V or 12 V pulses. TPS is tapped in parallel, not cut. Handbrake input expects about 11-14 V released and 0 V applied on OEM wiring (non-OEM switches need a 1 k pull-up). Coil check before power-up: "1.8 to 3 Ohms for a six speed transmission; or 4 to 5 Ohms for a five speed". — [MapDCCD V2 manual](http://mapdccd.com/media/MapDCCD_V2_installation_manual.pdf)
- MapDCCD auto mode uses "throttle position and your vehicles lateral acceleration using a built in 3-axis precision accelerometer"; the unit must be mounted fixed and calibrated. — [MapDCCD V2 manual](http://mapdccd.com/media/MapDCCD_V2_installation_manual.pdf)
- **DCCDPro Spiider** ($429; Spiider Plus $629): "utilizes the TPS (Throttle Position Sensor) and a G sensor" in place of the OEM wheel-speed data; needs the parking-brake state (diff opens with the brake on); defaults to auto mode on each power cycle; optional Left Foot Braking input ($50) and USB tuning kit ($50); can be driven from a knob, OEM STI thumbwheel or SI-Drive +/- switch; sold for "6 speed transmissions equipped with DCCD"; its vehicle selector lists WRX MY08-14 and Forester only up to MY08. DCCDPro also sells the DCCD transmission plug and receptacle separately. — [DCCDPro Spiider](https://www.dccdpro.com/product/dccdpro-universal-controller-spiider/); [DCCDPro setup post](https://www.dccdpro.com/technical-post/how-to-setup-a-spiider-dccd-controller/); [DCCDPro home](https://www.dccdpro.com/)
- **iWire iDCCD** ($949.99, 2008-2014 WRX version SKU PP-SUID001-GR-WRX): CAN-based, plug-in, app-configured, auto and manual modes. Listed fitments: 1998-2001 Impreza, 2002-2007 WRX, 2004-2008 Forester Turbo, 2008-2014 WRX, 2008-2021 STI, 2015-2021 WRX, 2022+ WRX. **No 2009-2013 Forester version is listed.** iWire states it "is not a replacement for the wiring changes required when converting an automatic chassis to a manual transmission". iWire's comparison post says competitors "rely on analog inputs like TPS and NPS that you have to tap at the ECU" while iDCCD can use analog or CAN. — [iWire 08-14 WRX iDCCD](https://iwireusa.com/products/2008-2014-wrx-idccd); [iWire comparison](https://iwireusa.com/blogs/iwire-university/subaru-dccd-controller-comparison); [iWire OEM vs aftermarket](https://iwireusa.com/blogs/iwire-university/oem-vs-aftermarket-dccd-in-your-subaru-swap)
- iWire DCCD Transmission Adapter ($149.99, PP-SUTAN02-0): mates an STI gearbox plug to a manual chassis harness for reverse lights and neutral switch (avoids P0851) and breaks out a red power wire plus white/black DCCD wires for any controller; "for manual cars only". — [iWire adapter](https://iwireusa.com/products/dccd-transmission-adapter)
- Other controller names seen once in a secondary source, not verified: Neetronics, RocketRally. — [subaruidiots.com](https://subaruidiots.com/transmission-sti-6-speed-swap-into-a-wrx/2/)

**Where the controller inputs exist on the 2010 Forester XT (FSM)**
- Throttle position (electronic throttle main sensor): ECM connector B134 pin 18, 0.64-0.72 V closed to 3.96 V fully open; sub sensor B134-28 (1.51-1.58 V to 4.17 V). Accelerator pedal main: B135-23 (1 V to 3.3 V); sub: B135-31. — [FSM EN(H4DOTC)(diag)-20](<X:/CARS/subie/2010/ENGINE 2 SECTION (H4DOTC)/ENGINE DIAGNOSTICS ENH4DOTCdiag/5 Engine Control Module ECM I-O Signal.pdf>)
- Engine speed output (tach pulse): ECM B136-22, "0 — 13 or more" V waveform. — [FSM EN(H4DOTC)(diag)-19](<X:/CARS/subie/2010/ENGINE 2 SECTION (H4DOTC)/ENGINE DIAGNOSTICS ENH4DOTCdiag/5 Engine Control Module ECM I-O Signal.pdf>)
- Vehicle speed pulse: VDC control module B310 pin 33, "Vehicle speed output signal ... 0 to 12 V pulse", wired GB to connector B36/i1 pin 2 then PG to combination meter i10 pin 31. — [FSM VDC(diag)-12](<X:/CARS/subie/2010/CHASSIS SECTION/VEHICLE DYNAMICS CONTROL VDC DIAGNOSTICS VDCdiag/5 Control Module I-O Signal.pdf>); [FSM WI-144](<X:/CARS/subie/2010/WIRING SYSTEM SECTION/41 Speedometer System.pdf>)
- Brake: ECM "Brake switch 2" B135-28 is 10-13 V with the pedal depressed, 0 V released; "Brake switch 1" B135-20 is the inverse. VDC module stop-light input is B310-30 (10-15 V with stop light on). — [FSM EN(H4DOTC)(diag)-20, -21](<X:/CARS/subie/2010/ENGINE 2 SECTION (H4DOTC)/ENGINE DIAGNOSTICS ENH4DOTCdiag/5 Engine Control Module ECM I-O Signal.pdf>); [FSM VDC(diag)-12](<X:/CARS/subie/2010/CHASSIS SECTION/VEHICLE DYNAMICS CONTROL VDC DIAGNOSTICS VDCdiag/5 Control Module I-O Signal.pdf>)
- Lateral G: both MAP and Spiider carry their own accelerometer, so no vehicle signal is needed. — [MapDCCD V2 manual](http://mapdccd.com/media/MapDCCD_V2_installation_manual.pdf); [DCCDPro setup post](https://www.dccdpro.com/technical-post/how-to-setup-a-spiider-dccd-controller/)

### Inferences
- Because the FSM equates "differential free" with under 0.5 V on the coil, an unpowered coil should leave the 2015 unit at its free state: the 41:59 planetary split plus whatever the mechanical limited-slip element contributes. This matches the vendor/forum "defaults to open" statements but no source tested a 2015 unit specifically.
- A controller for this coil must source about 4 A continuous at lock (FSM 3.6-4.0 A); MapDCCD's 10 A fuse is consistent with that.
- The FSM (1.2-2.5 ohm) and MapDCCD (1.8-3 ohm) resistance windows overlap but are not identical; the FSM figure is the one specific to the 2015 unit.
- The Forester's VDC speed pulse (B310-33, 0-12 V) is electrically within MapDCCD's stated speed-input range (5 V or 12 V pulses), so a speed-mapped mode looks feasible without any speed replicator. Pulses per mile were not found; MapDCCD has a software multiplier.
- iWire's iDCCD is the least certain fit for this car: no SH Forester part number, and an explicit caveat about automatic conversions.

### Gaps
- Coil inductance, PWM frequency and connector part number for the centre-diff plug: not found.
- Pulses-per-distance of the Forester VDC speed output: not found.
- Parking-brake switch pin on the 2010 Forester: not extracted (the wiring section "46 Parking Brake - Brake Fluid Level Warning Light System" exists in the FSM but was not read).
- No manufacturer statement on driving a 2015 unit long-term with the coil disconnected.

---

## 3. Ratios: 2015 STI 6MT, required rear differential, what the Forester has now

### Takeaway
The 2015 STI gearbox is 3.900 front / 1.103 transfer / **3.545 rear**; the Forester XT automatic currently has a **4.111** open rear diff ("T-type", ID code B1). A 4.111 or 3.90 rear diff behind this gearbox is a mismatch; the car needs a 3.545 rear diff (factory partner: R180 Torsen, ID code H5).

### Cited Findings
- 2015 STI 6MT ratios: 1st 3.636, 2nd 2.235, 3rd 1.521, 4th 1.137, 5th 0.971, 6th 0.756, reverse 3.545; front final (hypoid) 3.900; transfer reduction (helical) 1.103; rear final 3.545; helical front LSD; oil 4.1 L GL-5 75W-90. — [FSM 6MT(TY85)-2](<X:/CARS/subie/USDM WRX-STI FSM 2015 (VA)/TRANSMISSION SECTION/MANUAL TRANSMISSION AND DIFFERENTIAL 6MTTY85/1 General Description.pdf>); [FSM SPC-9](<X:/CARS/subie/USDM WRX-STI FSM 2015 (VA)/GENERAL INFORMATION SECTION/4 Specifications - WRX STI.pdf>)
- Transmission code for the 2015 STI is TY856UW9AA ("U: ... 6MT with driver's control center differential", "W: 2.5 L DOHC turbo"). — [FSM ID-7](<X:/CARS/subie/USDM WRX-STI FSM 2015 (VA)/GENERAL INFORMATION SECTION/7 Identification.pdf>)
- Cross-check, Rallispec chart row "TY856UW9AA US/CA STI MY15-17": 3.636 / 2.235 / 1.521 / 1.137 / 0.971 / 0.756, rev 3.545, transfer 1.100, final 3.900, DCCD 41:59 (centre diff 38913AA210), helical front (38410AA100), rear "R180 - 3.545" Torsen, oil pump "No". — [Rallispec chart](https://www.rallispec.com/downloads/Transmission%20ID%20Chart_Public.pdf)
- 2015 STI rear diff: "T-type", identification H5, Torsen LSD, 3.545 (39/11), 1.0 L. For comparison the 2015 WRX 6MT rear is B1, 4.111 (37/9), no LSD, 0.8 L and the CVT is B2, 3.900. — [FSM DI-2](<X:/CARS/subie/USDM WRX-STI FSM 2015 (VA)/CHASSIS SECTION/DIFFERENTIALS DI/1 General Description.pdf>); [FSM ID-7](<X:/CARS/subie/USDM WRX-STI FSM 2015 (VA)/GENERAL INFORMATION SECTION/7 Identification.pdf>)
- 2010 Forester 2.5 L Turbo 4AT: front final 4.111, rear final 4.111; rear differential "T-type", identification **B1**, 4.111 (37/9), LSD "None", 0.8 L. Non-turbo 4AT is TP 4.444; 5MT is T2 4.111. The ID code is white paint on the diff. — [FSM SPC-3](<X:/CARS/subie/2010/GENERAL INFORMATION SECTION/3 Specifications.pdf>); [FSM DI-2](<X:/CARS/subie/2010/CHASSIS SECTION/DIFFERENTIALS DI/1 General Description.pdf>); [FSM ID-5](<X:/CARS/subie/2010/GENERAL INFORMATION SECTION/6 Identification.pdf>)
- Cross-check: cars101 lists the 2010 Forester XT automatic final drive as 4.111 (non-turbo automatic 4.444) and "no manual available" on the XT. — [cars101 2010 Forester](https://www.cars101.com/subaru/forester/forester2010.html)
- Rule stated by vendors: the rear diff must equal the gearbox's rear ratio; a 3.54-rear six-speed uses a 1.1:1 transfer drop, and "not to install a 3.90 rear to 'correct' a 3.54 six-speed". Flatirons: "you WILL need to make sure you have the correct rear differential to match up with the reduction gear of the transmission"; MY06 was "the first year that came with the 1.1:1 reduction gear". — [Subimods blog](https://subimods.com/blogs/subimodsblog/sti-6-speed-swap-subaru-wrx); [Flatirons OEM transmissions](https://www.flatironstuning.com/subaru-oem-sti-transmissions-6-speed)
- 3.54 rear diff sources named by vendors: R180 3.54 = USDM 2006-2007 STI and Legacy Spec B (and, per Rallispec, every USDM STI MY06-21); R160 3.54 = "2002-2005 WRX rear" (gear set 38104AA060). An R180 ring and pinion does not fit an R160. A 2006-2007 WRX rear (3.70) matches no six-speed. — [Subimods blog](https://subimods.com/blogs/subimodsblog/sti-6-speed-swap-subaru-wrx); [Rallispec chart](https://www.rallispec.com/downloads/Transmission%20ID%20Chart_Public.pdf); [Flatirons 08-10 kit](https://www.flatironstuning.com/flatirons-tuning-6-speed-transmission-swap-package-08-10-wrx)
- R180 needs: STI-type rear axles (WRX rear axles do not fit an R180), its own mount ("Subaru OEM R180 Crossmember (08-21 STI)"), and a driveshaft/flange that matches (the R180 and R160 pinion flanges differ; yokes 38358AA000 small pattern and 38358AA040 large pattern are quoted for 2002-2007 parts). — [Subimods blog](https://subimods.com/blogs/subimodsblog/sti-6-speed-swap-subaru-wrx); [Flatirons 11-14 kit](https://www.flatironstuning.com/flatirons-tuning-6-speed-transmission-swap-package-11-14-wrx)
- Axle sizes: 2015 STI front shaft AC+AAR 28 mm, rear EBJ+EDJ 25 mm x 339.5 mm; 2010 Forester front EBJ+PTJ 26 mm, rear EBJ+DOJ 22 mm x 383.1 mm. — [FSM DS-3 (2015)](<X:/CARS/subie/USDM WRX-STI FSM 2015 (VA)/CHASSIS SECTION/DRIVE SHAFT SYSTEM DS/1 General Description.pdf>); [FSM DS-3 (2010)](<X:/CARS/subie/2010/CHASSIS SECTION/DRIVE SHAFT SYSTEM DS/1 General Description.pdf>)
- 2015 STI front axles plug into the gearbox with a circlip ("Replace the circlip of drive shaft with a new part") and the side-retainer oil seals are replaced whenever the shafts come out. — [FSM 6MT(TY85)-33, -35](<X:/CARS/subie/USDM WRX-STI FSM 2015 (VA)/TRANSMISSION SECTION/MANUAL TRANSMISSION AND DIFFERENTIAL 6MTTY85/6 Manual Transmission Assembly.pdf>)
- Forum anecdote (search summary only): on a 2009 SH an R180 "fits ... just fine" in the original Forester subframe once the longer rear-facing studs from the Forester diff are moved to the R180; for 2011-2014 WRX rear hubs STI rear axles go straight in, while 2008-2010 hubs need hybrid axles. — [subaruforester.org 441969 p.7 (not opened)](https://www.subaruforester.org/threads/2009-6-speed-transmission-swap-details.441969/page-7); [NASIOC t=2679062 (not opened)](https://forums.nasioc.com/forums/showthread.php?t=2679062)
- Seal part numbers conflict between two vendors for stub conversion: DCCDPro gives 806730041 left / 806730042 right; Subimods gives 806730042 left / 806730041 right. — [DCCDPro](https://www.dccdpro.com/technical-post/2008-sti-6-speed-trans-swap-guide/); contradicted by [Subimods blog](https://subimods.com/blogs/subimodsblog/sti-6-speed-swap-subaru-wrx)

### Inferences
- Front 3.900 against rear 3.545 x 1.103 = 3.910: the factory pairing is matched to within about 0.3 percent. The Forester's present 4.111 rear would give 4.111 x 1.103 = 4.534 against 3.900 front, about 16 percent mismatch, which a centre differential cannot tolerate.
- The owner's existing 2018 STI front axles are the type the 2015 gearbox is built for (male, circlip-retained, 28 mm), so the stub-conversion parts in the DCCDPro guide should not be needed. This is not confirmed by a source specific to this car.
- With 2018 STI rear axles and hubs already fitted, the factory-matched rear diff is the 2008+ STI R180 (3.545 Torsen, code H5). Whether those axles are currently plugged into the Forester's 4.111 R160 and so prove R160/R180 inner-spline interchange is something only the car can answer.
- An older (2002-2005 WRX) 3.54 R160 is a different-generation housing from the SH's "T-type" unit; vendors recommend it for 08-14 WRX kits but nothing found confirms how it mounts in an SH.

### Gaps
- Inner spline counts for 2008+ R160 versus R180 side gears: not found (forum posts conflict).
- Whether the SH rear subframe needs the "08-21 STI R180 crossmember" or only the stud change reported on the forum: not verified.
- Wikipedia "List of Subaru transmissions" was not used; the FSM plus Rallispec chart were treated as the two independent sources.

---

## 4. Fitment in the SH Forester / 2008-2014 WRX: mount, shifter, driveshaft, starter, clutch, pedals

### Takeaway
Everything forward of the driveshaft is standard STI hardware (pull-type 240 mm clutch, STI flywheel, STI slave, rod shifter with a reverse-lockout cable, MT crossmember set); the SH-specific unknowns are driveshaft length and the pedal box/firewall work, for which only anecdote was reachable.

### Cited Findings

**Crossmember and mount**
- 2015 STI 6MT is carried by a pitching stopper plus a "transmission cushion rubber" on a centre crossmember with separate front and rear crossmembers (torques 35 / 70 / 140 N-m). — [FSM 6MT(TY85)-29, -30](<X:/CARS/subie/USDM WRX-STI FSM 2015 (VA)/TRANSMISSION SECTION/MANUAL TRANSMISSION AND DIFFERENTIAL 6MTTY85/5 Transmission Mounting System.pdf>)
- 2010 Forester 5MT uses the same arrangement (front crossmember, rear crossmember, cushion rubber; 70 and 140 N-m), whereas the 4AT uses only a "transmission rear crossmember and rear cushion rubber" (35 / 70 N-m). — [FSM 5MT-28, -29](<X:/CARS/subie/2010/TRANSMISSION SECTION/MANUAL TRANSMISSION AND DIFFERENTIAL 5MT/4 Transmission Mounting System.pdf>); [FSM 4AT-41, -42](<X:/CARS/subie/2010/TRANSMISSION SECTION/AUTOMATIC TRANSMISSION 4AT/10 Transmission Mounting System.pdf>)
- Vendor: for 2008-2014 chassis use "GR linkage, shifter, mount, and crossmember"; the DCCDPro guide says the 2008 STI trans mount and support work without modification (in its GD context). — [Crawford guide](https://crawfordperformance.com/blogs/news/sti-6-speed-swap-guide); [DCCDPro](https://www.dccdpro.com/technical-post/2008-sti-6-speed-trans-swap-guide/)

**Shifter**
- 2015 STI shifter is a rod type (lever, rod, joint, stay, cushion rubber) with a "reverse check cable" and "reverse check lever" running to the gearbox; removal of the gearbox requires undoing "the joint COMPL, stay bolts and reverse check cable". — [FSM CS-4](<X:/CARS/subie/USDM WRX-STI FSM 2015 (VA)/TRANSMISSION SECTION/CONTROL SYSTEMS CS/1 General Description.pdf>); [FSM 6MT(TY85)-32](<X:/CARS/subie/USDM WRX-STI FSM 2015 (VA)/TRANSMISSION SECTION/MANUAL TRANSMISSION AND DIFFERENTIAL 6MTTY85/6 Manual Transmission Assembly.pdf>)
- The 2015 non-STI WRX 6MT is cable-shifted, so WRX (TY75) shifter parts do not apply to the STI box. — [FSM CS-5, CS-6](<X:/CARS/subie/USDM WRX-STI FSM 2015 (VA)/TRANSMISSION SECTION/CONTROL SYSTEMS CS/1 General Description.pdf>)
- Vendor: include "the complete STI shift linkage and shifter assembly, not just the transmission-side selector"; 08-14 interiors need "the matching STi shifter tower and surrounding trim". — [Crawford guide](https://crawfordperformance.com/blogs/news/sti-6-speed-swap-guide); [Chop Shop guide](https://chop-shop.org/blogs/news/wrx-six-speed-swap-guide-sti-6mt-compatibility-checklist-by-chassis-year)

**Driveshaft**
- 2010 Forester (all models): EDJ-type two-piece shaft; front section joint-to-joint 675.5 mm (AT) or 735.5 mm (MT); rear section 698 mm; tubes 63.5 / 57.5 mm. Wheelbase 2,615 mm. — [FSM DS-2 (2010)](<X:/CARS/subie/2010/CHASSIS SECTION/DRIVE SHAFT SYSTEM DS/1 General Description.pdf>); [FSM SPC-2](<X:/CARS/subie/2010/GENERAL INFORMATION SECTION/3 Specifications.pdf>)
- 2015 STI: "3UJ+CPS" type; front section 633.0 mm, rear section 753.5 mm; tubes 70.0 / 57.0 mm. Wheelbase 2,650 mm. (2015 WRX 6MT: EDJ, 735.5 + 723 mm.) — [FSM DS-2 (2015)](<X:/CARS/subie/USDM WRX-STI FSM 2015 (VA)/CHASSIS SECTION/DRIVE SHAFT SYSTEM DS/1 General Description.pdf>); [FSM SPC-8](<X:/CARS/subie/USDM WRX-STI FSM 2015 (VA)/GENERAL INFORMATION SECTION/4 Specifications - WRX STI.pdf>)
- The 2015 STI is described by Subaru as having "a one-inch longer wheelbase than the previous WRX STI". — [Subaru 2015 STI press kit](https://media.subaru.com/pressrelease/575/1/2015-subaru-wrx-sti)
- Vendor choices for the nearest chassis (08-14 WRX): with an R160, the "Subaru OEM Driveshaft (08-11 WRX Auto)"; with an R180, the "Subaru OEM Driveshaft (08-14 STI)". For a 15-21 chassis, the "(15-21 STI)" shaft. — [Flatirons 08-10 kit](https://www.flatironstuning.com/flatirons-tuning-6-speed-transmission-swap-package-08-10-wrx); [Flatirons 15-21 kit](https://www.flatironstuning.com/flatirons-tuning-6-speed-transmission-swap-package-15-21-wrx-1)
- Both gearboxes take a slip (sleeve) yoke: "Insert the sleeve yoke into the transmission" appears in both manuals. — [FSM DS-12 (2010)](<X:/CARS/subie/2010/CHASSIS SECTION/DRIVE SHAFT SYSTEM DS/2 Propeller Shaft.pdf>); [FSM DS-14 (2015)](<X:/CARS/subie/USDM WRX-STI FSM 2015 (VA)/CHASSIS SECTION/DRIVE SHAFT SYSTEM DS/2 Propeller Shaft.pdf>)
- Part 27111SC021 is listed by Subaru's catalogue as "PROPELLER SHAFT ASSEMBLY" superseding 27111SC020 (search-result summary; the catalogue page itself returned 403). — [parts.subaru.com (not opened)](https://parts.subaru.com/p/Subaru__Forester/PROPELLER-SHAFT-ASSEMBLY/49236499/27111SC021.html)
- Forum anecdote (search summary only): in Forester 6MT swaps "the issue ... is really the carrier bearing mount differences from the stock foz driveshaft vs. the sti driveshaft"; options quoted are to use the automatic driveshaft (changing its rear flange for an R180), shim, or move the Forester carrier mount onto the STI shaft; another poster says an automatic shaft from an SG Forester or GD Impreza is plug-and-play (older chassis). — [subaruforester.org 158121 (not opened)](https://www.subaruforester.org/threads/the-6-speed-forester-thread.158121/page-3)

**Clutch, flywheel, release system**
- 2015 STI clutch: **pull type**, cover set load 9,120 N, disc 240 x 160 mm, input spline 25.2 mm OD with 24 teeth, "conventional" (solid) flywheel, release lever on a removable "clutch release lever shaft", pedal full stroke 130-135 mm. — [FSM CL-2, CL-3](<X:/CARS/subie/USDM WRX-STI FSM 2015 (VA)/TRANSMISSION SECTION/CLUTCH SYSTEM CL/1 General Description.pdf>)
- 2010 Forester 5MT clutch for comparison: push type, 225 x 150 mm, same 25.2 mm / 24-tooth spline, flexible flywheel, pedal stroke 130-135 mm. — [FSM CL-2 (2010)](<X:/CARS/subie/2010/TRANSMISSION SECTION/CLUTCH SYSTEM CL/1 General Description.pdf>)
- Vendor: clutch kits and flywheels are common across "04-21 STI"; slave cylinder "06-21 STI"; "push-type and pull-type systems are not interchangeable without the correct fork, bearing, pressure plate, and related hardware". — [Flatirons 08-10 kit](https://www.flatironstuning.com/flatirons-tuning-6-speed-transmission-swap-package-08-10-wrx); [Crawford guide](https://crawfordperformance.com/blogs/news/sti-6-speed-swap-guide)
- Gearbox removal on the STI requires pulling the release shaft with a 6 mm bolt after removing a plug, because the bearing is captive in the pull-type cover. — [FSM 6MT(TY85)-32](<X:/CARS/subie/USDM WRX-STI FSM 2015 (VA)/TRANSMISSION SECTION/MANUAL TRANSMISSION AND DIFFERENTIAL 6MTTY85/6 Manual Transmission Assembly.pdf>)

**Starter**
- 2015 STI starter: Denso 428000-5760, reduction type, 12 V 1.0 kW, 9 pinion teeth. — [FSM SC(STI)-2](<X:/CARS/subie/USDM WRX-STI FSM 2015 (VA)/ENGINE 1 SECTION (STI)/STARTING-CHARGING SYSTEMS SCSTI/1 General Description.pdf>)
- 2010 Forester turbo (AT) starter: Mitsubishi M000T20175, 12 V 1.4 kW, 9 pinion teeth. Non-turbo MT starter: M000T30475, 1.0 kW, **8** teeth. — [FSM SC(H4SO)-2](<X:/CARS/subie/2010/ENGINE 1 SECTION (H4SO)/STARTING-CHARGING SYSTEMS SCH4SO/1 General Description.pdf>)
- Vendor statements conflict in scope: DCCDPro says slave and starter are reusable (GD WRX manual context); Subimods says "the five-speed starter fits. Flywheel ring-gear diameter does not change"; Flatirons adds a starter to its 15-21 WRX kit; Crawford warns "starter clearance is a common pitfall ... when combining parts from different years". — [DCCDPro](https://www.dccdpro.com/technical-post/2008-sti-6-speed-trans-swap-guide/); [Subimods blog](https://subimods.com/blogs/subimodsblog/sti-6-speed-swap-subaru-wrx); [Flatirons 15-21 kit](https://www.flatironstuning.com/flatirons-tuning-6-speed-transmission-swap-package-15-21-wrx-1); [Crawford guide](https://crawfordperformance.com/blogs/news/sti-6-speed-swap-guide)

**Pedals, hydraulics, firewall**
- Forum anecdote (search summary only, 2009 SH thread): needed "a clutch and brake pedal assembly" plus master/slave hardware; the firewall has a covered clutch-master opening ("removing the rubber plate and firewall material ... that covers the master cylinder hole") and "2 bolts tac welded into place that thread into the master cylinder"; items listed include banjo bolt, hose bracket hardware and clevis pin. — [subaruforester.org 441969 (not opened)](https://www.subaruforester.org/threads/2009-6-speed-transmission-swap-details.441969/)
- Aftermarket clutch master cylinders are catalogued for the 2009-2013 Forester (e.g. Perfection 800129, Beck Arnley 072-9828, LuK LMC645), consistent with a factory manual pedal/master existing for this body (US 2.5X 5MT); search-result summary only, listing not opened. — [parts listing (not opened)](https://www.partsgeek.com/mmparts/clutch_master_cylinder/subaru/forester.html)

### Inferences
- Shaft arithmetic from the two manuals (my own, treat with caution): Forester AT total joint-to-joint 675.5 + 698 = 1,373.5 mm; 2015 STI 633.0 + 753.5 = 1,386.5 mm; Forester 5MT 1,433.5 mm. The Forester is 35 mm shorter in wheelbase than the 2015 STI, so a 2015 STI shaft is unlikely to be right as-is; the Forester's own automatic shaft is only 13 mm shorter than the 2015 STI shaft overall. That is consistent with vendors choosing an automatic-car shaft for R160 builds, but rear-flange position differs between R160 and R180 and centre-bearing position differs between shafts, so it does not prove 27111SC021 fits.
- If an R180 is fitted, the stock Forester shaft's rear flange will not match (vendor statement for WRX); expect either an STI 08-14 shaft or a flange change, then check centre-bearing alignment.
- The Forester's present 9-tooth automatic starter and the STI's 9-tooth starter match in tooth count, while the Forester 5MT starter is 8-tooth; with an STI flywheel the STI-spec starter is the safe default. Not confirmed by any source for this exact combination.
- An automatic SH needs the MT crossmember set and cushion rubber, since the 4AT uses a different single rear crossmember.

### Gaps
- 2008-2014 STI and 2008-2011 WRX automatic driveshaft lengths: not found, so the best SH driveshaft cannot be stated from sources.
- Part numbers for the STI crossmembers, cushion rubber, shifter assembly, reverse check cable, pedal box and clutch master for an SH: not found.
- Whether the 2015 STI shift rod/stay length suits the SH console opening: not found (the only length data is DCCDPro's 2008-into-GD note).
- Whether the 4EAT flexplate bolts/crank spacer differ for the STI flywheel on an EJ255: not found.

---

## 5. Transmission-side electrics on the 2015 STI 6MT, and where they land on the Forester

### Takeaway
The 2015 STI gearbox has exactly three electrical items, all on one grey 6-pin connector (T9, mates to body connector B128): DCCD coil on pins 1 and 4, neutral switch on pins 2 and 5, reverse switch on pins 3 and 6. It has no speed sensor and no oil-temperature sensor. On the Forester side everything arrives at the automatic's B12/B11 connectors, where the reverse-lamp pair and the starter-inhibit pair are identified in the FSM.

### Cited Findings

**2015 STI gearbox harness (transmission cord)**
- Connector list for the EJ (STI) manual gearbox: T9 6-pole grey to B128 (bulkhead harness); T12 2-pole brown "Neutral position switch 1"; T13 2-pole grey "Back-up light switch"; T16/T17 2-pole "Center differential"; T5 4-pole to B19 and T6 4-pole are the rear oxygen sensor, not the gearbox. No speed sensor or temperature sensor appears. — [FSM WI-445](<X:/CARS/subie/USDM WRX-STI FSM 2015 (VA)/WIRING SYSTEM SECTION/66 Engine Wiring Harness and Transmission Cord.pdf>)
- Gearbox component list shows only "Neutral switch" and "Back-up light switch" on the case (plus harness stay and bracket). — [FSM 6MT(TY85)-5](<X:/CARS/subie/USDM WRX-STI FSM 2015 (VA)/TRANSMISSION SECTION/MANUAL TRANSMISSION AND DIFFERENTIAL 6MTTY85/1 General Description.pdf>)
- **DCCD coil**: coil to T16 pin 2 (B) to T9 pin 1, on to B128 pin 1 (R/W) and module B380-15 (+); coil to T16 pin 1 (G) to T9 pin 4, on to B128 pin 4 (Y/R) and module B380-32 (-). The coil plug inside the extension case is disconnected when the centre diff is removed and is fixed to the oil guide on refit. — [FSM WI-156](<X:/CARS/subie/USDM WRX-STI FSM 2015 (VA)/WIRING SYSTEM SECTION/17 Drivers Control Center Differential Control System.pdf>); [FSM 6MT(TY85)-56](<X:/CARS/subie/USDM WRX-STI FSM 2015 (VA)/TRANSMISSION SECTION/MANUAL TRANSMISSION AND DIFFERENTIAL 6MTTY85/17 Center Differential.pdf>)
- **Neutral position switch**: brown connector on the case; measured at the 6-pin harness connector "2 and 5": less than 1 ohm in neutral, 1 megohm or more in any gear; 32 N-m, new gasket. Circuit: ECM C35 (G/W) to B128 pin 2 / T9 pin 2, (B) to T12/T2 pin 1, switch, T2/T12 pin 2 (LG/Y) to T9 pin 5 / B128 pin 5 (L) onward to a joint. — [FSM 6MT(TY85)-41](<X:/CARS/subie/USDM WRX-STI FSM 2015 (VA)/TRANSMISSION SECTION/MANUAL TRANSMISSION AND DIFFERENTIAL 6MTTY85/12 Neutral Position Switch.pdf>); [FSM WI-203](<X:/CARS/subie/USDM WRX-STI FSM 2015 (VA)/WIRING SYSTEM SECTION/19 Engine Electrical System.pdf>)
- **Back-up light switch**: grey connector on the case; measured at the 6-pin connector "3 and 6": less than 1 ohm in reverse, 1 megohm or more otherwise; 32 N-m. Circuit: F/B fuse No. 18 (IG) (V) to B128 pin 3 / T9 pin 3, (G/W) to T13/T1 pin 1, switch, pin 2 (G) to T9 pin 6 / B128 pin 6 (BR) to the lamps and body unit. — [FSM 6MT(TY85)-40](<X:/CARS/subie/USDM WRX-STI FSM 2015 (VA)/TRANSMISSION SECTION/MANUAL TRANSMISSION AND DIFFERENTIAL 6MTTY85/11 Back-up Light Switch.pdf>); [FSM WI-107](<X:/CARS/subie/USDM WRX-STI FSM 2015 (VA)/WIRING SYSTEM SECTION/9 Back-up Light System.pdf>)
- Location: the single "Neutral position switch backup light switch connector" sits next to the rear oxygen sensor connector at the back of the engine bay, reached with the intercooler off; a "transmission radio ground cord" also bolts to the clutch housing. — [FSM 6MT(TY85)-31](<X:/CARS/subie/USDM WRX-STI FSM 2015 (VA)/TRANSMISSION SECTION/MANUAL TRANSMISSION AND DIFFERENTIAL 6MTTY85/6 Manual Transmission Assembly.pdf>); [FSM 6MT(TY85)-3](<X:/CARS/subie/USDM WRX-STI FSM 2015 (VA)/TRANSMISSION SECTION/MANUAL TRANSMISSION AND DIFFERENTIAL 6MTTY85/1 General Description.pdf>)
- The rear differential oil temperature sensor in the STI DCCD system is on the rear diff (connector R11, two wires through R339/i2 to the combination meter pins 24 and 34), not on the gearbox. — [FSM WI-157](<X:/CARS/subie/USDM WRX-STI FSM 2015 (VA)/WIRING SYSTEM SECTION/17 Drivers Control Center Differential Control System.pdf>)
- STI starter interlock is a pedal-mounted "clutch start switch" (B106) in the starter relay coil circuit, not a gearbox switch. — [FSM WI-203](<X:/CARS/subie/USDM WRX-STI FSM 2015 (VA)/WIRING SYSTEM SECTION/19 Engine Electrical System.pdf>)

**2010 Forester side (automatic turbo car)**
- Transmission connectors on the turbo AT car: T3 (12-pole black) to B12 (grey); T4 (20-pole grey) to B11; T5 (4-pole) to B19 with T6 = rear oxygen sensor; T7 (9-pole black) = inhibitor switch. Manual Foresters instead have T1 (2-pole grey) to B24 and T2 (2-pole brown) to B25. — [FSM WI-181, WI-183](<X:/CARS/subie/2010/WIRING SYSTEM SECTION/58 Engine Wiring Harness and Transmission Cord.pdf>)
- **Reverse lamps**: F/B fuse No. 18 (IG), wire GL, to B12 pin 9; return from the inhibitor switch on B12 pin 10, wire BrY, to the lamp joint (B434/B435) and rear lamps. On manual cars the same two wires go to B24 pin 2 (GL) and pin 1 (BrY), and a BrY branch also feeds body integrated unit B280 pin B18 ("MT" only). — [FSM WI-105](<X:/CARS/subie/2010/WIRING SYSTEM SECTION/24 Back-up Light System.pdf>)
- **Starter inhibit**: starter relay B225 pin 10 (WR) to B12 pin 12, through the inhibitor switch P/N contacts (T7 pins 6 and 9), back on B12 pin 11 (WB) to the starter solenoid B14. ECM C31 (WR) is tied to the relay-side node, C32 (WB) to the ignition ST line, C20 (BL) drives the relay coil. — [FSM WI-63](<X:/CARS/subie/2010/WIRING SYSTEM SECTION/8 Starter System.pdf>); [FSM WI-49](<X:/CARS/subie/2010/WIRING SYSTEM SECTION/5 Engine Electrical System.pdf>)
- How a manual Forester differs (non-turbo 5MT drawing): relay pin 10 goes straight to the starter; ECM C32 comes from the clutch start switch B106 (pin 1 WB in, pin 2 LW out); ECM C31 (GB) goes to the neutral position switch via B25 pin 2, with B25 pin 1 (BOr) as the return. Wire colours at C31/C32/relay differ between MT and AT builds (drawing notes *1-*3). — [FSM WI-36](<X:/CARS/subie/2010/WIRING SYSTEM SECTION/5 Engine Electrical System.pdf>); [FSM WI-62](<X:/CARS/subie/2010/WIRING SYSTEM SECTION/8 Starter System.pdf>)
- ECM pin functions on the turbo ECM: "Neutral position switch" B136-31 (ON 0 V, OFF 10-13 V); "Starter switch" B136-32; "Starter relay" B136-20; "Clutch switch" B136-25 (0 V depressed, 10-13 V released). — [FSM EN(H4DOTC)(diag)-18, -20](<X:/CARS/subie/2010/ENGINE 2 SECTION (H4DOTC)/ENGINE DIAGNOSTICS ENH4DOTCdiag/5 Engine Control Module ECM I-O Signal.pdf>)
- Forester 5MT neutral switch has the same sense as the STI one: less than 1 ohm in neutral, 1 megohm or more in gear. — [FSM 5MT-33](<X:/CARS/subie/2010/TRANSMISSION SECTION/MANUAL TRANSMISSION AND DIFFERENTIAL 5MT/7 Switches and Harness.pdf>)
- iWire: neutral switches "default to closed" on 2005+ Impreza/WRX/STI and must match what the ECU expects or AVCS and cruise misbehave; the neutral switch is separate from the clutch starter interlock, which "in most models has no connection to the ECU"; all neutral switches share a thread. — [iWire NPS article](https://iwireusa.com/blogs/iwire-university/neutral-position-switch-and-your-subaru-transmission-swap)
- The Forester VDC module has manual-only inputs: "Back-up light switch (MT model only)", "Clutch switch (MT model only)" and a hill start assist lamp "(MT model only)". — [FSM VDC(diag)-14](<X:/CARS/subie/2010/CHASSIS SECTION/VEHICLE DYNAMICS CONTROL VDC DIAGNOSTICS VDCdiag/5 Control Module I-O Signal.pdf>)

**Checklist of every wire on the gearbox (2015 STI, connector T9)**

| T9 pin | Gearbox-side wire | Function | Factory STI partner (B128) | Spec |
|---|---|---|---|---|
| 1 | B | DCCD coil (factory +) | R/W to B380-15 | 1.2-2.5 ohm across pins 1-4 |
| 4 | G | DCCD coil (factory -) | Y/R to B380-32 | up to about 4 A at lock |
| 2 | B | Neutral switch | G/W to ECM C35 | under 1 ohm in neutral |
| 5 | LG/Y | Neutral switch return | L | open in gear |
| 3 | G/W | Reverse switch feed | V from F/B fuse 18 (IG) | under 1 ohm in reverse |
| 6 | G | Reverse switch out | BR to lamps | open otherwise |

Sources for the table: [FSM WI-156](<X:/CARS/subie/USDM WRX-STI FSM 2015 (VA)/WIRING SYSTEM SECTION/17 Drivers Control Center Differential Control System.pdf>); [FSM WI-203](<X:/CARS/subie/USDM WRX-STI FSM 2015 (VA)/WIRING SYSTEM SECTION/19 Engine Electrical System.pdf>); [FSM WI-107](<X:/CARS/subie/USDM WRX-STI FSM 2015 (VA)/WIRING SYSTEM SECTION/9 Back-up Light System.pdf>).

### Inferences
- Reverse lamps on the Forester should work by putting the STI reverse switch (T9 pins 3 and 6) across the two wires that used to go to the inhibitor switch: B12 pin 9 (GL, fused IG feed) and B12 pin 10 (BrY, to lamps). Polarity does not matter for a plain switch.
- The starter will not crank until B12 pin 12 (WR) and B12 pin 11 (WB) are joined, either permanently or through a clutch start switch; the factory manual layout puts the clutch switch on the ECM C32 input instead, which is an engine-computer decision for the other researcher.
- On the automatic turbo harness the ECM's "neutral" pin C31 shares a wire with the starter-inhibit loop, so the STI neutral switch cannot simply be dropped onto it without deciding how that loop is handled. Flagged for the ECM researcher; not resolved here.
- The DCCD pair (T9 pins 1 and 4) has no counterpart in the Forester harness and must be run new to the standalone controller.
- With the automatic removed, nothing gearbox-mounted remains to feed the old TCU's front/rear/turbine speed or ATF temperature inputs; the 6MT offers no substitute signals.

### Gaps
- Terminal/housing part numbers for T9/B128: not found (DCCDPro and iWire sell mating plugs; iWire's adapter targets manual chassis).
- Pin assignment of the 2008-2014 STI gearbox connector (whether it is the same single 6-pin layout): not verified.
- Where B128 pin 5 (neutral switch return, wire L) terminates on the STI (continuation "C" on WI-203): not followed; assumed ground-side, unverified.

---

## 6. Vehicle speed: does the 6MT have a sensor, and how the SH gets speed

### Takeaway
The 2015 STI gearbox has no vehicle speed sensor, and the 2010 Forester does not need one: its speedometer is fed by a dedicated 0-12 V pulse wire from the VDC module, and the VDC module computes speed from the four wheel sensors.

### Cited Findings
- No speed sensor is in the STI manual-gearbox connector list or component list. — [FSM WI-445](<X:/CARS/subie/USDM WRX-STI FSM 2015 (VA)/WIRING SYSTEM SECTION/66 Engine Wiring Harness and Transmission Cord.pdf>); [FSM 6MT(TY85)-5](<X:/CARS/subie/USDM WRX-STI FSM 2015 (VA)/TRANSMISSION SECTION/MANUAL TRANSMISSION AND DIFFERENTIAL 6MTTY85/1 General Description.pdf>)
- "The 2008 transmission has no speed sensor"; 2008-and-newer STI six-speeds "no longer have the vehicle speed sensor on the front differential". — [DCCDPro](https://www.dccdpro.com/technical-post/2008-sti-6-speed-trans-swap-guide/); [Subimods blog](https://subimods.com/blogs/subimodsblog/sti-6-speed-swap-subaru-wrx)
- 2010 Forester speedometer circuit: combination meter i10 pin 31 (PG) to i1/B36 pin 2 (GB) to VDC CM B310 pin 33; meter power from F/B fuse No. 5 (IG). No transmission connection. — [FSM WI-144](<X:/CARS/subie/2010/WIRING SYSTEM SECTION/41 Speedometer System.pdf>)
- VDC module I/O: "Vehicle speed output signal" pin 33 is a 0-to-12 V pulse; CAN (+) pin 35, CAN (-) pin 10; wheel sensors are powered two-wire units (4.5-16.5 V supply, 5.9-16.8 mA rectangular signal): FL supply 26 / signal 1, FR 5 / 6, RL 2 / 27, RR 3 / 4. — [FSM VDC(diag)-12](<X:/CARS/subie/2010/CHASSIS SECTION/VEHICLE DYNAMICS CONTROL VDC DIAGNOSTICS VDCdiag/5 Control Module I-O Signal.pdf>)
- By contrast the 2015 STI cluster gets speed over CAN only (meter pins 32/33 CAN, no pulse wire). — [FSM WI-387](<X:/CARS/subie/USDM WRX-STI FSM 2015 (VA)/WIRING SYSTEM SECTION/51 Speedometer System.pdf>)
- iWire: "With CAN equipped cars the speed information comes directly from the ABS module via the CAN wiring, so whether the speed sensor is built into the transmission or not doesn't matter"; CAN-equipped models "do not have issues with the DCCD transmission swap assuming that the car came from the factory with a manual transmission (auto to manual conversions are another can of worms)". — [iWire OEM vs aftermarket](https://iwireusa.com/blogs/iwire-university/oem-vs-aftermarket-dccd-in-your-subaru-swap)

### Inferences
- Nothing transmission-mounted is required for the Forester's speedometer. How the ECM receives vehicle speed (CAN from VDC) is the CAN/ECM researchers' scope; the ECM I/O table read here shows no hard-wired vehicle-speed input pin among the pins reviewed, which is consistent with CAN delivery but was not exhaustively checked.
- B310-33 is the natural tap for a DCCD controller's speed input.

### Gaps
- Pulse rate of B310-33 versus road speed: not found.
- The automatic's TCU used its own front/rear output-shaft sensors; what the ECM or VDC expect from the TCU over CAN is outside this note.

---

## 7. 2015+ STI six-speeds versus 2008-2014 units: what matters for a swap

### Takeaway
Internally the 2015-2017 box is the 2008-2014 box (same ratios, same centre and front diff part numbers); 2018+ boxes changed the centre diff, and 2019-2021 changed third gear. Swap-relevant differences are peripheral: driveshaft, and for 2018+ the centre-diff type.

### Cited Findings
- Rallispec chart: TY856UW1MA (US/CA STI MY08-14) and TY856UW9AA (MY15-17) list identical ratios, transfer 1.100, final 3.900, DCCD 41:59 centre diff 38913AA210, front diff 38410AA100, R180 3.545 Torsen, no oil pump. TY856UW6AA (MY18) has centre diff 38913AA260; TY856UW6AB (MY19-21 and MY18 Type RA) also has 3rd gear 1.591. — [Rallispec chart](https://www.rallispec.com/downloads/Transmission%20ID%20Chart_Public.pdf)
- 2018 change: "the center differential is exclusively electronically controlled", versus a combination of mechanical and electronic control before; the same press-kit page also says the 6-speed "features a revised 3rd gear ratio and a short-throw shifter". — [Subaru 2018 STI press kit](https://media.subaru.com/pressrelease/1169/1/2018-subaru-wrx-sti-press-kit); the revised 3rd gear is placed at MY19-21 (not MY18 base) by the [Rallispec chart](https://www.rallispec.com/downloads/Transmission%20ID%20Chart_Public.pdf), so the two disagree on the year
- Vendor parts commonality across years: clutch and flywheel "04-21 STI"; slave cylinder "06-21 STI"; R180 crossmember "08-21 STI"; rear axles "11-21 STI"; front axles "10-21 STI"; driveshaft split "08-14 STI" versus "15-21 STI". — [Flatirons 11-14 kit](https://www.flatironstuning.com/flatirons-tuning-6-speed-transmission-swap-package-11-14-wrx); [Flatirons 15-21 kit](https://www.flatironstuning.com/flatirons-tuning-6-speed-transmission-swap-package-15-21-wrx-1)
- Flatirons sells the "6-Speed-USDM 15-17 STI Transmission" as the transmission option inside its 08-10 and 11-14 WRX kits, while warning the kits are designed around the 2007 box and other years must be checked. — [Flatirons 08-10 kit](https://www.flatironstuning.com/flatirons-tuning-6-speed-transmission-swap-package-08-10-wrx)
- Seller claim seen in a search summary (page itself returned 404): a 15+ STI swap into an 08-14 WRX is "all parts ... compatible but you will need the 08-14 STI driveshaft". — [Redline listing (not opened)](https://redlineautoparts.com/subaru/2015-2020-wrx-sti/2015-2017-subaru-wrx-sti-6-speed-manual-transmission-swap-kit-dccd-differential-axles-fits-2008-2021-wrx-73k-ss013)
- Retail listings title an OEM shift linkage rod as "6MT 2008-2021 STI" (search-result title only). — [FastWRX listing (not opened)](https://www.fastwrx.com/products/subaru-shift-linkage-rod-6mt-2008-2021-sti)
- The 2015 factory DCCD module is CAN-only (see section 2), so nothing from the 2015 donor's control side transfers. — [FSM 6MT(diag)-6](<X:/CARS/subie/USDM WRX-STI FSM 2015 (VA)/TRANSMISSION SECTION/MANUAL TRANSMISSION AND DIFFERENTIAL DIAGNOSTICS 6MTdiag/5 Drivers Control Center Differential DCCD Control Module I-O Signal.pdf>)

### Inferences
- A 2015 box behaves, for swap purposes, like a 2008-2014 box: same rear ratio requirement (3.545), same clutch family, same coil-drive requirement. Standalone controller settings published for 2008-2014 units should carry over; for a 2018+ unit they may not, because the mechanical limited-slip element was removed.
- The STI driveshaft is the one clearly year-specific item, and for an SH Forester neither STI shaft is a known fit.

### Gaps
- Any difference in the gearbox electrical connector, shifter rod length or reverse-check cable between 2008-2014 and 2015: not found in a readable source.
- Flatirons' "best year" guidance is in a video; the page text gives no 2015-specific caveats.

---

## 8. Sanity check: 2018 STI hubs with the SH Forester's ABS/VDC

### Takeaway
Sources agree with the owner's observation: the SH Forester and 2008-2021 STI are in the same wheel-speed sensor family, and both manuals describe the same hardware (magnetic encoder built into the hub unit).

### Cited Findings
- iWire groups "2008-2021 STi" and "2009-current Forester" together as the newer CAN-bus type and says hubs must match the chassis family; mixing families gives a waveform "not what your ABS module expects". — [iWire hubs](https://iwireusa.com/blogs/iwire-university/subaru-hub-swaps-and-the-effects-on-abs-and-wheel-speed)
- 2010 Forester: "the rear magnetic encoder is integrated with rear hub unit bearing". 2015 STI: "the rear magnetic encoder is integrated with the hub unit COMPL - rear axle". — [FSM VDC-27 (2010)](<X:/CARS/subie/2010/CHASSIS SECTION/VEHICLE DYNAMICS CONTROL VDC VDC/10 Rear Magnetic Encoder.pdf>); [FSM VDC-35 (2015)](<X:/CARS/subie/USDM WRX-STI FSM 2015 (VA)/CHASSIS SECTION/VEHICLE DYNAMICS CONTROL VDC VDC/12 Rear Magnetic Encoder.pdf>)
- Forester VDC sensor interface: powered two-wire sensors, 5.9-16.8 mA rectangular signal. — [FSM VDC(diag)-12](<X:/CARS/subie/2010/CHASSIS SECTION/VEHICLE DYNAMICS CONTROL VDC DIAGNOSTICS VDCdiag/5 Control Module I-O Signal.pdf>)
- iWire says CAN-era models "use the same connectors" for wheel-speed harnesses. — [iWire hubs](https://iwireusa.com/blogs/iwire-university/subaru-hub-swaps-and-the-effects-on-abs-and-wheel-speed)

### Inferences
- Since the owner's car reads correct speed with these hubs, the encoder pole count is evidently compatible; rolling-radius (tyre) changes, not the hubs, would be the remaining speed-scaling variable.

### Gaps
- Encoder pole counts for 2009-2013 Forester versus 2015+ STI hubs: not found in either manual or in iWire's article.
- No source specifically tests 2018 STI hubs on an SH Forester.
