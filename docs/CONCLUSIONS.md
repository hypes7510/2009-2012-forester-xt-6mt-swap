# What we figured out: the 2009–2012 Forester XT TCM on CAN

This page sums up our conclusions in plain language. The evidence is in:
- `can-bus/decoded/TCU-MAP/TCU-BYTE-MAP.txt` (byte by byte);
- `standin/README-STANDIN.md` (the model and its scores);
- the gateway run summaries.

Everything was measured on a 2010 US Forester XT (4EAT, factory ECU) between Dec 2026 and the date of this page.

---

## 1. How the TCM talks

- **The TCM sends exactly three CAN messages: 0x420, 0x421 and 0x422.** They're 8 bytes each, every 10 ms, on the 500 kbit/s high-speed CAN at the OBD port, sent as a group about 0.5 ms apart.
- **No checksum, no encryption.**
- **Two counters:**
  - 0x421 byte 3 goes +1 every frame and starts at 01 at key-on;
  - 0x422 byte 4's top two bits cycle 0, 1, 2 (3F, 7F, BF).
- **It runs on its own clock.** It doesn't sync to the ECU, and it drifts a full 10 ms against it about every 6 minutes.
- **Key-on:** its first frames come about 55 ms after the bus wakes.
- **Key-off:** it just stops, a few ms after the ABS/VDC module and before the body module. The ECU always goes quiet last.
- **The TCM doesn't care about electrical loads** (A/C, fans, lights, steering). It reacts only to the lever, the engine, road speed, the brake, cruise and its own oil temperature.

## 2. What each byte means (short version)

| Message / byte | Meaning |
|---|---|
| 0x420 b0 + 0x421 b1 | **Torque-down request.** Asks the ECU to cut torque during a shift. b0 = level, b1 = amount in 1/255 steps. **The ECU obeys it**: its own torque value drops by exactly that fraction. |
| 0x420 b1 | **Gear.** 88 = P, 77 = R, 00 = N, 11/22/33/44 = 1st–4th. Mid-shift it shows "going to / now in", e.g. 21 for 1st→2nd. |
| 0x420 b2 | **Flags:** in-gear and engine running (80), "normal shift pattern" (40), sport (08), torque-converter lock-up (1 open, 2 engaging, 4 locked). |
| 0x420 b3 | A level from 32 to 40, probably the 4EAT's AWD transfer clutch. 40 in P/N and when braking at speed. In 4th under load it rises with speed. |
| 0x420 b4 | **Turbine (gearbox input) speed**, about 8 rpm per count. Tops out at FF. |
| 0x420 b6 | **A calculated road-load / hill estimate:** wheel torque compared with actual acceleration, smoothed over about 1 s. −6 at rest. |
| 0x421 b0 | Torque limit. FF = none. |
| 0x421 b5 | **Shift mode:** B0 normal, 80 first 123 s after key-on, 10 sport, 40 manual (+/−), 60 cruise, D0 sport kick-down, 00 a 4EAT-internal timed mode. |
| 0x422 b0 | **Dash lamps.** 45 bulb check with the engine off, 00 about 2.2 s after the engine starts, 01 sport. |
| 0x422 b1 | **Manual-mode display:** gear 1–4, plus "up allowed" (08) and "down allowed" (10) arrows. They follow road speed. |
| 0x422 b2 | **Lever:** 07 P, 06 R, 05 N, 04 D (and the sport gate), 08 manual. |
| 0x422 b5 | **ATF temperature** = value − 50 °C. |
| Everything else | Constants: 0x420 b5 = 40, b7 = 80; 0x421 b2 = FF, b4/b6/b7 = 00; 0x422 b3 = FF, b6 = 00, b7 = 7D. |

**The "123-second" flag.** After a long key-off, the ECU sets a flag for exactly 123 s from key-on (0x410 byte 7 bit 5), and the TCM copies it into its mode bytes. After a short key-off the ECU skips it. **So a stand-in must copy the ECU's bit live, not run its own timer.**

## 3. What the car does without the TCM

**Engine off**
- No warning lights.
- The **gear letter on the dash goes blank**.
- The shift lock won't release (the TCM drives it).

**Engine running**, within about 1 s:
- **ECU:** **U0101** (lost communication with TCM) and the **check engine light**.
- **ABS/VDC module:** **C0044** (no CAN from TCM). The manual says "ABS does not operate, VDC does not operate", so the **ABS and VDC lights come on**.
- **Body module (BIU):** **U1222** (no TCM data).
- **Cruise:** disabled, and the light flashes.
- A strange noise from the automatic, because nothing is managing it.
- The ECU sends its 0x410 message **4–5× more often** while the TCM is missing.

**So you can't just unplug the TCM:** you lose ABS and VDC. Swapping in an MT ECU isn't enough either, because the ABS/VDC module listens for the TCM itself. That's why this project keeps the factory ECU and makes the TCM's messages.

