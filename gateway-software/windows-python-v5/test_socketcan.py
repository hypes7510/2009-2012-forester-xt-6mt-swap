"""
Tests the Linux SocketCAN adapter layer of gateway.py WITHOUT Linux or hardware, using a fake
socket and a fake `ip` command. Runs on Windows too.

  1. open() configures 500 kbit/s + listen-only on, reads it back, refuses if the kernel says otherwise.
  2. forward open() turns listen-only off; write() in listen mode is blocked.
  3. Bus frames come back as ("rx", Frame); our own TX comes back as ("echo", echo_id) only
     when the kernel flags MSG_CONFIRM, matched in send order even if two frames share an id.
  4. Frames sent by other programs on the laptop (MSG_DONTROUTE, no MSG_CONFIRM) are ignored.
  5. A kernel socket-buffer drop (SO_RXQ_OVFL count goes up) becomes an RX-overflow error frame.
  6. restart() takes the interface down/up (drops queued TX) and forgets pending echoes.
  7. Serial number -> canX lookup through a fake sysfs tree; unknown serial -> clear error.
  8. A whole Gateway run over two fake SocketCAN ports: frames forwarded byte-for-byte both ways.
"""
import collections
import json
import os
import socket
import struct
import sys
import tempfile
import threading
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gateway as G  # noqa: E402

P = G.SocketCanPort
SOL = socket.SOL_SOCKET


def pkt(cid, data):
    return struct.pack(P.FMT, cid, len(data), bytes(data).ljust(8, b"\x00"))


class FakeIp:
    def __init__(self, honour_listen=True, bitrate=500000):
        self.calls = []
        self.listen = False
        self.honour, self.bitrate = honour_listen, bitrate

    def __call__(self, args):
        self.calls.append(" ".join(args))
        if "listen-only" in args:
            v = args[args.index("listen-only") + 1] == "on"
            if self.honour:
                self.listen = v
        if args[:2] == ["-details", "-json"]:
            return json.dumps([{"linkinfo": {"info_data": {
                "bittiming": {"bitrate": self.bitrate},
                "ctrlmode": ["LISTEN-ONLY"] if self.listen else []}}}])
        return ""


class FakeSock:
    """A wire: whatever is send()-ed is confirmed back (MSG_CONFIRM) and delivered to the peer."""

    def __init__(self):
        self.inbox = collections.deque()
        self.cv = threading.Condition()
        self.peer = None
        self.sent = []
        self.closed = False
        self.ovfl = 0

    def settimeout(self, t):
        self.t = t

    def push(self, raw, flags=0, anc=None):
        with self.cv:
            self.inbox.append((raw, anc or [], flags))
            self.cv.notify()

    def recvmsg(self, n, an):
        with self.cv:
            if not self.inbox:
                self.cv.wait(self.t)
            if not self.inbox:
                raise socket.timeout()
            raw, anc, flags = self.inbox.popleft()
        return raw, anc, flags, None

    def send(self, raw):
        self.sent.append(raw)
        self.push(raw, P.MSG_CONFIRM)             # TX completion back to us
        if self.peer is not None:
            self.peer.push(raw)                   # and onto the other node's wire
        return len(raw)

    def close(self):
        self.closed = True


def port(name="TCM", listen=True, ip=None, sock=None):
    sock = sock or FakeSock()
    p = P(name, "can9", sock_factory=lambda: sock, run_ip=ip or FakeIp())
    p.open(listen)
    return p, sock


