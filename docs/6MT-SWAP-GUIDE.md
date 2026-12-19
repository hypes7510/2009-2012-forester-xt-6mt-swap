# 6MT swap guide: 2009-2012 Forester XT (SH) to an STI 6-speed

Built from doing the swap on a 2010 Forester XT, plus the forum and vendor pages we used. Check every part number against your own VIN, and every torque figure against a service manual. See also [LINKS.md](LINKS.md) for the full curated link list, and [FOR-AI-ASSISTANTS.md](../FOR-AI-ASSISTANTS.md) if you want an AI to help plan your build.

## What we actually used and learned (owner's notes, 2010 Forester XT)

These come from doing the work on this car. They aren't from a manual.

### Gearbox
- **2018 STI 6MT.** Its DCCD centre diff runs from a **standalone DCCD controller**, kept off the car's CAN bus.

### Clutch hydraulics
- **Clutch master cylinder: a ~2014–2016 one**, because it has **its own reservoir built in**.
  - The **2018 STI clutch master cylinder has no reservoir**. It feeds from the **brake fluid reservoir**.
  - So if you use the 2018 one, you also need the **2018 STI brake master cylinder**, or at least its **top (reservoir) half**, so the clutch line has somewhere to tap in.
- **Bleeding:** we bled the hydraulics with a **pneumatic (air-powered vacuum) bleeder**. It worked great.

### Pedal assembly
- The **~2014–2016 pedal assembly** has **four small nubs near the brake and throttle pedals**. Cut those off and it's nearly identical to what the Forester needs.
- It **still takes some modification** to fit and work.

### Brake light / brake pedal switch
- Most write-ups say you have to **rewire the brake pedal switch (brake lights)**. Instead, you can **reuse the switch from the Forester's own pedal assembly**.
- Brake lights work on this car. **Reverse lights are not done yet.** The plan is to run them through the 6MT's reverse switch.

### Still to do on this car
- Slave cylinder.
- Reverse lights.
- Neutral switch and clutch interlock: the 6MT neutral switch goes to the ECU's P/N input, and the clutch switch to the starter interlock.
- The TCM stand-in on CAN (the rest of this repo).


## A real SH Forester XT 4EAT → STI 6MT swap, step by step (forum summary)

This summarizes, in our own words, a member's write-up in the subaruforester.org thread ["2009 - 6 Speed Transmission swap details"](https://www.subaruforester.org/threads/2009-6-speed-transmission-swap-details.441969/), post #187 and the posts it quotes. Read the thread for the full detail and photos. Torque figures are as that member gave them; check them against a service manual.

**Rear differential (do this first)**
- Unbolt the driveshaft from the rear diff first. It spins freely, so wedge a wrench against the body to hold it.
- The STI box needs an **R180 rear diff**; the Forester's R160 ratio won't match.
- Move the **4-hole driveshaft collar (flange)** from the old diff to the R180 so the stock Forester driveshaft bolts up. That member couldn't remove his old collar, so he re-drilled the R180 flange 45° rotated instead. Only do that on a drill press, because it has to stay balanced.
- Also move over:
  - the **rear studs** from the old diff's face plate, because the STI ones are too short for the Forester subframe;
  - the plastic diff **vent**;
  - the **U-bolt bracket**.
- The stock Forester rear axles go into the R180, but the **outer stub ends up about an inch short** in the hub. The axle nut can't be fully staked. That member ran it that way and said he'd prefer a longer axle. **Treat this as a known weak point.**
- Fill the rear diff with about 1 qt of LSD-rated GL-5 75W-90 / 80W-90.

**Taking the 4EAT out**
- Remove:
  - the **whole exhaust**, the downpipe and the intercooler;
  - the driveshaft, its heat shield and centre bearing;
  - the pitch stop;
  - the starter plugs and bolts;
  - the ATF cooler lines;
  - the dipstick tube (awkward bracket);
  - the electrical plugs to the box;
  - the front hubs and axles (strut bolts, lower ball joint);
  - the bell-housing bolts (the bottom two are studs that stay in the block);
  - the crossmembers.
- Undo the **4 torque-converter bolts** through the inspection plate under the intake (6-point socket; hold the crank with a 22 mm socket). Then pull the converter and the **flex plate (8 bolts)**.
- Two people are close to mandatory for the box removal and refit.

