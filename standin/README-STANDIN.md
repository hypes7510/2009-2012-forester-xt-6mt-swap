# TCM stand-in model, built from every capture (2026-12-19)

Offline work only. Nothing here sends anything to the car.

## What it is

`model.py` makes the TCM's three frames (0x420 / 0x421 / 0x422, every 10 ms). It **works every byte out live** from:

- **what the car says on CAN:**
  - ECM 0x410: rpm, 123 s flag;
  - ECM 0x411: cruise;
  - ECM 0x412: pedal, torque;
  - ECM 0x600: coolant;
  - VDC 0x512: road speed, brake.
- **the wired inputs a TCM has:** lever position (P/R/N/D/M), sport gate, manual mode and the gear engaged. After the swap these come from:
  - the 6MT neutral and reverse switches;
  - the exact rpm/speed ratio, since there's no torque converter: with the clutch engaged, the ratio is the gear.

`score.py` replays every capture that has the real TCM on it. It feeds the car side into the model and compares each byte the model makes with what the real TCM sent at the same moment.

## Data used

41 captures from 2026-12-09 to 2026-12-19, about **1.77 million real-TCM frame groups** (≈ 4.9 hours on the bus). They cover:
- key-on/off;
- cold starts;
- selector walks;
- parked loads;
- the drives from 12-09, 12-13 and 12-17;
- cruise, sport and manual mode;
- every gateway forward and mirror run from 12-19, including both laptop drives.

Left out:
- captures without the TCM (TEST 2, 2b);
- listen-only gateway runs, where the TCM was retrying unacknowledged frames.

## Score (v4, `data/score-v4.txt`)

| byte | what | exact match | within tolerance |
|---|---|---|---|
| 0x420 b0, 0x421 b0/b1 | torque-down / limit | 99.75–99.98 % | misses are only the 4EAT's own shift torque cuts, which we leave out on purpose |
| 0x420 b1 | gear | 95.8 % (moving 86 %) | misses are the 4EAT's 1–1.7 s "shift in progress" display; a manual has none |
| 0x420 b2 | flags / lock-up | 93.7 % | see below |
| 0x420 b3 | transfer(?) level | 86.1 % | ±2: 90.6 % |
| 0x420 b4 | turbine | 56.4 % | ±2: 81.7 %, mean err 2.4 counts |
| 0x420 b6 | road-load estimate | 62.0 % | ±3: 82.0 %, mean err 2.3 |
| 0x421 b5 | shift mode | 98.9 % | |
| 0x422 b0 | lamps | 99.9 % | |
| 0x422 b1 | manual display | 99.4 % | |
| 0x422 b2 | lever | 99.95 % | |
| 0x422 b5 | ATF temp | 35.7 % | ±2 °C: 55.9 %, mean err 3.0 °C |
| counters, constants (11 bytes) | | 100 % | |

The 0x420 b2 misses:
- sport-mode bit 3 while moving (sport won't exist after the swap);
- the "engaging" lock-up state (2) at 20–40 mph;
- the 4EAT's own timed "00" shift-mode stretches, which a manual doesn't have.

The gear numbers are scored with the engaged gear given to the model, as the 6MT will give it. Estimating the gear from rpm/speed on the 4EAT logs scores lower, because converter slip makes rpm run ahead. Run `score.py --estimate-gear` to see it.

## Rules found in the data (beyond the byte map)

- **Gear ratios** (rpm per mph, converter locked): 156 / 80.7 / 53.6 / 36.1.
- **Turbine byte:**
  - in P/N: rpm ÷ 8.35;
  - in gear, stopped: 0;
  - moving: mph × ratio ÷ 8.0;
  - it tops out at FF.
- **Lock-up:** locked only in top gear, from 40 mph, at light pedal. It unlocks below 36 mph or on a big pedal.
- **Byte 3:**
  - 40 in P/N, and when braking at 30 mph or more in 3rd/4th;
  - in 4th under part load it rises with road speed (+3 at 30 mph to +9 at 75);
  - otherwise 32.
- **Byte 6:**
  - at rest: −6, −7 with the brake, −10 in N with the brake and engine running;
  - moving: a road-load/hill estimate, fitted with r = 0.79:
    `13.63 + 0.0335·(torque×ratio/100) − 8.60·accel(mph/s) − 0.524·mph + 0.206·mph²/100 − 2.66·brake + gear offset (1st −17.7, 2nd −3.2, 3rd −0.6)`;
  - smoothed with a ~1 s filter.
- **Manual-mode arrows:**
  - 1st: up only;
  - 2nd: up from 21.5 mph, down below 37 mph;
  - 3rd: up from 28 mph, down below 70 mph;
  - 4th: down only.
- **Sport kick-down D0:** sport mode with the pedal fully down.
- **ATF:** follows coolant with τ 900 s at idle and 550 s driving, plus 0.2 °C/min per 1000 rpm.
- **"00" shift mode:** whole-second stretches (7–42 s) at part throttle in 2nd/3rd. It's a 4EAT-internal timed mode, so the stand-in reports normal B0.

## Deliberate differences (the stand-in for a manual car)

- **Never asks for torque cuts.** 0x420 b0 = 00, 0x421 b1 = 00, 0x421 b0 = FF; no clutches to protect.
- **No "shift in progress" display.** It reports the engaged gear.
- **No 4EAT-internal modes** ("00", the engaging lock-up state).
- **6MT gears 5 and 6:** which value 0x420 b1 reports for them is OPEN (now 4). The gear-display sweep test (Drive, "LATER") checks what the dash can show.
- **No real ATF sensor.** ATF is modelled from coolant and rpm. Its start value at key-on still needs a rule; scoring seeds it from the real reading.

## Next steps

1. **Live shadow test on the laptop gateway.** Run `model.py` live beside mirror mode: the real TCM still runs the 4EAT and the car still gets the mirrored frames. Log every model byte against the real one, at engine-off, idle and on a drive, then compare with this report.
2. **Hand bytes over one at a time** in mirror mode, starting with the 100 % ones (constants, counters, lamps, lever, shift mode), with the owner's go-ahead for each run.
3. **Decide what a manual reports:** gears 5/6, N with the clutch in, and D vs manual mode for the dash. This needs the sweep test.
4. **Measure the real 6MT rpm/mph ratios** on the first drive after the swap. `RATIO_6MT` is calculated, not measured.

## Files

- `model.py`: the stand-in.
- `score.py`: the scorer.
- `extract_dataset.py`: builds `data/dataset.csv` from the captures.
- `fit_*.py`: the fits behind each rule.
- `probe_signals.py`: quick look at one log.
- `data/score-v0…v4.txt`: score history.