def main():
    res = []

    # 1
    ip = FakeIp()
    p, s = port(ip=ip)
    ok = ip.listen and any("bitrate 500000" in c for c in ip.calls) and any("listen-only on" in c for c in ip.calls)
    try:
        P("X", "can9", sock_factory=FakeSock, run_ip=FakeIp(honour_listen=False)).open(True)
        ok = False                                 # must refuse
    except G.PortError:
        pass
    try:
        P("X", "can9", sock_factory=FakeSock, run_ip=FakeIp(bitrate=250000)).open(True)
        ok = False
    except G.PortError:
        pass
    res.append(("1 listen-only + 500k configured and verified, refuses otherwise", ok))

    # 2
    try:
        p.write(G.Frame(0x420, 8, bytes(8)), 0)
        ok = False
    except G.PortError:
        ok = True
    ipf = FakeIp()
    pf, sf = port(listen=False, ip=ipf)
    ok = ok and not ipf.listen and any("listen-only off" in c for c in ipf.calls)
    res.append(("2 forward turns listen-only off; listen blocks writes", ok))

    # 3
    pf.write(G.Frame(0x7E0, 8, bytes([1] * 8)), 3)
    pf.write(G.Frame(0x7E0, 8, bytes([2] * 8)), 4)
    sf.push(pkt(0x420, [0x10, 0, 0, 0, 0, 0, 0, 0]))       # a bus frame
    evs = [pf.read(0.1) for _ in range(3)]
    kinds = [e[0] for e in evs]
    echo_ids = [e[1] for e in evs if e[0] == "echo"]
    rx = [e[1] for e in evs if e[0] == "rx"]
    ok = kinds.count("echo") == 2 and echo_ids == [3, 4] and len(rx) == 1 and rx[0].arb_id == 0x420 \
        and rx[0].data == bytes([0x10] + [0] * 7)
    res.append(("3 rx frames vs MSG_CONFIRM echoes, echo ids in order", ok))

    # 4
    sf.push(pkt(0x123, [9]), P.MSG_DONTROUTE)
    ok = pf.read(0.1) is None
    res.append(("4 frames from other local programs ignored", ok))

    # 5
    sf.push(pkt(0x100, [1]), 0, [(SOL, P.SO_RXQ_OVFL, struct.pack("=I", 3))])
    e = pf.read(0.1)
    ok = e and e[0] == "rx" and e[1].is_err and e[1].data[1] == G.CTRL_RX_OVERFLOW
    res.append(("5 kernel drop count -> RX-overflow error frame", bool(ok)))

    # 6
    pf.write(G.Frame(0x200, 1, b"\x01"), 7)
    n_before = len(ipf.calls)
    pf.restart()
    ok = any(c.endswith("down") for c in ipf.calls[n_before:]) and any(c.endswith("up") for c in ipf.calls[n_before:]) \
        and len(pf._fifo) == 0
    res.append(("6 restart = interface down/up, pending echoes forgotten", ok))

    # 7
    root = tempfile.mkdtemp(prefix="sysfs-", dir=r"A:\AI-AppStorage-owner\Temp")
    for ifn, serial in (("can0", "0019002F5246570D20313833"), ("can1", "SECOND123"), ("wlan0", None)):
        d = os.path.join(root, ifn)
        os.makedirs(os.path.join(root, "usbdev_" + ifn, "intf"), exist_ok=True)
        os.makedirs(d, exist_ok=True)
        with open(os.path.join(d, "type"), "w") as f:
            f.write("280\n" if serial else "1\n")
        if serial:
            with open(os.path.join(root, "usbdev_" + ifn, "serial"), "w") as f:
                f.write(serial + "\n")
            # device -> .../usbdev_X/intf  (Windows: write the target path in a file instead of a symlink)
            target = os.path.join(root, "usbdev_" + ifn, "intf")
            try:
                os.symlink(target, os.path.join(d, "device"), target_is_directory=True)
            except OSError:
                os.makedirs(os.path.join(d, "device"), exist_ok=True)
                with open(os.path.join(d, "device", "..", "serial"), "w") as f:
                    f.write(serial + "\n")
    found = dict((s, d.split(" ")[0]) for s, d in P.scan(root))
    q = P("TCM", "SECOND123", sock_factory=FakeSock, run_ip=FakeIp(), sysfs=root)
    ok = found.get("0019002F5246570D20313833") == "can0" and found.get("SECOND123") == "can1" \
        and "wlan0" not in found.values() and q._resolve() == "can1"
    try:
        P("TCM", "NOPE", sysfs=root)._resolve()
        ok = False
    except G.PortError:
        pass
    res.append(("7 serial -> canX via sysfs, unknown serial refused", ok))

    # 8 whole gateway over fake SocketCAN: car node <-> [car port | gateway | tcm port] <-> TCM node
    car_wire, tcm_wire = FakeSock(), FakeSock()       # the gateway's two sockets
    car_node, tcm_node = FakeSock(), FakeSock()       # the other nodes on each bus
    car_node.peer, tcm_node.peer = car_wire, tcm_wire
    car_wire.peer, tcm_wire.peer = car_node, tcm_node
    gc = P("CAR", "can0", sock_factory=lambda: car_wire, run_ip=FakeIp())
    gt = P("TCM", "can1", sock_factory=lambda: tcm_wire, run_ip=FakeIp())
    gw = G.Gateway(gc, gt, True, log_dir=None, beep=False)
    gw.start()
    sent_car, sent_tcm = [], []
    for i in range(300):
        d1 = bytes([i & 0xFF, 1, 2, 3, 4, 5, 6, 7])
        d2 = bytes([0x10, i & 0xFF, 0, 0, 0, 0, 0, 0])
        car_node.send(pkt(0x0D0 + (i % 5), d1))
        sent_car.append((0x0D0 + (i % 5), d1))
        tcm_node.send(pkt(0x420 + (i % 3), d2))
        sent_tcm.append((0x420 + (i % 3), d2))
        time.sleep(0.001)
    time.sleep(0.5)
    gw.stop()

    def unpack(raws):
        out = []
        for r in raws:
            cid, dlc, data = struct.unpack(P.FMT, r)
            out.append((cid, data[:dlc]))
        return out
    got_tcm = unpack(tcm_wire.sent)                    # what the gateway put on the TCM bus
    got_car = unpack(car_wire.sent)
    s = gw.summary()

    def suffix(got, sent):
        return len(got) > 250 and sent[len(sent) - len(got):] == got
    ok = suffix(got_tcm, sent_car) and suffix(got_car, sent_tcm) and s["lost"] == 0 and not s["fatal"]
    res.append(("8 gateway over fake SocketCAN: byte-for-byte both ways (%d / %d), lost %d" % (
        len(got_tcm), len(got_car), s["lost"]), ok))

    allok = True
    for name, ok in res:
        print("%-78s %s" % (name, "PASS" if ok else "FAIL"))
        allok &= bool(ok)
    print("\nALL PASS" if allok else "\nSOME FAILED")
    return 0 if allok else 1


if __name__ == "__main__":
    sys.exit(main())
