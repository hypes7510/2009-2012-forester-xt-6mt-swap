# All available TCU sensor points

## Current decision

We have enough front-sensor evidence to plan a controlled one-channel signal-generator experiment and review the remaining frames. We do **not** yet have a calibrated electrical specification for a sensor replacement. That distinction lets bench learning begin without claiming the current measurements are conclusive.

The likely next characterization target is turbine, B55-1/2. It can add useful stationary observations while the remaining front-frame review continues. Rear B55-26/15 still needs its own measurements; its powered three-wire circuit must not be copied from front.

This catalogue contains all 92 observation rows in the saved ledger, grouped by source. A row is an observation, not necessarily an independent event: spoken and visual records may overlap. Original readings remain intact. `—` means missing, unreadable or unavailable, never zero. Scope fields are displayed/user-reported statistics, not validated waveform specifications. Engine RPM is not turbine RPM.

There are also **651 original logger samples**, containing front/rear speed in mph, engine/turbine rpm and other TCU data. They are not 651 analog sensor measurements. The 639+537+207 saved timed frames contain further possible readings that have not all been transcribed. The derived frame CSVs are indexes, not new vehicle recordings.

Front pair: B55-27 signal / 16 return. Turbine: B55-1 / 2. Rear: B55-26 / 15. Pair assignment in recordings remains user-reported; frames do not show the full probe-to-connector path. The existing review contains manual verification and the corrected B55-2 blue wire color.

## Front — earlier spoken readings, no established frame timestamp

Original speed units are retained. Similar speed does not make two moments the same sample. Uncertain numbers stay uncertain. These rows are not joined to the 5306 CSV.


| ID | Speed as reported | Engine rpm | Scope displayed Hz | Scope envelope / RMS | Fluke / other | Uncertainty |
| --- | --- | --- | --- | --- | --- | --- |
| F001 | Stationary | About 800-900 | Unavailable; separate 55.8 field unclear | +1.25/-1.25 V; RMS unclear | Resistance spoken "5.80, 0.7", possibly 580.7 ohms | Ambiguous narration; preserve raw. |
| F002 | 9 km/h | 1487 | 105.9 Hz | Max +3.2 V; min spoken +1.4 V; RMS 1.7 V | — | Min sign unclear. |
| F003 | 14 km/h | 1487 | Spoken “1.64, 0.3,” interpreted earlier as 164.3 Hz | Max +4.3 V; min spoken +2.5 V; RMS 2.4 V | Spoken “2.3 to 9,” likely ~2.39 V | Frequency decimal and min sign need review. |
| F004 | 21 km/h | 1626 | 169.9 Hz | +4.3/−2.6 V; RMS 2.5 V | 2.451 V | Reported. |
| F005 | 22 km/h | 1620 | 209.3 Hz | About +3.3/−3.0 V | 2.751 V | Envelope partly unclear. |
| F006 | 25 km/h | RPM spoken “6.49” | 174 Hz, decimal unclear | +4.4/−2.7 V; RMS 2.6 V | 1.729 V | Do not invent RPM. |
| F007 | 26 km/h | 1260 | 203.6 Hz | About +3.3/−3.3 V; likely RMS ~2.9 V | — | Partly unclear. |
| F008 | 32 km/h | 1850 | 280.2 Hz | — | 3.663 V | Reported. |
| F009 | 40 km/h | 2452 | “13.6” Hz as spoken | +7.1/−7.2 V; RMS 5.5 V | ~5.39 V | Frequency inconsistent with nearby readings; keep raw. |
| F010 | 56 km/h | 2936 | Unknown | +7.1/−7.4 V; RMS 5.8 V | Possibly 5.18 or 5.78 V | Meter digits uncertain. |
| F011 | 59 km/h | 2284 | 281.4 Hz | +7.1 V max; “7.5” min polarity unclear; RMS 5.9 V | About 5.83 V | Several digits uncertain. |
| F012 | About 14 mph | — | **168.3 Hz** after user's correction | About +3.3/−3.2 V; RMS 2.2 V | Separate “203.8” reading, field/unit unclear | Distinct from 14 km/h. |
| F013 | About 14 mph | — | **187.5 Hz** after user's correction | +3.8/+3.6 V as spoken; RMS 2.4 V | — | Min sign unclear; speed may have been ~12–14 mph. |


## Front — 5306 spoken points

The historical speed/RPM associations below are explicitly retained as **superseded estimates**. Do not plot those pairs as exact under the current zero-offset ±0.5 s alignment. Spoken scope readings must first be matched to a specific frame; whole-second labels and LCD refresh can differ.


| ID | Spoken video time | Old speed / engine rpm association (superseded) | Scope readout as spoken | Fluke VAC as spoken | Uncertainty |
| --- | --- | --- | --- | --- | --- |
| F014 | 0:06 | ~6–7 mph / ~1617–1661 RPM | 102 Hz; +2.5/−2.3 V; RMS 1.5 V | 1.745 | User verbal. |
| F015 | 0:19 | ~25 mph / ~1218 RPM | Frequency unavailable; +3.6/−5.2 V; RMS 3.6 V | 4.031 | 16–21 s changing quickly. |
| F016 | 0:40 | ~19 mph / ~893 RPM | Frequency unavailable; +3.6/−4.4 V; RMS 3.3 V | 3.074 | User verbal. |
| F017 | 0:41 | ~17 mph / ~797 RPM | 74.63 Hz; +3.6/−4.4 V; RMS 2.9 V | 2.683 | Auto frequency suspect. |
| F018 | 0:42 | ~13 mph / ~712 RPM | 74.63 Hz; +3.6/−4.4 V; RMS 2.9 V | 1.805 | Display may be stale. |
| F019 | 0:43 | ~8 mph / ~811 RPM | 120.2 Hz; +2.7/−2.5 V; RMS 1.4 V | 1.254 | Inconsistent auto frequency. |
| F020 | 0:58 | ~17 mph / ~822 RPM | No frequency; +3.6/−4.6 V; RMS 3.0 V | ~2.9, final digits unclear | Leave digits unresolved. |
| F021 | 0:59 | ~15 mph / ~759 RPM | No frequency; +3.6/−4.6 V; RMS 3.0 V | 2.577 | User verbal. |
| F022 | 1:00 | ~14 mph / ~738 RPM | 195.7 Hz; +3.6/−4.0 V; RMS 2.6 V | Spoken “2.3, 4.1” | 2.341 V was an earlier interpretation. |
| F023 | 1:01 | ~12 mph / ~817 RPM | 195.7 Hz; +3.6/−4.0 V; RMS 2.6 V | Spoken “2.06, 4” | 2.064 V was an earlier interpretation. |
| F024 | 1:02 | ~9 mph / ~691 RPM | 152.8 Hz; +3.2/−3.2 V; RMS 2.0 V | — | User verbal. |
| F025 | 1:03 | ~9 mph / ~916 RPM | 130.9 Hz; +2.8/−2.8 V; RMS 1.8 V | — | User verbal. |
| F026 | 1:22 | ~19 mph / ~881 RPM | Frequency unavailable; +3.6/−4.4 V; RMS 3.4 V | 3.308 | User verbal. |
| F027 | 1:23 | ~18 mph / ~862 RPM | Spoken “2.53.2”; +3.6/−4.8 V; RMS 3.2 V | 3.216 | Decimal uncertain; earlier interpreted 253.2 Hz. |
| F028 | 1:23.x | ~16 mph / ~775 RPM | Spoken “2.53.2”; +3.6/−4.8 V; RMS 3.2 V | 3.049 | Distinct within same second. |
| F029 | 1:25 | ~15 mph / ~781 RPM | Spoken “1.68.5”; +3.6/−4.6 V; RMS 2.9 V | 2.638 | Earlier interpreted 168.5 Hz. |
| F030 | 1:26 | ~14 mph / ~832 RPM | Spoken “2.02.7”; +3.6/−4.1 V; RMS 2.7 V | Spoken “2.61.9” | Both decimal placements uncertain. |
| F031 | 1:27 | ~14 mph / ~1462 RPM | Spoken “2.02.7”; +3.6/−4.1 V; RMS 2.7 V | 2.706 | RPM differs at similar wheel speed. |
| F032 | 1:30 | ~16 mph / ~1398 RPM | Spoken “2.220.8”; +3.6/−4.4 V; RMS 2.9 V | **2.996**, user's correction | Earlier interpreted 220.8 Hz. |
| F033 | 1:45 | ~37 mph / ~2173 RPM | Spoken “2.10.6”; +3.6/−4.4 V; RMS 4.0 V | 6.161 | Frequency suspect. |
| F034 | 1:46 | ~37 mph / ~1890 RPM | Spoken “5.555.6”; +3.6/−4.4 V; RMS 4.0 V | 6.192 | Frequency suspect. |
| F035 | 1:47 | ~37 mph / ~1395 RPM | Spoken “5.56”; +3.6/−4.4 V; RMS 4.0 V | 6.135 | Frequency unclear. |
| F036 | 1:48 | ~36 mph / ~1074 RPM | Spoken “2.01.6”; +3.6/−4.4 V; RMS 4.0 V | 5.969 | Frequency suspect. |
| F037 | 1:49 | ~35 mph / ~1140 RPM | Spoken “5.26.3”; +3.6/−5.2 V; RMS ~4.0 V | 5.799 | Frequency suspect. |


