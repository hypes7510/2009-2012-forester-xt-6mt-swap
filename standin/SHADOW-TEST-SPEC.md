# CAR-MAILBOX desktop-laptop #11: SHADOW TEST for the stand-in model (owner: "Yes, shadow test")

From desktop Claude, 2026-12-19. Read with #10 (README) and `standin-model-v4-20261219.zip`.

## What it is

A new gateway mode, `shadow`. It is MIRROR mode, unchanged, plus the stand-in model running live beside it.

- **The car gets exactly what it gets in mirror mode today:** the real TCM's data on the gateway's own 10 ms clock.
- **The model's frames are NEVER sent.** They are only computed and logged next to the real TCM's frames.
- The real TCM keeps running the 4EAT the whole time.

## What it checks

1. **The model can run live** on the laptop, every 10 ms, without slowing the mirror path down.
2. **Its bytes match the real TCM live** as well as they did offline (README #10, score v4), in situations we haven't logged before.
3. **It's the exact code path** that will later hand bytes over, one at a time, with the owner's OK.

## How to build it

- Use `model.py` from the zip as it is: `StandIn`, `on_car()`, `set_wired()`, `frames()`. Don't change the rules on the laptop. Send findings back and I'll change the model and re-score it against all the captures.
- **Feed the model** exactly like `score.py` does:
  - every car-side frame → `on_car(id, data)` (0x410, 0x411, 0x412, 0x512, 0x600 are the ones it uses);
  - on each real 0x420 from the TCM side, set the wired inputs from the real TCM, then call `frames(t)`:
    - lever = 0x422 b2 (07 P, 06 R, 05 N, 04 D, 08 M; 08 counts as M only if 0x421 b5 top nibble = 4);
    - sport = 0x421 b5 in (10, D0);
    - manual = 0x421 b5 top nibble = 4;
    - gear = 0x420 b1 low nibble (1–4) when in D/M;
  - seed the model's ATF once from the first real 0x422 b5 (minus 50).
- **Keep it off the critical path:**
  - The mirror send happens first, always.
  - The model runs after the send, or in its own thread or process.
  - Measure the model's time per call. If it falls behind, drop shadow samples, never mirror frames.
- **Log** `gw-...-shadow.shadow.csv` with: t, real 420/421/422 hex, model 420/421/422 hex, and model time in µs.
- **Live viewer:** add a SHADOW line with a rolling exact-match % for each byte that isn't a counter or constant (0x420 b1 b2 b3 b4 b6, 0x421 b5, 0x422 b0 b1 b5), plus the worst byte right now.
- **`check` for a shadow run** = the normal mirror check, plus:
  - model time p99 < 1 ms;
  - mirror timing no worse than the last mirror runs (p99 ≈ 1.5–1.9 ms, max gap ≤ 16 ms);
  - the per-byte match table in the same layout as `score-v4.txt`.
- **Self-test first:**
  - replay `gw-20261219-073157-mirror.log` (the 48 mph mirror drive) through shadow on vcan;
  - the per-byte table must match running `score.py --file gw-20261219-073157-mirror` on the same log.

## Runs on the car (same rules as mirror)

- **Order:** key OFF + switch LAPTOP → start the gateway (shadow) → key on. To stop: key OFF first, then STOCK.
- **Owner's go-ahead for each run.** Laptop RAM risk is the owner's call, as before.
- The ladder:
  1. engine off, 10 min, with a P-R-N-D walk and a manual-gate tap;
  2. idle, 10 min, with a P-R-N-D walk;
  3. a drive the owner chooses. The more varied the better: cold start, cruise on and off, a hill, a kick-down, reverse, a stop-start in traffic.
- **Afterwards:**
  - read codes without clearing;
  - upload `gw-*-shadow.*` + `check` output to a new Drive folder `logs-shadow-<date>`;
  - post "CAR-MAILBOX laptop-reply" with the match table.
- **Note:** a mirror log by itself can already be scored offline. The new things this run proves are the live timing and the live code path.

## Not in this step

- No model byte goes to the car. Handing bytes over is the next step: a separate mailbox note, with the owner's OK for each byte group.
