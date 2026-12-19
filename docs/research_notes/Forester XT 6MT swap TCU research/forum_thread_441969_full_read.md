# subaruforester.org thread 441969, "2009 - 6 Speed Transmission swap details?", read in full

Source: https://www.subaruforester.org/threads/2009-6-speed-transmission-swap-details.441969/ (7 pages, 197 posts, 185 unique once the first post repeated on each page is removed). Read on 2026-12-07 through the owner's own Chrome. The 84 posts touching electronics were read in full; the rest are mechanical install steps.

All of this is forum report, not factory documentation. Short quotes only; the rest is paraphrase.

## The original build (Superacerc)
- **Car and parts:** a 2009 US Forester XT 4EAT with a ~2004 JDM STI 6-speed (5x100). That box has its own speed sensor. He used an R180 rear diff with the stock Forester driveshaft, redrilling the R180 flange 45 degrees for the Forester bolt pattern. He used a DCCDPro controller and kept the stock Forester hubs, ABS sensors and ABS module.
- **Speedometer:** he wired the 6-speed's speed sensor (3 wires) into the light-grey firewall plug where the 4EAT sensor connected. His speedo kept the 4EAT's calibration. **This does not apply to a 2015 box, which has no speed sensor.**
- **Starter, "parking wire":** on the black firewall plug from the 4EAT range switch, the corner yellow/red wire is ground. The fatter wire next to it is "Park"; grounding it lets the car crank. He wired the clutch-pedal starter switch across Park and ground. He did **not** use the 6-speed's neutral switch. His reason: the 6MT switch is open in neutral, while the 4EAT circuit closes in P/N, so the logic is the opposite. He notes there is a proper ECU pin for the clutch switch but did not use it.
- **Key release:** in the 10-pin plug for the removed automatic shifter, he joined two pairs ("red and red", "black and blue"). One pair is the park/key-lock inhibitor, so the key comes out. The other tells the OBD-II port the ignition is on.
- **Reverse lights:** the wire next to the Park wire on the black plug is reverse (green with stripe, third from the corner ground). He fed a key-on 12 V pin through the 6-speed reverse switch to that wire.
- **DCCDPro:** throttle-position input from the ECU plug nearest the passenger seat, pin 18 (white wire). Handbrake wire spliced in. Power taken from the cigarette-lighter circuit.

## What "Fixed problem.....still using cobb....no codes" actually fixed (page 3 to page 4)
- **The problem:** after the swap he had a CEL, and the Accessport would not talk to the ECU.
- **Cause:** the unplugged shifter plug. Without it the OBD port does not see ignition-on.
- **Fix:**
  - Plug the shifter connector back in (later, jumper it).
  - Read the code.
  - Delete that code in AccessTuner Race and reflash.
- **Result:** no CEL, still on Cobb, and he says he did not need the ECU's manual-mode pin.
- **What it did NOT fix:** his concluding remarks say the ABS module is still non-functional, which also disables traction control and cruise. He blames losing the TCU that "took care of the ABS speed sensor data". The workarounds he names are a WRX ECU or a WRX ABS module; he never reported solving it.

## Later posters
- **iWire, reported by one poster:** a full ECU swap is "damn near impossible without a donor car" on a CAN car.
- **nate_fisher:** suggests an 08–14 WRX ECU and key combo, and re-marrying the Accessport.
- **Strubby89:** U0101 ("unable to communicate with TCU") is his only code after the swap.
- **tytyytyt:** asks whether a WRX ABS pump makes ABS/VDC work. No answer.
- **Jase3040, the important one:**
  - He fitted a WRX ABS pump and the ABS light stayed on.
  - Swapping the ECU stopped the car starting (immobilizer).
  - What worked: someone from a Facebook SH Forester group changed his ROM so the ECU "thinks it's a wrx and no longer a forester". He doesn't know what was changed.
  - Separately, with only the P0600 code deleted, the throttle would not fully open on a 3rd-gear pull until about 4,800 rpm. The ROM conversion cured that.
- **Rikiswapped, 2008 Impreza 2.5i 4EAT to 5MT:**
  - Codes: P0600 (serial communication), C0047 (CAN communication, "ABS will not function"), C0021 and C0071.
  - The car is in limp mode.
- **STA:** asks whether the ABS issue is only on automatic-to-manual swaps. No answer.

## What this means for the owner's car (inference)
- Following the thread exactly gives a car that runs without a CEL but has **no ABS, VDC or cruise**. Deleting P0600 alone may also leave a hidden throttle limit.
- The only reported full fix kept the original ECU hardware: a ROM re-identified as WRX plus a WRX ABS pump. That combination is reported once, second-hand.
- The thread has no TCM-emulation or CAN-node attempt. That route (the gateway or CAN node in the main report) remains the only way found to keep the Forester ROM and the current ABS/VDC module without changing parts.
- The starter and key-release wiring in the thread is directly reusable; the speed-sensor wiring is not.
