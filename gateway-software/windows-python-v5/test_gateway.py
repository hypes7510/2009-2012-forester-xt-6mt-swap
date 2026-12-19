"""
Tests gateway.py with NO hardware: virtual CAN buses on this PC, fed with real TCM-IN captures.

  car node --virtual 'car'-- [gateway] --virtual 'tcm'-- TCM node
  Monitors on both virtual buses record what arrives (and when).

The TCM node sends only 0x420/0x421/0x422 (the TCM's own frames); the car node sends the rest.

Checks
  1. 181920 key-on + lever walk, real speed: exact both ways (after the first TCM frame).
  2. 000703 normal start, engine running, real speed: exact both ways; check_run() PASS.
  3. 164655 parked loads at 4x (about 5,100 frames/s): exact both ways.
  4. Switch flip: TCM silent for 1 s (switch on STOCK), then appears. Nothing reaches the TCM
     before it is heard; after that every car frame arrives.
  5. TCM goes quiet mid-run: "TCM side silent" alarm, and forwarding into the TCM stops.
  6. Error frames are never forwarded; an RX-overflow error frame raises the "overflow" alarm.
  7. No-ACK TCM side (echoes never come back): "did not acknowledge" + "LOST" alarms + flush.
  8. listen sends nothing.
  9. Bench mode (virtual): replay both directions, exact, PASS.
 10. Real cruise on an uphill (drive 2026-12-13): exact both ways; check_run PASS, and the ECM's
     0x601 bit3 clearing during TCM cruise is counted as normal, not as "TCM missing".
"""
import os
import re
import sys
import tempfile
import threading
import time

import can

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gateway as G  # noqa: E402

CAP = r"N:\subie 6speed\captures"
C181920 = CAP + r"\laptop_sync_20261211\captures\candump-20261210-181920_datalog.log"
C000703 = CAP + r"\laptop_sync_20261211\captures\candump-20261211-000703_datalog.log"
C164655 = CAP + r"\parked_loads_20261210\extracted\candump-20261210-164655_datalog.log"
C050816 = CAP + r"\drive_20261213\extracted\can\candump-20261213-050816_datalog.log"   # drive, TCM in
TCM_IDS = set(G.TCM_IDS)


class Node(threading.Thread):
    def __init__(self, channel, frames, speed, start_after=0.0, stop_after=None, inject=None):
        super().__init__(daemon=True)
        self.bus = can.Bus(interface="virtual", channel=channel, receive_own_messages=False)
        self.frames, self.speed = frames, speed
        self.start_after, self.stop_after, self.inject = start_after, stop_after, inject
        self.sent = []                       # (cid, data, t_perf)

    def run(self):
        t0 = time.perf_counter()
        for i, (t, cid, data) in enumerate(self.frames):
            if t < self.start_after:
                continue
            if self.stop_after is not None and t > self.stop_after:
                break
            d = t0 + t / self.speed - time.perf_counter()
            if d > 0:
                time.sleep(d)
            self.bus.send(can.Message(arbitration_id=cid, is_extended_id=False, data=data))
            self.sent.append((cid, data, time.perf_counter()))
            if self.inject and i == 200:
                self.bus.send(self.inject)


class Monitor(threading.Thread):
    def __init__(self, channel):
        super().__init__(daemon=True)
        self.bus = can.Bus(interface="virtual", channel=channel, receive_own_messages=False)
        self.got, self.errors, self.running = [], 0, True

    def run(self):
        while self.running:
            m = self.bus.recv(0.05)
            if m is None:
                continue
            if m.is_error_frame:
                self.errors += 1
            else:
                self.got.append((m.arbitration_id, bytes(m.data), time.perf_counter()))


class NoEchoPort(G.VirtualPort):
    """A TCM side where nothing ever acknowledges: echoes never return."""

    def write(self, frame, echo_id):
        if self.listen_only:
            raise G.PortError("blocked")
        self.bus.send(self._can.Message(arbitration_id=frame.arb_id, is_extended_id=False,
                                        dlc=frame.dlc, data=frame.data))


