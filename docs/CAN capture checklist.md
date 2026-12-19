# CAN capture checklist: 2010 Forester XT, 4EAT still installed

**Goal:** record what the TCM sends on the bus before the 4EAT comes out. After the swap this can never be recorded again.
**Bus (factory manual):** high-speed CAN, 500 kbps, 11-bit IDs, OBD-II pin 6 = CAN-H, pin 14 = CAN-L. The terminators are in the ECU and the VDC unit.

---

## 1. Pick the adapter (do this first, at the bench)

Windows on this PC has never seen a CAN adapter or the OpenPort, so these checks must be done on the laptop you will use in the car.

- [ ] Plug the old USB-to-CAN adapter into the laptop. Device Manager → the device → Properties → Details → **Hardware Ids**. Write down the `VID_xxxx&PID_xxxx`.
  - `VID_1D50&PID_606F` = candleLight (gs_usb) firmware.
  - A COM port = slcan/LAWICEL, or a cheap CH340 "USB-CAN analyzer" with its own protocol.
- [ ] Use it only if it can be made **listen-only**:

| Adapter | How to make it silent | OK for the car? |
|---|---|---|
| Macchina M2/A0 or ESP32 (GVRET) in SavvyCAN | Tick "Listen Only" in the connection window | Yes, preferred |
| PEAK PCAN-USB in PEAK's PCAN-View | Tick "Listen-only" | Yes |
| CANable on slcan firmware | SavvyCAN's checkbox does **not** silence it; it still acknowledges (ACKs) frames. Silence it from a serial terminal: `C` `S6` `M1` `O` | Acceptable at exactly 500 kbps |
| Tactrix OpenPort 2.0 (Tactrix's `canlogger` sample) | Its "sniff mode" may still ACK on some firmware | Fallback only |
| Pico 2 + SN65HVD230 transceiver | No transmit pin connected; physically cannot send | Safest; needs small firmware |

- [ ] **Bench test any unknown adapter** on a 2-node test bus first: a second adapter, a 120 Ω resistor at each end, 500 kbps. Confirm frames are received before it goes near the car.

## 2. Car preparation

- [ ] Key off and wait a few minutes. Meter **OBD pin 6 to pin 14 = about 60 Ω**. About 120 Ω means a terminator is missing: stop and investigate.
- [ ] Adapter's own **120 Ω terminator OFF**. Do not use a CANable's 5 V pin.
- [ ] Wiring: CAN-H → pin 6, CAN-L → pin 14, ground → pin 4 or 5. Keep the leads short.
- [ ] In the software, set **500 kbps** and **listen-only BEFORE connecting** to the car. Never try another bitrate on the car.
- [ ] Laptop **on battery**, charger unplugged.
- [ ] **Nothing else on the OBD port:** no RomRaider, scan tool or Accessport during capture. Their requests pollute the log.

## 3. Captures (save each as its own file; GVRET CSV or CRTD keeps timestamps)

Write the clock time of every event on paper as you go.

- [ ] **01_key_on_P.csv**: key on, engine off, selector in P, 60 s.
- [ ] **02_selector_walk.csv**: engine off, foot on brake, P → R → N → D → manual gate (this XT has no 3/2/1 positions; the captures show only P/R/N/D/manual), 5 s each.
- [ ] **03_idle_P_N.csv**: engine idling, 60 s in P, then 60 s in N.
- [ ] **04_drive.csv**: short drive through every gear, steady cruise (lock-up), one kick-down. **A passenger starts and stops the recording, or it runs untouched. Never handle the laptop while driving.** Secure the laptop and the OBD lead.
- [ ] **05_key_off.csv**: from engine running, key off; record until the bus goes quiet.

## 4. Attribution capture (finds which IDs are the TCM's)

- [ ] **Ignition OFF.** Unplug TCM connectors **B54 and B55** (under the driver-side dash).
- [ ] Key on, engine **off**, record 60 s → **06_key_on_TCM_unplugged.csv**. Key off.
- [ ] Reconnect B54/B55 with the ignition off.
- [ ] **Do not start or drive the car with the TCM unplugged.** Never unplug or plug in with the key on.
- [ ] Expect stored codes and warning lights. Clear them afterwards with your scan tool or RomRaider/FreeSSM.
- [ ] In SavvyCAN → File Comparison: file 01 as "interest", file 06 as "reference". The IDs only in 01 are the TCM's. Expected: **0x420, 0x421, 0x422** (unconfirmed for this car).

## 5. What to bring back

All six files and the paper timeline. With those I can produce the TCM's ID list, periods, counters and changing bytes. That becomes the spec for the CAN node.

## Optional while the 4EAT is still in (SKIPPED 2026-12-10: the user has a scope but chose to focus on the CAN stand-in. Only needed for the abandoned keep-the-TCM route.)

- [ ] **Turbine sensor:** scope across B55-1/2 in N at about 1,000 / 2,000 / 3,000 rpm, with **turbine rpm logged in RomRaider at the same time** (not during the CAN capture).
- [ ] **Rear sensor B55-26/15:** key-on DC level, then a waveform at steady 20/40/60 km/h.
