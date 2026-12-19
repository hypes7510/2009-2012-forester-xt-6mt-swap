#!/usr/bin/env python3
"""Save the OBD freeze frame, then CLEAR trouble codes (OBD service 04) - ONLY with the owner's OK.

Written 2026-12-19 when the owner asked "save and clear" after P0304 stored. Refuses unless:
  * run with --owner-said-yes
  * the engine is NOT running (0x410 rpm = 0) and the car bus is awake (key on)
Steps: 1) freeze frame (service 02, frame 0) from every module -> printed (tee it to a file)
       2) one service 04 broadcast on 0x7DF, answers listed (0x44 = cleared)
       3) codes read again (services 03/07/0A)
Usage:  clear_dtcs.py IFACE --owner-said-yes      (interface in normal mode)
"""
import os, socket, struct, sys, time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import read_dtcs as R  # noqa: E402

PIDS = [  # pid, name, decode(bytes) -> str
    (0x02, "DTC that stored the freeze frame", lambda b: R.dtc_text(b[0], b[1]) if len(b) > 1 else b.hex()),
    (0x03, "fuel system status", lambda b: b.hex(" ")),
    (0x04, "engine load %", lambda b: "%.1f" % (b[0] * 100 / 255)),
    (0x05, "coolant C", lambda b: "%d" % (b[0] - 40)),
    (0x06, "short fuel trim bank1 %", lambda b: "%.1f" % ((b[0] - 128) * 100 / 128)),
    (0x07, "long fuel trim bank1 %", lambda b: "%.1f" % ((b[0] - 128) * 100 / 128)),
    (0x0B, "manifold pressure kPa", lambda b: "%d" % b[0]),
    (0x0C, "engine rpm", lambda b: "%.0f" % (((b[0] << 8) | b[1]) / 4)),
    (0x0D, "speed km/h", lambda b: "%d" % b[0]),
    (0x0E, "timing advance deg", lambda b: "%.1f" % (b[0] / 2 - 64)),
    (0x0F, "intake air C", lambda b: "%d" % (b[0] - 40)),
    (0x10, "MAF g/s", lambda b: "%.2f" % (((b[0] << 8) | b[1]) / 100)),
    (0x11, "throttle %", lambda b: "%.1f" % (b[0] * 100 / 255)),
]


def request(s, payload, timeout=1.0):
    s.setblocking(False)
    try:
        while True:
            s.recv(16)
    except BlockingIOError:
        pass
    s.setblocking(True)
    R.send(s, 0x7DF, [len(payload)] + list(payload))
    msgs, end = {}, time.time() + timeout
    while time.time() < end:
        s.settimeout(max(0.01, end - time.time()))
        try:
            cid, dlc, data = struct.unpack(R.FMT, s.recv(16))
        except socket.timeout:
            break
        cid &= 0x7FF
        if 0x7E8 <= cid <= 0x7EF and data[0] >> 4 == 0:
            msgs[cid] = data[1:1 + (data[0] & 0x0F)]
    return msgs


def engine_rpm(s, seconds=1.0):
    end = time.time() + seconds
    rpm, n = None, 0
    while time.time() < end:
        s.settimeout(0.2)
        try:
            cid, dlc, d = struct.unpack(R.FMT, s.recv(16))
        except socket.timeout:
            continue
        n += 1
        if cid & 0x7FF == 0x410:
            rpm = d[5] | (d[6] << 8)
    return rpm, n


def main():
    if len(sys.argv) != 3 or sys.argv[2] != "--owner-said-yes":
        sys.exit(__doc__)
    s = socket.socket(socket.AF_CAN, socket.SOCK_RAW, socket.CAN_RAW)
    s.bind((sys.argv[1],))
    rpm, n = engine_rpm(s)
    if n < 100 or rpm is None:
        sys.exit("Car bus not awake (%d frames) - key on first. Nothing cleared." % n)
    if rpm != 0:
        sys.exit("Engine is running (%d rpm) - clearing only with the engine OFF. Nothing cleared." % rpm)
    print("Key on, engine off (rpm 0). %s" % time.strftime("%Y-%m-%d %H:%M:%S"))
    print("\n1) FREEZE FRAME (service 02, frame 0)")
    for pid, name, dec in PIDS:
        for cid, p in sorted(request(s, [0x02, pid, 0x00]).items()):
            who = R.NAMES.get(cid, "0x%03X" % cid)
            if len(p) >= 3 and p[0] == 0x42 and p[1] == pid:
                body = p[3:]
                try:
                    val = dec(body)
                except Exception:  # noqa: BLE001
                    val = body.hex(" ")
                print("   %s  %-34s %s   (raw %s)" % (who, name, val, body.hex(" ")))
            else:
                print("   %s  %-34s answer %s" % (who, name, p.hex(" ")))
        time.sleep(0.05)
    print("\n2) CLEAR (service 04, broadcast)")
    ans = request(s, [0x04], timeout=2.0)
    if not ans:
        print("   no answer from any module")
    for cid, p in sorted(ans.items()):
        who = R.NAMES.get(cid, "0x%03X" % cid)
        print("   %s: %s" % (who, "CLEARED (44)" if p[:1] == b"\x44" else "answer " + p.hex(" ")))
    time.sleep(1.0)
    print("\n3) CODES NOW")
    for svc, label in R.SERVICES:
        msgs = R.read_service(s, svc)
        for cid in sorted(msgs):
            p = msgs[cid]
            body = p[2:] if len(p) >= 2 else b""
            codes = [R.dtc_text(body[i], body[i + 1]) for i in range(0, len(body) - 1, 2) if body[i] or body[i + 1]]
            print("   %-9s %s: %s" % (label, R.NAMES.get(cid, "0x%03X" % cid), ", ".join(codes) or "none"))
        time.sleep(0.1)


if __name__ == "__main__":
    main()
