# Automatic-to-manual swap case studies: 2009–2013 Forester SH (esp. XT) and same-era Subarus — what owners did about the electronics

Research date: 2026-12-07. Scope: forum/video/vendor anecdotes only; nothing here is factory data.

**How each source was read (matters for reliability):**

- **[direct]** = I read the page text myself (RomRaider forum/docs, YouTube descriptions and auto-captions, Grassroots Motorsports forum, LegacyGT.com via page fetch, iWire, Consumer Guide).
- **[search]** = the page could **not** be opened. subaruforester.org, subaruoutback.org and rs25.com redirect automated readers to a TollBit pay-per-crawl bot wall (HTTP 307 to a tollbit host for the fetch tool; HTTP 402 in the built-in browser for subaruforester.org); NASIOC shows an interactive Cloudflare challenge. I did not try to get past either. web.archive.org was not used: the fetch tool cannot reach it and the browser requires the user's own request for that site. Everything tagged [search] comes from the web-search tool's extracts/summaries of those pages, so wording, usernames, dates and post positions are **second-hand and unverified against the full thread**. Where a username or page number is given it is what the search extract reported.
- The session's shared web-search allowance ran out near the end, so Reddit, clubwrx/iwsti/wrxforums and a last pass on NASIOC got little or no coverage, and one late lead (EugeneUtopia's 2010 XT project thread) could not be followed up.
- Forum posts are paraphrased throughout (one short verbatim quote only, in the Legacy section). DTC numbers, pin numbers, ROM IDs and part numbers are reproduced as data.
- Generation labels: **SH** = 2009–2013 Forester (target). **GR/GH/GE/GV** = 2008–2014 Impreza/WRX (same electronics era). **SG** = 2003–2008 Forester, **SJ** = 2014–2018 Forester, **BL/BP** = 2005–2009 Legacy/Outback (comparison only).

---

## 1. The owner's bookmarked thread: "2009 – 6 Speed Transmission swap details?" (subaruforester.org thread 441969)

### Takeaway
The thread's author put a 2004 JDM STI 6-speed (the older type with its own speed sensor) into a 2009 USDM Forester XT, kept the Forester automatic-car ECU, and ended with ABS/VDC module non-functional and therefore no traction control and no cruise; he names fitting a WRX ECU as the known workaround. Later posters (page 9) report U0101 as the remaining check-engine code (it returns after clearing) and one fix by fitting a WRX ABS pump and having the ROM changed so the ECU identifies as a WRX; elsewhere on the forum a 2010 XT owner reports that a WRX map would not flash (section 3). **I could not read the thread page by page** (bot wall) — see Gaps.

