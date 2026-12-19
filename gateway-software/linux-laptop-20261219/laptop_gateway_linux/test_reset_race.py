#!/usr/bin/env python3
"""Regression test for the 2026-12-19 05:10 key-on stop: 'TCM adapter write failed (Network is down)'.

An adapter reset (down/up) leaves one ENETDOWN pending on the raw socket. If the first thing
after the reset was a write, the gateway stopped forwarding. Uses the vcan0/vcan1 test buses
(made by: sudo forester-can vcan). Sends nothing to a real adapter.
"""
import subprocess, sys, time
import gateway as g

HELPER = ["sudo", "-n", g.HELPER]


def main():
    subprocess.run(HELPER + ["vcan"], check=True)
    a = g.SocketCanPort("A", "vcan0")
    b = g.SocketCanPort("B", "vcan0")
    a.open(False)
    b.open(True)
    ok = True
    fr = g.Frame(0x420, 8, bytes(range(8)), time.time(), time.perf_counter())
    for n in range(5):
        subprocess.run(HELPER + ["reset", "vcan0"], check=True)   # like the gateway's wake-up flush
        try:
            a.write(fr, n)
            print("write right after reset %d: ok" % (n + 1))
        except g.PortError as e:
            print("write right after reset %d: FAILED - %s" % (n + 1, e))
            ok = False
    # the frame must really arrive on the bus
    got = 0
    end = time.time() + 1.0
    while time.time() < end:
        ev = b.read(0.05)
        if ev and ev[0] == "rx" and ev[1].can_id == 0x420:
            got += 1
    print("frames received on the bus: %d of 5" % got)
    ok = ok and got == 5
    a.close(); b.close()
    print("RESULT:", "PASS" if ok else "FAIL")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