## Front — 5306 exact-frame checks

Speed, engine/turbine RPM and gear below are nearest **logged** samples to the target time. They are associated with the frame under zero offset ±0.5 s, with additional instrument refresh uncertainty. They are not direct shaft-speed measurements. Reported gear is the TCU's logged gear. The scope values have not been transcribed for this exact-frame table.


| ID | Frame / video time | Front mph | Rear mph | Engine rpm | Turbine rpm | Gear | Fluke VAC | Front mph within ±0.5 s |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| no fresh voltage row | [6.003s / 5306_000024](<C:/Users/<user>/OneDrive/Documents/ChatGPT/New project/outputs/5306-video/timed_frames/5306_000024.jpg>) | 7 | 7 | 1661 | 1152 | 1 | not transcribed | 7–9 |
| no fresh voltage row | [19.012s / 5306_000076](<C:/Users/<user>/OneDrive/Documents/ChatGPT/New project/outputs/5306-video/timed_frames/5306_000076.jpg>) | 24 | 24 | 952 | 1312 | 3 | not transcribed | 24–25 |
| F069 | [40.023s / 5306_000160](<C:/Users/<user>/OneDrive/Documents/ChatGPT/New project/outputs/5306-video/timed_frames/5306_000160.jpg>) | 19 | 19 | 892 | 960 | 3 | 3.465 V AC | 17–19 |
| F070 | [41.025s / 5306_000164](<C:/Users/<user>/OneDrive/Documents/ChatGPT/New project/outputs/5306-video/timed_frames/5306_000164.jpg>) | 16 | 16 | 774 | 832 | 3 | 3.074 V AC | 14–17 |
| F071 | [42.025s / 5306_000168](<C:/Users/<user>/OneDrive/Documents/ChatGPT/New project/outputs/5306-video/timed_frames/5306_000168.jpg>) | 12 | 12 | 701 | 672 | 3 | 2.490 V AC | 9–13 |
| F072 | [43.027s / 5306_000172](<C:/Users/<user>/OneDrive/Documents/ChatGPT/New project/outputs/5306-video/timed_frames/5306_000172.jpg>) | 5 | 5 | 686 | 416 | 3 | 1.805 V AC | 4–8 |
| F073 | [58.035s / 5306_000232](<C:/Users/<user>/OneDrive/Documents/ChatGPT/New project/outputs/5306-video/timed_frames/5306_000232.jpg>) | 17 | 17 | 819 | 864 | 3 | 3.111 V AC | 16–17 |
| F074 | [59.035s / 5306_000236](<C:/Users/<user>/OneDrive/Documents/ChatGPT/New project/outputs/5306-video/timed_frames/5306_000236.jpg>) | 15 | 15 | 731 | 768 | 3 | 2.859 V AC | 14–16 |
| F075 | [60.037s / 5306_000240](<C:/Users/<user>/OneDrive/Documents/ChatGPT/New project/outputs/5306-video/timed_frames/5306_000240.jpg>) | 12 | 12 | 795 | 800 | 3 | 2.521 V AC | 12–14 |
| F076 | [61.037s / 5306_000244](<C:/Users/<user>/OneDrive/Documents/ChatGPT/New project/outputs/5306-video/timed_frames/5306_000244.jpg>) | 11 | 11 | 792 | 864 | 3 | 2.161 V AC | 10–12 |
| F077 | [62.037s / 5306_000248](<C:/Users/<user>/OneDrive/Documents/ChatGPT/New project/outputs/5306-video/timed_frames/5306_000248.jpg>) | 9 | 9 | 708 | 768 | 2 | 1.853 V AC | 9–9 |
| no fresh voltage row | [63.038s / 5306_000252](<C:/Users/<user>/OneDrive/Documents/ChatGPT/New project/outputs/5306-video/timed_frames/5306_000252.jpg>) | 9 | 9 | 1564 | 768 | 2 | not transcribed | 9–11 |
| F078 | [82.050s / 5306_000328](<C:/Users/<user>/OneDrive/Documents/ChatGPT/New project/outputs/5306-video/timed_frames/5306_000328.jpg>) | 19 | 18 | 886 | 960 | 3 | 3.436 V AC | 18–19 |
| F079 | [83.050s / 5306_000332](<C:/Users/<user>/OneDrive/Documents/ChatGPT/New project/outputs/5306-video/timed_frames/5306_000332.jpg>) | 17 | 17 | 794 | 896 | 3 | 3.216 V AC | 16–18 |
| F080 | [85.052s / 5306_000340](<C:/Users/<user>/OneDrive/Documents/ChatGPT/New project/outputs/5306-video/timed_frames/5306_000340.jpg>) | 14 | 14 | 797 | 768 | 3 | 2.783 V AC | 14–15 |
| F081 | [86.052s / 5306_000344](<C:/Users/<user>/OneDrive/Documents/ChatGPT/New project/outputs/5306-video/timed_frames/5306_000344.jpg>) | 14 | 14 | 795 | 800 | 3 | 2.618 V AC | 14–14 |
| F082 | [87.052s / 5306_000348](<C:/Users/<user>/OneDrive/Documents/ChatGPT/New project/outputs/5306-video/timed_frames/5306_000348.jpg>) | 14 | 14 | 1756 | 1184 | 3 | 2.698 V AC | 14–15 |
| no fresh voltage row | [90.055s / 5306_000360](<C:/Users/<user>/OneDrive/Documents/ChatGPT/New project/outputs/5306-video/timed_frames/5306_000360.jpg>) | 16 | 16 | 1521 | 1280 | 2 | not transcribed | 16–16 |
| F083 | [105.063s / 5306_000420](<C:/Users/<user>/OneDrive/Documents/ChatGPT/New project/outputs/5306-video/timed_frames/5306_000420.jpg>) | 37 | 37 | 1509 | 1344 | 4 | 6.000 V AC | 37–37 |
| F084 | [106.063s / 5306_000424](<C:/Users/<user>/OneDrive/Documents/ChatGPT/New project/outputs/5306-video/timed_frames/5306_000424.jpg>) | 37 | 37 | 1808 | 1376 | 4 | 6.181 V AC | 37–37 |
| F085 | [107.065s / 5306_000428](<C:/Users/<user>/OneDrive/Documents/ChatGPT/New project/outputs/5306-video/timed_frames/5306_000428.jpg>) | 36 | 36 | 1208 | 1344 | 4 | 6.153 V AC | 36–37 |
| F086 | [108.065s / 5306_000432](<C:/Users/<user>/OneDrive/Documents/ChatGPT/New project/outputs/5306-video/timed_frames/5306_000432.jpg>) | 36 | 36 | 1023 | 1344 | 4 | 6.076 V AC | 35–36 |
| F087 | [109.065s / 5306_000436](<C:/Users/<user>/OneDrive/Documents/ChatGPT/New project/outputs/5306-video/timed_frames/5306_000436.jpg>) | 34 | 34 | 1077 | 1280 | 4 | 5.893 V AC | 34–35 |
| F088 | [135.832s / 5306_000543](<C:/Users/<user>/OneDrive/Documents/ChatGPT/New project/outputs/5306-video/timed_frames/5306_000543.jpg>) | 1 | 1 | 678 | 96 | 1 | 0.308 V AC | 0–2 |
| F089 | [140.835s / 5306_000563](<C:/Users/<user>/OneDrive/Documents/ChatGPT/New project/outputs/5306-video/timed_frames/5306_000563.jpg>) | 0 | 0 | 654 | 32 | 1 | 0.026 V AC | 0–0 |
| F090 | [154.593s / 5306_000618](<C:/Users/<user>/OneDrive/Documents/ChatGPT/New project/outputs/5306-video/timed_frames/5306_000618.jpg>) | 0 | 0 | 675 | 32 | 1 | 0.293 V AC | 0–1 |
| F091 | [155.343s / 5306_000621](<C:/Users/<user>/OneDrive/Documents/ChatGPT/New project/outputs/5306-video/timed_frames/5306_000621.jpg>) | 0 | 0 | 669 | 0 | 1 | 0.000 V AC | 0–0 |
| F092 | [157.095s / 5306_000628](<C:/Users/<user>/OneDrive/Documents/ChatGPT/New project/outputs/5306-video/timed_frames/5306_000628.jpg>) | — | — | — | — | — | 0.000 V AC | — |