def is_suffix(got, sent):
    g = [(c, d) for c, d, _ in got]
    s = [(c, d) for c, d, _ in sent]
    return len(g) > 0 and s[len(s) - len(g):] == g


def run(name, cap, seconds, speed, forward=True, tcm_start_after=0.0, tcm_stop_after=None,
        inject=None, tcm_port=None, log_dir=None, start=0.0):
    frames = G.load_capture(cap, seconds, start)
    car_frames = [f for f in frames if f[1] not in TCM_IDS]
    tcm_frames = [f for f in frames if f[1] in TCM_IDS]
    mon_car, mon_tcm = Monitor("car"), Monitor("tcm")
    gw = G.Gateway(G.VirtualPort("CAR", "car"), tcm_port or G.VirtualPort("TCM", "tcm"), forward,
                   log_dir=log_dir, beep=False)
    gw.start()
    mon_car.start()
    mon_tcm.start()
    car = Node("car", car_frames, speed, inject=inject)
    tcm = Node("tcm", tcm_frames, speed, start_after=tcm_start_after, stop_after=tcm_stop_after)
    alarms = []
    car.start()
    tcm.start()
    while car.is_alive() or tcm.is_alive():
        time.sleep(0.25)
        alarms += gw.tick(0.25)[1]
    time.sleep(0.3)
    alarms += gw.tick(0.25)[1]
    mon_car.running = mon_tcm.running = False
    mon_car.join()
    mon_tcm.join()
    gw.stop()
    for b in (car.bus, tcm.bus, mon_car.bus, mon_tcm.bus):
        b.shutdown()
    at_tcm = [x for x in mon_tcm.got if x[0] not in TCM_IDS]       # came through the gateway
    at_car = [x for x in mon_car.got if x[0] in TCM_IDS]
    return {"name": name, "car": car, "tcm": tcm, "at_tcm": at_tcm, "at_car": at_car,
            "err_at_tcm": mon_tcm.errors, "s": gw.summary(), "alarms": alarms, "log_base": gw.log_base}


def has(alarms, text):
    return any(text in a for a in alarms)