## 4. The ECU "TCM missing" flags are really "ECU fault" flags

- When the TCM is missing, the ECU sets 0x411 byte 0/7 bit 0 and clears 0x601 byte 0 bit 3. We first read these as "TCM missing".
- During a gateway idle test the same flags came on with the TCM present, at the exact moment a **P0304** misfire went from pending to stored and turned on the check engine light.
- **Conclusion:** those bits mean "the ECU has a fault / its light is on", which includes TCM-missing. Don't treat them as proof the TCM is gone.

## 5. Fault codes we saw, and what they meant

| Code | Module | What it was here |
|---|---|---|
| U0101 | ECU | TCM messages missing with the engine running (TCM unplugged). |
| C0044 | ABS/VDC | No CAN from the TCM: ABS and VDC disabled. |
| U1222 | BIU (body) | No TCM data. |
| P0304 | ECU | Cylinder 4 misfire, nothing to do with the CAN work. The freeze frame showed it during warm-up, at idle, with short-term trim −25 % (running rich). It came back after clearing. Suspects: warm-up enrichment in the tune, the cylinder 4 injector, coil or plug. |
| (none) | TCM | **No TCM codes at all**, through every gateway, mirror and drive test. |

Other codes the manuals list for this situation: U0402 (TCM data abnormal), P0700 (TCM requests the light), U1212 / U1201 (BIU bad data / counter error), C0045 (TCM malfunction) and C0057. **A stand-in must keep every one of these quiet.**

## 6. What a stand-in has to do (and what it shouldn't)

- **Send all three messages every 10 ms from key-on.**
  - Counters always moving.
  - Never stop while the car is awake.
  - Stop with the other modules at key-off.
- **Work every byte out from the car's own CAN data:**
  - rpm and torque (ECU 0x410/0x412);
  - road speed and brake (VDC 0x512);
  - cruise (0x411);
  - coolant (0x600);
  - the ECU's 123 s flag.
- **Add the gearbox switches:** neutral, reverse and the gear engaged. With a manual and the clutch engaged, rpm ÷ road speed gives the exact gear.
- **Never ask for a torque cut.** Always send 00 / FF. A manual has no clutch packs to protect.
- **Our model** matches the real TCM on **16 of 24 bytes 99.4–100 %** of the time, and gets close on the rest. It was scored on 1.77 million real TCM frames.
- **A real-world warning from the forum:** a fixed-frames-plus-counter node in an Outback ran fine, then failed after 5–15 minutes of driving. The bytes have to **move like the real ones**, and car tests must run 15 minutes or more.

## 7. Laptop gateway lessons (they apply to any box in the middle)

- **Start order:** key OFF → switch to LAPTOP → start the gateway → key ON. Starting while on STOCK, or keying on first, blanks the gear letter.
- **Stop order:** key OFF first → then switch to STOCK. If you flip while the gateway is still sending, the CAN adapter keeps a stuck frame and needs a physical replug. Our automatic USB reset made the adapter deaf, so it was removed.
- **Terminators:** ON on the TCM-side adapter (it's the stub end), OFF on the car-side adapter. A meter across OBD pins 6–14 should read about 60 Ω.
- **Mirror mode works on the road.** The gateway sends the TCM's frames on its own 10 ms clock with data copied from the real TCM. It passed engine-off, idle and a 48 mph drive: 0 lost frames, p99 delay about 1.7 ms, torque requests through in under 1 ms.
- **The car runs normally through the gateway.** No TCM codes and no U-codes were caused by it.

## 8. Hardware conclusions from the swap

- **The 2018 STI wheel-bearing magnetic ABS encoders work with the 2010 Forester's ABS.**
- **2018 STI knuckles bolt to the Forester unmodified with STI struts.** With Forester struts, the strut bolt spacing and width differ, so the knuckles need modifying.
- STI hubs bring the **5×114.3** bolt pattern (the Forester is 5×100).
- **Clutch master cylinder:**
  - 2014–2016 has its own reservoir;
  - 2018 feeds from the brake reservoir, so it also needs the 2018 brake master cylinder or its reservoir half.
- **Pedal box:** the ~2014–2016 one fits after cutting four small nubs and some modification.
- **Brake light switch:** you can reuse the Forester's.

## 9. Still open

- **What the dash can show for 6MT 5th/6th.** The manual-mode gear field has room for 1–7; a sweep test is planned.
- **The 4EAT-internal bytes** (0x420 b3, b6; the "00" mode): whether the ABS/VDC module uses them is unknown. They're modelled to move like the real ones.
- **A live test of the stand-in on the car.** Next is the shadow test: the model runs beside mirror mode and its frames are compared byte for byte, but none are sent.
- **A read-only dump of the TCM's ROM** (FastECU lists this TCM) to confirm the logic from the inside.
