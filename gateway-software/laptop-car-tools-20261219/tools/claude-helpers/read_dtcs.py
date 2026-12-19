#!/usr/bin/env python3
"""Read OBD-II trouble codes over CAN (READ ONLY).

Sends only OBD service 03 (stored), 07 (pending) and 0A (permanent) as a broadcast
on 0x7DF and prints every answer from 0x7E8-0x7EF (0x7E8 = ECM, 0x7E9 = TCM).
NEVER sends service 04 (clear codes) - there is no option for it.

Usage:  read_dtcs.py IFACE        (the interface must already be in normal mode)
Normally run through read_dtcs.sh, which puts the OBD2 adapter in normal mode
for the read and back to listen-only afterwards.
"""
import socket, struct, sys, time

FMT = "=IB3x8s"
NAMES = {0x7E8: "ECM", 0x7E9: "TCM"}
SERVICES = [(0x03, "stored"), (0x07, "pending"), (0x0A, "permanent")]


def dtc_text(a, b):
    letter = "PCBU"[a >> 6]
    return "%s%d%X%02X" % (letter, (a >> 4) & 3, a & 0x0F, b)


def send(s, can_id, data):
    data = bytes(data) + b"\x00" * (8 - len(data))
    s.send(struct.pack(FMT, can_id, 8, data))


def read_service(s, svc):
    # drain
    s.setblocking(False)
    try:
        while True:
            s.recv(16)
    except BlockingIOError:
        pass
    s.setblocking(True)
    send(s, 0x7DF, [0x01, svc])
    msgs, partial = {}, {}
    end = time.time() + 1.0
    while time.time() < end:
        s.settimeout(max(0.01, end - time.time()))
        try:
            frame = s.recv(16)
        except socket.timeout:
            break
        cid, dlc, data = struct.unpack(FMT, frame)
        cid &= 0x7FF
        if not (0x7E8 <= cid <= 0x7EF):
            continue
        pci = data[0] >> 4
        if pci == 0:
            n = data[0] & 0x0F
            msgs[cid] = data[1:1 + n]
        elif pci == 1:
            n = ((data[0] & 0x0F) << 8) | data[1]
            partial[cid] = [n, bytearray(data[2:8])]
            send(s, cid - 8, [0x30, 0x00, 0x00])  # flow control: send all, no gap
            end = time.time() + 1.0
        elif pci == 2 and cid in partial:
            partial[cid][1] += data[1:8]
            if len(partial[cid][1]) >= partial[cid][0]:
                msgs[cid] = bytes(partial[cid][1][:partial[cid][0]])
                del partial[cid]
    return msgs


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    s = socket.socket(socket.AF_CAN, socket.SOCK_RAW, socket.CAN_RAW)
    s.bind((sys.argv[1],))
    for svc, label in SERVICES:
        msgs = read_service(s, svc)
        if not msgs:
            print("%-9s (service %02X): no answer from any module" % (label, svc))
        for cid in sorted(msgs):
            p = msgs[cid]
            who = NAMES.get(cid, "0x%03X" % cid)
            if not p or p[0] != svc + 0x40:
                print("%-9s %s: unexpected answer %s" % (label, who, p.hex(" ")))
                continue
            body = p[2:] if len(p) >= 2 else b""   # p[1] = number of codes on CAN
            codes = [dtc_text(body[i], body[i + 1]) for i in range(0, len(body) - 1, 2)
                     if body[i] or body[i + 1]]
            print("%-9s %s: %s" % (label, who, ", ".join(codes) if codes else "none"))
        time.sleep(0.1)


if __name__ == "__main__":
    main()