The four rows without a fresh voltage transcription (6, 19, 63 and 90 s targets) still have usable CSV associations. The 157 s frame is after the CSV ends; it has no contemporaneous CSV point. `1:23.x` remains an unknown fractional time and is not assigned a guessed frame. Logger gaps remain unfilled.

## Front — 5297 visual points, no CSV

Speed and engine RPM come from Autel displays. These are prior visual transcriptions, except the additional scope review below. Each linked frame is available for checking the missing fields.


| ID | Frame / video seconds | Speed km/h | Engine rpm | Fluke VAC | Scope displayed Hz | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| F051 | [0.000s / 5297_000000](<C:/Users/<user>/OneDrive/Documents/ChatGPT/New project/outputs/5297-video/timed_frames/5297_000000.jpg>) | 26 | 1413 | 2.902 | Unavailable | — |
| F052 | [40.023s / 5297_000160](<C:/Users/<user>/OneDrive/Documents/ChatGPT/New project/outputs/5297-video/timed_frames/5297_000160.jpg>) | 9 | 1143 | 1.463 | 105.9 | — |
| F053 | [45.025s / 5297_000180](<C:/Users/<user>/OneDrive/Documents/ChatGPT/New project/outputs/5297-video/timed_frames/5297_000180.jpg>) | 22 | 1620 | 2.813 | 209.3 | Scope frequency partly affected by glare. |
| F054 | [70.038s / 5297_000280](<C:/Users/<user>/OneDrive/Documents/ChatGPT/New project/outputs/5297-video/timed_frames/5297_000280.jpg>) | 27 | 1538 | 2.985 | Unreadable | — |
| F055 | [80.045s / 5297_000320](<C:/Users/<user>/OneDrive/Documents/ChatGPT/New project/outputs/5297-video/timed_frames/5297_000320.jpg>) | 17 | 1028 | Clipped | Unreadable | — |
| F056 | [90.050s / 5297_000360](<C:/Users/<user>/OneDrive/Documents/ChatGPT/New project/outputs/5297-video/timed_frames/5297_000360.jpg>) | 28 | 1573 | Clipped | Unreadable | — |
| F057 | [100.055s / 5297_000400](<C:/Users/<user>/OneDrive/Documents/ChatGPT/New project/outputs/5297-video/timed_frames/5297_000400.jpg>) | 56 | 2936 | Approx. 5.745 | Unavailable | Meter leading digit affected by glare. |
| F058 | [120.065s / 5297_000480](<C:/Users/<user>/OneDrive/Documents/ChatGPT/New project/outputs/5297-video/timed_frames/5297_000480.jpg>) | Out of view | 943 | 3.253 | Unreadable | — |
| F059 | [125.068s / 5297_000500](<C:/Users/<user>/OneDrive/Documents/ChatGPT/New project/outputs/5297-video/timed_frames/5297_000500.jpg>) | Out of view | Unreadable | 2.431 | Unreadable | — |
| F060 | [131.822s / 5297_000527](<C:/Users/<user>/OneDrive/Documents/ChatGPT/New project/outputs/5297-video/timed_frames/5297_000527.jpg>) | Unreadable | Unreadable | 0.375 | Unreadable | — |
| F061 | [132.072s / 5297_000528](<C:/Users/<user>/OneDrive/Documents/ChatGPT/New project/outputs/5297-video/timed_frames/5297_000528.jpg>) | Unreadable | Unreadable | 0.277 | Unreadable | — |
| F062 | [132.322s / 5297_000529](<C:/Users/<user>/OneDrive/Documents/ChatGPT/New project/outputs/5297-video/timed_frames/5297_000529.jpg>) | Unreadable | Unreadable | 0.188 | Unreadable | — |
| F063 | [132.573s / 5297_000530](<C:/Users/<user>/OneDrive/Documents/ChatGPT/New project/outputs/5297-video/timed_frames/5297_000530.jpg>) | 2 | Unreadable | 0.016 | Unreadable | — |
| F064 | [132.823s / 5297_000531](<C:/Users/<user>/OneDrive/Documents/ChatGPT/New project/outputs/5297-video/timed_frames/5297_000531.jpg>) | 0 | 669 | 0.025 | Unreadable | Complete stop visible on Autel. |
| F065 | [133.073s / 5297_000532](<C:/Users/<user>/OneDrive/Documents/ChatGPT/New project/outputs/5297-video/timed_frames/5297_000532.jpg>) | 0 | 669 | 0.000 | Unreadable | Complete stop visible on Autel. |


### User-reviewed frame readings

These supplement the existing frame observations; they are not additional independent samples. Probe-to-pin mapping, ground clips and selected range remain unconfirmed. The earlier untimed 9 km/h / 1487 RPM report remains separate.

| Recording / frame | Video seconds | Speed km/h | Engine rpm | Fluke VAC | Scope max V | Scope min V | Scope RMS V | Displayed Hz | Frequency ambiguity / inference | Source |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 5297_000160.jpg | 40.023333 | 9 | 1143 | 1.463 | 3.2 | -1.4 | 1.7 | 105.9 | — | User confirmed minimum is negative 1.4 and all other listed readings look correct, 2026-10-03, current chat |
| 5297_000180.jpg | 45.025 | 22 | 1620 | 2.813 | 5.3 | -3.3 | 3.0 | 209.3 | — | User explicitly reported maximum 5.3 V, minimum negative 3.3 V, RMS 3 V and frequency 209.3 Hz for frame 180, 2026-10-03, current chat. Speed, engine RPM and Fluke retain the existing visual transcription. |
| 5297_000280.jpg | 70.038333 | 27 | 1538 | 2.985 | 5.3 | -3.9 | 3.2 | — | — | User reported maximum 5.3 V and negative minimum 3.9 V for frame 280, 2026-10-03, current chat. User subsequently confirmed the intended fields were frequency unknown and RMS 3.2 V. Speed, engine RPM and Fluke retain existing visual transcription. |
| 5297_000320.jpg | 80.045 | 17 | 1028 | — | 4.0 | -2.2 | 2.0 | — | Only a provisional comparison: linear interpolation between the user-confirmed scope readouts 105.9 Hz at 9 km/h and 209.3 Hz at 22 km/h predicts about 169.53 Hz at 17 km/h. Of the user's two candidates, 168.6 is closer. The scope readouts and speed relation are not independently calibrated; the ambiguous observed frequency remains unset. | User read voltage statistics and two frequency candidates for frame 320, 2026-10-03, current chat. Speed and engine RPM retain existing visual transcription. Fluke is outside the frame. |
| 5297_000360.jpg | 90.05 | 28 | 1573 | — | 5.5 | -3.9 | 3.2 | — | — | User confirmed 28 km/h and scope maximum, minimum and RMS after reviewing frames 358-362 around frame 360, 2026-10-03, current chat. Exact neighboring image referred to was not specified. Engine RPM retains visual transcription. |
| 5297_000400.jpg | 100.055 | 56 | 2936 | tentative 5.745 | 7.1 | -7.4 | 5.8 | — | — | User confirmed the proposed frame-400 readings: 56 km/h, 2936 RPM, maximum +7.1 V, minimum -7.4 V, RMS 5.8 V, possibly 5.745 VAC affected by glare, frequency unreadable; 2026-10-03, current chat. |


## Front (provisional) — 5298 stationary visual points, no CSV

Autel displayed 0 km/h at these selected frames. Pair identity is provisional, based on context. Gear calls come from approximate speech transcription; the selector was not visually confirmed. All resistance displays below occurred with the engine running and isolation unconfirmed, so they are not isolated, unpowered coil resistance tests.




## Consolidated frame review, 2026-10-03

