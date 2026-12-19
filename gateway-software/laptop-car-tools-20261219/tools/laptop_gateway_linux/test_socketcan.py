"""
Runs the REAL Linux adapter code (SocketCanPort: CAN sockets, MSG_CONFIRM echoes, the kernel
queue) on two kernel virtual CAN buses, vcan0 = car side, vcan1 = TCM side. No hardware.
The vcan buses are made by the forester-can helper (no password).   python3 test_socketcan.py

  car node --vcan0-- [gateway, SocketCanPort] --vcan1-- TCM node      monitors on both buses

Checks
  S1. 000703 engine running, 20 s real speed: exact both ways, nothing lost, check_run PASS + IDLE_READY.
  S2. 2026-12-13 drive 05:31-05:33 (1-2 pull), 60 s real speed, gateway at real-time priority:
      exact both ways, nothing lost, delay p99 < 5 ms.
  S3. TCM appears after 1 s (switch flip): nothing reaches vcan1 before the TCM is heard.
  S4. listen: the gateway sends nothing on either bus.
  S5. MIRROR (2026-12-19): the 1-2 pull, 60 s real speed, real-time priority: check_run (mirror)
      PASS - own counters unbroken, data = the TCM's, torque changes within 5 ms, nothing lost.
"""
import os
import socket
import struct
import subprocess
import sys
import tempfile
import threading
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gateway as G  # noqa: E402
import test_gateway as T  # noqa: E402

FR = struct.Struct("=IB3x8s")


def sh(*a):
    subprocess.run(list(a), check=False, capture_output=True)


def make_vcan():
    G._helper("vcan")


def raw(iface):
    s = socket.socket(socket.AF_CAN, socket.SOCK_RAW, socket.CAN_RAW)
    s.setsockopt(socket.SOL_SOCKET, socket.SO_RCVBUF, 1 << 20)
    s.bind((iface,))
    return s


class Node(threading.Thread):
    def __init__(self, iface, frames, start_after=0.0):
        super().__init__(daemon=True)
        self.s = raw(iface)
        self.s.setsockopt(socket.SOL_CAN_RAW, socket.CAN_RAW_RECV_OWN_MSGS, 0)
        self.s.setsockopt(socket.SOL_CAN_RAW, socket.CAN_RAW_FILTER, struct.pack("=II", 0, 0x7FF | 0x80000000))
        self.frames, self.start_after, self.sent = frames, start_after, []

    def run(self):
        t0 = time.perf_counter()
        for t, cid, data in self.frames:
            if t < self.start_after:
                continue
            d = t0 + t - time.perf_counter()
            if d > 0:
                time.sleep(d)
            self.s.send(FR.pack(cid, len(data), data.ljust(8, b"\0")))
            self.sent.append((cid, data, time.perf_counter()))


class Mon(threading.Thread):
    def __init__(self, iface):
        super().__init__(daemon=True)
        self.s = raw(iface)
        self.s.settimeout(0.05)
        self.got, self.running = [], True

    def run(self):
        while self.running:
            try:
                b = self.s.recv(16)
            except socket.timeout:
                continue
            cid, dlc, data = FR.unpack(b)
            self.got.append((cid & 0x7FF, data[:dlc], time.perf_counter()))


def go(name, frames, forward=True, tcm_start_after=0.0, log_dir=None, mirror=False):
    car_f = [f for f in frames if f[1] not in T.TCM_IDS]
    tcm_f = [f for f in frames if f[1] in T.TCM_IDS]
    m0, m1 = Mon("vcan0"), Mon("vcan1")
    gw = G.Gateway(G.SocketCanPort("CAR", "vcan0"), G.SocketCanPort("TCM", "vcan1"), forward, log_dir=log_dir, beep=False,
                   mirror=mirror)
    gw.start()
    m0.start()
    m1.start()
    car, tcm = Node("vcan0", car_f), Node("vcan1", tcm_f, start_after=tcm_start_after)
    alarms = []
    car.start()
    tcm.start()
    while car.is_alive() or tcm.is_alive():
        time.sleep(0.25)
        alarms += gw.tick(0.25)[1]
    time.sleep(0.3)
    alarms += gw.tick(0.25)[1]
    m0.running = m1.running = False
    m0.join()
    m1.join()
    gw.stop()
    # monitors also see the nodes' own frames on their bus; keep only what came through the gateway
    at_tcm = [x for x in m1.got if x[0] not in T.TCM_IDS]
    at_car = [x for x in m0.got if x[0] in T.TCM_IDS]
    return {"name": name, "car": car, "tcm": tcm, "at_tcm": at_tcm, "at_car": at_car, "s": gw.summary(),
            "alarms": alarms, "log_base": gw.log_base}