def main():
    G._windows_realtime(True)
    out = []
    logdir = tempfile.mkdtemp(prefix="gwtest-", dir=r"A:\AI-AppStorage-owner\Temp")

    r = run("1 key-on + lever walk (181920), real speed", C181920, 20, 1.0)
    first_tcm = r["tcm"].sent[0][2]
    late = [x for x in r["at_tcm"] if x[2] < first_tcm]
    ok = (is_suffix(r["at_tcm"], r["car"].sent) and is_suffix(r["at_car"], r["tcm"].sent)
          and len(r["at_car"]) == len(r["tcm"].sent) and not late and r["s"]["lost"] == 0)
    out.append((r, ok))

    r = run("2 engine running (000703), real speed + check_run", C000703, 20, 1.0, log_dir=logdir)
    rep = G.check_run(r["log_base"])
    ok = (is_suffix(r["at_tcm"], r["car"].sent) and len(r["at_car"]) == len(r["tcm"].sent)
          and r["s"]["lost"] == 0 and rep["PASS"])
    r["check"] = rep
    out.append((r, ok))

    r = run("3 parked loads (164655) at 4x speed", C164655, 15, 4.0)
    ok = (is_suffix(r["at_tcm"], r["car"].sent) and len(r["at_car"]) == len(r["tcm"].sent)
          and r["s"]["lost"] == 0)
    out.append((r, ok))

    r = run("4 switch flip: TCM appears after 1 s", C181920, 4, 1.0, tcm_start_after=1.0)
    first_tcm = r["tcm"].sent[0][2]
    early = [x for x in r["at_tcm"] if x[2] < first_tcm]
    ok = (not early and is_suffix(r["at_tcm"], r["car"].sent) and r["s"]["held"] > 50
          and len(r["at_car"]) == len(r["tcm"].sent))
    r["early"] = len(early)
    out.append((r, ok))

    r = run("5 TCM goes quiet at 1.5 s", C181920, 4, 1.0, tcm_stop_after=1.5)
    last_tcm = r["tcm"].sent[-1][2]
    after = [x for x in r["at_tcm"] if x[2] > last_tcm + G.HEARD_S + 0.05]
    ok = has(r["alarms"], "TCM side silent") and not after and r["s"]["held"] > 100
    r["after"] = len(after)
    out.append((r, ok))

    ovf = can.Message(arbitration_id=0x4, is_error_frame=True, data=bytes([0, 0x01, 0, 0, 0, 0, 0, 0]))
    r = run("6 error frames: not forwarded, overflow alarm", C181920, 3, 1.0, inject=ovf)
    ok = r["err_at_tcm"] == 0 and r["s"]["err_car"] == 1 and has(r["alarms"], "overflow")
    out.append((r, ok))

    r = run("7 TCM side never acknowledges", C181920, 3, 1.0, tcm_port=NoEchoPort("TCM", "tcm"))
    ok = has(r["alarms"], "did not acknowledge") and has(r["alarms"], "LOST") and r["s"]["flushes"] >= 2
    out.append((r, ok))

    r = run("8 listen sends nothing", C181920, 3, 1.0, forward=False)
    ok = not r["at_tcm"] and not r["at_car"] and r["s"]["into_tcm"] == 0 and r["s"]["into_car"] == 0
    out.append((r, ok))

    # 10: real cruise on an uphill (drive 2026-12-13, 05:18:50-05:19:30). The ECM clears 0x601 b0
    # bit3 while the TCM is in cruise; check_run must not call that "TCM missing".
    r = run("10 cruise + uphill (050816 @05:18:50), real speed + check_run", C050816, 40, 1.0,
            log_dir=logdir, start=633.8)
    rep = G.check_run(r["log_base"])
    m = re.search(r"^(\d+) of \d+ frames \(plus (\d+) during", rep["ECM_0x601_TCM_missing_flag"])
    ok = (is_suffix(r["at_tcm"], r["car"].sent) and len(r["at_car"]) == len(r["tcm"].sent)
          and r["s"]["lost"] == 0 and rep["PASS"] and m and m.group(1) == "0" and int(m.group(2)) > 0)
    r["check"] = rep
    out.append((r, ok))

    b = G.Bench(G.VirtualPort("CAR", "bench"), G.VirtualPort("TCM", "bench"), G.load_capture(C000703, 15))
    quiet = b.probe_quiet(0.5)
    br = b.run()
    out.append(({"name": "9 bench mode (virtual) 15 s of 000703", "bench": br, "quiet": quiet}, br["PASS"] and quiet == 0))

    allok = True
    for r, ok in out:
        print("\n== %s ==" % r["name"])
        if "bench" in r:
            print("  ", r["bench"])
        else:
            s = r["s"]
            print("  car sent %d -> arrived at TCM %d | TCM sent %d -> arrived at car %d" % (
                len(r["car"].sent), len(r["at_tcm"]), len(r["tcm"].sent), len(r["at_car"])))
            print("  lost %d  overflows %d  stale %d  held %d  flushes %d  delay avg %s p99 %s max %s ms" % (
                s["lost"], s["overflows"], s["stale"], s["held"], s["flushes"],
                s["delay_avg_ms"], s["delay_p99_ms"], s["delay_max_ms"]))
            for k in ("early", "after"):
                if k in r:
                    print("  %s: %d" % (k, r[k]))
            if "check" in r:
                print("  check_run:", r["check"])
            print("  alarms: %s" % (sorted(set(a.split(" (")[0] for a in r["alarms"])) or "none"))
        print("  RESULT: %s" % ("PASS" if ok else "FAIL"))
        allok &= ok
    print("\nALL PASS" if allok else "\nSOME FAILED")
    return 0 if allok else 1


if __name__ == "__main__":
    sys.exit(main())