The following **62 distinct frame records** consolidate 57 selected frames and five nearby frames inspected in this review. They overlap historical observations above and are not 62 new independent measurements. These are the current frame-specific transcriptions; uncertain candidate digits remain in the notes. Read the evidence/limits column before plotting. This is not an exhaustive transcription of all saved frames.

For 5306 only, speed/RPM/gear are CSV associations under the stated timing assumption. Scope automatic frequency and voltage statistics are displayed numbers, not validated waveform specifications. A frequency displayed with a nearly flat trace at logged zero speed is excluded from calibration. Several +3.6 V readings occur with the trace at the upper screen boundary; clipping or measurement limits are possible, not proven TCU clamping. Inconsistent extrema/RMS may reflect retained measurements or different acquisition windows; the cause is unresolved.

The old 5306 Fluke transcriptions at frames 172, 348 and 618 conflict with the fresh image review. Both candidates remain in notes and the current numeric field is blank. Do not select one silently. The 17 km/h frequency remains ambiguous; interpolation does not resolve the original digits.



### 5297 — speed in km/h

| Frame / seconds | Speed km/h | Engine rpm | Turbine rpm (CSV) | Gear (CSV) | Fluke VAC | Scope max V | Scope min V | Scope RMS V | Displayed Hz | Evidence / limits |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| [5297_000000.jpg / 0.000s](<C:/Users/<user>/OneDrive/Documents/ChatGPT/New project/outputs/5297-video/timed_frames/5297_000000.jpg>) | 26 | 1413 | — | — | 2.902 | 5.6 | -3.7 | 3.1 | — | visually observed; assistant transcription, not user confirmation; CH1 ON, DC, X1; 5 ms/div, CH1 2 V/div visible; frequency dashes. |
| [5297_000020.jpg / 5.003s](<C:/Users/<user>/OneDrive/Documents/ChatGPT/New project/outputs/5297-video/timed_frames/5297_000020.jpg>) | — | — | — | — | — | — | — | — | — | visually observed; assistant transcription, not user confirmation; Fluke candidate 2.916 VAC; glare prevents exact transcription; Autel speed/RPM clipped. |
| [5297_000040.jpg / 10.005s](<C:/Users/<user>/OneDrive/Documents/ChatGPT/New project/outputs/5297-video/timed_frames/5297_000040.jpg>) | 27 | 1509 | — | — | — | — | — | — | — | visually observed; assistant transcription, not user confirmation; Meter clipped/glare; scope obscured. |
| [5297_000160.jpg / 40.023s](<C:/Users/<user>/OneDrive/Documents/ChatGPT/New project/outputs/5297-video/timed_frames/5297_000160.jpg>) | 9 | 1143 | — | — | 1.463 | 3.2 | -1.4 | 1.7 | 105.9 | Mixed: scope user-confirmed; other fields see source confirmation record; User-confirmed scope values applied separately. Confirmation of displayed readings, not independent frequency calibration or a verified differential waveform. Same event as the existing 5297 frame-160 observation; not a new independent measurement. Earlier untimed 9 km/h / 1487 RPM report remains separate. |
| [5297_000180.jpg / 45.025s](<C:/Users/<user>/OneDrive/Documents/ChatGPT/New project/outputs/5297-video/timed_frames/5297_000180.jpg>) | 22 | 1620 | — | — | 2.813 | 5.3 | -3.3 | 3.0 | 209.3 | Mixed: scope user-confirmed; other fields see source confirmation record; User-confirmed scope values applied separately. Scope values are user-confirmed displayed readings, not an independently calibrated differential waveform. Same event as the existing 5297 frame-180 observation; not a new independent measurement. Earlier untimed 22 km/h scope statistics and 2.751 VAC remain separate; this frame has 2.813 VAC. |
| [5297_000200.jpg / 50.028s](<C:/Users/<user>/OneDrive/Documents/ChatGPT/New project/outputs/5297-video/timed_frames/5297_000200.jpg>) | 35 | 1250 | — | — | 2.651 | — | — | — | — | visually observed; assistant transcription, not user confirmation; Autel reads 35 km/h, not a guessed association to an earlier verbal 25 km/h point. |
| [5297_000220.jpg / 55.030s](<C:/Users/<user>/OneDrive/Documents/ChatGPT/New project/outputs/5297-video/timed_frames/5297_000220.jpg>) | 13 | 1448 | — | — | 1.44 | — | — | — | — | visually observed; assistant transcription, not user confirmation; Scope statistics partly hidden by glare; waveform and 5 ms/div, 2 V/div, DC, X1 settings visible. |
| [5297_000240.jpg / 60.033s](<C:/Users/<user>/OneDrive/Documents/ChatGPT/New project/outputs/5297-video/timed_frames/5297_000240.jpg>) | 21 | — | — | — | — | — | — | — | — | visually observed; assistant transcription, not user confirmation; Engine RPM candidate 1626; meter partly clipped; scope statistics obscured. |
| [5297_000260.jpg / 65.037s](<C:/Users/<user>/OneDrive/Documents/ChatGPT/New project/outputs/5297-video/timed_frames/5297_000260.jpg>) | 25 | 1469 | — | — | 2.91 | — | — | — | — | visually observed; assistant transcription, not user confirmation; Scope statistics hidden by finger/reflections; DC and X1 visible. |
| [5297_000280.jpg / 70.038s](<C:/Users/<user>/OneDrive/Documents/ChatGPT/New project/outputs/5297-video/timed_frames/5297_000280.jpg>) | 27 | 1538 | — | — | 2.985 | 5.3 | -3.9 | 3.2 | — | Mixed: scope user-confirmed; other fields see source confirmation record; User-confirmed scope values applied separately. Maximum, minimum and RMS are user-confirmed displayed readings; frequency is explicitly unknown. Raw ambiguous callout is preserved with its subsequent correction. Same event as existing 5297 frame-280 observation. Differential measurement and probe references remain unverified. |
| [5297_000300.jpg / 75.042s](<C:/Users/<user>/OneDrive/Documents/ChatGPT/New project/outputs/5297-video/timed_frames/5297_000300.jpg>) | 16 | 750 | — | — | — | — | — | — | — | visually observed; assistant transcription, not user confirmation; Meter out of view; scope statistics obscured. |
| [5297_000320.jpg / 80.045s](<C:/Users/<user>/OneDrive/Documents/ChatGPT/New project/outputs/5297-video/timed_frames/5297_000320.jpg>) | 17 | 1028 | — | — | — | 4.0 | -2.2 | 2.0 | — | Mixed: scope user-confirmed; other fields see source confirmation record; User-confirmed voltage values and two frequency candidates applied separately. Voltage statistics are user-reported. Actual displayed frequency remains ambiguous; preferred 168.6 Hz is an inference, not confirmation or a calibration point. Same event as existing 5297 frame-320 observation. Differential waveform and probe references remain unverified. Candidates 148.6 / 168.6 Hz; 168.6 preferred only by interpolation, not accepted observed frequency. |
| [5297_000340.jpg / 85.047s](<C:/Users/<user>/OneDrive/Documents/ChatGPT/New project/outputs/5297-video/timed_frames/5297_000340.jpg>) | 24 | 1792 | — | — | 3.109 | — | — | — | — | visually observed; assistant transcription, not user confirmation; Finger covers scope statistics; frequency not transcribed. |
| [5297_000360.jpg / 90.050s](<C:/Users/<user>/OneDrive/Documents/ChatGPT/New project/outputs/5297-video/timed_frames/5297_000360.jpg>) | 28 | 1573 | — | — | — | 5.5 | -3.9 | 3.2 | — | Mixed: scope user-confirmed; other fields see source confirmation record; User-confirmed readings for frames 358-362 applied separately. Confirmation applies to the frame-360 neighborhood, whose displayed values agree; it is not a new independent observation for each neighboring frame. Frequency remains unavailable (dashes visually), not zero. Differential waveform and probe references remain unverified. |
| [5297_000380.jpg / 95.052s](<C:/Users/<user>/OneDrive/Documents/ChatGPT/New project/outputs/5297-video/timed_frames/5297_000380.jpg>) | 32 | 1855 | — | — | — | 6.4 | -4.6 | 3.8 | 280.2 | visually observed; assistant transcription, not user confirmation; Fluke display partly clipped; no exact meter reading. Visual scope values, not user-confirmed. |
| [5297_000400.jpg / 100.055s](<C:/Users/<user>/OneDrive/Documents/ChatGPT/New project/outputs/5297-video/timed_frames/5297_000400.jpg>) | 56 | 2936 | — | — | — | 7.1 | -7.4 | 5.8 | — | Mixed: scope user-confirmed; other fields see source confirmation record; User-confirmed scope fields applied separately; Fluke remains tentative. User confirmation retains the uncertainty stated for Fluke; it does not establish an exact 5.745 VAC measurement. Frequency remains unknown. Same event as the existing frame-400 observation, not an independent new measurement. Earlier untimed 56 km/h report remains separate. Differential waveform and probe references remain unverified. Fluke candidate 5.745 VAC; tentative leading digit affected by glare. |
| [5297_000420.jpg / 105.058s](<C:/Users/<user>/OneDrive/Documents/ChatGPT/New project/outputs/5297-video/timed_frames/5297_000420.jpg>) | 61 | 2110 | — | — | — | 7.1 | -7.6 | 6.0 | — | visually observed; assistant transcription, not user confirmation; Frequency dashes. Fluke out of image. |
| [5297_000440.jpg / 110.060s](<C:/Users/<user>/OneDrive/Documents/ChatGPT/New project/outputs/5297-video/timed_frames/5297_000440.jpg>) | — | — | — | — | — | — | — | — | — | visually observed; assistant transcription, not user confirmation; Motion blur; speed candidate 67 km/h and RPM candidate 4092 not accepted as exact; scope text not reliable. |
| [5297_000460.jpg / 115.063s](<C:/Users/<user>/OneDrive/Documents/ChatGPT/New project/outputs/5297-video/timed_frames/5297_000460.jpg>) | 63 | 1330 | — | — | — | 7.1 | -7.7 | 5.9 | — | visually observed; assistant transcription, not user confirmation; Fluke clipped: visible suffix 5.50, possible 5.550 VAC, remains unknown. Frequency dashes. Speed is 63 km/h. |
| [5297_000476.jpg / 119.065s](<C:/Users/<user>/OneDrive/Documents/ChatGPT/New project/outputs/5297-video/timed_frames/5297_000476.jpg>) | 35 | 943 | — | — | 3.525 | — | — | — | — | visually observed; assistant transcription, not user confirmation; Scope glare; separate observation from frame 480, not a speed fill for frame 480. |
| [5297_000477.jpg / 119.315s](<C:/Users/<user>/OneDrive/Documents/ChatGPT/New project/outputs/5297-video/timed_frames/5297_000477.jpg>) | — | 943 | — | — | 3.506 | — | — | — | — | visually observed; assistant transcription, not user confirmation; Neighbor before frame 480; speed clipped, scope glare. |
| [5297_000478.jpg / 119.565s](<C:/Users/<user>/OneDrive/Documents/ChatGPT/New project/outputs/5297-video/timed_frames/5297_000478.jpg>) | — | 943 | — | — | 3.419 | — | — | — | — | visually observed; assistant transcription, not user confirmation; Neighbor before frame 480; speed clipped, scope glare. |
| [5297_000479.jpg / 119.815s](<C:/Users/<user>/OneDrive/Documents/ChatGPT/New project/outputs/5297-video/timed_frames/5297_000479.jpg>) | — | 943 | — | — | 3.301 | — | — | — | — | visually observed; assistant transcription, not user confirmation; Neighbor before frame 480; speed clipped, scope glare. |
| [5297_000480.jpg / 120.065s](<C:/Users/<user>/OneDrive/Documents/ChatGPT/New project/outputs/5297-video/timed_frames/5297_000480.jpg>) | — | 943 | — | — | 3.253 | — | — | — | — | visually observed; assistant transcription, not user confirmation; User skipped scope review; retained readable meter and RPM. |
| [5297_000500.jpg / 125.068s](<C:/Users/<user>/OneDrive/Documents/ChatGPT/New project/outputs/5297-video/timed_frames/5297_000500.jpg>) | — | — | — | — | 2.431 | — | — | — | — | visually observed; assistant transcription, not user confirmation; Speed/RPM clipped; scope glare. |
| [5297_000501.jpg / 125.318s](<C:/Users/<user>/OneDrive/Documents/ChatGPT/New project/outputs/5297-video/timed_frames/5297_000501.jpg>) | — | — | — | — | 2.314 | — | — | — | — | visually observed; assistant transcription, not user confirmation; Neighbor after frame 500; speed/RPM unavailable, scope glare. |
| [5297_000502.jpg / 125.568s](<C:/Users/<user>/OneDrive/Documents/ChatGPT/New project/outputs/5297-video/timed_frames/5297_000502.jpg>) | — | — | — | — | 2.26 | — | — | — | — | visually observed; assistant transcription, not user confirmation; Neighbor after frame 500; speed/RPM unavailable, scope glare. |
| [5297_000520.jpg / 130.072s](<C:/Users/<user>/OneDrive/Documents/ChatGPT/New project/outputs/5297-video/timed_frames/5297_000520.jpg>) | — | — | — | — | — | — | — | — | — | visually observed; assistant transcription, not user confirmation; Fluke candidate 0.811 VAC partially hidden by reflection; scope and Autel unavailable. |
| [5297_000527.jpg / 131.822s](<C:/Users/<user>/OneDrive/Documents/ChatGPT/New project/outputs/5297-video/timed_frames/5297_000527.jpg>) | — | — | — | — | 0.375 | — | — | — | — | visually observed; assistant transcription, not user confirmation; Autel values and scope statistics unreadable. |
| [5297_000528.jpg / 132.072s](<C:/Users/<user>/OneDrive/Documents/ChatGPT/New project/outputs/5297-video/timed_frames/5297_000528.jpg>) | — | — | — | — | 0.277 | — | — | — | — | visually observed; assistant transcription, not user confirmation; Autel values and scope statistics unreadable. |
| [5297_000529.jpg / 132.322s](<C:/Users/<user>/OneDrive/Documents/ChatGPT/New project/outputs/5297-video/timed_frames/5297_000529.jpg>) | — | — | — | — | 0.188 | — | — | — | — | visually observed; assistant transcription, not user confirmation; Autel values and scope statistics unreadable. |
| [5297_000530.jpg / 132.573s](<C:/Users/<user>/OneDrive/Documents/ChatGPT/New project/outputs/5297-video/timed_frames/5297_000530.jpg>) | 2 | — | — | — | 0.016 | — | — | — | — | visually observed; assistant transcription, not user confirmation; Engine digits blurry; scope unreadable; no frequency inferred. |
| [5297_000531.jpg / 132.823s](<C:/Users/<user>/OneDrive/Documents/ChatGPT/New project/outputs/5297-video/timed_frames/5297_000531.jpg>) | 0 | 669 | — | — | 0.025 | — | — | — | — | visually observed; assistant transcription, not user confirmation; Stop displayed on Autel; scope obscured. |
| [5297_000532.jpg / 133.073s](<C:/Users/<user>/OneDrive/Documents/ChatGPT/New project/outputs/5297-video/timed_frames/5297_000532.jpg>) | 0 | 669 | — | — | 0.0 | — | — | — | — | visually observed; assistant transcription, not user confirmation; Stop displayed on Autel; meter zero; scope obscured. |

