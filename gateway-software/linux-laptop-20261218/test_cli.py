"""
End-to-end test of the gateway.py COMMANDS (the same ones the app runs), on vcan0 (car) and
vcan1 (TCM). config.json must point at vcan0/vcan1; vcan0 and vcan1 must NOT be wired together.

  C1. bench refuses to run when it hears traffic it did not send (live bus).
  C2. forward --duration 25 with a car node on vcan0 and a TCM node on vcan1 (000703 replay),
      answers FORWARD like the app does, then `check` -> PASS + IDLE_READY.
  C3. listen --duration 5: runs, nothing is sent (no frames from the gateway on either bus).
"""
import glob
import json
import os
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import gateway as G  # noqa: E402
import test_gateway as T  # noqa: E402
import test_socketcan as S  # noqa: E402

GW = [sys.executable, "-u", os.path.join(HERE, "gateway.py")]


def run(args, stdin="", timeout=120):
    r = subprocess.run(GW + args, input=stdin, capture_output=True, text=True, timeout=timeout, cwd=HERE)
    return r.returncode, r.stdout + r.stderr


def main():
    out = []
    frames = G.load_capture(T.C000703, 20)
    car_f = [f for f in frames if f[1] not in T.TCM_IDS]
    tcm_f = [f for f in frames if f[1] in T.TCM_IDS]

    # C1: a node talks on vcan0 while bench probes
    n = S.Node("vcan0", car_f[:3000])
    n.start()
    rc, txt = run(["bench", "--capture", T.C000703, "--seconds", "5"], stdin="BENCH\n")
    n.join()
    ok = "live bus" in txt and "Bench test refused" in txt
    out.append(("C1 bench refuses on a live bus", ok, txt.strip().splitlines()[-1]))

    # C2: forward via the command line, nodes on both buses
    m0, m1 = S.Mon("vcan0"), S.Mon("vcan1")
    m0.start()
    m1.start()
    car, tcm = S.Node("vcan0", car_f), S.Node("vcan1", tcm_f)
    p = subprocess.Popen(GW + ["forward", "--duration", "25", "--no-beep"], stdin=subprocess.PIPE,
                         stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, cwd=HERE)
    p.stdin.write("FORWARD\n")
    p.stdin.flush()
    time.sleep(1.5)
    car.start()
    tcm.start()
    txt, _ = p.communicate(timeout=60)
    m0.running = m1.running = False
    m0.join()
    m1.join()
    base = sorted(glob.glob(os.path.join(HERE, "logs", "gw-*-forward.events.txt")))[-1][:-len(".events.txt")]
    rc2, ck = run(["check", base])
    rep = json.loads(ck[ck.index("{"):])
    at_tcm = [x for x in m1.got if x[0] not in T.TCM_IDS]
    at_car = [x for x in m0.got if x[0] in T.TCM_IDS]
    ok = (p.returncode == 0 and rep["PASS"] and rep["IDLE_READY"] and len(at_car) == len(tcm.sent)
          and T.is_suffix(at_tcm, car.sent))
    out.append(("C2 forward command + check", ok, "car sent %d -> TCM got %d | TCM sent %d -> car got %d | check %s" % (
        len(car.sent), len(at_tcm), len(tcm.sent), len(at_car),
        {k: rep[k] for k in ("PASS", "IDLE_READY", "lost_frames", "delay_p99_ms", "delay_max_ms")})))

    # C3: listen sends nothing
    m0, m1 = S.Mon("vcan0"), S.Mon("vcan1")
    m0.start()
    m1.start()
    car, tcm = S.Node("vcan0", car_f[:5000]), S.Node("vcan1", tcm_f[:1500])
    p = subprocess.Popen(GW + ["listen", "--duration", "5", "--no-beep"], stdin=subprocess.DEVNULL,
                         stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, cwd=HERE)
    time.sleep(1.0)
    car.start()
    tcm.start()
    txt, _ = p.communicate(timeout=30)
    m0.running = m1.running = False
    m0.join()
    m1.join()
    leaked = [x for x in m1.got if x[0] not in T.TCM_IDS] + [x for x in m0.got if x[0] in T.TCM_IDS]
    s = json.loads(txt[txt.rindex("{", 0, txt.rindex('"car_rx"')):txt.rindex("}") + 1])
    ok = p.returncode == 0 and not leaked and s["into_tcm"] == 0 and s["into_car"] == 0 and s["car_rx"] > 0
    out.append(("C3 listen command sends nothing", ok, "heard car %d tcm %d, sent 0, leaked %d" % (
        s["car_rx"], s["tcm_rx"], len(leaked))))

    allok = True
    for name, ok, detail in out:
        print("== %s ==\n  %s\n  RESULT: %s" % (name, detail, "PASS" if ok else "FAIL"))
        allok &= ok
    print("\nALL PASS" if allok else "\nSOME FAILED")
    return 0 if allok else 1


if __name__ == "__main__":
    sys.exit(main())
