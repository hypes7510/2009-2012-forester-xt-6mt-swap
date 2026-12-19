"""
Tests gateway.py (Linux) with NO hardware: in-process virtual CAN buses, fed with real captures.

  car node --virtual 'car'-- [gateway] --virtual 'tcm'-- TCM node
  Monitors on both virtual buses record what arrives (and when).

The TCM node sends only 0x420/0x421/0x422 (the TCM's own frames); the car node sends the rest.

Checks (1-9 are the Windows v3 checks, unchanged)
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
 10. NEW: 2 minutes of the 2026-12-13 drive (05:31-05:33: the 1-2 pull, up to ~79 mph), real
     speed: exact both ways, nothing lost, check_run() PASS + IDLE_READY.
 11. NEW: transmit queue full (TxBusy) on the TCM side now and then: order kept, nothing lost.
"""
import os
import re
import sys
import tempfile
import threading
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gateway as G  # noqa: E402

CAP = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "logs", "can"))
C181920 = CAP + "/candump-20261210-181920_datalog.log"
C000703 = CAP + "/candump-20261211-000703_datalog.log"
C164655 = CAP + "/candump-20261210-164655_datalog.log"
C20261213 = CAP + "/candump-20261213-050816_datalog.log"
TCM_IDS = set(G.TCM_IDS)


def load_window(path, start_s, seconds):
    out, t0 = [], None
    with open(path) as f:
        for line in f:
            m = re.match(r"\((\d+\.\d+)\) \S+ ([0-9A-F]+)#([0-9A-F]*)", line)
            if not m or len(m.group(2)) > 3:
                continue
            t = float(m.group(1))
            t0 = t if t0 is None else t0
            if t - t0 < start_s:
                continue
            if t - t0 > start_s + seconds:
                break
            out.append((t - t0 - start_s, int(m.group(2), 16), bytes.fromhex(m.group(3))))
    return out


class Node(threading.Thread):
    def __init__(self, channel, frames, speed, start_after=0.0, stop_after=None, inject=None):
        super().__init__(daemon=True)
        self.bus = G.MemBus(channel)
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
            self.bus.send(G.Frame(cid, len(data), data))
            self.sent.append((cid, data, time.perf_counter()))
            if self.inject is not None and i == 200:
                self.bus.send(self.inject)


class Monitor(threading.Thread):
    def __init__(self, channel):
        super().__init__(daemon=True)
        self.bus = G.MemBus(channel)
        self.got, self.errors, self.running = [], 0, True

    def run(self):
        while self.running:
            m = self.bus.recv(0.05)
            if m is None:
                continue
            if m.is_err:
                self.errors += 1
            else:
                self.got.append((m.arb_id, bytes(m.data), time.perf_counter()))


class NoEchoPort(G.VirtualPort):
    """A TCM side where nothing ever acknowledges: echoes never return."""

    def write(self, frame, echo_id):
        if self.listen_only:
            raise G.PortError("blocked")
        self.bus.send(frame)


class BusyPort(G.VirtualPort):
    """A TCM side whose transmit queue is full every 50th write (kernel ENOBUFS)."""
    n = 0

    def write(self, frame, echo_id):
        BusyPort.n += 1
        if BusyPort.n % 50 == 0:
            raise G.TxBusy()
        super().write(frame, echo_id)


def is_suffix(got, sent):
    g = [(c, d) for c, d, _ in got]
    s = [(c, d) for c, d, _ in sent]
    return len(g) > 0 and s[len(s) - len(g):] == g