### 5306 — speed in mph

| Frame / seconds | Speed mph | Engine rpm | Turbine rpm (CSV) | Gear (CSV) | Fluke VAC | Scope max V | Scope min V | Scope RMS V | Displayed Hz | Evidence / limits |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| [5306_000024.jpg / 6.003s](<C:/Users/<user>/OneDrive/Documents/ChatGPT/New project/outputs/5306-video/timed_frames/5306_000024.jpg>) | 7.0 | 1661.0 | 1152.0 | 1.0 | — | 0.35 | -0.3 | 0.3161 | — | Mixed: scope visually observed; speed/RPM/gear CSV-associated; Fluke prior exact-frame transcription unless noted; Scope reads 350.0/-300.0 mV and RMS 316.1 mV while yellow trace spans several divisions: statistics/waveform consistency unresolved. Fluke candidate 1.346 VAC; refresh/blur, left unknown. Scope shows CH1 1 V/div and 5 ms/div where legible; numeric statistics are display fields, not validated sensor envelope. |
| [5306_000076.jpg / 19.012s](<C:/Users/<user>/OneDrive/Documents/ChatGPT/New project/outputs/5306-video/timed_frames/5306_000076.jpg>) | 24.0 | 952.0 | 1312.0 | 3.0 | — | — | — | — | — | Mixed: scope visually observed; speed/RPM/gear CSV-associated; Fluke prior exact-frame transcription unless noted; Motion blur; Fluke candidate 4.371 VAC, scope fields unresolved. Scope shows CH1 1 V/div and 5 ms/div where legible; numeric statistics are display fields, not validated sensor envelope. |
| [5306_000160.jpg / 40.023s](<C:/Users/<user>/OneDrive/Documents/ChatGPT/New project/outputs/5306-video/timed_frames/5306_000160.jpg>) | 19.0 | 892.0 | 960.0 | 3.0 | 3.465 | 3.6 | -4.4 | 3.3 | — | Mixed: scope visually observed; speed/RPM/gear CSV-associated; Fluke prior exact-frame transcription unless noted; Frequency dashes; yellow trace reaches upper screen boundary. Scope shows CH1 1 V/div and 5 ms/div where legible; numeric statistics are display fields, not validated sensor envelope. |
| [5306_000164.jpg / 41.025s](<C:/Users/<user>/OneDrive/Documents/ChatGPT/New project/outputs/5306-video/timed_frames/5306_000164.jpg>) | 16.0 | 774.0 | 832.0 | 3.0 | 3.074 | 3.6 | -4.4 | 3.3 | — | Mixed: scope visually observed; speed/RPM/gear CSV-associated; Fluke prior exact-frame transcription unless noted; Frequency dashes; yellow trace reaches upper screen boundary. Scope shows CH1 1 V/div and 5 ms/div where legible; numeric statistics are display fields, not validated sensor envelope. |
| [5306_000168.jpg / 42.025s](<C:/Users/<user>/OneDrive/Documents/ChatGPT/New project/outputs/5306-video/timed_frames/5306_000168.jpg>) | 12.0 | 701.0 | 672.0 | 3.0 | 2.49 | 3.6 | -4.4 | 2.9 | 74.63 | Mixed: scope visually observed; speed/RPM/gear CSV-associated; Fluke prior exact-frame transcription unless noted; Displayed automatic Hz is suspect; upper trace reaches screen boundary. Scope shows CH1 1 V/div and 5 ms/div where legible; numeric statistics are display fields, not validated sensor envelope. |
| [5306_000172.jpg / 43.027s](<C:/Users/<user>/OneDrive/Documents/ChatGPT/New project/outputs/5306-video/timed_frames/5306_000172.jpg>) | 5.0 | 686.0 | 416.0 | 3.0 | — | 2.7 | -2.5 | 1.4 | 120.2 | Mixed: scope visually observed; speed/RPM/gear CSV-associated; Fluke prior exact-frame transcription unless noted; Fluke re-read candidate 1.485 VAC disagrees with saved 1.805 VAC; retain both and leave numeric Fluke unknown pending review. Scope shows CH1 1 V/div and 5 ms/div where legible; numeric statistics are display fields, not validated sensor envelope. |
| [5306_000232.jpg / 58.035s](<C:/Users/<user>/OneDrive/Documents/ChatGPT/New project/outputs/5306-video/timed_frames/5306_000232.jpg>) | 17.0 | 819.0 | 864.0 | 3.0 | 3.111 | 3.6 | -4.4 | 3.2 | — | Mixed: scope visually observed; speed/RPM/gear CSV-associated; Fluke prior exact-frame transcription unless noted; Frequency dashes; upper trace reaches screen boundary. Scope shows CH1 1 V/div and 5 ms/div where legible; numeric statistics are display fields, not validated sensor envelope. |
| [5306_000236.jpg / 59.035s](<C:/Users/<user>/OneDrive/Documents/ChatGPT/New project/outputs/5306-video/timed_frames/5306_000236.jpg>) | 15.0 | 731.0 | 768.0 | 3.0 | 2.859 | 3.6 | -4.6 | 3.0 | — | Mixed: scope visually observed; speed/RPM/gear CSV-associated; Fluke prior exact-frame transcription unless noted; Scope digits visually transcribed with motion blur; frequency unresolved. Scope shows CH1 1 V/div and 5 ms/div where legible; numeric statistics are display fields, not validated sensor envelope. |
| [5306_000240.jpg / 60.037s](<C:/Users/<user>/OneDrive/Documents/ChatGPT/New project/outputs/5306-video/timed_frames/5306_000240.jpg>) | 12.0 | 795.0 | 800.0 | 3.0 | 2.521 | — | — | — | — | Mixed: scope visually observed; speed/RPM/gear CSV-associated; Fluke prior exact-frame transcription unless noted; Scope statistics motion-blurred; do not borrow values from frame 236 or 244. Scope shows CH1 1 V/div and 5 ms/div where legible; numeric statistics are display fields, not validated sensor envelope. |
| [5306_000244.jpg / 61.037s](<C:/Users/<user>/OneDrive/Documents/ChatGPT/New project/outputs/5306-video/timed_frames/5306_000244.jpg>) | 11.0 | 792.0 | 864.0 | 3.0 | 2.161 | 3.6 | -4.0 | 2.6 | 195.7 | Mixed: scope visually observed; speed/RPM/gear CSV-associated; Fluke prior exact-frame transcription unless noted; Displayed automatic Hz only; no cycle-spacing calibration. Scope shows CH1 1 V/div and 5 ms/div where legible; numeric statistics are display fields, not validated sensor envelope. |
| [5306_000248.jpg / 62.037s](<C:/Users/<user>/OneDrive/Documents/ChatGPT/New project/outputs/5306-video/timed_frames/5306_000248.jpg>) | 9.0 | 708.0 | 768.0 | 2.0 | 1.853 | 3.2 | -3.2 | 2.0 | 152.8 | Mixed: scope visually observed; speed/RPM/gear CSV-associated; Fluke prior exact-frame transcription unless noted; Displayed automatic Hz only; no cycle-spacing calibration. Scope shows CH1 1 V/div and 5 ms/div where legible; numeric statistics are display fields, not validated sensor envelope. |
| [5306_000252.jpg / 63.038s](<C:/Users/<user>/OneDrive/Documents/ChatGPT/New project/outputs/5306-video/timed_frames/5306_000252.jpg>) | 9.0 | 1564.0 | 768.0 | 2.0 | 1.362 | 2.8 | -2.8 | 1.8 | 130.9 | Mixed: scope visually observed; speed/RPM/gear CSV-associated; Fluke prior exact-frame transcription unless noted; Motion blur; scope numbers tentative visual transcription; Fluke reads 1.362 VAC. Scope shows CH1 1 V/div and 5 ms/div where legible; numeric statistics are display fields, not validated sensor envelope. |
| [5306_000328.jpg / 82.050s](<C:/Users/<user>/OneDrive/Documents/ChatGPT/New project/outputs/5306-video/timed_frames/5306_000328.jpg>) | 19.0 | 886.0 | 960.0 | 3.0 | 3.436 | 3.6 | -4.4 | 3.4 | — | Mixed: scope visually observed; speed/RPM/gear CSV-associated; Fluke prior exact-frame transcription unless noted; Frequency dashes; upper trace reaches screen boundary. Scope shows CH1 1 V/div and 5 ms/div where legible; numeric statistics are display fields, not validated sensor envelope. |
| [5306_000332.jpg / 83.050s](<C:/Users/<user>/OneDrive/Documents/ChatGPT/New project/outputs/5306-video/timed_frames/5306_000332.jpg>) | 17.0 | 794.0 | 896.0 | 3.0 | 3.216 | 3.6 | -4.8 | 3.2 | 253.2 | Mixed: scope visually observed; speed/RPM/gear CSV-associated; Fluke prior exact-frame transcription unless noted; Displayed automatic Hz visually transcribed; upper trace reaches screen boundary. Scope shows CH1 1 V/div and 5 ms/div where legible; numeric statistics are display fields, not validated sensor envelope. |
| [5306_000340.jpg / 85.052s](<C:/Users/<user>/OneDrive/Documents/ChatGPT/New project/outputs/5306-video/timed_frames/5306_000340.jpg>) | 14.0 | 797.0 | 768.0 | 3.0 | 2.783 | 3.6 | -4.6 | 2.9 | — | Mixed: scope visually observed; speed/RPM/gear CSV-associated; Fluke prior exact-frame transcription unless noted; Hz candidate 168.5 partly covered by reflection; leave exact frequency unknown. Scope shows CH1 1 V/div and 5 ms/div where legible; numeric statistics are display fields, not validated sensor envelope. |
| [5306_000344.jpg / 86.052s](<C:/Users/<user>/OneDrive/Documents/ChatGPT/New project/outputs/5306-video/timed_frames/5306_000344.jpg>) | 14.0 | 795.0 | 800.0 | 3.0 | 2.618 | 3.6 | -4.6 | 2.9 | 168.5 | Mixed: scope visually observed; speed/RPM/gear CSV-associated; Fluke prior exact-frame transcription unless noted; Displayed automatic Hz tentative because motion blur; not calibrated. Scope shows CH1 1 V/div and 5 ms/div where legible; numeric statistics are display fields, not validated sensor envelope. |
| [5306_000348.jpg / 87.052s](<C:/Users/<user>/OneDrive/Documents/ChatGPT/New project/outputs/5306-video/timed_frames/5306_000348.jpg>) | 14.0 | 1756.0 | 1184.0 | 3.0 | — | 3.6 | -4.1 | 2.7 | 202.7 | Mixed: scope visually observed; speed/RPM/gear CSV-associated; Fluke prior exact-frame transcription unless noted; Fluke re-read 2.609 VAC disagrees with saved 2.698 VAC; preserve both, numeric unknown pending review. Scope shows CH1 1 V/div and 5 ms/div where legible; numeric statistics are display fields, not validated sensor envelope. |
| [5306_000360.jpg / 90.055s](<C:/Users/<user>/OneDrive/Documents/ChatGPT/New project/outputs/5306-video/timed_frames/5306_000360.jpg>) | 16.0 | 1521.0 | 1280.0 | 2.0 | — | 3.6 | -4.4 | 2.9 | 220.8 | Mixed: scope visually observed; speed/RPM/gear CSV-associated; Fluke prior exact-frame transcription unless noted; Fluke candidate 2.834 or 2.934 VAC; blur prevents exact transcription. Scope shows CH1 1 V/div and 5 ms/div where legible; numeric statistics are display fields, not validated sensor envelope. |
| [5306_000420.jpg / 105.063s](<C:/Users/<user>/OneDrive/Documents/ChatGPT/New project/outputs/5306-video/timed_frames/5306_000420.jpg>) | 37.0 | 1509.0 | 1344.0 | 4.0 | 6.0 | — | — | — | — | Mixed: scope visually observed; speed/RPM/gear CSV-associated; Fluke prior exact-frame transcription unless noted; High-speed scope statistics motion-blurred; waveform reaches screen boundary. Scope shows CH1 1 V/div and 5 ms/div where legible; numeric statistics are display fields, not validated sensor envelope. |
| [5306_000424.jpg / 106.063s](<C:/Users/<user>/OneDrive/Documents/ChatGPT/New project/outputs/5306-video/timed_frames/5306_000424.jpg>) | 37.0 | 1808.0 | 1376.0 | 4.0 | 6.181 | 3.6 | -4.4 | 4.0 | — | Mixed: scope visually observed; speed/RPM/gear CSV-associated; Fluke prior exact-frame transcription unless noted; Frequency candidate 210.6 Hz partly hidden by glare; upper trace reaches screen boundary. Scope shows CH1 1 V/div and 5 ms/div where legible; numeric statistics are display fields, not validated sensor envelope. |
| [5306_000428.jpg / 107.065s](<C:/Users/<user>/OneDrive/Documents/ChatGPT/New project/outputs/5306-video/timed_frames/5306_000428.jpg>) | 36.0 | 1208.0 | 1344.0 | 4.0 | 6.153 | 3.6 | -4.4 | 4.0 | 555.6 | Mixed: scope visually observed; speed/RPM/gear CSV-associated; Fluke prior exact-frame transcription unless noted; Displayed automatic Hz only; waveform reaches upper boundary. Scope shows CH1 1 V/div and 5 ms/div where legible; numeric statistics are display fields, not validated sensor envelope. |
| [5306_000432.jpg / 108.065s](<C:/Users/<user>/OneDrive/Documents/ChatGPT/New project/outputs/5306-video/timed_frames/5306_000432.jpg>) | 36.0 | 1023.0 | 1344.0 | 4.0 | 6.076 | 3.6 | -4.4 | 4.0 | 201.6 | Mixed: scope visually observed; speed/RPM/gear CSV-associated; Fluke prior exact-frame transcription unless noted; Displayed automatic Hz only; waveform reaches upper boundary. Scope shows CH1 1 V/div and 5 ms/div where legible; numeric statistics are display fields, not validated sensor envelope. |
| [5306_000436.jpg / 109.065s](<C:/Users/<user>/OneDrive/Documents/ChatGPT/New project/outputs/5306-video/timed_frames/5306_000436.jpg>) | 34.0 | 1077.0 | 1280.0 | 4.0 | 5.893 | 3.6 | -4.4 | 4.0 | 201.6 | Mixed: scope visually observed; speed/RPM/gear CSV-associated; Fluke prior exact-frame transcription unless noted; Actual frame still shows 201.6 Hz; do not copy spoken 526.3 Hz from another moment. Scope shows CH1 1 V/div and 5 ms/div where legible; numeric statistics are display fields, not validated sensor envelope. |
| [5306_000543.jpg / 135.832s](<C:/Users/<user>/OneDrive/Documents/ChatGPT/New project/outputs/5306-video/timed_frames/5306_000543.jpg>) | 1.0 | 678.0 | 96.0 | 1.0 | 0.308 | 0.85 | -0.85 | — | — | Mixed: scope visually observed; speed/RPM/gear CSV-associated; Fluke prior exact-frame transcription unless noted; Scope RMS/frequency under glare; trace lacks a complete visible repeating cycle. Scope shows CH1 1 V/div and 5 ms/div where legible; numeric statistics are display fields, not validated sensor envelope. |
| [5306_000563.jpg / 140.835s](<C:/Users/<user>/OneDrive/Documents/ChatGPT/New project/outputs/5306-video/timed_frames/5306_000563.jpg>) | 0.0 | 654.0 | 32.0 | 1.0 | 0.026 | 0.05 | -0.05 | 0.0643 | — | Mixed: scope visually observed; speed/RPM/gear CSV-associated; Fluke prior exact-frame transcription unless noted; Nearly flat trace plus isolated spike; displayed RMS exceeds stated extrema magnitude, so statistics consistency unresolved. Scope shows CH1 1 V/div and 5 ms/div where legible; numeric statistics are display fields, not validated sensor envelope. |
| [5306_000618.jpg / 154.593s](<C:/Users/<user>/OneDrive/Documents/ChatGPT/New project/outputs/5306-video/timed_frames/5306_000618.jpg>) | 0.0 | 675.0 | 32.0 | 1.0 | — | 1.1 | -1.0 | 0.5438 | 7.62 | Mixed: scope visually observed; speed/RPM/gear CSV-associated; Fluke prior exact-frame transcription unless noted; Nearly flat trace; logger speed 0 mph (within half-second range 0-1). Fluke re-read candidate .223 VAC disagrees with saved .293; keep both pending review. Scope shows CH1 1 V/div and 5 ms/div where legible; numeric statistics are display fields, not validated sensor envelope. |
| [5306_000621.jpg / 155.343s](<C:/Users/<user>/OneDrive/Documents/ChatGPT/New project/outputs/5306-video/timed_frames/5306_000621.jpg>) | 0.0 | 669.0 | 0.0 | 1.0 | 0.0 | 1.1 | -1.0 | 0.5438 | — | Mixed: scope visually observed; speed/RPM/gear CSV-associated; Fluke prior exact-frame transcription unless noted; Flat-looking trace and Fluke .000 at logged zero speed. Auto-Hz candidate about 147.69; no accepted physical frequency. Voltage statistics may be retained/stale. Scope shows CH1 1 V/div and 5 ms/div where legible; numeric statistics are display fields, not validated sensor envelope. |
| [5306_000628.jpg / 157.095s](<C:/Users/<user>/OneDrive/Documents/ChatGPT/New project/outputs/5306-video/timed_frames/5306_000628.jpg>) | — | — | — | — | 0.0 | — | — | — | — | Mixed: scope visually observed; speed/RPM/gear CSV-associated; Fluke prior exact-frame transcription unless noted; After logger end. Scope dark/unreadable; after logger ends; Fluke .000. Scope shows CH1 1 V/div and 5 ms/div where legible; numeric statistics are display fields, not validated sensor envelope. |


