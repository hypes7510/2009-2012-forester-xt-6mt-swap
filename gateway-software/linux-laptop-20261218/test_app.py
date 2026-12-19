"""
Presses the real buttons of gateway_app.py on vcan0 (car) / vcan1 (TCM) and reads the status bar.
  A1. FORWARD dialog: the Start button stays OFF until every box is ticked AND FORWARD is typed.
  A2. BENCH (30 s, vcan0+vcan1 wired with cangw) -> log shows "PASS": true.
  A3. FORWARD with car + TCM nodes, STOP (switch-on-STOCK confirm) -> automatic check -> "Last run: PASS".
  A4. LISTEN, then STOP -> idle, nothing sent.
  A5. Check last run button -> PASS.
"""
import os
import subprocess
import sys
import threading
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import gi  # noqa: E402

gi.require_version("Gtk", "4.0")
from gi.repository import GLib, Gtk  # noqa: E402

import gateway as G  # noqa: E402
import gateway_app as A  # noqa: E402
import test_gateway as T  # noqa: E402
import test_socketcan as S  # noqa: E402

results = []
dialogs = []
orig_ask = A.App.ask
orig_start = A.App.start


def ask_spy(self, title, text, checks=(), typed=None, on_yes=None, yes="Start"):
    before = set(Gtk.Window.list_toplevels())
    orig_ask(self, title, text, checks, typed, on_yes, yes)
    new = [w for w in Gtk.Window.list_toplevels() if w not in before]
    dialogs.append((title, new[0] if new else None))


def start_spy(self, mode, args, root=False, stdin_lines=()):
    args = ["30" if a == "600" else a for a in args]          # bench: 30 s instead of 600 s in the test
    orig_start(self, mode, args, root, stdin_lines)


A.App.ask = ask_spy
A.App.start = start_spy


def walk(w):
    yield w
    c = w.get_first_child()
    while c is not None:
        yield from walk(c)
        c = c.get_next_sibling()


def widgets(win, cls):
    return [w for w in walk(win) if isinstance(w, cls)]


def answer(win, tick=True, text=None, press=True):
    """Tick boxes / type text in a dialog, report whether the Start button is enabled, press it."""
    for cb in widgets(win, Gtk.CheckButton):
        cb.set_active(tick)
    for e in widgets(win, Gtk.Entry):
        e.set_text(text or "")
    yes = [b for b in widgets(win, Gtk.Button) if b.get_label() not in (None, "Cancel")][-1]
    enabled = yes.get_sensitive()
    if press and enabled:
        yes.emit("clicked")
    return enabled


def status(app):
    return app.status.get_label()


def text(app):
    b = app.buf
    return b.get_text(b.get_start_iter(), b.get_end_iter(), False)


def script(app):
    """Generator: yields seconds to wait between steps."""
    frames = G.load_capture(T.C000703, 25)
    car_f = [f for f in frames if f[1] not in T.TCM_IDS]
    tcm_f = [f for f in frames if f[1] in T.TCM_IDS]
    yield 1

    # A1 forward dialog gating
    app.on_forward()
    yield 0.3
    title, d = dialogs[-1]
    e1 = answer(d, tick=False, text="", press=False)
    e2 = answer(d, tick=True, text="", press=False)
    e3 = answer(d, tick=True, text="forward", press=False)
    e4 = answer(d, tick=True, text="FORWARD", press=False)
    d.destroy()
    results.append(("A1 FORWARD start button locked until all ticked + FORWARD typed",
                    (not e1 and not e2 and not e3 and e4), "untick:%s ticked:%s lowercase:%s ok:%s" % (e1, e2, e3, e4)))
    yield 0.3

    # A2 bench, adapters 'wired' with cangw
    subprocess.run(["sudo", "-n", "cangw", "-A", "-s", "vcan0", "-d", "vcan1", "-e"])
    subprocess.run(["sudo", "-n", "cangw", "-A", "-s", "vcan1", "-d", "vcan0", "-e"])
    app.on_bench()
    yield 0.3
    answer(dialogs[-1][1])
    while app.proc:
        yield 1
    subprocess.run(["sudo", "-n", "cangw", "-F"])
    t = text(app)
    results.append(("A2 BENCH button (30 s, wired vcan)", '"PASS": true' in t.split("bench")[-1],
                    status(app)))
    yield 0.5

    # A3 forward with nodes, then STOP
    m0, m1 = S.Mon("vcan0"), S.Mon("vcan1")
    m0.start()
    m1.start()
    app.on_forward()
    yield 0.3
    answer(dialogs[-1][1], text="FORWARD")
    yield 2
    car, tcm = S.Node("vcan0", car_f), S.Node("vcan1", tcm_f)
    car.start()
    tcm.start()
    seen_fwd = False
    while car.is_alive() or tcm.is_alive():
        seen_fwd |= status(app).startswith("FORWARDING")
        yield 1
    yield 1
    app.on_stop()
    yield 0.3
    answer(dialogs[-1][1])
    while app.proc:
        yield 0.5
    yield 1
    m0.running = m1.running = False
    at_car = [x for x in m0.got if x[0] in T.TCM_IDS]
    results.append(("A3 FORWARD + STOP + automatic check", seen_fwd and status(app).startswith("Last run: PASS")
                    and len(at_car) == len(tcm.sent),
                    "%s | TCM sent %d -> car got %d" % (status(app), len(tcm.sent), len(at_car))))

    # A4 listen + stop
    app.on_listen()
    yield 3
    lst = status(app)
    app.on_stop()
    while app.proc:
        yield 0.5
    results.append(("A4 LISTEN + STOP", lst.startswith("LISTENING") and status(app).startswith("Idle"),
                    "%s -> %s" % (lst, status(app))))

    # A5 check button
    app.on_check()
    yield 0.5
    results.append(("A5 Check last run button", status(app).startswith("Last run: PASS"), status(app)))
    app.quit()


def main():
    app = A.App()

    def kick():
        gen = script(app)

        def step():
            try:
                d = next(gen)
            except StopIteration:
                return False
            GLib.timeout_add(int(d * 1000), step)
            return False
        GLib.timeout_add(500, step)
        return False

    app.connect("activate", lambda *_: GLib.idle_add(kick))
    app.run([])
    allok = True
    for name, ok, detail in results:
        print("== %s ==\n  %s\n  RESULT: %s" % (name, detail, "PASS" if ok else "FAIL"))
        allok &= ok
    print("\nALL PASS" if allok and len(results) == 5 else "\nSOME FAILED")
    return 0 if allok else 1


if __name__ == "__main__":
    sys.exit(main())