def main():
    make_vcan()
    logdir = tempfile.mkdtemp(prefix="gwvcan-")
    out = []

    r = go("S1 vcan: engine running (000703), 20 s real speed + check_run", G.load_capture(T.C000703, 20), log_dir=logdir)
    rep = G.check_run(r["log_base"])
    r["check"] = rep
    out.append((r, T.is_suffix(r["at_tcm"], r["car"].sent) and len(r["at_car"]) == len(r["tcm"].sent)
                and r["s"]["lost"] == 0 and rep["PASS"] and rep["IDLE_READY"]))

    G._realtime(True)
    r = go("S2 vcan: drive 2026-12-13 1-2 pull, 60 s real speed, real-time priority",
           T.load_window(T.C20261213, 1395, 60), log_dir=logdir)
    rep = G.check_run(r["log_base"])
    r["check"] = rep
    out.append((r, T.is_suffix(r["at_tcm"], r["car"].sent) and len(r["at_car"]) == len(r["tcm"].sent)
                and r["s"]["lost"] == 0 and (r["s"]["delay_p99_ms"] or 99) < 5.0 and rep["PASS"]))

    r = go("S3 vcan: TCM appears after 1 s", G.load_capture(T.C181920, 4), tcm_start_after=1.0)
    first = r["tcm"].sent[0][2]
    early = [x for x in r["at_tcm"] if x[2] < first]
    r["early"] = len(early)
    out.append((r, not early and r["s"]["held"] > 50 and len(r["at_car"]) == len(r["tcm"].sent)))

    r = go("S4 vcan: listen sends nothing", G.load_capture(T.C181920, 3), forward=False)
    out.append((r, not r["at_tcm"] and not r["at_car"] and r["s"]["into_tcm"] == 0 and r["s"]["into_car"] == 0))

    r = go("S5 vcan: MIRROR, drive 2026-12-13 1-2 pull, 60 s real speed, real-time priority",
           T.load_window(T.C20261213, 1395, 60), log_dir=logdir, mirror=True)
    rep = G.check_run(r["log_base"])
    r["check"] = rep
    out.append((r, rep["PASS"] and rep["mode"] == "MIRROR" and T.is_suffix(r["at_tcm"], r["car"].sent)
                and r["s"]["lost"] == 0))

    allok = True
    for r, ok in out:
        s = r["s"]
        print("\n== %s ==" % r["name"])
        print("  car sent %d -> arrived at TCM %d | TCM sent %d -> arrived at car %d" % (
            len(r["car"].sent), len(r["at_tcm"]), len(r["tcm"].sent), len(r["at_car"])))
        print("  lost %d  overflows %d  stale %d  held %d  flushes %d  txbusy %d  delay avg %s p99 %s max %s ms" % (
            s["lost"], s["overflows"], s["stale"], s["held"], s["flushes"], s["tx_queue_full_retries"],
            s["delay_avg_ms"], s["delay_p99_ms"], s["delay_max_ms"]))
        if "early" in r:
            print("  early: %d" % r["early"])
        if "check" in r:
            print("  check_run:", r["check"])
        print("  alarms: %s" % (sorted(set(a.split(" (")[0] for a in r["alarms"])) or "none"))
        print("  RESULT: %s" % ("PASS" if ok else "FAIL"))
        allok &= ok
    print("\nALL PASS" if allok else "\nSOME FAILED")
    return 0 if allok else 1


if __name__ == "__main__":
    sys.exit(main())