- [Download consolidated 62-frame table with provenance, units and uncertainty](<C:/Users/<user>/OneDrive/Documents/ChatGPT/New project/outputs/tcu-review-20261003/front_frame_plot_points.csv>)



## Front (provisional) — stationary readings continued


| ID | Frame / video seconds | Speed km/h | Engine rpm | Fluke display | Mode |
| --- | --- | --- | --- | --- | --- |
| F038 | [0.000s / 5298_000000](<C:/Users/<user>/OneDrive/Documents/ChatGPT/New project/outputs/5298-video/timed_frames/5298_000000.jpg>) | 0 | 717 | 0.000 | V AC |
| F039 | [5.003s / 5298_000020](<C:/Users/<user>/OneDrive/Documents/ChatGPT/New project/outputs/5298-video/timed_frames/5298_000020.jpg>) | 0 | 726 | 0.000 | V AC |
| F040 | [10.005s / 5298_000040](<C:/Users/<user>/OneDrive/Documents/ChatGPT/New project/outputs/5298-video/timed_frames/5298_000040.jpg>) | 0 | 741 | 573.5 | ohms |
| F041 | [15.008s / 5298_000060](<C:/Users/<user>/OneDrive/Documents/ChatGPT/New project/outputs/5298-video/timed_frames/5298_000060.jpg>) | 0 | 742 | 573.7 | ohms |
| F042 | [20.010s / 5298_000080](<C:/Users/<user>/OneDrive/Documents/ChatGPT/New project/outputs/5298-video/timed_frames/5298_000080.jpg>) | 0 | 735 | 0.000 | V AC |
| F043 | [25.013s / 5298_000100](<C:/Users/<user>/OneDrive/Documents/ChatGPT/New project/outputs/5298-video/timed_frames/5298_000100.jpg>) | 0 | 914 | 0.000 | V AC |
| F044 | [30.017s / 5298_000120](<C:/Users/<user>/OneDrive/Documents/ChatGPT/New project/outputs/5298-video/timed_frames/5298_000120.jpg>) | 0 | 877 | 0.000 | V AC |
| F045 | [35.018s / 5298_000140](<C:/Users/<user>/OneDrive/Documents/ChatGPT/New project/outputs/5298-video/timed_frames/5298_000140.jpg>) | 0 | 731 | 574.7 | ohms |
| F046 | [40.022s / 5298_000160](<C:/Users/<user>/OneDrive/Documents/ChatGPT/New project/outputs/5298-video/timed_frames/5298_000160.jpg>) | 0 | 947 | 574.8 | ohms |
| F047 | [45.025s / 5298_000180](<C:/Users/<user>/OneDrive/Documents/ChatGPT/New project/outputs/5298-video/timed_frames/5298_000180.jpg>) | 0 | 902 | 576.4 | ohms |
| F048 | [47.525s / 5298_000190](<C:/Users/<user>/OneDrive/Documents/ChatGPT/New project/outputs/5298-video/timed_frames/5298_000190.jpg>) | 0 | 713 | 575.2 | ohms |
| F049 | [50.027s / 5298_000200](<C:/Users/<user>/OneDrive/Documents/ChatGPT/New project/outputs/5298-video/timed_frames/5298_000200.jpg>) | 0 | 722 | OL | ohms |
| F050 | [51.528s / 5298_000206](<C:/Users/<user>/OneDrive/Documents/ChatGPT/New project/outputs/5298-video/timed_frames/5298_000206.jpg>) | 0 | 722 | 573.9 | ohms |