### Cited Findings
**Car, transmission, date**
- Car: 2009 USDM Forester XT (TD05-20G, methanol injection). Transmission: 2004 JDM STI 6-speed with R180 rear diff. The author's YouTube clip (channel "Superace RC PPG", published 2015-03-16) states this and links the thread as the swap write-up. — [direct] [YouTube: 09 USDM Forester with 6 speed](https://www.youtube.com/watch?v=Bf0M6vnu0pc)
- Thread author is Superacerc; thread has at least 10 pages (search index lists page-7, page-9, page-10). — [search] [thread p.1](https://www.subaruforester.org/threads/2009-6-speed-transmission-swap-details.441969/), [p.10](https://www.subaruforester.org/threads/2009-6-speed-transmission-swap-details.441969/page-10)
- First post contains a lettered parts list (a–u): clutch and pedal assembly, master and slave cylinders, DCCD controller, shifter parts, axles, driveshaft, about six quarts of gear oil; stock 6-speed flywheel with a Clutchmasters FX400 six-puck clutch. No Subaru part numbers surfaced in the extracts. — [search] [thread p.1](https://www.subaruforester.org/threads/2009-6-speed-transmission-swap-details.441969/)
- Mechanical notes (page 7 extract): four of the 4EAT mounting holes reused; R180 in the original Forester subframe with the longer R160 bolts carried over; stock Forester front axles kept because 2004 STI axles do not match the SH hub. — [search] [thread p.7](https://www.subaruforester.org/threads/2009-6-speed-transmission-swap-details.441969/page-7)

**Wiring as described by the author (all [search], [thread p.1](https://www.subaruforester.org/threads/2009-6-speed-transmission-swap-details.441969/))**
- Two 4EAT plugs remain at the firewall (a larger gray one and a black one). Only three wires on the gray plug are needed; they go to the speed sensor at the very rear of the (2004-type) 6-speed and tie into the ECU.
- Starter/park interlock: the plug from the old automatic shifter is called the inhibitor switch; two wire pairs on the car-side plug are joined (red with red, black with blue).
- Clutch switches: the switch at the far end of pedal travel is the starter-inhibit switch and goes to ECU connector B136 pin 32; the author says the car still works if it is not wired. A second clutch switch is used for cruise cancel.
- Reverse lamps: 12 V is fed through the transmission's reverse switch to the tail-lamp reverse circuit via the transmission plug.
- DCCD: the two DCCD wires (green and black) from the 6-speed harness were cut out, run through the firewall and into the centre console to a DCCD Pro controller.
- ECU: the author notes the ECU knows a TCM and automatic are attached, and that B136 pin 15 can be grounded so the ECU reads the car as a manual. Whether he actually grounded it is not clear from the extracts.

**TCM / ECU / result**
- Another SH builder ("Project (SH)wagon") says Superacerc was still running the 4EAT-car ECU and other original components. — [search] [Project (SH)wagon p.16](https://www.subaruforester.org/threads/project-sh-wagon.501769/page-16)
- Author's closing status: the only non-functional item is the ABS module, which also takes out traction control and cruise control; he attributes it to losing the TCU's part in handling ABS speed data and names a WRX ECU as the known workaround. One search extract describes this as the state after the TCU was removed; removal vs. unplugging is not confirmed. — [search] [thread p.1](https://www.subaruforester.org/threads/2009-6-speed-transmission-swap-details.441969/)

**Later pages (other swappers)**
- Strubby89 (page 9): after a six-speed swap, U0101 (ECM cannot communicate with TCM) is his only check-engine code. Ozark08 (identified in the extract as a 2008 manual Forester XT owner) replies that the code can simply be deleted and does nothing. Strubby89 answers that he tried and it comes back, and that he plans to flash a 2010 WRX manual-transmission tune. Others suggest disabling the code with an AccessPort or RomRaider (advanced options). Outcome not found. — [search] [thread p.9](https://www.subaruforester.org/threads/2009-6-speed-transmission-swap-details.441969/page-9)
- Jase3040 (page 9 per the extract): after his manual swap he fitted a WRX ABS pump but still had the ABS lamp; what fixed it was having someone change his ROM — he does not know what was changed, but the ECU now identifies as a WRX instead of a Forester. Car/year not captured. — [search] [thread p.9](https://www.subaruforester.org/threads/2009-6-speed-transmission-swap-details.441969/page-9)
- Another reply in the same discussion: the ROM must be changed from FXT to WRX or the ECU replaced; P0600 puts the car into limp mode; and simply swapping the ECU stops the car starting (the extract gives no reason; an immobilizer mismatch is the likely cause). — [search] [thread p.9](https://www.subaruforester.org/threads/2009-6-speed-transmission-swap-details.441969/page-9)
- ABS hardware advice attributed to these SH swap threads: the STI pump integrates differently because VDC/traction control are triggered differently on the STI; the safest choice is a same-year WRX pump. — [search] [thread p.1](https://www.subaruforester.org/threads/2009-6-speed-transmission-swap-details.441969/)
- A poster links a NASIOC thread on re-wiring TCU/ABS/speedometer wiring for 4EAT→MT swaps (older cars); page not identified. — [search] [thread](https://www.subaruforester.org/threads/2009-6-speed-transmission-swap-details.441969/)
- 2008+ 6-speeds have no speed sensor; speed comes from the ABS wheel sensors, and older-chassis swappers bridge that with a converter (MAPDCCD or iWire VSS module). This came back with the six-speed swap threads on the same forum; the exact thread was not pinned down and it may be an SG-era thread. — [search] [2007 XT six-speed swap thread](https://www.subaruforester.org/threads/2007-xt-sports-6-speed-swap-for-under-3k-heres-how-comprehensive-swap-thread-pictures.854917/)

### Inferences
- The author's car is the "live with it" outcome: stock automatic-car ECU, automatic-variant ABS/VDC unit, TCM out of the loop → ABS/VDC fault, cruise dead. The thread itself points to the cure used by others (WRX ROM/ECU plus WRX ABS/VDC unit), not to any TCM emulator.
- His 2004 gearbox had a transmission speed sensor; the owner's 2015 STI 6-speed does not, so the three-wire gray-plug step does not transfer.

### Gaps
- Pages 2–8 and most of page 10 were not seen at all; no post numbers or dates; photos and pin diagrams unseen. Whether the TCM was physically removed, which codes Superacerc had, and whether he ever fitted a WRX ECU are **not found**.
- AT OIL TEMP lamp behaviour, cluster gear indicator, hill-start and remote start are **not mentioned in any extract** of this thread.
- To close this gap the thread needs to be read in a normal browser by the owner (or saved as PDF), or the owner needs to approve use of an archive copy.

---

## 2. The other bookmarked threads (VSS location; SH cluster swap; 2005 4EAT→5MT wiring how-to)

### Takeaway
The SH cluster thread shows the cluster is an immobilizer/odometer node that must be paired when changed; the 2005 (SG, pre-SH) wiring how-to is the classic "pull one TCU plug, ground the MT pin, re-pin the inhibitor coupler" recipe and shows the older-generation symptoms (first-gear boost cap, no cruise, P0502 limp). The 2012 VSS-location thread could not be retrieved.

### Cited Findings
**"2012 – Vehicle Speed Sensor (VSS) location" (thread 807892) — SH**
- **Not found**: the search index did not return this thread and the site cannot be opened. — attempted [thread 807892](https://www.subaruforester.org/threads/2012-vehicle-speed-sensor-vss-location.807892/)
- Nearest SH-relevant extracts (source threads **not pinned down**; both came back from subaruforester.org searches and the links are only the likeliest candidates): (a) a swap discussion states the speedometer needs no transmission sensor — vehicle speed is the average of the wheel speeds, passed from the ABS unit through the ECU to the cluster; (b) a 2012 Forester 2.5 automatic owner reports a brown wire to the TCM at pin B27 as the place to find the transmission speed signal (may or may not be the bookmarked thread). — [search] candidates: [2009 manual-swap thread 818552](https://www.subaruforester.org/threads/2009-manual-swap-gremlins-p0600-or-immobilizer-updated.818552/), [P0500 thread](https://www.subaruforester.org/threads/p0500-code-vss-speed-sensor.612673/)
- SH 4EAT hardware changed between 2010 and 2011: a member who fitted a 2011 FXT 4EAT to a 2009 car got transmission warning lamps until he also fitted a 2011 TCM, and another member states the output-shaft speed sensor was eliminated between 2010 and 2011. — [search] [2011→2009 4EAT swap – solved](https://www.subaruforester.org/threads/2009-4eat-swap-2011-to-2009-throws-a-handfull-of-transmission-lights-solved.813057/), [2013 4EAT upgrade thread p.2](https://www.subaruforester.org/threads/2013-looking-to-upgrade-my-4eat-trans-need-some-suggestions.827102/page-2)

**"2013 – How to swap gauge cluster in an SH" (thread 563497) — SH** (all [search], [thread](https://www.subaruforester.org/threads/2013-how-to-swap-gauge-cluster-in-an-sh-3rd-gen.563497/))
- Any 2009–2013 Forester cluster can be used, and some 2008–2014 WRX/STI clusters; but the check-engine-lamp signal polarity was reversed between MY2011 and MY2012, so 2012–2013 clusters do not work properly in 2009–2011 cars (and vice versa) without modification.
- Mileage lives in the cluster (owners documented it or used a third-party odometer service); the immobilizer data is also in the cluster, so a replacement must be paired to the keys (dealer/locksmith with Subaru tools; one owner used a cloning service and the car then started on the donor cluster without key programming).
- Temporary workaround described: start on the old cluster, switch off without removing the key, plug in the new cluster — the immobilizer check is only repeated when the key is removed.
- Part numbers mentioned: 85001SC240, 85261FG020 (the version with an LCD), 85003SC310 (2011 Forester). One owner notes the Touring cluster he used has no gear indicator. Automatic-vs-manual cluster differences are **not discussed**.

**"2005 – How to wire your 4EAT to 5MT swap" (thread 414786) — SG generation, comparison only** (all [search], [thread p.1](https://www.subaruforester.org/threads/2005-how-to-%E2%96%BA-wire-your-4eat-to-5mt-swap.414786/), [p.3](https://www.subaruforester.org/threads/2005-how-to-%E2%96%BA-wire-your-4eat-to-5mt-swap.414786/page-3), [p.6](https://www.subaruforester.org/threads/2005-how-to-%E2%96%BA-wire-your-4eat-to-5mt-swap.414786/page-6))
- TCU: the guide pulls the TCU's middle plug and leaves the other two connected (reasoning that the TCU is involved with ABS); the author had not tested ABS. Other posters removed the TCU entirely; one later regained ABS by plugging the TCM back in; one (2006 non-VDC) found ABS unaffected by removal.
- ECU: ground pin 34 of connector B134 for the turbo 5MT identification (pin 19 of B136 for the non-turbo 5MT ECU). One poster reports his AccessPort still identified the ECU as 4EAT after grounding.
- Start/neutral: neutral-switch wires routed to the inhibitor coupler (pins 1 and 4 at the AT harness); coupler pins 2/4 re-pinned to 9/10; inhibitor pins 11 and 12 joined for cruise; clutch switch added in series with the brake switch; reverse-lamp circuit must be merged or the lamps do not work.
- Speed: 4EAT has three speed sensors, the 5MT one sensor with three pins; no speed signal → P0502, limp mode, 4000 rpm limit.
- Symptom when the automatic ROM/TCU arrangement was left wrong: boost capped near 7 psi and cruise could not be set.

### Inferences
- If the ECU hardware were ever replaced on the SH (WRX/STI ECU route), the cluster thread's immobilizer/odometer constraints apply on top of the ECU–BIU–key matching reported in section 3.

### Gaps
- VSS thread content not retrieved. Whether SH automatic and manual clusters differ electrically (gear display, AT OIL TEMP lamp driver) — not found.

---

## 3. Other SH Forester (2009–2013) automatic-to-manual swaps and what happened

### Takeaway
About ten SH conversions are referenced, and none documents a TCM emulator or a retained-and-fooled TCM. They fall into two camps: (1) keep the Forester automatic ECU/ABS unit and live with P0600/U0101, ABS/VDC lamps and no cruise (sometimes with codes tuned out); (2) make the car look like a manual WRX/STI — WRX ROM or WRX/STI ECU, WRX manual ABS/VDC pump, and, if the ECU box itself is changed, the matching cluster, body unit and key. Camp 2 is the only one with a reported clean ABS lamp, and it has at least one documented failure (immobilizer no-start).

### Cited Findings
**Case table (SH only)**

| # | Who / source | Car & gearbox | ECU / TCM handling | Reported result |
|---|---|---|---|---|
| 1 | Superacerc — [search] [thread 441969](https://www.subaruforester.org/threads/2009-6-speed-transmission-swap-details.441969/), [direct] [video](https://www.youtube.com/watch?v=Bf0M6vnu0pc) | 2009 USDM XT; 2004 JDM STI 6MT, R180, DCCD Pro | Forester 4EAT-car ECU retained; TCM apparently out of circuit | ABS module non-functional → no traction control, no cruise. Workaround named: WRX ECU |
| 2 | Author of "Manual Swap gremlins – P0600 or Immobilizer?" — [search] [thread 818552](https://www.subaruforester.org/threads/2009-manual-swap-gremlins-p0600-or-immobilizer-updated.818552/) | 2009 XT; **2015 STI 6MT** (same gearbox family as the owner's) | Stock ECU flash. Also tried a VIN-matched 2008–2012 manual-WRX set: cluster, key barrel, body control unit, ECM, keyless antenna | Persistent P0600; CEL, VDC/TC-off and ABS lamps, occasional blinking temperature lamp; cruise and traction control disabled; ~400 miles driven. Grounding ECM B136 pin 15 → security lamp flashes, no crank/poor crank; removing the ground restores starting but CEL stays. Grounding neutral and clutch switch pins did not help. WRX parts set still tripped the immobilizer (no crank/start). Unplugging the ABS module changed nothing. Author's last update: no definitive answer; suspects the dual AT/MT calibration found on other models does not exist for the AT-only 2009 XT; considered moving everything over from a 2010 manual Forester |
| 3 | Author of "2013 – SH Drivetrain Swap / STI 6-Speed!" — [search] [thread 826923](https://www.subaruforester.org/threads/2013-sh-drivetrain-swap-sti-6-speed.826923/) | 2013 SH; STI 6MT drivetrain | Forester ECU retained (to avoid immobilizer/key reprogramming); tuner deleted most non-essential codes | No current DTCs after the tune, but VDC and ABS lamps remain lit — author blames missing communication between G-sensor, VDC/ABS unit and ECU. TCM status and cruise not stated |
| 4 | Strubby89 — [search] [thread 441969 p.9](https://www.subaruforester.org/threads/2009-6-speed-transmission-swap-details.441969/page-9) | SH XT six-speed swap (year given inconsistently: 2009 in one extract, 2010 in another) | Stock ECU | U0101 only code; returns after clearing; planned 2010 WRX MT tune. Outcome not found |
| 5 | Unnamed 2010 XT six-speed owner — [search] [DailyDriven thread p.2](https://www.subaruforester.org/threads/dailydriven-11-fxt-vf52-build.679026/page-2) | 2010 XT, six-speed | Tried to flash a WRX map into the Forester ECU | Same U0101; the WRX map would not take. (Possibly the same person as #4 — unverified) |
| 6 | Jase3040 — [search] [thread 441969 p.9](https://www.subaruforester.org/threads/2009-6-speed-transmission-swap-details.441969/page-9) | SH manual swap (details not captured) | WRX ABS pump fitted; then ROM changed by a third party so the ECU identifies as WRX | ABS lamp persisted with the pump alone; cleared after the ROM change |
| 7 | EugeneUtopia — [search] [project thread 253010](https://subaruforester.org/vbulletin/f115/eugeneutopia-s-2010-fxt-project-253010), named in [thread 325137](https://www.subaruforester.org/threads/sh-fxt-transmission-swap-can-it-be-done.325137/) | 2010 XT; 6-speed (called very thorough by others) | WRX ECU; the extract says the WRX ABS pump was needed to remove the error lamp caused by the Forester ABS pump talking to the WRX ECU | Details not retrieved |
| 8 | Two posters in "SH Forester XT with Manual Transmission" — [search] [thread 546849](https://www.subaruforester.org/threads/sh-forester-xt-with-manual-transmission.546849/) | (a) SH XT, 5-speed; (b) SH XT, full STI 6-speed | (a) WRX ECU on the stock Forester harness; (b) stock ECU and harness, done in his own garage | (a) about US$7k incl. shop labour; (b) about US$5k. Lamps/cruise not captured |
| 9 | KR Motorsports — [direct] [video 1](https://www.youtube.com/watch?v=0Lfu1Bx5vZQ) (2023-04-19), [video 2](https://www.youtube.com/watch?v=j-_hPWSNJYk) (2023-09-07) | 2010 XT with EJ20X; 6MT from a Legacy GT (cable-shift; 2010 per captions, 2012 per description), Legacy GT rear diff, 2015 WRX axles | 2008 STI ECU **plus** matching STI cluster, STI ignition key and STI body control module, grafted to the Forester harness from wiring diagrams | Car starts and runs on the STI ECU. CEL on (exhaust AVCS not yet wired), traction lamp on (he attributes it to the CEL), SI-Drive not working, MPG display lost, rear-diff-temp lamp present. While the 4EAT was still fitted the car would not come out of gear on the STI ECU. He states everyone else who did a manual/STI swap on a Forester replaced the entire body harness. Needed an SH manual-Forester driveshaft (Legacy GT shaft right length, wrong carrier-bearing mount). No post-swap ABS/VDC/cruise report found |
| 10 | "DailyDriven 11' FXT" build — [search] [thread 679026 p.2](https://www.subaruforester.org/threads/dailydriven-11-fxt-vf52-build.679026/page-2) | 2011 XT; STI 6MT | Owner does not say. A reply by luvnish (explicitly second-hand, from other Subaru models) says the TCM must stay for ABS/traction control, the shifter plug must be bridged so the TCM sees Drive, and an ECU pin grounded | No first-hand result |

**Advice threads without a build (SH)**
- "SH FXT Transmission Swap.. Can it be done?": possible but not simple; a tune is needed at minimum to disable transmission codes; the VDC system has to be dealt with — the reply's removal/replace list includes yaw-rate sensor, steering-angle sensor, TCU and the ABS/VDC module; names Amalgrover and EugeneUtopia as having done 6-speed swaps. — [search] [thread 325137](https://www.subaruforester.org/threads/sh-fxt-transmission-swap-can-it-be-done.325137/)
- "2011 – Is it possible to do a manual swap?": B136 pin 15 is given as the MT/AT identification pin (ground = manual); posters disagree whether that suffices — one says the ECU needs the TCM, another says the complete harness and ECU from a manual car are required. — [search] [thread 831352](https://www.subaruforester.org/threads/2011-is-it-possible-to-do-a-manual-swap.831352/)
- "2010 Forester XT change to manual": a commenter warns stability control may not work with a manual because the calibration differs. — [search] [thread 90508](https://www.subaruforester.org/threads/2010-forester-xt-change-to-manual.90508/)
- Immobilizer chain on these cars as listed by a poster: ECU, body unit, cluster and the key transponder. — [search] [thread 831998](https://www.subaruforester.org/threads/2011-full-wrx-ej255-and-drivetrain-swap.831998/)
- Vendor position (iWire): on CAN-bus cars an automatic-to-manual change can be more complicated than an engine swap; for the 2009–2013 Forester XT specifically they acknowledge it is a common request because no factory manual existed for that group, and state they have no solution. Their published conversion guide covers non-CAN cars only (Forester 2008 and earlier). — [direct] [iWire CANbus Part 2](https://iwireusa.com/blogs/iwire-university/canbus-part-2-can-bus-and-your-subaru-swap), [iWire AT→MT overview](https://iwireusa.com/blogs/iwire-university/subaru-auto-to-manual-transmission-conversion-basic-overview)

**Symptom roll-up for SH swaps**

| Item | What was reported | Source |
|---|---|---|
| TCM | Out of circuit in case 1 (implied); not stated in cases 2–8. Nobody documents leaving it powered with a manual box | cases above |
| Check-engine | U0101 (cases 4, 5), P0600 (case 2); cleared only by tune (case 3) | cases above |
| AT OIL TEMP lamp | Only a temperature lamp that blinks occasionally in case 2 (ambiguous — the extract does not name the lamp) | [search] [818552](https://www.subaruforester.org/threads/2009-manual-swap-gremlins-p0600-or-immobilizer-updated.818552/) |
| ABS / VDC lamps | On in cases 1, 2, 3; cleared in case 6 (WRX pump + WRX-identity ROM); case 7 used WRX ECU + WRX pump | cases above |
| Cruise | Dead in cases 1 and 2. One reply says it is the CEL itself that disables cruise | [search] [818552](https://www.subaruforester.org/threads/2009-manual-swap-gremlins-p0600-or-immobilizer-updated.818552/) |
| Speedometer | No complaint found; one extract says speed is derived from the wheel sensors via the ABS unit and ECU (source thread not pinned down, see section 2) | [search] candidate [818552](https://www.subaruforester.org/threads/2009-manual-swap-gremlins-p0600-or-immobilizer-updated.818552/) |
| Gear indicator | Not reported. The 2011 Megashift author expected to lose the shifter-position readout if the TCM were disconnected | [search] [750874](https://www.subaruforester.org/threads/2011-xt-4eat-standalone-tcu-building-a-megashift-tcu-updated.750874/) |
| Hill-start, remote start | Not found | — |
| Idle / rev hang | Not found for SH. Older cars: see sections 4 and 5 | — |
| Limp / power | P0600 said to cause limp mode (reply in thread 441969); case 2 drove ~400 miles with it | [search] [441969 p.9](https://www.subaruforester.org/threads/2009-6-speed-transmission-swap-details.441969/page-9) |

### Inferences
- "What other swappers do" on the SH is **not** TCM emulation. The only route with a reported clean ABS lamp is converting the car's electronic identity to a manual WRX (ROM/ECU + manual ABS/VDC unit), and its weak point is the immobilizer chain (case 2 failed even with a VIN-matched parts set; case 9 succeeded with a full 2008 STI ECU/cluster/body unit/key set).
- The stock-ECU route is repeatable but its end state is consistent across three independent builds: P0600 and/or U0101, ABS/VDC lamps, no cruise.
- B136 pin 15 is cited by several independent SH posters as the MT/AT identification input, yet the one first-hand test on a 2009 XT produced a security-lamp no-start, so its effect on the AT-only XT calibration is unsettled.

### Gaps
- Not found for any SH build: what the TCM itself does when left connected, AT OIL TEMP lamp pattern, cluster gear display, hill-start assist, remote start, idle behaviour.
- Cases 6–8 lack year, ROM details and who did the ROM work. EugeneUtopia's and Amalgrover's build threads were not readable.
- No SH build log reports ABS, VDC **and** cruise all confirmed working after a swap.

---

## 4. Same-generation Impreza/WRX (2008–2014) and, as a labelled secondary comparison, 2005–2009 Legacy/Outback 5EAT→manual

### Takeaway
I found no documented, completed automatic-to-manual conversion on a 2008–2014 Impreza/WRX/2.5GT. The best-documented CAN-era comparison is the 2005–2009 Legacy/Outback (different platform): there, flashing a manual ROM onto the automatic ECU is the routine fix for engine-side faults, cruise is the usual casualty, and one builder restored cruise and VDC on a 2008 car by replacing the TCM with a small CAN transmitter.

### Cited Findings
**2008–2014 Impreza/WRX (GR/GH/GE/GV)**
- NASIOC "2008 WRX AT to Manual swap" (2016): a question thread; replies give a US$5–8k DIY estimate for a six-speed conversion and resale warnings; no build or electronics report. — [search] [NASIOC t=2786878](https://forums.nasioc.com/forums/showthread.php?t=2786878)
- No thread found for a 2009–2010 Impreza 2.5GT (EJ255 + 4EAT) or 2008–2011 2.5i automatic converted to manual. — searches returned only pre-2008 material, e.g. [rs25 wiring guide](https://www.rs25.com/threads/how-to-wire-an-automatic-to-manual-swap.225751/)
- Cluster/body-unit pairing on this generation: a 2009 WRX cluster change left the car not starting; a replacement cluster's reference code must match the body unit or P1578 (meter failure) sets and the car will not start. (Thread identified from the search result list, not confirmed.) — [search] [NASIOC t=1902574](https://forums.nasioc.com/forums/showthread.php?t=1902574)
- Flatirons Tuning's GR WRX six-speed video is a manual-to-manual (5MT→6MT) parts guide — no TCM question arises. — [direct] [YouTube](https://www.youtube.com/watch?v=CieGYuOJQj4)
- General (generation not stated) claim on the GRM forum, 2013: park/neutral and inhibitor inputs are grounded and the TCU unplugged so the ECM does not expect it; the poster was himself running a ROM from an automatic car. Another poster notes the 2010 Forester XT never came with a manual so ECU programming may be the issue. — [direct] [GRM thread](https://grassrootsmotorsports.com/forum/grm/forester-transmission-swap-questions/69481/page1/)

**2005–2009 Legacy GT / Outback (BL/BP) — different generation, comparison only**
- 2005 5EAT wagon → Spec B 6MT (subie-roo, 2019–2021): wiring was minor (clutch switch, reverse lamps); with the AT ROM the ECU keeps trying to talk to the TCU; changing the ECU identification pin made no difference; flashing an MT ROM cleared the cluster "Er" codes; cruise does not work (not pursued). — [direct] [LegacyGT 130497](https://www.legacygt.com/topic/130497-5eat-to-6mt-swap/)
- Rule of thumb from Warlock (2019): an MT ROM can overwrite an AT ROM when the first four characters of the ROM ID match — example given: A2WC521C can be overwritten with A2WC500N but not with A2UG000B. — [direct] [LegacyGT 130497](https://www.legacygt.com/topic/130497-5eat-to-6mt-swap/)
- TheHoffmann (2021; automatic GT ECU with a 6MT): cluster showed Er HC, cruise dead, throttle plate limited to about 35 %, AVCS inactive; grounding the manual pin did not help; flashing a stock JDM Legacy GT manual map (found on the RomRaider forum) with a Tactrix cable fixed all of it, cruise included. — [direct] [LegacyGT 130497](https://www.legacygt.com/topic/130497-5eat-to-6mt-swap/)
- Rcnesneg (2021), 2008 3.0R with 6MT, AT ROM retained: "I just have an arduino pretending to be the TCM on CANBUS." He reports cruise and VDC working. He adds that 2005–2009 cars share broadly the same TCM CAN traffic but it is not reachable at the OBD port before 2008, that his 2008 code does not work on a 2005 (someone else was writing that), and that no US-market H6 manual ROM exists. — [direct] [LegacyGT 130497 p.1](https://www.legacygt.com/topic/130497-5eat-to-6mt-swap/), [p.2](https://www.legacygt.com/topic/130497-5eat-to-6mt-swap/page/2/)
- ESP Dyno (2010; 2005 GT wagon): disconnected the TCM (with it connected there were more problems than it was worth); the automatic ECU bumped the idle on every shift until he moved the neutral-switch ground to the parking-brake lamp ground; left with no cruise and a small CAN error on the odometer display; later reflashed to an MT ROM. NSFW notes that the logger exposes a switch for the retard request coming from the automatic; frank_ster says the TCU sends two signals to the ECU, one being torque permission. — [direct] [LegacyGT 65604 p.5](https://www.legacygt.com/topic/65604-another-5eat-to-6mt5mt-swap-questions-05-lgt-thread/page/5/)
- Rick (2010; 2006 car): automatic cluster still fitted and showing a CAN-bus error above the odometer. Adamslaunwhite (2015): odometer display reports the TCU is not detected, cruise lamp flashes occasionally without a CEL, but speedometer and ABS kept working because speed comes from the ABS sensors over CAN; 2008+ STI pedals reverse the brake-switch logic. — [direct] [LegacyGT 65604 p.5](https://www.legacygt.com/topic/65604-another-5eat-to-6mt5mt-swap-questions-05-lgt-thread/page/5/), [LegacyGT 110437](https://www.legacygt.com/topic/110437-5eat-to-6mt-finished/)
- MonopolyMan (2022; 2005 USDM GT): had to keep the transmission computer or the car would not start; the pin-34 trick did nothing (ECU still thinks AT); constant P0700, P0705 and P0773; looking for a reflash or codes switched off. — [direct] [LegacyGT 65604 p.12](https://www.legacygt.com/topic/65604-another-5eat-to-6mt5mt-swap-questions-05-lgt-thread/page/12/)
- utc_pyro (2018): the ECU flash is the easy part (identification pin plus EcuFlash); body unit, cluster and ABS computer are the hard part because they still expect the TCU; cruise fails for that reason; suggests a roughly US$20 Arduino TCU simulator and sniffing the bus with a working TCU first. SkippBeatz: just flash the manual ROM — has done several. — [direct] [LegacyGT 125499](https://www.legacygt.com/topic/125499-05-lego-gt-mt-swap-ecu-flash-to-mt-from-5eat/)
- Pin data quoted for the 2005 Legacy ECU: B134 pin 34 = AT/MT identification; B137 pin 9 = neutral switch (manual expects 12 V in neutral, automatic 0 V); B134 pin 1 = clutch switch; separate ECU part numbers for manual and automatic. — [direct] [LegacyGT 65604 p.1](https://www.legacygt.com/topic/65604-another-5eat-to-6mt5mt-swap-questions-05-lgt-thread/)

**2008 Outback 3.0R 5EAT→6MT with TCM replaced by a CAN transmitter (BP, different platform)**
- Builder's video (Peter Jorgensen, 2021-03-17): mechanicals finished and running well; no ABS/VDC/cruise in normal driving yet; ABS and VDC work for short periods with a laptop connected; cruise powers up but will not set. Gearbox from a 2007 JDM Legacy 3.0R Spec B. — [direct] [YouTube](https://www.youtube.com/watch?v=t0W0aJ_cv2M)
- Build thread: with P0600 flashed out of the ECU and the TCM removed the car ran all day but was down on power, with no ABS/VDC. With an EVTVdue (Arduino-type CAN board) replaying the TCM's messages — described as all constants plus one counter — power, ABS, VDC and cruise worked for 5–15 minutes and then dropped out; he suspected his transmit timing drifting relative to the other modules. Status dated 2021-03-25: TCM replaced by the on-board Arduino and the car running and driving normally. The ECU also expects torque-reduction and in-gear information. Another builder is reported to have passed emissions with the TCM replaced and the ECU unchanged. The ABS module cannot be reflashed to a manual variant. Code and wiring were shared through a Google Drive guide and a Facebook group ("EZ30R MT Swappers"). — [search] [subaruoutback.org 531081](https://www.subaruoutback.org/threads/peters-h6-manual-swap-outback.531081/), [p.3](https://www.subaruoutback.org/threads/peters-h6-manual-swap-outback.531081/page-3)
- The Google Doc walkthrough linked from LegacyGT now returns HTTP 410 (gone). — [direct] attempted [Google Doc](https://docs.google.com/document/d/1ntiKh1Rs9RkUIdw0GFQQPNcwHSUsbam8Vc8odcRlcXU/edit?usp=sharing)
- A poster in the same forum gives the ECM's P0600 criteria as: bus-off flag, or no ID / no data refresh from the body unit within 500 ms. — [search] [subaruoutback.org 548577 p.2](https://www.subaruoutback.org/threads/p0600-limp-mode-er-hc-er-ss.548577/page-2)

### Inferences
- The Legacy/Outback evidence splits the problem in two: the **engine ECU** side is cured by a manual ROM (or by supplying the TCM's CAN messages), while **VDC/ABS and cruise** depend on the other modules still seeing TCM traffic — which is exactly what a CAN node (option B) supplies and what a manual ROM alone does not.
- The 2008 Outback result suggests the TCM's outgoing traffic can be mostly static, but that timing/counter behaviour matters (the 5–15 minute drop-out). That is a different platform and TCM (5EAT); message IDs and content must not be assumed for the SH 4EAT.

### Gaps
- No same-generation Impreza/WRX conversion write-up found (2008 WRX automatic, 2.5GT, 2.5i). clubwrx/iwsti/wrxforums/Reddit were not reachable or returned nothing in search.
- The Outback builder's actual message list/code was not retrievable (bot wall; dead Google Doc).
- Search budget for the session ran out before a final pass on NASIOC and Reddit.

---

## 5. Did anyone leave the TCM plugged in with no automatic attached, or build/buy something to keep the car quiet?

### Takeaway
No SH owner documents a powered TCM with no 4EAT, nor any sensor-emulation box for it. Evidence from older cars says a retained TCM with nothing attached throws its own codes and makes things worse unless it is fooled or the ROM is changed. Three approaches for keeping the rest of the car quiet exist in the wider community — an Arduino CAN TCM replacement (2008 Outback 3.0R, working), an STM32-based substitute TCU and a custom ECU ROM with TCU emulation (both from Russian-speaking tuners, discussed in an SG-era Forester thread) — but none is documented on an SH and none is an off-the-shelf product.

### Cited Findings
- SH, plan only: the author of a 2011 XT standalone-TCU (Megashift) project intended to leave the stock TCM connected to CAN and nothing else so the ABS computer would stay happy, and to spoof the missing solenoid loads to avoid dash lamps; he was unsure it would work, and his fallback was to disconnect the TCM, ground the ECU MT pin and fit a manual ABS pump. He also notes SH line-pressure control became closed-loop around 2009 and that the TCM learns around a resistor trick. The project was not installed (AWD control concerns); no test result found. — [search] [thread 750874](https://www.subaruforester.org/threads/2011-xt-4eat-standalone-tcu-building-a-megashift-tcu-updated.750874/), [p.2](https://www.subaruforester.org/threads/2011-xt-4eat-standalone-tcu-building-a-megashift-tcu-updated.750874/page-2)
- Claim by Mech314 (in an SG-generation 5MT-swap thread, page 6): once the 4EAT is removed the TCM faults because it sees no solenoids, no temperature sensor and none of its three speed sensors, and takes ABS, VDC and cruise down with it; unplugging the TCM instead makes the other modules fault because they wait for its CAN data. He says the answer is to make the TCM believe a 4EAT is present, or to get a custom ECU ROM with TCU emulation from "Dmitry" (ECUresearch/DimeMod circle), which he says had worked for him for two years. Another member checked the public ROM-patcher web page with a 2007 XT manual ROM and found no TCU-related option, i.e. it is a bespoke service. — [search] [thread 250418 p.6](https://www.subaruforester.org/threads/2006-so-you-want-to-do-a-5mt-swap.250418/page-6)
- Same thread: another Russian builder is said to have designed an STM32 board that reads vehicle speed and RPM and sends CAN packets so the ECU allows full boost and cruise — described as progressing, with a post announcing a fake TCU ready for testing; no finished result found. — [search] [thread 250418 p.6](https://www.subaruforester.org/threads/2006-so-you-want-to-do-a-5mt-swap.250418/page-6)
- Why it matters on those SG cars: with the automatic ROM, the TCM (seeing no speed input) keeps reporting first gear, so boost is capped near 7 psi and cruise cannot be set; with a manual ROM and the (modified) TCM still connected those problems go away but VDC stops working. One member (elislider) reports no CEL after reflashing to a manual map with the TCM still connected. One poster notes iWire told him his 2007 XT uses a digital ECU–TCU link rather than CAN, which conflicts with the CAN wording used by others. — [search] [thread 250418 p.6](https://www.subaruforester.org/threads/2006-so-you-want-to-do-a-5mt-swap.250418/page-6), [2007 boost thread p.2](https://www.subaruforester.org/threads/2007-only-reaching-6-7psi-boost-need-help-merged-thread-updated.829622/page-2)
- SG 2005 how-to: TCM left partly connected (middle plug removed only). Older-generation reports of a connected TCM with no automatic: transmission codes regardless of the AT/MT pin, an ATF-temperature fault that runs the radiator fans flat out, and loss of scan-tool/tuning access to the ECU. iWire's non-CAN guide explains the last point: on some turbo models the OBD communication wire runs through the TCU and must be de-pinned if the scanner cannot reach the ECU; the same guide says to leave the TCU plugged in unless a manual ABS pump is fitted. — [search] [thread 414786](https://www.subaruforester.org/threads/2005-how-to-%E2%96%BA-wire-your-4eat-to-5mt-swap.414786/), [rs25 thread](https://www.rs25.com/threads/another-auto-to-manual-swap-with-issues.179382/), [5-speed swap thread](https://www.subaruforester.org/threads/5-speed-swap.128081/) (exact post for the fan/lock-out remark not pinned down); [direct] [iWire AT→MT overview](https://iwireusa.com/blogs/iwire-university/subaru-auto-to-manual-transmission-conversion-basic-overview)
- Legacy (BL/BP): TCM connected gave more trouble than disconnecting it (ESP Dyno); on another 2005 car the TCM had to stay or the engine would not start, at the price of constant P0700/P0705/P0773 (MonopolyMan). — [direct] [LegacyGT 65604 p.5](https://www.legacygt.com/topic/65604-another-5eat-to-6mt5mt-swap-questions-05-lgt-thread/page/5/), [p.12](https://www.legacygt.com/topic/65604-another-5eat-to-6mt5mt-swap-questions-05-lgt-thread/page/12/)
- Working replacement device, other platform: Arduino/EVTVdue CAN transmitter standing in for the TCM on a 2008 Outback 3.0R (section 4). — [search] [subaruoutback.org 531081](https://www.subaruoutback.org/threads/peters-h6-manual-swap-outback.531081/)
- Vendor: iWire prototyped a CAN emulator that recreates the IDs an ECU needs from missing modules (for CAN engines in non-CAN cars); it worked on several cars but they failed emissions testing and development stopped. Their transmission-side products are a VSS replicator and a DCCD controller, not a TCM substitute. — [direct] [iWire CANbus Part 2](https://iwireusa.com/blogs/iwire-university/canbus-part-2-can-bus-and-your-subaru-swap)
- Stock-car baseline (2009 XT, no swap): with fuse 33 missing (it had been put in slot 32 by mistake) the car set P0600 and P0700; after correcting it, ECU and TCU codes had to be cleared separately. The extract does not say what fuse 33 feeds; the code pair suggests the TCM supply. — [search] [thread 853795](https://www.subaruforester.org/threads/2009-code-p0600-p0700-p1718-replaced-vehicle.853795/)

### Inferences
- Option A (stock TCM kept and fed emulated speed signals) has **no documented precedent on the SH**. The nearest statements (Mech314; the Megashift plan) both say speed sensors alone are not enough — solenoid loads, the ATF temperature input and the range switch would also need to look healthy — which matches the owner's own open question about the TCM's other duties.
- Option B has a working precedent only on a 2008 BP Outback (5EAT TCM). It kept the automatic ROM and restored cruise and VDC, which none of the SH "WRX-identity" builds explicitly confirm for cruise.
- If fuse 33 is indeed the TCM supply (to be checked against the wiring diagram), an unpowered TCM on an otherwise stock 2009 XT yields P0600 + P0700 from the ECU; U0101 is what SH swappers report when the TCM is gone. Those are the codes to expect at minimum before any emulation.

### Gaps
- No report of what an SH TCM does on the bench/in the car with solenoids and sensors missing (which lamps, whether it still transmits normally on CAN).
- No purchasable TCM emulator for any CAN-era Subaru was found. Status and availability of the ECUresearch custom ROM and the STM32 board are unknown.

---

## 6. Donor parts: non-US manual SH XT, US 2.5X 5MT, WRX/STI — and ROM/calibration details for an open-source reflash

### Takeaway
The US-market SH XT was automatic-only (confirmed), manual SH XTs were sold elsewhere (Australia; EDM and JDM manual XT calibrations exist), but I found no SH swap that used non-US Forester electronics. Donors actually used are manual-WRX/STI ECUs or ROMs, WRX manual ABS pumps, a complete 2008 STI ECU/cluster/body-unit/key set, and manual-Forester mechanical parts. RomRaider's lists give the exact calibration IDs involved.

### Cited Findings
**Market availability**
- US: only the automatic was offered on the 2.5 XT; the 5-speed manual was standard on non-turbo models. — [direct] [Consumer Guide 2009–13 Forester](https://consumerguide.com/used/2009-13-subaru-forester/); echoed by iWire and a GRM poster (section 3/4 links)
- Australia: 2008, 2009 and 2010 Forester XT 2.5 turbo listed with a five-speed manual. — [search] [CarExpert 2010 XT manual](https://www.carexpert.com.au/subaru/forester/2010-xt-2-5l-suv-4x4-petrol-manual-jjoa558m20090513), [CarExpert 2008 XT manual](https://www.carexpert.com.au/subaru/forester/2008-xt-2-5l-suv-4x4-petrol-manual-jjoa558m20070810)

**Calibration (CAL) IDs and ECU IDs from RomRaider's stock ROM list** — [direct] [RomRaider Stock ROM List](https://www.romraider.com/forum/viewtopic.php?f=35&t=7591) (first post 2011, last edited 2017)

| Market / year / model | Trans (as listed) | CAL ID | ECU ID |
|---|---|---|---|
| USDM 2009 Forester XT | AT | AZ1G101R | 5C12504007 |
| **USDM 2010 Forester XT** | AT | **AZ1G601R** | 6C12506007 |
| USDM 2011 Forester XT | AT | AE5IB40R | 7112507407 |
| USDM 2013 Forester XT | listed "MT" (see note) | AE5L500R | 8512506007 |
| EDM 2009/10 Forester XT | AT | AZ1G101N | 5C42504007 |
| EDM 2009/10 Forester XT | **MT** | **AZ1G101M** | 5C42584007 |
| EDM 2011 Forester XT | AT / listed AT | AZ1G900P / AZ1G900O | 7142504007 / 7142584007 |
| JDM 2009 Forester XT | AT | AZ1G105L | 5C04505207 |
| JDM 2010 / 2011 Forester XT | MT | AZ1J200N / AZ1J500L | 6C045A3007 / 7104584007 |
| SADM 2009 / 2011 Forester XT | AT | AZ1G100T / AZ1G111T | 5CA2504007 / 5CA2507007 |
| USDM 2010 Impreza 2.5GT | AT | AZ1G701B | 6E12506007 |
| USDM 2008 WRX | AT / MT | AZ1E401B / AZ1E401A | 5112504107 / 5112584107 |
| USDM 2009 WRX | MT | AZ1G401V | 6612784007 |
| USDM 2010 WRX | MT | AZ1G701V, AZ1G710V | 6E12786007, 6E12787007 |
| USDM 2011 WRX | MT | AE5IA10L, AE5IB00L, AE5IB40L | 7412587107, 7412587207, 7412587407 |
| USDM 2008/09 STI | MT | AZ1G201I, AZ1G202I | 5A12784107, 6912783007 |
| USDM 2009 / 2010 Forester 2.5 (non-turbo) | MT | EZ1G109K / EZ1GB10K | 5C12187007 / 6C12188007 |

- Note: the "MT" label on the USDM 2013 XT entry conflicts with the market facts above and with the entry's R suffix and ECU-ID pattern (same as the AT entries) — treat as a list error. The owner's actual CAL ID must be read from the car.
- A stock EDM 2009/10 Forester XT manual ROM (AZ1G101M) is posted in that list, and its definitions are in the main RomRaider release. — [direct] [RomRaider t=9563](https://romraider.com/forum/viewtopic.php?f=8&t=9563)
- RomRaider documentation: on some early models one ROM serves both transmissions and the ECU picks tables by detecting the TCM; 32-bit models have separate AT and MT revisions, distinguished by the last character of the ID, and flashing the wrong one can cause driveability problems. — [direct] [RomRaider AT vs MT](https://www.romraider.com/Documentation/AtVsMt)
- RomRaider FAQ: the Tactrix OpenPort 2.0 is the cable that can read/flash the CAN-bus ECUs (2008+ Impreza, 2007+ Legacy/Outback/Forester/Tribeca). — [direct] [RomRaider FAQ](https://www.romraider.com/Documentation/RomRaiderFAQ)
- Per-gear requested-torque limit tables exist in 2008+ WRX and 2009+ Forester XT ROMs (located for AZ1G101N at 0xDD470/0xDD588); in the automatic ROMs examined they are two-row tables set to a flat maximum. — [direct] [RomRaider t=7048](https://www.romraider.com/forum/viewtopic.php?f=25&t=7048)

**Reflash reports (who, what, result)**
- SG, 2004 XT automatic (hellish_STi, 2012): flashed a manual Forester XT ROM onto the automatic ECU to stop fuel cut on shifts — worked, no driveability issues. An EcuFlash *test* write appeared to succeed but left the old map in place; the real write took. Immobilizer raised as the concern for 2007+. — [direct] [RomRaider t=8687](https://www.romraider.com/forum/viewtopic.php?f=15&t=8687)
- SG (TurboQueef, 2019; signature shows a 2005 car, the IDs are the ones RomRaider lists for the 2004 USDM Forester XT): overwrote A2ZJ201D (AT) with A2ZJ500I (MT); everything worked (a boost-reading fault turned out to be a failed MAP sensor). — [direct] [RomRaider t=8687](https://www.romraider.com/forum/viewtopic.php?f=15&t=8687)
- SG, 2006 XT manual conversion (91 XR7, 2015): even with the ECU identification pin grounded (he gives it as C15 or C16) the ECU still behaved as automatic, with a slight idle/start-up issue. He asked about going from A8DH100D as he wrote it (RomRaider lists the 2006 USDM automatic ID as A8DH101D) to the manual A8DH101I, then reported that a manual-transmission ROM flashed successfully and the car ran better, with an occasional lean surge left. A second member (crazymoet) had wired his car exactly like a manual and still had idle problems until he flashed a manual map. — [direct] [RomRaider t=11835](https://www.romraider.com/forum/viewtopic.php?f=15&t=11835)
- BL/BP: Warlock's four-character rule and TheHoffmann's JDM manual-map fix (section 4).
- SH: one success by a third-party ROM change to WRX identity (Jase3040), one planned 2010 WRX MT flash (Strubby89), one WRX map that would not take (section 3, cases 4–6). No CAL IDs, tool names or tuner names were captured for any SH case.
- iWire (non-CAN guide): the MT identification pin does not change the mapping; reflash to a manual map or swap to a manual ECU; with a Cobb AccessPort, uninstall it, reflash with open-source tools, then reinstall. — [direct] [iWire AT→MT overview](https://iwireusa.com/blogs/iwire-university/subaru-auto-to-manual-transmission-conversion-basic-overview)

**Hardware donors and part numbers actually mentioned**
- WRX manual ECU / 2008–2012 WRX VIN-matched set (cluster, key barrel, body control unit, ECM, keyless antenna); WRX manual ABS pump (same-year WRX recommended over STI); 2008 STI ECU + cluster + body control module + key; SH manual-Forester driveshaft; a 2010 manual Forester considered as a full donor. — section 3 sources
- Part numbers found: clusters 85001SC240, 85261FG020, 85003SC310 (cluster thread, section 2); manual neutral-position switch 32008AA141 (2009 manual Forester owner). — [search] [cluster thread](https://www.subaruforester.org/threads/2013-how-to-swap-gauge-cluster-in-an-sh-3rd-gen.563497/), [P0851 thread](https://subaruforester.org/vbulletin/f89/po0851-neutral-switch-low-103012)
- **Not found**: ECU, body-unit, VDC unit, harness or pedal-box part numbers for any SH swap; any use of Australian/European/JDM manual-XT electronics in a US car.

### Inferences
- The owner's presumed stock calibration (AZ1G601R, 2010 USDM XT AT) shares the AZ1G prefix with the 2010 USDM WRX manual ROMs (AZ1G701V/AZ1G710V) and with the EDM manual Forester XT ROM (AZ1G101M, a 2009/10 calibration). Under the Legacy community's four-character rule of thumb these would be candidate overwrite sources, but that rule is unverified on this ECU family, the ECU IDs differ, and SH results are one success versus one refusal — so this is a hypothesis to test with a read-back and a recoverable plan, not a proven step.
- An EDM manual Forester XT ROM is, on paper, a closer functional match than a WRX ROM (same vehicle, VDC, body unit), but it is a different market and model year; no one is recorded as having tried it on a US car.
- Reports of a ROM that will not flash should be checked against the EcuFlash test-write behaviour described on the RomRaider forum before concluding a ROM is incompatible.

### Gaps
- No SH write-up gives the CAL ID flashed, the tool, or the immobilizer handling. Whether a WRX MT ROM on the Forester ECU keeps the immobilizer pairing intact — not found.
- Which VDC/ABS unit part numbers are AT vs MT for the SH, and whether the AT unit tolerates a manual ROM — not found.

---

## 7. Codes reported after these swaps and how they were handled

### Takeaway
On the SH the reported engine-side codes are U0101 and P0600 (with P0700 when the TCM is unpowered); they come back when cleared and were either tuned out, eliminated by a WRX-identity ROM, or tolerated. ABS/VDC faults are reported as lamps, not code numbers. P0851/P0852 and P17xx codes are not reported in any SH swap I could see.

### Cited Findings
| Code / symptom | Generation | Who / context | Handling | Source |
|---|---|---|---|---|
| U0101 (lost communication with TCM) | SH | Strubby89; a 2010 XT six-speed owner | Returns after clearing; advice to disable it in the tune (AccessPort or RomRaider); WRX MT ROM planned | [search] [441969 p.9](https://www.subaruforester.org/threads/2009-6-speed-transmission-swap-details.441969/page-9), [679026 p.2](https://www.subaruforester.org/threads/dailydriven-11-fxt-vf52-build.679026/page-2) |
| P0600 (serial/CAN communication link) | SH | 2009 XT + 2015 6MT | Persistent; disables cruise and traction control; said by another poster to cause limp mode; fix suggested = WRX ROM or ECU | [search] [818552](https://www.subaruforester.org/threads/2009-manual-swap-gremlins-p0600-or-immobilizer-updated.818552/), [441969 p.9](https://www.subaruforester.org/threads/2009-6-speed-transmission-swap-details.441969/page-9) |
| P0600 + P0700 | SH (stock car) | Fuse 33 missing (assumed TCM supply) | Restore fuse; clear ECU and TCU separately | [search] [853795](https://www.subaruforester.org/threads/2009-code-p0600-p0700-p1718-replaced-vehicle.853795/) |
| P1718 (AT CAN communication, TCM side) | SH (stock cars) | Appears alongside P0600/P0700 in non-swap threads | — | [search] [853795](https://www.subaruforester.org/threads/2009-code-p0600-p0700-p1718-replaced-vehicle.853795/) |
| Unspecified swap-related DTCs | SH | 2013 STI-drivetrain build | Most non-essential codes deleted by the tuner; ABS/VDC lamps remained | [search] [826923](https://www.subaruforester.org/threads/2013-sh-drivetrain-swap-sti-6-speed.826923/) |
| ABS / VDC / traction lamps (no code numbers given) | SH | Cases 1–3 | Tolerated; or WRX ABS pump + WRX ROM/ECU (cases 6, 7) | section 3 |
| Security lamp, no crank | SH | B136 pin 15 grounded on a 2009 XT; also with WRX ECM/BCM/cluster set | Removed the ground; unresolved for the parts set | [search] [818552](https://www.subaruforester.org/threads/2009-manual-swap-gremlins-p0600-or-immobilizer-updated.818552/) |
| P1578 (meter failure), no start | GR WRX | 2009 WRX cluster changed without matching the body unit | Pairing required | [search] [NASIOC t=1902574](https://forums.nasioc.com/forums/showthread.php?t=1902574) |
| P0600 flashed out, TCM removed | BP 2008 Outback 3.0R | Peter's H6 swap | Car ran but low power, no ABS/VDC until TCM CAN traffic was emulated | [search] [subaruoutback 531081](https://www.subaruoutback.org/threads/peters-h6-manual-swap-outback.531081/) |
| P0700, P0705, P0773 | BL 2005 Legacy GT | TCM kept with a manual box | Constant; owner seeking reflash/DTC disable | [direct] [LegacyGT 65604 p.12](https://www.legacygt.com/topic/65604-another-5eat-to-6mt5mt-swap-questions-05-lgt-thread/page/12/) |
| Cluster code Er HC; odometer CAN/TCU-not-detected message; flashing cruise lamp | BL/BP | Several Legacy swappers | Er codes cleared by MT ROM; CAN message tolerated | [direct] [LegacyGT 130497](https://www.legacygt.com/topic/130497-5eat-to-6mt-swap/), [LegacyGT 110437](https://www.legacygt.com/topic/110437-5eat-to-6mt-finished/) |
| P0502 (VSS), limp, 4000 rpm limit | SG | Missing speed signal after 5MT swap | Wire the speed sensor | [search] [414786](https://www.subaruforester.org/threads/2005-how-to-%E2%96%BA-wire-your-4eat-to-5mt-swap.414786/) |
| P0851 / P0852 (neutral switch input low/high; AT and MT variants exist) | various | Not reported in any SH swap; an older-generation six-speed swapper notes two neutral-switch DTCs can be removed with pro-tuning software (thread not pinned down — one of the forum's six-speed swap threads) | Wire the neutral switch or disable | [search] candidate [93832](https://www.subaruforester.org/threads/6-speed-swap.93832/), [P0852 thread](https://www.subaruforester.org/threads/dtc-code-p0852-neutral-switch-input-circuit-high.625538/) |
| Two TCU codes removed from a pro-tune | older WRX | NASIOC 2012 swap with limp mode, no ABS/cruise | Tuner (EFI Logics) removed them | [search] candidates [NASIOC t=2185645](https://forums.nasioc.com/forums/showthread.php?t=2185645), [t=2057671](https://forums.nasioc.com/forums/showthread.php?t=2057671) (exact thread not confirmed) |
| P1702 | SVX (pre-CAN) | Serial TCU link emulated with an Arduino so a manual swap sets no CEL | Emulator | [search] [SVX forum](http://subaru-svx.net/forum/showthread.php?p=751368) |

- Rev hang / idle (not codes, older cars): an SG six-speed swapper found rev hang lasted longer when the neutral switch logic was wrong (ECU saw neutral when in gear), which also broke cruise; Legacy ESP Dyno's idle bump on every shift was a neutral-input issue too. — [search] [thread 88024](https://www.subaruforester.org/threads/fxt-manual-trans-throttle-hang-between-shifts.88024/); [direct] [LegacyGT 65604 p.5](https://www.legacygt.com/topic/65604-another-5eat-to-6mt5mt-swap-questions-05-lgt-thread/page/5/)

### Inferences
- Disabling U0101/P0600/P0700 in an open-source tune stops the check-engine lamp (and, per one reply, a CEL is itself what blocks cruise), but three SH builds show the ABS/VDC unit keeps its own fault state regardless — a DTC delete is not a complete fix.
- On the Outback, removing P0600 without supplying TCM traffic left the engine down on power, so some torque-limiting logic keys on the missing messages rather than on the stored code. Whether the SH ECU behaves the same is unknown.

### Gaps
- No VDC/ABS C-code numbers were captured for any SH swap. No SH report of P0705, P0851/P0852 or P17xx after a swap — which may only reflect what I could see through search extracts.
- Whether cruise returns on an SH once the CEL-setting codes are disabled but the ABS/VDC lamp remains — not found.