**Fitting the 6MT**
- **Flywheel:** 8 bolts at about 53 ft-lb (as given).
- **Clutch:** use an alignment tool. The 9 pressure-plate bolts go about 11 ft-lb (as given), tightened evenly.
- **Engine mounts:** earlier-STI-style mount plates need **4 extra nuts**, the same type as the turbo/up-pipe nuts. Leave the bottom nuts loose so the engine can rock while you mate the box.
- **Mating:** tip the engine back with a strap from the alternator bracket to the empty pitch-stop mount. Fit the **shift fork** as the box goes onto the studs, and click it into the throw-out bearing when the gap is about 2 inches.
- **Crossmember:** only **4 of the original 6 bolts** fit, and you need **2 more, larger front bolts**. Pry out a rubber body grommet there first.
- **After:** fit the slave cylinder and its spring, the shifter, its bushing and c-clip, and the stock Forester **front axles**. Refit the driveshaft. Move the **O2-sensor harness** from the old box to its plug at the pitch stop.
- **Gearbox oil:** about 4–5 qt. The member notes that brass synchros may prefer conventional or blended oil over straight synthetic if they grind.

**Electronics: the part this repo is about**
- After the swap, that car first lost **ABS, traction control and cruise**, because the TCM had been removed and the ABS/VDC module expects it on CAN.
- A transmission specialist told him an **ECU swap** is close to impossible without a donor car.
- Later in the thread the member reported it **fixed**, still on Cobb, with no codes, but the method isn't described on that page.
- **This repo's answer** is to keep the factory ECU and give the car the TCM messages it expects. See `standin/` and `can-bus/decoded/TCU-MAP/`.

## Parts list template: what a 6MT swap kit includes