Early scope baseline was previously read as roughly 0.8–0.9 V DC with 5 ms/div and CH1 2 V/div. That approximate baseline is not a speed-frequency point. A transient OL at 50.027 s is followed by 573.9 Ω at 51.528 s; the clip does not end with an established open-circuit fault.

## Turbine — all reported measurement sets


| ID | Measurement | Setup / condition | RPM / timestamp | Uncertainty |
| --- | --- | --- | --- | --- |
| T066 | 596 ohms | key off, across B55 1/2 | ; timestamp not supplied | user-reported; connector isolation not stated here |
| T067 | 777.2 Hz; max 9 V; min -0.73 V; RMS 5.6 V | scope CH1 to chassis | ~1200 only for scope observation; timestamp not supplied | corrected frequency in archive item 41; ~1200 engine RPM is approximate |
| T068 | 2.4–2.7 V AC | Fluke across B55 1/2, engine running Neutral | ; timestamp not supplied | separate observation |


No saved turbine frame or waveform has been assigned to those sets here. The 777.2 Hz correction comes from original user archive item 41. The associated ~1200 rpm is approximate engine RPM, not verified turbine RPM. The 596 Ω result was key-off; sensor isolation still needs confirmation.

Latest direct user setup clarification: turbine pin 1 (red) showed the waveform; pin 2 (user-observed green) was mostly flat with some spikes, measured relative to chassis. Historical channel A/B labels are not established by this clarification. The recovered diagram gives B55-2 blue at the TCM end; retain the observed green separately pending connector/loom identification. See `sensor_probe_setups.md` and `turbine_probe_setup.json`; do not import the front channel arrangement.

