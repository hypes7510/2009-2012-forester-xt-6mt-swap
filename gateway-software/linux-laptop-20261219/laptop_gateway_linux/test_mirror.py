#!/usr/bin/env python3
"""
Tests MIRROR mode with NO hardware: in-process virtual buses fed with real captures
(same harness as test_gateway.py). Sends nothing to any adapter.

  1. 000703 engine running, 20 s real speed: check_run (mirror) PASS - data = TCM's, counters
     own and unbroken, ~100/s, no gap > 50 ms; first own 0x421 counter is 01.
  2. 2026-12-13 drive 05:31-05:33 (1-2 pull, torque requests), 120 s real speed: PASS and every
     torque change reached the car within 5 ms.
  3. TCM goes quiet at 1.5 s (key off / switch to STOCK): mirror stops within 50 ms + one period,
     nothing sent after, "TCM side silent" alarm.
  4. TCM appears after 1 s (switch flip): nothing sent before its first set, then counter 01.
  5. TCM restarts (quiet 0.5 s, then back): two starts, the second again begins at 01.
  6. Car side silent: mirror sends nothing.
  7. listen mode with mirror asked for: nothing sent at all.
"""
import os
import sys
import tempfile
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gateway as G  # noqa: E402
from test_gateway import (C000703, C181920, C20261213, TCM_IDS, Monitor, Node,  # noqa: E402
                          load_window)


def run(name, frames, speed, forward=True, tcm_windows=((0.0, None),), car=True, log_dir=None):
    tag = "%s-%f" % (name.split()[0], time.time())
    ch_car, ch_tcm = "mcar" + tag, "mtcm" + tag
    car_frames = [f for f in frames if f[1] not in TCM_IDS] if car else []
    tcm_frames = [f for f in frames if f[1] in TCM_IDS]
    mon_car, mon_tcm = Monitor(ch_car), Monitor(ch_tcm)
    gw = G.Gateway(G.VirtualPort("CAR", ch_car), G.VirtualPort("TCM", ch_tcm), forward,
                   log_dir=log_dir, beep=False, mirror=True)
    gw.start()
    mon_car.start()
    mon_tcm.start()
    nodes = [Node(ch_car, car_frames, speed)]
    nodes += [Node(ch_tcm, tcm_frames, speed, start_after=a, stop_after=b) for a, b in tcm_windows]
    alarms = []
    for n in nodes:
        n.start()
    while any(n.is_alive() for n in nodes):
        time.sleep(0.25)
        alarms += gw.tick(0.25)[1]
    time.sleep(0.3)
    alarms += gw.tick(0.25)[1]
    mon_car.running = mon_tcm.running = False
    mon_car.join()
    mon_tcm.join()
    gw.stop()
    for b in [n.bus for n in nodes] + [mon_car.bus, mon_tcm.bus]:
        b.shutdown()
    tcm_sent = sorted([x for n in nodes[1:] for x in n.sent], key=lambda x: x[2])
    return {"name": name, "gw": gw, "s": gw.summary(), "alarms": alarms, "log_base": gw.log_base,
            "at_car": [x for x in mon_car.got if x[0] in TCM_IDS], "tcm_sent": tcm_sent,
            "at_tcm": [x for x in mon_tcm.got if x[0] not in TCM_IDS]}


def first_421(at_car):
    return next((d[3] for c, d, _ in at_car if c == 0x421), None)


def main():
    only = set(sys.argv[1:])
    logdir = tempfile.mkdtemp(prefix="mirrortest-")
    out = []

    def want(n):
        return not only or str(n) in only

    if want(1):
        r = run("1 engine running (000703), 20 s real speed + check", G.load_capture(C000703, 20), 1.0,
                log_dir=logdir)
        rep = G.check_run(r["log_base"])
        r["check"] = rep
        out.append((r, rep["PASS"] and rep["mode"] == "MIRROR" and first_421(r["at_car"]) == 1
                    and r["s"]["mirror"]["starts"] == 1))

    if want(2):
        r = run("2 drive 2026-12-13 05:31-05:33 (1-2 pull), 120 s real speed + check",
                load_window(C20261213, 1380, 120), 1.0, log_dir=logdir)
        rep = G.check_run(r["log_base"])
        r["check"] = rep
        out.append((r, rep["PASS"] and rep["torque_changes"] > 0 and rep["torque_delay_max_ms"] <= 5.0))

    if want(3):
        r = run("3 TCM goes quiet at 1.5 s", G.load_capture(C181920, 4), 1.0, tcm_windows=((0.0, 1.5),))
        last_tcm = r["tcm_sent"][-1][2]
        after = [x for x in r["at_car"] if x[2] > last_tcm + G.MIRROR_HOLD_S + G.MIRROR_PERIOD_S + 0.005]
        r["after"] = len(after)
        out.append((r, not after and r["s"]["mirror"]["stops"] >= 1
                    and any("TCM side silent" in a for a in r["alarms"])))

    if want(4):
        r = run("4 switch flip: TCM appears after 1 s", G.load_capture(C181920, 3), 1.0,
                tcm_windows=((1.0, None),))
        first_tcm = r["tcm_sent"][0][2]
        early = [x for x in r["at_car"] if x[2] < first_tcm]
        r["early"] = len(early)
        out.append((r, not early and first_421(r["at_car"]) == 1 and len(r["at_car"]) > 100))

    if want(5):
        r = run("5 TCM restarts (quiet 1.5-2.0 s)", G.load_capture(C181920, 4), 1.0, log_dir=logdir,
                tcm_windows=((0.0, 1.5), (2.0, None)))
        rep = G.check_run(r["log_base"])
        r["check"] = rep
        ctr = [d[3] for c, d, _ in r["at_car"] if c == 0x421]
        restart_at_01 = any(ctr[i] == 1 for i in range(1, len(ctr)))
        out.append((r, r["s"]["mirror"]["starts"] == 2 and restart_at_01 and rep["counter_errors"] == 0
                    and rep["data_mismatches"] == 0))

    if want(6):
        r = run("6 car side silent: mirror sends nothing", G.load_capture(C181920, 2), 1.0, car=False)
        out.append((r, not r["at_car"] and r["s"]["mirror"]["starts"] == 0))

    if want(7):
        r = run("7 listen mode (mirror asked for): nothing sent", G.load_capture(C181920, 2), 1.0, forward=False)
        out.append((r, not r["at_car"] and not r["at_tcm"] and r["gw"].mode == "LISTEN"
                    and r["s"]["into_car"] == 0 and r["s"]["into_tcm"] == 0))

    allok = True
    for r, ok in out:
        print("\n== %s ==" % r["name"])
        m = r["s"].get("mirror", {})
        print("  TCM sent %d | own frames at car %d | starts %s stops %s late %s torque-fast %s | age p99 %s max %s ms" % (
            len(r["tcm_sent"]), len(r["at_car"]), m.get("starts"), m.get("stops"), m.get("late_sets"),
            m.get("torque_fast_sends"), m.get("data_age_p99_ms"), m.get("data_age_max_ms")))
        for k in ("early", "after"):
            if k in r:
                print("  %s: %d" % (k, r[k]))
        if "check" in r:
            print("  check:", r["check"])
        print("  alarms: %s" % (sorted(set(a.split(" (")[0] for a in r["alarms"])) or "none"))
        print("  RESULT: %s" % ("PASS" if ok else "FAIL"))
        allok &= ok
    print("\nALL PASS" if allok else "\nSOME FAILED")
    return 0 if allok else 1


if __name__ == "__main__":
    sys.exit(main())