def run(name, frames, speed, forward=True, tcm_start_after=0.0, tcm_stop_after=None,
        inject=None, tcm_port=None, log_dir=None):
    tag = "%s-%f" % (name.split()[0], time.time())
    ch_car, ch_tcm = "car" + tag, "tcm" + tag
    car_frames = [f for f in frames if f[1] not in TCM_IDS]
    tcm_frames = [f for f in frames if f[1] in TCM_IDS]
    mon_car, mon_tcm = Monitor(ch_car), Monitor(ch_tcm)
    if tcm_port is not None:
        tcm_port.channel = ch_tcm
    gw = G.Gateway(G.VirtualPort("CAR", ch_car), tcm_port or G.VirtualPort("TCM", ch_tcm), forward,
                   log_dir=log_dir, beep=False)
    gw.start()
    mon_car.start()
    mon_tcm.start()
    car = Node(ch_car, car_frames, speed, inject=inject)
    tcm = Node(ch_tcm, tcm_frames, speed, start_after=tcm_start_after, stop_after=tcm_stop_after)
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
    only = set(sys.argv[1:])
    out = []
    logdir = tempfile.mkdtemp(prefix="gwtest-")

    def want(n):
        return not only or str(n) in only

    if want(1):
        r = run("1 key-on + lever walk (181920), real speed", G.load_capture(C181920, 20), 1.0)
        first_tcm = r["tcm"].sent[0][2]
        late = [x for x in r["at_tcm"] if x[2] < first_tcm]
        ok = (is_suffix(r["at_tcm"], r["car"].sent) and is_suffix(r["at_car"], r["tcm"].sent)
              and len(r["at_car"]) == len(r["tcm"].sent) and not late and r["s"]["lost"] == 0)
        out.append((r, ok))

    if want(2):
        r = run("2 engine running (000703), real speed + check_run", G.load_capture(C000703, 20), 1.0, log_dir=logdir)
        rep = G.check_run(r["log_base"])
        ok = (is_suffix(r["at_tcm"], r["car"].sent) and len(r["at_car"]) == len(r["tcm"].sent)
              and r["s"]["lost"] == 0 and rep["PASS"])
        r["check"] = rep
        out.append((r, ok))

    if want(3):
        r = run("3 parked loads (164655) at 4x speed", G.load_capture(C164655, 15), 4.0)
        ok = (is_suffix(r["at_tcm"], r["car"].sent) and len(r["at_car"]) == len(r["tcm"].sent)
              and r["s"]["lost"] == 0)
        out.append((r, ok))

    if want(4):
        r = run("4 switch flip: TCM appears after 1 s", G.load_capture(C181920, 4), 1.0, tcm_start_after=1.0)
        first_tcm = r["tcm"].sent[0][2]
        early = [x for x in r["at_tcm"] if x[2] < first_tcm]
        ok = (not early and is_suffix(r["at_tcm"], r["car"].sent) and r["s"]["held"] > 50
              and len(r["at_car"]) == len(r["tcm"].sent))
        r["early"] = len(early)
        out.append((r, ok))

    if want(5):
        r = run("5 TCM goes quiet at 1.5 s", G.load_capture(C181920, 4), 1.0, tcm_stop_after=1.5)
        last_tcm = r["tcm"].sent[-1][2]
        after = [x for x in r["at_tcm"] if x[2] > last_tcm + G.HEARD_S + 0.05]
        ok = has(r["alarms"], "TCM side silent") and not after and r["s"]["held"] > 100
        r["after"] = len(after)
        out.append((r, ok))

    if want(6):
        ovf = G.Frame(G.CAN_ERR_FLAG | 0x4, 8, bytes([0, 0x01, 0, 0, 0, 0, 0, 0]))
        r = run("6 error frames: not forwarded, overflow alarm", G.load_capture(C181920, 3), 1.0, inject=ovf)
        ok = r["err_at_tcm"] == 0 and r["s"]["err_car"] == 1 and has(r["alarms"], "overflow")
        out.append((r, ok))

    if want(7):
        r = run("7 TCM side never acknowledges", G.load_capture(C181920, 3), 1.0, tcm_port=NoEchoPort("TCM", "x"))
        ok = has(r["alarms"], "did not acknowledge") and has(r["alarms"], "LOST") and r["s"]["flushes"] >= 2
        out.append((r, ok))

    if want(8):
        r = run("8 listen sends nothing", G.load_capture(C181920, 3), 1.0, forward=False)
        ok = not r["at_tcm"] and not r["at_car"] and r["s"]["into_tcm"] == 0 and r["s"]["into_car"] == 0
        out.append((r, ok))

    if want(9):
        b = G.Bench(G.VirtualPort("CAR", "bench"), G.VirtualPort("TCM", "bench"), G.load_capture(C000703, 15))
        quiet = b.probe_quiet(0.5)
        br = b.run()
        out.append(({"name": "9 bench mode (virtual) 15 s of 000703", "bench": br, "quiet": quiet},
                    br["PASS"] and quiet == 0))

    if want(10):
        r = run("10 drive 2026-12-13 05:31-05:33 (1-2 pull), 120 s real speed + check_run",
                load_window(C20261213, 1380, 120), 1.0, log_dir=logdir)
        rep = G.check_run(r["log_base"])
        ok = (is_suffix(r["at_tcm"], r["car"].sent) and len(r["at_car"]) == len(r["tcm"].sent)
              and r["s"]["lost"] == 0 and rep["PASS"] and rep["IDLE_READY"])
        r["check"] = rep
        out.append((r, ok))

    if want(11):
        r = run("11 TCM transmit queue full now and then (TxBusy)", G.load_capture(C000703, 10), 1.0,
                tcm_port=BusyPort("TCM", "x"))
        ok = (is_suffix(r["at_tcm"], r["car"].sent) and len(r["at_car"]) == len(r["tcm"].sent)
              and r["s"]["lost"] == 0 and r["s"]["tx_queue_full_retries"] > 0)
        out.append((r, ok))

    allok = True
    for r, ok in out:
        print("\n== %s ==" % r["name"])
        if "bench" in r:
            print("  ", r["bench"])
        else:
            s = r["s"]
            print("  car sent %d -> arrived at TCM %d | TCM sent %d -> arrived at car %d" % (
                len(r["car"].sent), len(r["at_tcm"]), len(r["tcm"].sent), len(r["at_car"])))
            print("  lost %d  overflows %d  stale %d  held %d  flushes %d  txbusy %d  delay avg %s p99 %s max %s ms" % (
                s["lost"], s["overflows"], s["stale"], s["held"], s["flushes"], s["tx_queue_full_retries"],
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