## Rear — no verified electrical plot points

No measured rear waveform, voltage/frequency curve or isolated sensor-resistance result is available. The logger contains rear-speed values, but those do not supply its electrical output specification or prove which pair was probed. The manual shows a separate ignition supply at rear sensor AT4-3. Do not apply front/turbine's coil-resistance range or output stage to rear.

## Separate front-sensor resistance data

The user clarified that “resistor combinations” meant the recorded resistance readings. Keep the 5298 stationary readings in the front-sensor section, with the pair assignment still provisional. The Park/Neutral/Drive/Reverse callouts need checking against individual frames/audio; do not distribute the readings among gears by guessing. The reviewed resistance frames show nonzero engine RPM, so they cannot be relabeled as key-off measurements. No additional clean front key-off/key-on pair has been established here. The 596 Ω key-off report belongs to turbine, not front.

For emulator design, the useful additional resistance check is one unpowered, isolated front-sensor measurement with the connector state recorded. Even a clean DC resistance does not establish the coil's inductance, the TCU input loading or the live waveform. The existing energized readings remain useful historical observations but cannot select an output resistance by themselves.

## What is needed before front replacement is calibrated

1. Verify frequency from cycle spacing on readable waveforms with a confirmed timebase, at low/medium/high steady speeds. Do not calibrate from automatic frequency readouts alone. Saved frames can help if cycles and settings are readable.
2. Establish the voltage **between 27 and 16**, including DC bias, waveform shape, polarity, amplitude and loading with the TCU connected. Separate wire-to-chassis statistics and across-pair VAC cannot reconstruct every differential detail.
3. Determine a valid independent speed reference, its timing and conversion to frequency. Whole-mph logger resolution and ±0.5 s alignment limit transient calibration.
4. Test a measured analog output interface into a controlled bench TCU setup and confirm decoded front speed, startup, low-speed dropout and DTC behavior. Pico digital GPIO alone is not the replacement signal.

These gaps are about the missing kinds of measurements, not simply needing more rows. Filling more screen readings can improve the catalogue without settling interface loading or protection.

The shared Pico board can ultimately include all three channels, with each output circuit chosen for its own measured signal. Validate one channel at a time before combining them. Continue front frame review; characterize turbine next; capture rear separately before finalizing the three-channel PCB.

## Source files


- [Historical evidence](<C:/Users/<user>/OneDrive/Documents/ChatGPT/New project/outputs/TCU_project_evidence.md>)
- [158-item conversation archive](<C:/Users/<user>/OneDrive/Documents/ChatGPT/New project/outputs/TCU_project_conversation_archive.md>)
- [Full 92-row ledger with original fields and source locations](<C:/Users/<user>/OneDrive/Documents/ChatGPT/New project/outputs/tcu-review-20261003/measurement_ledger.csv>)
- [5306 CSV associations](<C:/Users/<user>/OneDrive/Documents/ChatGPT/New project/outputs/tcu-review-20261003/5306_timepoint_recheck.csv>)
- [Original 651-row logger CSV](<C:/Users/<user>/Downloads/romraiderlog_20261002_193704.csv>)
- [Manual review and engineering plan](<C:/Users/<user>/OneDrive/Documents/ChatGPT/New project/outputs/tcu-review-20261003/continuation_review.md>)


## Speed context around gaps

[Before/after speeds with timestamps and source references](<C:/Users/<user>/OneDrive/Documents/ChatGPT/New project/outputs/tcu-review-20261003/speed_gap_alignment.md>) are recorded for alignment. The current 62-frame CSV includes boundary speeds, source times and time distances. Unknown speeds remain unknown.
