#!/usr/bin/env python3
"""
Forester XT Laptop Gateway - simple window for gateway.py (Linux).

Big buttons for: Listen (safe), Bench test, FORWARD, STOP, Check last run, and the two
self-tests. forward / bench / the vcan self-test ask for the laptop password in a normal
pop-up (sudo). Every safety step of gateway.py stays: the window only types the same
answers a person would type in the terminal, after the person ticks the same checklist.
"""
import glob
import json
import os
import signal
import subprocess
import sys
import threading
import time

import gi

gi.require_version("Gtk", "4.0")
from gi.repository import GLib, Gtk  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import gateway as G  # noqa: E402

PY = sys.executable or "/usr/bin/python3"
GW = os.path.join(HERE, "gateway.py")
LOGS = os.path.join(HERE, "logs")
CAPS = os.path.expanduser("~/car/logs/can")
DEFAULT_BENCH = os.path.join(CAPS, "candump-20261211-000703_datalog.log")

CSS = b"""
.big { font-size: 18px; padding: 10px 14px; }
.status { font-size: 20px; font-weight: bold; padding: 10px; border-radius: 8px; }
.ok { background: #1f7a3a; color: white; }
.idle { background: #4a4a4a; color: white; }
.warn { background: #b06a00; color: white; }
.alarm { background: #b3001b; color: white; }
.fwd { background: #b3001b; color: white; font-weight: bold; }
.stop { background: #222; color: #ffcc00; font-weight: bold; font-size: 22px; }
.mono { font-family: monospace; font-size: 12px; }
"""