From the [Flatirons 6-speed swap package for 2008–10 WRX](https://www.flatironstuning.com/flatirons-tuning-6-speed-transmission-swap-package-08-10-wrx). It's built for a WRX, but the same kinds of parts apply to an SH Forester XT. Adapt it and check fitment.
- **The kit's "basic" contents:** shift linkage, seals, gaskets and mounts.
- **Still needed beyond the basic kit:**
  - transmission;
  - driveshaft;
  - clutch;
  - flywheel;
  - clutch slave cylinder (OEM 06–21 STI is listed);
  - shift knob;
  - rear differential, and its parts.
- **Rear diff choice changes everything else:**
  - *R160:* needs an R160 with a ratio that matches the gearbox. Flatirons bases its kits on a 2007 STI box and an early-WRX R160. You also need a shorter driveshaft, because the stock one is too long with the 6MT in a WRX.
  - *R180:* needs a different driveshaft (length and flange), different rear axles (length and spline), and the R180 rear diff crossmember/bracket.
- **Centre diff:** a DCCD box needs a controller. A standalone **MAP DCCD controller** is the option they list; this car uses a standalone controller too.
- **Their note:** confirm compatibility if your box isn't the 2007-STI type their kit is based on. **The 2018 box has a different centre-diff part number**, so check your controller supports it.

**Driveshaft note** ([IWSTI thread](https://www.iwsti.com/threads/driveshaft-compatibility.282193/)): aftermarket shafts for the 2015+ STI use a different part number and are believed to be longer than earlier-generation ones. Measure, don't assume.


## Research notes: ratios, ID codes, parts (from the bookmarked sources)


Scope: swapping a Subaru WRX STI 6-speed manual (TY856 family) into an SH-chassis Forester XT (EJ255 turbo, factory 4-speed automatic). The reference car is a 2010 Forester XT receiving a 2018 STI 6MT with a standalone DCCD controller.

This is a summary of public sources, written in my own words. Each fact links to the page it came from. Most of the forum and vendor pages on the source list refused automated access (see section 6). Many parts-list and wiring questions are therefore marked **not covered** rather than filled in from memory. Check everything against the factory service manual and the parts catalogue for your VIN before buying or cutting anything.

Abbreviations: FD = final drive. T.R. = transfer ratio (the centre-diff/transfer gear feeding the rear output). MY = model year. JDM/US/EU = market.

---

## 1. Choosing the transmission

### 5MT vs 6MT strength

None of the readable sources gives a torque rating for any Subaru manual gearbox. The [Wikipedia transmission list](https://en.wikipedia.org/wiki/List_of_Subaru_transmissions) gives torque figures only for CVTs. The common forum view that the TY856 is much stronger than the 5-speed TY75x units may well be right, but no source read for this summary supports it. Treat it as unverified here.

### Which boxes are TY856, and from which cars

The [Rallispec transmission ID chart](https://www.rallispec.com/downloads/Transmission%20ID%20Chart_Public.pdf) is the most complete source read. It lists TY856 codes for:

- **US/CA STI:** MY04 to MY21 (codes TY856WH3MA, WH4MA, WW6MA, WW7MA, WW8MA/MD, UW1MA, UW9AA, UW6AA, UW6AB).
- **JDM, UK, EU and AU STI:** from MY01 onward.
- **Legacy Spec B 6MT:** US/AU MY07-09 (TY856WWDAA/WWDAD/WWEAA). These have a viscous centre diff and an open front diff.
- **Legacy 3.0R Spec B:** with an R160 rear diff.
- **JDM Forester STI:** MY04-07, with a viscous centre diff.

The [Gearhack chart](https://www.gearhack.com/myink/ViewPage.php?file=docs/Subaru%20Transmission%20Chart) covers older TY856 codes (MY01-07) and agrees with Rallispec on most of them.

The Rallispec chart also lists separate cable-shift "TY751/TY756" 6-speeds (WRX MY15+, Legacy/Outback, SJ Forester 2.5i, Crosstrek). These are a different, lighter gearbox family from the TY856, and none of them has a DCCD.

### Centre differential types

| Type | Where Rallispec lists it | Split listed |
|---|---|---|
| Viscous coupling | JDM STI base MY01-05, Legacy Spec B, JDM Forester STI | 50:50 |
| DCCD (early) | JDM STI RA / Spec C MY01-02 | 45:55 |
| DCCD / "A.DCCD" | STI MY03-07 | 35:65 (to MY05), then 41:59 |
| DCCD | STI MY08-21 | 41:59 |

- **DCCD hardware generations.** [Wikipedia](https://en.wikipedia.org/wiki/List_of_Subaru_transmissions) describes the 2008+ STI centre diff as electronically controlled and calls it electromechanical for 2008-16.
- **Centre-diff part number change.** [Rallispec](https://www.rallispec.com/downloads/Transmission%20ID%20Chart_Public.pdf) lists centre-diff part 38913AA210 for MY08-17 US STI boxes and 38913AA260 for MY18-21. So the 2018 unit carries a different centre-diff part than earlier boxes.
- **What this means for a standalone controller.** No readable source says whether a given standalone DCCD controller behaves the same on the 38913AA260 unit. Confirm that with the controller vendor.
- **Front diff.** US STI boxes from MY05 list a helical front LSD (part 38410AA100). Earlier ones list a Suretrac front diff.
- **Oil pump.** The Rallispec chart has an "oil pump" column. It reads "Yes" for most early boxes and "No" for all MY08+ boxes and the late-MY07 ("D" suffix) boxes.

### Identifying a box

- **Read the full code.** The ID code is the stamped/tagged transmission code (for example TY856UW6AA). The useful identifier is the whole code, matched row-for-row against a chart such as [Rallispec's](https://www.rallispec.com/downloads/Transmission%20ID%20Chart_Public.pdf).
- **Prefix families.** From the chart itself: TY856 is the STI-type 6MT, TY75x are 5-speeds, and TY751/TY756 are cable-shift 6-speeds.
- **No decoding key.** Neither chart explains what each later character in the code means.
- **The likely code for a 2018 US STI box** is **TY856UW6AA**. **TY856UW6AB** covers US MY19-21 and the MY18 Type RA. The two codes differ in 3rd gear (see section 2), so read the tag; don't assume from the model year.

---

## 2. Gear and final-drive ratios

### TY856 6MT ratios (Rallispec unless noted)

| Code | Application | 1st | 2nd | 3rd | 4th | 5th | 6th | Rev | T.R. | FD | Rear diff |
|---|---|---|---|---|---|---|---|---|---|---|---|
| TY856WW6MA | US/CA STI MY05 | 3.636 | 2.375 | 1.761 | 1.346 | 0.971 | 0.756 | 3.545 | 1.000 | 3.900 | R180 3.900 |
| TY856WW7MA | US/CA STI MY06 | 3.636 | 2.375 | 1.761 | 1.346 | 0.971 | 0.756 | 3.545 | 1.100 | 3.900 | R180 3.545 |
| TY856WW8MA/MD | US/CA STI MY07 | 3.636 | 2.235 | 1.521 | 1.137 | 0.971 | 0.756 | 3.545 | 1.100 | 3.900 | R180 3.545 |
| TY856UW1MA | US/CA STI MY08-14 | 3.636 | 2.235 | 1.521 | 1.137 | 0.971 | 0.756 | 3.545 | 1.100 | 3.900 | R180 3.545 Torsen |
| TY856UW9AA | US/CA STI MY15-17 | 3.636 | 2.235 | 1.521 | 1.137 | 0.971 | 0.756 | 3.545 | 1.100 | 3.900 | R180 3.545 Torsen |
| **TY856UW6AA** | **US STI MY18** | 3.636 | 2.235 | 1.521 | 1.137 | 0.971 | 0.756 | 3.545 | 1.100 | 3.900 | R180 3.545 Torsen |
| TY856UW6AB | US STI MY19-21, MY18 Type RA | 3.636 | 2.235 | 1.591 | 1.137 | 0.971 | 0.756 | 3.545 | 1.100 | 3.900 | R180 3.545 Torsen |
| TY856WWEAA | US/AU Legacy Spec B MY08-09 | 3.636 | 2.235 | 1.521 | 1.137 | 0.891 | 0.707 | 3.545 | 1.100 | 3.900 | R180 3.545 Torsen |
| TY856UB1KA | JDM STI MY08-14 | 3.636 | 2.375 | 1.761 | 1.346 | 1.062 | 0.842 | 3.545 | 1.100 | 3.900 | R180 3.545 |

Every TY856 row in both the Rallispec and [Gearhack](https://www.gearhack.com/myink/ViewPage.php?file=docs/Subaru%20Transmission%20Chart) charts shows a **3.900** front final drive. No source read lists a 4.444 TY856.

### Disagreements between sources

- **3rd gear on 2008+ US boxes.** [Wikipedia](https://en.wikipedia.org/wiki/List_of_Subaru_transmissions) gives 3rd as 1.590 for MY08-14 and 1.521 for MY15-18. It also lists the MY08-14 row under the code TY856UB1KA, which Rallispec assigns to the JDM box with different ratios. Rallispec gives 1.521 for all US MY08-18 boxes and 1.591 for MY19-21. Wikipedia and Rallispec agree on the MY18 TY856UW6AA ratios.
- **TY856UW1MA.** [Gearhack](https://www.gearhack.com/myink/ViewPage.php?file=docs/Subaru%20Transmission%20Chart) labels it a European MY06-07 STI. Rallispec labels it US/CA MY08-14. The Gearhack page itself warns that some of its columns may be misaligned.
- **Rear-diff note on Wikipedia.** Wikipedia's note on 2004-07 STIs (3.90 for 2004-05, 3.545 for 2006-07) lines up with the Rallispec **rear-diff** column, not the front final drive.
- **2018-20 WRX final drive.** Wikipedia gives 4.44 for the 2018-20 WRX cable-shift 6MT. Rallispec gives 4.111 for TY751VB6CA. This doesn't affect a TY856 swap.

### 2010 Forester for comparison

**4EAT.** From [Subaru Canada's 2010 Forester spec sheet](https://www.subaru.ca/Print/Specifications.aspx?WebSiteID=282&Range=Forester&ModelYear=2010&CarIds=407,475,409,477,410,478,412,413,414,415&GroupID=5&t=1505433770002):

- Ratios: 1st 2.785, 2nd 1.545, 3rd 1.000, 4th 0.694, reverse 2.272.
- Final drive: 4.444 on most trims, but 4.111 on two automatic-only columns.
- The 4.111 columns also call for 91 octane, so they are probably the 2.5XT trims. The sheet does not label them, so the XT 4EAT final drive is **unconfirmed**. Check the tag on your own gearbox and rear diff.

**5MT.** The Subaru.ca sheet lists a 5MT at 3.454 / 2.062 / 1.448 / 1.088 / 0.780, reverse 3.333, FD 4.111. Those ratios match the [Rallispec](https://www.rallispec.com/downloads/Transmission%20ID%20Chart_Public.pdf) row for the **non-turbo** US/CA Forester X MY09-13 (TY758VCZAA, R160 open rear).

Rallispec's only turbo SH Forester manual is JDM: TY758VBZAA (MY09-12) at 3.454 / 1.947 / 1.296 / 0.972 / 0.738, reverse 3.333, T.R. 1.000, FD 4.444, R160 open rear. Earlier US Forester XT 5MTs (MY04-07, for example TY755VW5AA) also show 4.444 with an R160 viscous rear.

### Why the final drive and rear diff must match

- **Front and rear must turn at the same speed.** The front diff is inside the gearbox. The rear diff is driven through the centre diff and the transfer gear. The effective rear reduction is the transfer ratio times the rear-diff ratio, and it has to equal the front final drive. Otherwise the centre diff, and with it the DCCD or viscous unit, is always slipping.
- **The numbers on 2006+ STI boxes.** These boxes have a 1.100 transfer ratio and an R180 **3.545** rear diff. My arithmetic: 1.100 x 3.545 = 3.90, which matches the 3.900 front. Earlier boxes with a 1.000 transfer ratio use an R180 **3.900** rear ([Rallispec](https://www.rallispec.com/downloads/Transmission%20ID%20Chart_Public.pdf)).
- **What that means here.** A 2018 TY856 needs a **3.545** rear diff, not the Forester's original rear diff. The SH Forester rear diffs in the chart are R160 at 4.444 or 4.111. The R180 rear diff is physically larger than the Forester's R160. No readable source covers mounting an R180 in an SH Forester.

---

## 3. Parts list

Most of the pages that would have given a parts list could not be read. That includes the DCCDPro swap guide (404), both Flatirons Tuning swap packages (403) and the SubaruForester.org swap thread (blocked). The table records what the readable sources support; everything else is marked **not covered**.

| Item | What readable sources say |
|---|---|
| Gearbox | TY856. A 2018 US STI box is TY856UW6AA, or TY856UW6AB for a Type RA ([Rallispec](https://www.rallispec.com/downloads/Transmission%20ID%20Chart_Public.pdf)). |
| Rear diff | Must be 3.545 to suit a 1.100-transfer TY856. The 2008-21 STI uses an R180 3.545 Torsen ([Rallispec](https://www.rallispec.com/downloads/Transmission%20ID%20Chart_Public.pdf), [Gearhack](https://www.gearhack.com/myink/ViewPage.php?file=docs/Subaru%20Transmission%20Chart)). Rear subframe and mounting fitment in an SH: **not covered**. |
| Driveshaft | See section 5. |
| Shifter and linkage | **Not covered.** |
| Crossmember and mounts | **Not covered.** |
| Clutch, flywheel, slave cylinder | **Not covered.** Rallispec lists no clutch data. |
| Pedal box, clutch master, hydraulic line | **Not covered.** |
| Axles | **Not covered.** |
| Gearbox harness | The [2018 WRX manual transmission harness page](https://www.subarupartsdeal.com/parts-list/2018-subaru-wrx/manual_transmission/transmission_harness.html) lists transmission harness 24031AA480 and sensor harness 24039AA231, plus stays 24046AA151, 24046AA200 (qty 2) and 31271AA011. It shows two diagram variants, "6MT.20F" and "6MT.257", and does not say which belongs to the STI. It lists no neutral or reverse switch. **Confirm these numbers against an STI VIN before ordering.** |
| Speed sensor | **Not covered.** |
| DCCD controller | The [Flatirons MAP DCCD controller page](https://www.flatironstuning.com/map-dccd-center-differential-controller) refused access, so its features and inputs are **not covered**. Note the 2018 centre-diff part change in section 1. |
| ECU | **Not covered.** No readable source addressed the 4EAT-to-manual ECU or TCU change on an SH. |
| Cluster | The [SH cluster swap thread](https://www.subaruforester.org/threads/2013-how-to-swap-gauge-cluster-in-an-sh-3rd-gen.563497/) was blocked. **Not covered.** |

---

## 4. Wiring and electrical notes

None of the readable sources covered wiring:

- **Reverse lights and neutral switch.** The only harness source ([2018 WRX MT harness listing](https://www.subarupartsdeal.com/parts-list/2018-subaru-wrx/manual_transmission/transmission_harness.html)) lists harness assemblies and stays but no switches or connector pinouts.
- **Clutch switch and starter interlock.** **Not covered.** Both subaru-svx.net archive threads ([1](http://www.subaru-svx.net/forum/archive/index.php/t-13785.html), [2](http://www.subaru-svx.net/forum/archive/index.php/t-20378.html)) and the [NASIOC thread](https://forums.nasioc.com/forums/showthread.php?t=678591) returned 403.
- **DCCD.** **Not covered** by a readable source. The only DCCD facts here are the hardware ones in section 1.

Use the factory wiring diagrams for the donor STI and for the SH Forester, and the controller vendor's instructions, for all of the above. Don't rely on this summary for wiring.

---

## 5. Driveshaft notes

- **The Forester's own driveshaft.** [SubaruPartsDeal lists 27111SC021](https://www.subarupartsdeal.com/parts/subaru-propeller-shaft-assembly~27111sc021.html), "Propeller Shaft Assy", for the 2009-2013 Forester across X, XS and XT trims and NA and turbo engines. It supersedes 27111SC020. The page does **not** say which transmission it suits, and it gives no shaft length. The 70.4 in figure on the page is the shipping-box dimension, not the shaft length.
- **Whether the 4EAT shaft fits a TY856.** No readable source answers this. The two pages most likely to cover it, the [IWSTI driveshaft compatibility thread](https://www.iwsti.com/threads/driveshaft-compatibility.282193/) and the [LegacyCentral thread](https://bbs.legacycentral.org/viewtopic.php?t=42624), could not be read. Front spline, overall length, centre-bearing position and rear flange all need confirming. The rear flange also depends on the rear-diff change to an R180 (section 2).
- **Practical check.** Measure the installed gap from the TY856 rear output to the rear diff flange with both units in their final positions. Compare it with the candidate shaft before buying. A custom shaft is the fallback if no OEM shaft matches.

---

## 6. Sources

| URL | Status |
|---|---|
| https://www.subaruforester.org/threads/2009-6-speed-transmission-swap-details.441969/ | Failed (redirected to a bot-access gate; not retried) |
| https://www.dccdpro.com/technical-post/2008-sti-6-speed-trans-swap-guide/ | Failed (404) |
| https://www.flatironstuning.com/flatirons-tuning-6-speed-transmission-swap-package-08-10-wrx | Failed (403) |
| https://www.flatironstuning.com/flatirons-6-speed-transmission-swap-package-06-07-wrx | Failed (403) |
| https://www.flatironstuning.com/map-dccd-center-differential-controller | Failed (403) |
| https://en.m.wikipedia.org/wiki/List_of_Subaru_transmissions#Six-speed_2 | Read (via the en.wikipedia.org redirect) |
| https://www.gearhack.com/myink/ViewPage.php?file=docs/Subaru%20Transmission%20Chart | Read |
| https://www.rallispec.com/downloads/Transmission%20ID%20Chart_Public.pdf | Read (via the vendor's own CDN redirect) |
| https://forums.nasioc.com/forums/showthread.php?t=678591 | Failed (403) |
| http://www.subaru-svx.net/forum/archive/index.php/t-13785.html | Failed (403) |
| http://www.subaru-svx.net/forum/archive/index.php/t-20378.html | Failed (403) |
| https://www.iwsti.com/threads/driveshaft-compatibility.282193/ | Failed (redirected to a bot-access gate; not retried) |
| https://bbs.legacycentral.org/viewtopic.php?t=42624 | Failed (403) |
| https://www.subarupartsdeal.com/parts/subaru-propeller-shaft-assembly~27111sc021.html | Read |
| https://www.subarupartsdeal.com/parts-list/2018-subaru-wrx/manual_transmission/transmission_harness.html | Read (part list only; diagram not readable) |
| https://www.subaruforester.org/threads/2013-how-to-swap-gauge-cluster-in-an-sh-3rd-gen.563497/ | Failed (redirected to a bot-access gate; not retried) |
| https://www.subaru.ca/Print/Specifications.aspx?WebSiteID=282&Range=Forester&ModelYear=2010&CarIds=407,475,409,477,410,478,412,413,414,415&GroupID=5&t=1505433770002 | Read (trim columns not labelled) |