class App(Gtk.Application):
    def __init__(self):
        super().__init__(application_id="local.forester.gateway")
        self.proc = None
        self.mode = None
        self.last_alarm_t = 0

    # ------------------------------------------------------------------ layout
    def do_activate(self):
        prov = Gtk.CssProvider()
        prov.load_from_data(CSS)
        from gi.repository import Gdk
        Gtk.StyleContext.add_provider_for_display(Gdk.Display.get_default(), prov, 800)

        self.win = Gtk.ApplicationWindow(application=self, title="Forester XT - Laptop Gateway")
        self.win.set_default_size(980, 720)
        root = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=10)
        for m in ("top", "bottom", "start", "end"):
            getattr(root, "set_margin_" + m)(14)
        self.win.set_child(root)

        self.status = Gtk.Label(label="Idle - nothing running", xalign=0)
        self.status.add_css_class("status")
        self.status.add_css_class("idle")
        root.append(self.status)

        # adapters
        fr = Gtk.Frame(label=" Adapters ")
        ab = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=6)
        for m in ("top", "bottom", "start", "end"):
            getattr(ab, "set_margin_" + m)(8)
        fr.set_child(ab)
        self.adapters = Gtk.Label(xalign=0)
        self.adapters.add_css_class("mono")
        ab.append(self.adapters)
        row = Gtk.Box(spacing=8)
        row.append(Gtk.Label(label="CAR side (OBD port):"))
        self.dd_car = Gtk.DropDown.new_from_strings(["-"])
        row.append(self.dd_car)
        row.append(Gtk.Label(label="   TCM side:"))
        self.dd_tcm = Gtk.DropDown.new_from_strings(["-"])
        row.append(self.dd_tcm)
        b = Gtk.Button(label="Save sides")
        b.connect("clicked", self.on_save)
        row.append(b)
        ab.append(row)
        root.append(fr)

        # buttons
        grid = Gtk.Grid(column_spacing=10, row_spacing=10)
        self.b_listen = self._btn("1. LISTEN (safe, sends nothing)", self.on_listen)
        self.b_bench = self._btn("2. BENCH TEST (adapters wired together, no car)", self.on_bench)
        self.b_fwd = self._btn("3. FORWARD (car <-> laptop <-> TCM)", self.on_forward, "fwd")
        self.b_stop = self._btn("STOP", self.on_stop, "stop")
        self.b_check = self._btn("Check last run", self.on_check)
        self.b_t1 = self._btn("Self-test (no hardware, ~4 min)", self.on_selftest)
        self.b_t2 = self._btn("Self-test on virtual CAN (~2 min)", self.on_vcantest)
        grid.attach(self.b_listen, 0, 0, 1, 1)
        grid.attach(self.b_bench, 1, 0, 1, 1)
        grid.attach(self.b_fwd, 0, 1, 1, 1)
        grid.attach(self.b_stop, 1, 1, 1, 1)
        grid.attach(self.b_check, 0, 2, 1, 1)
        tb = Gtk.Box(spacing=10, homogeneous=True)
        tb.append(self.b_t1)
        tb.append(self.b_t2)
        grid.attach(tb, 1, 2, 1, 1)
        grid.set_column_homogeneous(True)
        root.append(grid)

        rule = Gtk.Label(xalign=0, wrap=True, label=(
            "Any beep, light or odd noise: FLIP THE SWITCH TO STOCK FIRST, then press STOP.   "
            "Never drive on the rig. Engine runs only with the owner's go-ahead and a hand on the switch."))
        root.append(rule)

        sw = Gtk.ScrolledWindow(vexpand=True)
        self.tv = Gtk.TextView(editable=False, monospace=True, cursor_visible=False)
        self.buf = self.tv.get_buffer()
        sw.set_child(self.tv)
        self.sw = sw
        root.append(sw)

        self.win.connect("close-request", self.on_close)
        self.refresh_adapters()
        GLib.timeout_add_seconds(2, self.refresh_adapters)
        self.set_running(False)
        self.win.present()
        self.log("Laptop Gateway (Linux). Pick the CAR and TCM adapters, press Save sides, then LISTEN.")

    def _btn(self, text, cb, css="big"):
        b = Gtk.Button(label=text)
        b.add_css_class("big")
        if css != "big":
            b.add_css_class(css)
        b.connect("clicked", cb)
        return b

    # ------------------------------------------------------------------ helpers
    def log(self, text):
        end = self.buf.get_end_iter()
        self.buf.insert(end, text + "\n")
        if self.buf.get_line_count() > 3000:
            r = self.buf.get_iter_at_line(1000)
            self.buf.delete(self.buf.get_start_iter(), r[1] if isinstance(r, tuple) else r)
        adj = self.sw.get_vadjustment()
        GLib.idle_add(lambda: adj.set_value(adj.get_upper()) or False)

    def set_status(self, text, kind):
        self.status.set_label(text)
        for c in ("ok", "idle", "warn", "alarm"):
            self.status.remove_css_class(c)
        self.status.add_css_class(kind)

    def set_running(self, running):
        for b in (self.b_listen, self.b_bench, self.b_fwd, self.b_check, self.b_t1, self.b_t2):
            b.set_sensitive(not running)
        self.b_stop.set_sensitive(running)

    def beep(self, long=False):
        """Alarm sound. Never raises: a missing player must not stop the app."""
        G._beep(long)

    def config(self):
        try:
            with open(G.CONFIG) as f:
                return json.load(f)
        except (OSError, ValueError):
            return {}

    def refresh_adapters(self):
        devs = G.scan_interfaces()
        cfg = self.config()
        lines, serials = [], []
        for iface, serial, driver, _usb in devs:
            st = G.link_state(iface)
            mode = "-" if not st else "%s  %s  %s" % ("UP" if st[0] else "DOWN",
                                                     "LISTEN-ONLY" if st[1] else "NORMAL (can send)", st[2] or "")
            side = "CAR" if serial == cfg.get("car") else "TCM" if serial == cfg.get("tcm") else "   "
            lines.append("%s  %-6s serial %-26s %-8s %s" % (side, iface, serial, driver, mode))
            if driver != "virtual":
                serials.append(serial)
        if not lines:
            lines = ["No CAN adapters plugged in."]
        missing = [s for s in ("car", "tcm") if cfg.get(s) and cfg[s] not in serials]
        if missing:
            lines.append("Saved but NOT plugged in: " + ", ".join("%s (%s)" % (m.upper(), cfg[m]) for m in missing))
        self.adapters.set_label("\n".join(lines))
        opts = ["-"] + serials
        for dd, key in ((self.dd_car, "car"), (self.dd_tcm, "tcm")):
            cur = [dd.get_model().get_string(i) for i in range(dd.get_model().get_n_items())]
            if cur != opts and not self.proc:
                dd.set_model(Gtk.StringList.new(opts))
                if cfg.get(key) in opts:
                    dd.set_selected(opts.index(cfg[key]))
        return True

    def ask(self, title, text, checks=(), typed=None, on_yes=None, yes="Start"):
        d = Gtk.Window(title=title, transient_for=self.win, modal=True)
        d.set_default_size(620, -1)
        box = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=10)
        for m in ("top", "bottom", "start", "end"):
            getattr(box, "set_margin_" + m)(16)
        d.set_child(box)
        lab = Gtk.Label(label=text, xalign=0, wrap=True)
        box.append(lab)
        cbs = []
        for c in checks:
            cb = Gtk.CheckButton(label=c)
            box.append(cb)
            cbs.append(cb)
        ent = None
        if typed:
            box.append(Gtk.Label(label='Type %s to confirm:' % typed, xalign=0))
            ent = Gtk.Entry()
            box.append(ent)
        row = Gtk.Box(spacing=10, halign=Gtk.Align.END)
        bn = Gtk.Button(label="Cancel")
        by = Gtk.Button(label=yes)
        by.add_css_class("big")
        row.append(bn)
        row.append(by)
        box.append(row)

        def upd(*_a):
            ok = all(c.get_active() for c in cbs) and (ent is None or ent.get_text().strip() == typed)
            by.set_sensitive(ok)
        for c in cbs:
            c.connect("toggled", upd)
        if ent:
            ent.connect("changed", upd)
        upd()
        bn.connect("clicked", lambda *_: d.destroy())

        def yes_cb(*_a):
            d.destroy()
            if on_yes:
                on_yes()
        by.connect("clicked", yes_cb)
        d.present()

    # ------------------------------------------------------------------ run gateway.py
    def start(self, mode, args, root=False, stdin_lines=()):
        cmd = [PY, "-u", GW] + args if mode != "selftest" and mode != "vcantest" else [PY, "-u"] + args
        env = None
        if root:   # sudo asks for the password in a small window (askpass.sh); the app never sees it
            cmd = ["sudo", "-A", "/usr/bin/env", "PYTHONUNBUFFERED=1"] + cmd
            env = dict(os.environ, SUDO_ASKPASS=os.path.join(HERE, "askpass.sh"))
        self.log("\n>>> %s" % " ".join(cmd))
        try:
            self.proc = subprocess.Popen(cmd, stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                                         text=True, bufsize=1, cwd=HERE, env=env)
        except OSError as e:
            self.log("Could not start: %s" % e)
            return
        self.mode = mode
        self.set_running(True)
        for line in stdin_lines:
            self.proc.stdin.write(line + "\n")
        self.proc.stdin.flush()
        self.set_status({"listen": "LISTENING - adapters listen-only, nothing is sent",
                         "forward": "STARTING FORWARD - enter the password if asked",
                         "bench": "BENCH TEST running - adapters wired to each other only",
                         "selftest": "Self-test running (no hardware) ...",
                         "vcantest": "Virtual-CAN self-test running ..."}[mode],
                        "warn" if mode == "forward" else "ok")
        threading.Thread(target=self.reader, args=(self.proc,), daemon=True).start()

    def reader(self, proc):
        for line in proc.stdout:
            GLib.idle_add(self.on_line, line.rstrip("\n"))
        rc = proc.wait()
        GLib.idle_add(self.on_exit, rc)

    def on_line(self, line):
        self.log(line)
        if "!!!" in line or "ALARM" in line or "FATAL" in line:
            self.set_status(line.strip(" !"), "alarm")
            if time.time() - self.last_alarm_t > 1.0:
                self.beep(long="FLIP" in line or "FATAL" in line or "STOPPED" in line)
                self.last_alarm_t = time.time()
        elif line.endswith("[OK]"):
            if self.mode == "forward":
                self.set_status("FORWARDING  " + line[:-4].split("  ", 1)[-1], "ok")
            else:
                self.set_status("LISTENING  " + line[:-4].split("  ", 1)[-1], "ok")
        elif "Now flip the bypass switch to LAPTOP" in line:
            self.set_status("FORWARDING - now flip the bypass switch to LAPTOP", "warn")
        elif line.strip() in ("ALL PASS",):
            self.set_status("Self-test: ALL PASS", "ok")
        elif line.strip() == "SOME FAILED":
            self.set_status("Self-test: SOME FAILED - see the text below", "alarm")
        return False

    def on_exit(self, rc):
        mode, self.proc, self.mode = self.mode, None, None
        self.set_running(False)
        self.log("<<< finished (exit code %s)" % rc)
        if mode == "forward":
            self.set_status("FORWARDING STOPPED - the switch must be on STOCK", "alarm")
            self.beep(long=True)
            last = self.last_run()
            if last:
                self.log("Checking the run ...")
                self.run_check(last)
        elif mode in ("listen", "bench") and not self.status.get_css_classes().count("alarm"):
            self.set_status("Idle - %s finished" % mode, "idle")
        elif rc == 126 or rc == 127:
            self.set_status("Not started (password cancelled?)", "idle")
        return False

    # ------------------------------------------------------------------ buttons
    def on_save(self, *_a):
        car = self.dd_car.get_model().get_string(self.dd_car.get_selected())
        tcm = self.dd_tcm.get_model().get_string(self.dd_tcm.get_selected())
        if car == "-" or tcm == "-" or car == tcm:
            self.log("Pick two DIFFERENT adapters: one CAR, one TCM.")
            return
        with open(G.CONFIG, "w") as f:
            json.dump({"car": car, "tcm": tcm}, f, indent=2)
        self.log("Saved: CAR = %s, TCM = %s" % (car, tcm))
        self.refresh_adapters()

    def need_config(self):
        c = self.config()
        if not c.get("car") or not c.get("tcm"):
            self.log("First pick the CAR and TCM adapters and press Save sides (needs both adapters plugged in).")
            return False
        return True

    def on_listen(self, *_a):
        if self.need_config():
            self.start("listen", ["listen", "--no-beep"])

    def on_bench(self, *_a):
        if not self.need_config():
            return
        cap = DEFAULT_BENCH

        def go():
            self.start("bench", ["bench", "--capture", cap, "--seconds", "600"], stdin_lines=["BENCH"])
        self.ask("Bench test", "BENCH TEST: 600 s replay of %s.\nThe laptop will SEND on both adapters." %
                 os.path.basename(cap),
                 checks=["The two adapters are wired ONLY to each other: H-H, L-L, GND-GND",
                         "Both 120 ohm terminators are ON",
                         "NOTHING is connected to the car"],
                 on_yes=go, yes="Start bench test")

    def on_forward(self, *_a):
        if not self.need_config():
            return

        def go():
            self.start("forward", ["forward", "--no-beep"], stdin_lines=["FORWARD"])
        self.ask("FORWARD - the laptop will SEND to the car and the TCM",
                 "FORWARD copies every frame between the car and the TCM.\nTick every line, then type FORWARD.",
                 checks=["The bench test PASSED on these two adapters",
                         "The bypass switch is on STOCK right now (flip it to LAPTOP after it starts)",
                         "TCM-side terminator ON, car-side terminator OFF",
                         "Laptop charged or on mains, lid open; RomRaider and candump are closed",
                         "Key ON, ENGINE OFF (engine only with the owner's go-ahead + a hand on the switch)",
                         "Any beep: I flip the switch to STOCK FIRST, then press STOP"],
                 typed="FORWARD", on_yes=go, yes="Start forwarding")

    def on_stop(self, *_a):
        if not self.proc:
            return
        if self.mode == "forward":
            def stop_fwd():
                try:
                    self.proc.stdin.write("q\ny\n")
                    self.proc.stdin.flush()
                except (OSError, AttributeError):
                    pass
            self.ask("Stop forwarding", "Is the bypass switch on STOCK?",
                     checks=["Yes, the switch is on STOCK"], on_yes=stop_fwd, yes="Stop forwarding")
        elif self.mode == "listen":
            self.proc.stdin.write("q\n")
            self.proc.stdin.flush()
        else:
            try:
                self.proc.send_signal(signal.SIGINT)
            except (PermissionError, ProcessLookupError):
                self.log("This one stops by itself when it is done.")

    def last_run(self):
        runs = sorted(glob.glob(os.path.join(LOGS, "gw-*-forward.events.txt")))
        return runs[-1][:-len(".events.txt")] if runs else None

    def run_check(self, base):
        try:
            rep = G.check_run(base)
        except Exception as e:  # noqa: BLE001
            self.log("Check failed: %s" % e)
            return
        self.log(json.dumps(rep, indent=2))
        if rep.get("PASS"):
            self.set_status("Last run: PASS%s" % ("  +  IDLE_READY" if rep.get("IDLE_READY") else ""), "ok")
        else:
            self.set_status("Last run: FAIL - see the report below", "alarm")

    def on_check(self, *_a):
        last = self.last_run()
        if not last:
            self.log("No forward run found yet in %s" % LOGS)
            return
        self.log("Checking %s" % last)
        self.run_check(last)

    def on_selftest(self, *_a):
        self.start("selftest", [os.path.join(HERE, "test_gateway.py")])

    def on_vcantest(self, *_a):
        self.start("vcantest", [os.path.join(HERE, "test_socketcan.py")])

    def on_close(self, *_a):
        if self.proc and self.mode == "forward":
            self.log("Forwarding is running: press STOP (switch on STOCK first) before closing.")
            return True
        if self.proc:
            try:
                self.proc.stdin.write("q\n")
                self.proc.stdin.flush()
            except OSError:
                pass
        return False


if __name__ == "__main__":
    App().run([])
