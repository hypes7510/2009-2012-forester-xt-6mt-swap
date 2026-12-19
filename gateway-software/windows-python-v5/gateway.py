#!/usr/bin/env python3
"""
Laptop CAN gateway: the laptop does the gateway box's job.

    CAR bus (ECM, ABS, cluster) -- adapter "car" --+
                                                   LAPTOP: copies every frame both ways
    TCM ----------------------- adapter "tcm" -----+

Rules this program keeps, always:
  * It never makes up or changes a frame. Every frame it sends onto the car or the TCM is a
    byte-for-byte copy of a frame it just received on the other side. Error frames are never
    forwarded. (The separate "bench" command replays a capture, and refuses to run if it
    hears any traffic it did not send, i.e. if it is plugged into a real car.)
  * 500 kbit/s only. There is no option to change it.
  * "listen" starts both adapters in hardware listen-only: they cannot send anything, not even
    an acknowledge. It refuses to start if an adapter does not support listen-only.
  * Nothing is forwarded INTO a side until that side has been heard within the last 100 ms, and
    the adapter's transmit queue is flushed (adapter restarted) every time a side is heard again.
    So frames queued while the switch was on STOCK never reach the TCM late.
  * Any lost frame (TX queue full, adapter RX overflow), error-passive, bus-off, a silent side
    or a lost adapter -> alarm + beep. If an adapter disappears, forwarding stops.

Commands
  python gateway.py list                              show adapters and serial numbers
  python gateway.py setup --car SERIAL --tcm SERIAL   remember which adapter is which side
  python gateway.py bench --capture FILE              BENCH ONLY: the two adapters wired to each other
  python gateway.py listen                            both adapters listen-only, nothing is sent
  python gateway.py forward                           forward both ways (bypass switch on LAPTOP)
  python gateway.py check LOGBASE                     pass/fail report for a finished run
Keys while running: q = stop (asks first), Ctrl+C = stop now.
"""
import argparse
import collections
import datetime
import json
import os
import re
import struct
import sys
import threading
import time

BITRATE = 500_000            # the car's high-speed CAN. Never change.
CAN_EFF_FLAG = 0x80000000
CAN_RTR_FLAG = 0x40000000
CAN_ERR_FLAG = 0x20000000
NONE_ECHO = 0xFFFFFFFF

TX_SLOTS = 10                # echo ids 0..9 (the Linux gs_usb driver's TX slot count; safe for every firmware)
BACKLOG_MAX = 300            # frames waiting for a free TX slot (in order); more than this = lost + alarm
HEARD_S = 0.10               # a side counts as "present" if heard within this (TCM sends every 10 ms)
STALE_S = 0.25               # a sent frame not echoed after this = nobody acknowledged it
SILENT_S = 0.5               # alarm: one side quiet this long while the other talks
LAT_ALARM_MS = 20.0
TCM_IDS = (0x420, 0x421, 0x422)   # the TCM's own frames (100/s each, from the TCM-in captures)

# error frame: class bits in the id, controller detail in data[1] (Linux can/error.h)
ERR_CLASS = {0x1: "tx-timeout", 0x2: "lost-arbitration", 0x4: "controller", 0x8: "protocol",
             0x10: "transceiver", 0x20: "no-ACK", 0x40: "BUS-OFF", 0x80: "bus-error", 0x100: "restarted"}
CTRL_RX_OVERFLOW, CTRL_TX_OVERFLOW = 0x01, 0x02
CTRL_RX_PASSIVE, CTRL_TX_PASSIVE = 0x10, 0x20

HERE = os.path.dirname(os.path.abspath(__file__))
CONFIG = os.path.join(HERE, "config.json")


class PortError(Exception):
    pass


class Frame:
    __slots__ = ("can_id", "dlc", "data", "t_wall", "t_mono")

    def __init__(self, can_id, dlc, data, t_wall=None, t_mono=None):
        self.can_id = can_id
        self.dlc = dlc
        self.data = bytes(data)
        self.t_wall = time.time() if t_wall is None else t_wall
        self.t_mono = time.perf_counter() if t_mono is None else t_mono

    arb_id = property(lambda s: s.can_id & 0x1FFFFFFF)
    is_ext = property(lambda s: bool(s.can_id & CAN_EFF_FLAG))
    is_rtr = property(lambda s: bool(s.can_id & CAN_RTR_FLAG))
    is_err = property(lambda s: bool(s.can_id & CAN_ERR_FLAG))

    def candump_id(self):
        return ("%08X" % self.arb_id) if self.is_ext else ("%03X" % self.arb_id)

    def candump(self):
        return "%s#%s" % (self.candump_id(), "R" if self.is_rtr else self.data.hex().upper())


# --------------------------------------------------------------------------- adapters

def _usb_modules():
    """pyusb + gs_usb, with the libusb DLL from the libusb-package wheel on Windows."""
    try:
        import libusb_package
        p = libusb_package.get_library_path()
        if p:
            d = os.path.dirname(str(p))
            os.environ["PATH"] = d + os.pathsep + os.environ.get("PATH", "")
            if hasattr(os, "add_dll_directory"):
                os.add_dll_directory(d)
    except ImportError:
        pass
    import usb.core
    from gs_usb.gs_usb import GsUsb
    from gs_usb.gs_usb_frame import GsUsbFrame
    from gs_usb import constants as C
    return usb.core, GsUsb, GsUsbFrame, C


class GsUsbPort:
    """candleLight / CANable-candleLight (gs_usb) adapter, chosen by serial number.
    gs_usb.start() already masks the requested flags with the adapter's capabilities, so
    HW timestamps are only used if supported; frame size follows the flags actually set."""

    def __init__(self, name, serial):
        self.name, self.serial = name, serial
        self.dev = None
        self.listen_only = True

    @staticmethod
    def scan():
        _, GsUsb, _, _ = _usb_modules()
        out = []
        for d in GsUsb.scan():
            try:
                out.append((d.serial_number, str(d)))
            except Exception as e:  # noqa: BLE001
                out.append(("?", "unreadable (%s)" % e))
        return out

    def _start(self):
        _, _, _, C = self._mods
        want = C.GS_CAN_MODE_HW_TIMESTAMP | (C.GS_CAN_MODE_LISTEN_ONLY if self.listen_only else C.GS_CAN_MODE_NORMAL)
        if not self.dev.set_bitrate(BITRATE):
            raise PortError("%s adapter refused 500 kbit/s" % self.name)
        self.dev.start(want)
        flags = self.dev.device_flags
        if self.listen_only and not (flags & C.GS_CAN_MODE_LISTEN_ONLY):
            self.dev.stop()
            raise PortError("%s adapter does not support listen-only; refusing to start" % self.name)
        self._hw = bool(flags & C.GS_CAN_MODE_HW_TIMESTAMP)
        self._size = 24 if self._hw else 20

    def open(self, listen_only):
        self._mods = _usb_modules()
        usbcore, GsUsb, self._Frame, _ = self._mods
        self._usbcore = usbcore
        devs = []
        for _attempt in range(5):                  # Windows sometimes fails one string read ("no langid"): retry
            devs = []
            for d in GsUsb.scan():
                try:
                    if d.serial_number == self.serial:
                        devs.append(d)
                except (ValueError, usbcore.USBError):
                    continue
            if devs:
                break
            time.sleep(0.3)
        if not devs:
            raise PortError("%s adapter %s not found (run: python gateway.py list)" % (self.name, self.serial))
        self.dev = devs[0]
        self.listen_only = listen_only
        self._start()

    def restart(self):
        """Reset the adapter: throws away every frame queued for transmit."""
        self.dev.stop()
        self._start()

    def read(self, timeout_s):
        try:
            raw = self.dev.gs_usb.read(0x81, self._size, max(1, int(timeout_s * 1000)))
        except self._usbcore.USBTimeoutError:
            return None
        except self._usbcore.USBError as e:
            raise PortError("%s adapter read failed (%s) - unplugged?" % (self.name, e))
        t_mono, t_wall = time.perf_counter(), time.time()
        f = self._Frame()
        self._Frame.unpack_into(f, bytes(raw), self._hw)
        if f.echo_id != NONE_ECHO:
            return ("echo", f.echo_id, t_mono)
        n = min(f.can_dlc, 8)
        return ("rx", Frame(f.can_id, f.can_dlc, bytes(f.data[:n]), t_wall, t_mono))

    def write(self, frame, echo_id):
        if self.listen_only:
            raise PortError("%s: write attempted in listen-only mode (blocked)" % self.name)
        g = self._Frame(can_id=frame.can_id, data=list(frame.data))
        g.can_dlc = frame.dlc
        g.echo_id = echo_id
        try:
            self.dev.send(g)
        except self._usbcore.USBError as e:
            raise PortError("%s adapter write failed (%s) - unplugged?" % (self.name, e))

    def close(self):
        if self.dev is not None:
            try:
                self.dev.stop()
            finally:
                try:                                   # release the USB handle so the adapter can be reopened
                    import usb.util
                    usb.util.dispose_resources(self.dev.gs_usb)
                except Exception:  # noqa: BLE001
                    pass
                self.dev = None


class SocketCanPort:
    """Linux: candleLight/CANable (gs_usb) adapters run by the kernel's gs_usb driver show up as
    SocketCAN interfaces (can0, can1, ...). The adapter is picked by its USB serial number (found
    through sysfs), so a renumbered canX can't swap CAR and TCM. A canX name is accepted too.

    - Bitrate and listen-only are set on the interface with `ip link` (needs root: run with sudo),
      then read back. Listen mode refuses to start unless the kernel reports listen-only ON.
    - TX completion ("echo"): the socket gets its own frames back flagged MSG_CONFIRM only after
      the frame really went out on the bus (CAN_RAW_RECV_OWN_MSGS). Matched in send order.
    - Frames sent by OTHER programs on this laptop (MSG_DONTROUTE without MSG_CONFIRM) are ignored.
    - Lost frames in the kernel socket buffer (SO_RXQ_OVFL) are reported as an RX-overflow error.
    - restart() takes the interface down and up: that throws away everything queued for transmit.
    """

    ARPHRD_CAN = 280
    SOL_CAN_RAW = 101
    CAN_RAW_ERR_FILTER = 2
    CAN_RAW_RECV_OWN_MSGS = 4
    SO_RXQ_OVFL = 40
    SO_RCVBUFFORCE = 33
    MSG_CONFIRM = 0x800
    MSG_DONTROUTE = 0x4
    FMT = "=IB3x8s"

    def __init__(self, name, serial, sock_factory=None, run_ip=None, sysfs="/sys/class/net"):
        self.name, self.serial = name, serial
        self.listen_only = True
        self.sock = None
        self.ifname = None
        self._sock_factory = sock_factory or self._real_socket
        self._run_ip = run_ip or self._real_ip
        self._sysfs = sysfs
        self._fifo = collections.deque()       # (echo_id, can_id, data) in send order
        self._ovfl = 0

    # ---- discovery
    @staticmethod
    def scan(sysfs="/sys/class/net"):
        out = []
        if not os.path.isdir(sysfs):
            return out
        for ifn in sorted(os.listdir(sysfs)):
            try:
                with open(os.path.join(sysfs, ifn, "type")) as f:
                    if int(f.read().strip()) != SocketCanPort.ARPHRD_CAN:
                        continue
            except (OSError, ValueError):
                continue
            serial, drv = "?", "?"
            dev = os.path.join(sysfs, ifn, "device")
            try:
                with open(os.path.join(os.path.realpath(dev), "..", "serial")) as f:
                    serial = f.read().strip()
            except OSError:
                pass
            try:
                drv = os.path.basename(os.path.realpath(os.path.join(dev, "driver")))
            except OSError:
                pass
            out.append((serial, "%s (driver %s)" % (ifn, drv)))
        return out

    def _resolve(self):
        if re.match(r"^v?can\d+$", self.serial):
            return self.serial
        for serial, desc in self.scan(self._sysfs):
            if serial == self.serial:
                return desc.split(" ")[0]
        raise PortError("%s adapter %s not found (run: sudo python3 gateway.py list)" % (self.name, self.serial))

    # ---- interface setup
    @staticmethod
    def _real_ip(args):
        import subprocess
        r = subprocess.run(["ip"] + args, capture_output=True, text=True, timeout=5)
        if r.returncode != 0:
            raise PortError("ip %s failed: %s" % (" ".join(args), (r.stderr or r.stdout).strip()))
        return r.stdout

    def _configure(self):
        ifn = self.ifname
        self._run_ip(["link", "set", "dev", ifn, "down"])
        self._run_ip(["link", "set", "dev", ifn, "type", "can", "bitrate", str(BITRATE),
                      "listen-only", "on" if self.listen_only else "off", "restart-ms", "0"])
        self._run_ip(["link", "set", "dev", ifn, "txqueuelen", "100"])
        self._run_ip(["link", "set", "dev", ifn, "up"])
        info = json.loads(self._run_ip(["-details", "-json", "link", "show", "dev", ifn]))[0]
        ld = info.get("linkinfo", {}).get("info_data", {})
        rate = ld.get("bittiming", {}).get("bitrate")
        lo = "LISTEN-ONLY" in (ld.get("ctrlmode") or [])
        if rate != BITRATE:
            raise PortError("%s (%s) is at %s bit/s, not 500000; refusing" % (self.name, ifn, rate))
        if self.listen_only and not lo:
            raise PortError("%s (%s) did not enter listen-only; refusing to start" % (self.name, ifn))
        if not self.listen_only and lo:
            raise PortError("%s (%s) is still listen-only; cannot forward" % (self.name, ifn))

    def _real_socket(self):
        import socket
        s = socket.socket(socket.PF_CAN, socket.SOCK_RAW, socket.CAN_RAW)
        s.setsockopt(self.SOL_CAN_RAW, self.CAN_RAW_RECV_OWN_MSGS, 1)
        s.setsockopt(self.SOL_CAN_RAW, self.CAN_RAW_ERR_FILTER, struct.pack("=I", 0x1FFFFFFF))
        s.setsockopt(socket.SOL_SOCKET, self.SO_RXQ_OVFL, 1)
        try:
            s.setsockopt(socket.SOL_SOCKET, self.SO_RCVBUFFORCE, 4 << 20)
        except OSError:
            s.setsockopt(socket.SOL_SOCKET, socket.SO_RCVBUF, 4 << 20)
        s.bind((self.ifname,))
        return s

    def open(self, listen_only):
        self.listen_only = listen_only
        self.ifname = self._resolve()
        self._configure()
        self.sock = self._sock_factory()
        self._fifo.clear()
        self._ovfl = 0

    def restart(self):
        """Interface down/up: drops every frame queued for transmit."""
        if self.sock is not None:
            self.sock.close()
        self._configure()
        self.sock = self._sock_factory()
        self._fifo.clear()
        self._ovfl = 0

    # ---- frames
    def read(self, timeout_s):
        import socket
        self.sock.settimeout(max(0.001, timeout_s))
        try:
            raw, anc, flags, _ = self.sock.recvmsg(16, getattr(socket, "CMSG_SPACE", lambda n: 64)(4))
        except socket.timeout:
            return None
        except OSError as e:
            raise PortError("%s adapter read failed (%s) - unplugged?" % (self.name, e))
        t_mono, t_wall = time.perf_counter(), time.time()
        for level, typ, val in anc:
            if level == socket.SOL_SOCKET and typ == self.SO_RXQ_OVFL and len(val) >= 4:
                n = struct.unpack("=I", val[:4])[0]
                if n != self._ovfl:
                    self._ovfl = n                 # kernel dropped frames: report as RX overflow
                    return ("rx", Frame(CAN_ERR_FLAG | 0x4, 8, bytes([0, CTRL_RX_OVERFLOW, 0, 0, 0, 0, 0, 0]),
                                        t_wall, t_mono))
        if len(raw) < 16:
            return None
        can_id, dlc, data = struct.unpack(self.FMT, raw[:16])
        if flags & self.MSG_CONFIRM:
            for i, (eid, cid, d) in enumerate(self._fifo):
                if cid == can_id and d == data[:len(d)]:
                    del self._fifo[i]
                    return ("echo", eid, t_mono)
            return None
        if flags & self.MSG_DONTROUTE:
            return None                            # sent by another program on this laptop: not from the bus
        n = min(dlc, 8)
        return ("rx", Frame(can_id, dlc, data[:n], t_wall, t_mono))

    def write(self, frame, echo_id):
        if self.listen_only:
            raise PortError("%s: write attempted in listen-only mode (blocked)" % self.name)
        pkt = struct.pack(self.FMT, frame.can_id, frame.dlc, frame.data.ljust(8, b"\x00"))
        try:
            self.sock.send(pkt)
        except OSError as e:
            raise PortError("%s adapter write failed (%s)" % (self.name, e))
        self._fifo.append((echo_id, frame.can_id, frame.data))

    def close(self):
        if self.sock is not None:
            self.sock.close()
            self.sock = None


def make_port(name, serial):
    """Linux -> SocketCAN (kernel gs_usb driver); Windows -> pyusb gs_usb."""
    if sys.platform.startswith("linux"):
        return SocketCanPort(name, serial)
    return GsUsbPort(name, serial)


def scan_ports():
    return SocketCanPort.scan() if sys.platform.startswith("linux") else GsUsbPort.scan()


class VirtualPort:
    """python-can virtual bus, for tests on a PC with no adapters. Emulates TX echoes."""

    def __init__(self, name, channel):
        self.name, self.channel = name, channel
        self.listen_only = True
        self._echo = collections.deque()

    def open(self, listen_only):
        import can
        self._can = can
        self.listen_only = listen_only
        self.bus = can.Bus(interface="virtual", channel=self.channel, receive_own_messages=False)

    def restart(self):
        self._echo.clear()

    def read(self, timeout_s):
        if self._echo:
            eid, t = self._echo.popleft()
            return ("echo", eid, t)
        m = self.bus.recv(min(timeout_s, 0.005))
        if m is None:
            return None
        cid = m.arbitration_id
        cid |= CAN_EFF_FLAG if m.is_extended_id else 0
        cid |= CAN_RTR_FLAG if m.is_remote_frame else 0
        cid |= CAN_ERR_FLAG if m.is_error_frame else 0
        return ("rx", Frame(cid, m.dlc, bytes(m.data)))

    def write(self, frame, echo_id):
        if self.listen_only:
            raise PortError("%s: write attempted in listen-only mode (blocked)" % self.name)
        self.bus.send(self._can.Message(arbitration_id=frame.arb_id, is_extended_id=frame.is_ext,
                                        is_remote_frame=frame.is_rtr, dlc=frame.dlc, data=frame.data))
        self._echo.append((echo_id, time.perf_counter()))

    def close(self):
        self.bus.shutdown()


# --------------------------------------------------------------------------- gateway

class Side:
    def __init__(self, name, port, logname):
        self.name, self.port, self.logname = name, port, logname
        self.lock = threading.Lock()          # guards port.write/restart, pending and free slots
        self.pending = {}                     # echo_id -> (t_mono, t_wall, frame) of frames sent INTO this side
        self.free = collections.deque(range(TX_SLOTS))
        self.backlog = collections.deque()    # (t_mono, frame) waiting for a TX slot, oldest first
        self.flush_req = False
        self.last_rx = None
        self.rx = self.tx = self.drops = self.gated = self.stale = self.flushes = 0
        self.errframes = self.overflows = 0
        self.passive = self.busoff = False
        self.lat = []
        self.rx_mark = self.drops_mark = self.overflow_mark = 0


class Gateway:
    def __init__(self, car_port, tcm_port, forward, log_dir=None, beep=True):
        self.car = Side("CAR", car_port, "can0")
        self.tcm = Side("TCM", tcm_port, "can1")
        self.forward = forward
        self.log_dir = log_dir
        self.beep = beep
        self.running = False
        self.fatal = None
        self.alarms = []
        self.lat_max_ms = 0.0
        self._lat_all = []
        self._log_lock = threading.Lock()
        self._log = self._ev = self._tx = None
        self.log_base = None
        self._threads = []

    # ---- logs: .log = candump of everything RECEIVED (can0 car, can1 TCM), same format as the
    #      other captures; .tx.csv = every forwarded frame with its delay; .events.txt = status/alarms
    def _open_logs(self):
        if not self.log_dir:
            return
        os.makedirs(self.log_dir, exist_ok=True)
        stamp = datetime.datetime.now().strftime("%Y%m%d-%H%M%S")
        self.log_base = os.path.join(self.log_dir, "gw-%s-%s" % (stamp, "forward" if self.forward else "listen"))
        self._log = open(self.log_base + ".log", "w", buffering=1 << 16)
        self._ev = open(self.log_base + ".events.txt", "w", buffering=1)
        if self.forward:
            self._tx = open(self.log_base + ".tx.csv", "w", buffering=1 << 16)
            self._tx.write("into,id,data,rx_wall,delay_ms\n")
        self._event("start mode=%s car=%s tcm=%s bitrate=%d" % (
            "FORWARD" if self.forward else "LISTEN", getattr(self.car.port, "serial", self.car.port.name),
            getattr(self.tcm.port, "serial", self.tcm.port.name), BITRATE))

    def _event(self, text):
        if self._ev:
            self._ev.write("%s %s\n" % (datetime.datetime.now().strftime("%H:%M:%S.%f")[:-3], text))

    def _alarm(self, text):
        self.alarms.append((time.time(), text))
        self._event("ALARM " + text)

    # ---- run
    def start(self):
        listen = not self.forward
        self.car.port.open(listen)
        try:
            self.tcm.port.open(listen)
        except Exception:
            self.car.port.close()
            raise
        self._open_logs()
        self.running = True
        self.t0 = time.perf_counter()
        for src, dst in ((self.car, self.tcm), (self.tcm, self.car)):
            th = threading.Thread(target=self._pump, args=(src, dst), daemon=True, name="pump-" + src.name)
            th.start()
            self._threads.append(th)

    def stop(self):
        self.running = False
        for th in self._threads:
            th.join(timeout=1.0)
        for s in (self.car, self.tcm):
            try:
                s.port.close()
            except Exception:  # noqa: BLE001
                pass
        self._event("stop " + json.dumps(self.summary()))
        for f in (self._log, self._ev, self._tx):
            if f:
                f.close()

    def _flush(self, side, why):
        """Restart this side's adapter (drops anything queued) and free its TX slots.
        Only ever called from the pump thread that reads this side."""
        with side.lock:
            side.port.restart()
            side.pending.clear()
            side.free = collections.deque(range(TX_SLOTS))
            side.backlog.clear()
            side.flushes += 1
            side.flush_req = False
        self._event("%s adapter flushed (%s)" % (side.name, why))

    def _pump(self, src, dst):
        """Read src. Echoes confirm frames we sent INTO src. New frames are copied INTO dst."""
        while self.running:
            try:
                if src.flush_req and self.forward:
                    self._flush(src, "requested")
                ev = src.port.read(0.02)
            except PortError as e:
                self._set_fatal(str(e))
                return
            if ev is None:
                continue
            if ev[0] == "echo":
                with src.lock:
                    item = src.pending.pop(ev[1], None)
                    if item is not None:
                        src.free.append(ev[1])
                    err = self._drain(src)
                if err:
                    self._set_fatal(err)
                    return
                if item is not None:
                    d = (ev[2] - item[0]) * 1000.0
                    src.lat.append(d)
                    if self._tx:
                        with self._log_lock:
                            self._tx.write("%s,%s,%s,%.6f,%.3f\n" % (src.name, item[2].candump_id(),
                                                                       item[2].data.hex().upper(), item[1], d))
                continue
            fr = ev[1]
            if fr.is_err:
                self._error_frame(src, fr)
                continue                                   # never forwarded
            now = fr.t_mono
            if self.forward and (src.last_rx is None or now - src.last_rx > HEARD_S):
                try:                                       # side (re)appeared: drop anything stale queued in it
                    self._flush(src, "side heard; resync, a frame or two during the reset is not forwarded")
                except PortError as e:
                    self._set_fatal(str(e))
                    return
            src.last_rx = now
            src.rx += 1
            if self._log:
                with self._log_lock:
                    self._log.write("(%.6f) %s %s\n" % (fr.t_wall, src.logname, fr.candump()))
            if not self.forward or self.fatal:
                continue
            if dst.last_rx is None or now - dst.last_rx > HEARD_S:
                dst.gated += 1                             # other side not present: hold, don't queue
                continue
            with dst.lock:
                dst.backlog.append((now, fr))
                if len(dst.backlog) > BACKLOG_MAX:
                    dst.backlog.popleft()
                    dst.drops += 1
                err = self._drain(dst)
            if err:
                self._set_fatal(err)
                return

    def _drain(self, side):
        """Send queued frames INTO side while TX slots are free. Caller holds side.lock.
        Order is kept; a frame that waited longer than STALE_S is dropped (counted as lost)."""
        if side.flush_req:                      # a flush is pending: send nothing until the adapter is reset
            return None
        now = time.perf_counter()
        while side.free and side.backlog:
            t, fr = side.backlog.popleft()
            if now - t > STALE_S:
                side.drops += 1
                continue
            eid = side.free.popleft()
            side.pending[eid] = (t, fr.t_wall, fr)
            try:
                side.port.write(fr, eid)                  # byte-for-byte copy
                side.tx += 1
            except PortError as e:
                side.pending.pop(eid, None)
                side.free.append(eid)
                return str(e)
        return None

    def _error_frame(self, side, fr):
        side.errframes += 1
        cls = fr.arb_id
        ctrl = fr.data[1] if len(fr.data) > 1 else 0
        if cls & 0x4:
            if ctrl & (CTRL_RX_OVERFLOW | CTRL_TX_OVERFLOW):
                side.overflows += 1
            if ctrl & (CTRL_RX_PASSIVE | CTRL_TX_PASSIVE):
                side.passive = True
        if cls & 0x40:
            side.busoff = True
        names = [n for b, n in ERR_CLASS.items() if cls & b]
        self._event("%s error frame %s %s ctrl=0x%02X" % (side.name, fr.candump(), "/".join(names), ctrl))

    def _set_fatal(self, text):
        if not self.fatal:
            self.fatal = text
            self._alarm("FATAL " + text)

    # ---- once per tick: housekeeping + status line
    def tick(self, interval):
        now = time.perf_counter()
        alarms = []
        if self.fatal:
            alarms.append("ADAPTER PROBLEM: %s -> FLIP THE SWITCH TO STOCK" % self.fatal)
        for s in (self.car, self.tcm):
            with s.lock:
                old = [k for k, v in s.pending.items() if now - v[0] > STALE_S]
                for k in old:
                    s.pending.pop(k, None)     # NOT returned to s.free: the adapter may still hold that
                                               # frame under this echo id. _flush() rebuilds the slots.
            s.stale += len(old)
            quiet = s.last_rx is None or now - s.last_rx > HEARD_S
            if old and self.forward:
                alarms.append("%s side did not acknowledge %d frames" % (s.name, len(old)))
                s.flush_req = True                         # its own pump restarts the adapter
            elif quiet and self.forward and s.pending:
                s.flush_req = True
            if s.drops != s.drops_mark:
                alarms.append("%d frames LOST into %s (TX slots full)" % (s.drops - s.drops_mark, s.name))
            if s.overflows != s.overflow_mark:
                alarms.append("%s adapter reported overflow (frames lost)" % s.name)
            if s.passive:
                alarms.append("%s adapter error-passive" % s.name)
                s.passive = False
            if s.busoff:
                alarms.append("%s adapter BUS-OFF" % s.name)
            s.drops_mark, s.overflow_mark = s.drops, s.overflows
        if self.forward and now - self.t0 > 1.0:
            for a, b in ((self.tcm, self.car), (self.car, self.tcm)):
                a_quiet = a.last_rx is None or now - a.last_rx > SILENT_S
                b_talks = b.last_rx is not None and now - b.last_rx < SILENT_S
                if a_quiet and b_talks:
                    alarms.append("%s side silent (switch position? %s awake? wiring?)" % (
                        a.name, "TCM" if a is self.tcm else "car"))
        lat = self.car.lat + self.tcm.lat
        self.car.lat, self.tcm.lat = [], []
        self._lat_all.extend(lat)
        lat.sort()
        lmax = lat[-1] if lat else 0.0
        lavg = sum(lat) / len(lat) if lat else 0.0
        lp99 = lat[max(0, int(len(lat) * 0.99) - 1)] if lat else 0.0
        self.lat_max_ms = max(self.lat_max_ms, lmax)
        if lmax > LAT_ALARM_MS:
            alarms.append("delay spike %.1f ms" % lmax)
        if self.forward:
            line = "%s  CAR->TCM %4d/s  TCM->CAR %4d/s  delay avg %.2f p99 %.2f max %.2f ms  lost %d  stale %d  held %d" % (
                datetime.datetime.now().strftime("%H:%M:%S"),
                (self.car.rx - self.car.rx_mark) / interval, (self.tcm.rx - self.tcm.rx_mark) / interval,
                lavg, lp99, lmax, self.car.drops + self.tcm.drops + self.car.overflows + self.tcm.overflows,
                self.car.stale + self.tcm.stale, self.car.gated + self.tcm.gated)
        else:
            line = "%s  CAR rx %4d/s  TCM rx %4d/s  errors car %d tcm %d  overflow %d" % (
                datetime.datetime.now().strftime("%H:%M:%S"),
                (self.car.rx - self.car.rx_mark) / interval, (self.tcm.rx - self.tcm.rx_mark) / interval,
                self.car.errframes, self.tcm.errframes, self.car.overflows + self.tcm.overflows)
        self.car.rx_mark, self.tcm.rx_mark = self.car.rx, self.tcm.rx
        for a in alarms:
            self._alarm(a)
        self._event("STATUS " + line)
        return line, alarms

    def summary(self):
        lat = sorted(self._lat_all)
        return {"car_rx": self.car.rx, "tcm_rx": self.tcm.rx, "into_tcm": self.tcm.tx, "into_car": self.car.tx,
                "lost": self.car.drops + self.tcm.drops, "overflows": self.car.overflows + self.tcm.overflows,
                "stale": self.car.stale + self.tcm.stale, "held": self.car.gated + self.tcm.gated,
                "flushes": self.car.flushes + self.tcm.flushes,
                "err_car": self.car.errframes, "err_tcm": self.tcm.errframes,
                "delay_avg_ms": round(sum(lat) / len(lat), 3) if lat else None,
                "delay_p99_ms": round(lat[max(0, int(len(lat) * 0.99) - 1)], 3) if lat else None,
                "delay_max_ms": round(self.lat_max_ms, 3), "fatal": self.fatal, "alarms": len(self.alarms)}


# --------------------------------------------------------------------------- bench test (no car!)

def load_capture(path, seconds=None, start=0.0):
    """Frames as (t, id, data), t from 0. start skips that many seconds of the capture first."""
    out, t0, tf = [], None, None
    with open(path) as f:
        for line in f:
            m = re.match(r"\((\d+\.\d+)\) \S+ ([0-9A-F]+)#([0-9A-F]*)", line)
            if not m or len(m.group(2)) > 3:
                continue
            t = float(m.group(1))
            tf = t if tf is None else tf
            if t - tf < start:
                continue
            t0 = t if t0 is None else t0
            if seconds and t - t0 > seconds:
                break
            out.append((t - t0, int(m.group(2), 16), bytes.fromhex(m.group(3))))
    return out


class Bench:
    """Two adapters wired directly to each other (H-H, L-L, GND, both terminators ON).
    'car' replays the capture's car frames, 'tcm' replays its TCM frames, at recorded timing, both
    at once. Each must receive exactly what the other sent. Proves echo ids, slots and USB
    throughput on the real adapters. Refuses to run if it hears traffic it did not send."""

    def __init__(self, car_port, tcm_port, frames, speed=1.0):
        self.ports = {"car": car_port, "tcm": tcm_port}
        self.plan = {"car": [f for f in frames if f[1] not in TCM_IDS],
                     "tcm": [f for f in frames if f[1] in TCM_IDS]}
        self.speed = speed
        self.got = {"car": [], "tcm": []}
        self.sent = {"car": [], "tcm": []}
        self.echoes = {"car": 0, "tcm": 0}
        self.slot_waits = {"car": 0, "tcm": 0}
        self.late_ms = {"car": 0.0, "tcm": 0.0}
        self.err = []
        self.running = False

    def probe_quiet(self, seconds=2.0):
        for p in self.ports.values():
            p.open(True)
        heard = 0
        t_end = time.time() + seconds
        while time.time() < t_end:
            for p in self.ports.values():
                ev = p.read(0.02)
                if ev and ev[0] == "rx":
                    heard += 1
        for p in self.ports.values():
            p.close()
        return heard

    def run(self):
        for p in self.ports.values():
            p.open(False)
        self.running = True
        slots = {k: threading.Semaphore(TX_SLOTS) for k in self.ports}
        free = {k: collections.deque(range(TX_SLOTS)) for k in self.ports}
        locks = {k: threading.Lock() for k in self.ports}
        t_start = time.perf_counter() + 0.5

        def reader(k):
            p = self.ports[k]
            while self.running:
                try:
                    ev = p.read(0.02)
                except PortError as e:
                    self.err.append(str(e))
                    return
                if ev is None:
                    continue
                if ev[0] == "echo":
                    with locks[k]:
                        free[k].append(ev[1])
                    slots[k].release()
                    self.echoes[k] += 1
                elif not ev[1].is_err:
                    self.got[k].append((ev[1].arb_id, ev[1].data))

        def sender(k):
            p = self.ports[k]
            for t, cid, data in self.plan[k]:
                due = t_start + t / self.speed
                d = due - time.perf_counter()
                if d > 0:
                    time.sleep(d)
                else:
                    self.late_ms[k] = max(self.late_ms[k], -d * 1000)
                if not slots[k].acquire(timeout=0.0):
                    self.slot_waits[k] += 1
                    if not slots[k].acquire(timeout=1.0):
                        self.err.append("%s: no echo for 1 s (echo ids not returned?)" % k)
                        return
                with locks[k]:
                    eid = free[k].popleft()
                try:
                    p.write(Frame(cid, len(data), data), eid)
                except PortError as e:
                    self.err.append(str(e))
                    return
                self.sent[k].append((cid, data))

        rs = [threading.Thread(target=reader, args=(k,), daemon=True) for k in self.ports]
        ss = [threading.Thread(target=sender, args=(k,), daemon=True) for k in self.ports]
        for th in rs + ss:
            th.start()
        for th in ss:
            th.join()
        time.sleep(0.5)
        self.running = False
        for th in rs:
            th.join(timeout=1)
        for p in self.ports.values():
            p.close()
        ok_c2t = self.got["tcm"] == self.sent["car"]
        ok_t2c = self.got["car"] == self.sent["tcm"]
        return {"car_sent": len(self.sent["car"]), "tcm_received": len(self.got["tcm"]), "car_to_tcm_exact": ok_c2t,
                "tcm_sent": len(self.sent["tcm"]), "car_received": len(self.got["car"]), "tcm_to_car_exact": ok_t2c,
                "echoes": self.echoes, "slot_waits": self.slot_waits,
                "sender_late_max_ms": {k: round(v, 2) for k, v in self.late_ms.items()},
                "errors": self.err, "PASS": ok_c2t and ok_t2c and not self.err}


# --------------------------------------------------------------------------- check a finished run

def check_run(base):
    """Pass/fail for a FORWARD run: TCM-present flags in the ECM frames, TCM frames delivered
    to the car with no gaps, nothing lost."""
    rx = collections.Counter()
    flag411 = flag601 = n411 = n601 = cruise601 = 0
    tcm_cruise, edges, clear601 = False, [], []
    with open(base + ".log") as f:
        for line in f:
            m = re.match(r"\((\d+\.\d+)\) (can\d) ([0-9A-F]+)#([0-9A-F]*)", line)
            if not m:
                continue
            t, ch, cid, d = float(m.group(1)), m.group(2), int(m.group(3), 16), m.group(4)
            rx[(ch, cid)] += 1
            if ch == "can1" and cid == 0x421 and len(d) >= 12:
                c = int(d[10:12], 16) == 0x60                # TCM in cruise mode (0x421 b5 = 60)
                if c != tcm_cruise:
                    edges.append(t)
                tcm_cruise = c
            if ch == "can0" and cid == 0x411 and len(d) >= 16:
                n411 += 1
                flag411 += int(d[14:16], 16) & 0x01          # set = ECM says TCM missing
            if ch == "can0" and cid == 0x601 and len(d) >= 2:
                n601 += 1
                if not int(d[0:2], 16) & 0x08:
                    # bit3 clear = ECM says TCM missing, BUT the 2026-12-13 drive (TCM in) shows the
                    # ECM also clears it for exactly as long as the TCM reports cruise (b5 = 60),
                    # starting ~1 ms after the TCM. Within 50 ms of a cruise edge it is excused too.
                    if tcm_cruise:
                        cruise601 += 1
                    else:
                        clear601.append(t)
    for t in clear601:
        if any(abs(t - e) <= 0.05 for e in edges):
            cruise601 += 1
        else:
            flag601 += 1
    delivered = collections.Counter()
    last, maxgap, srcgap, added = {}, collections.defaultdict(float), collections.defaultdict(float), collections.defaultdict(float)
    delays = []
    if os.path.exists(base + ".tx.csv"):
        with open(base + ".tx.csv") as f:
            next(f)
            for line in f:
                into, cid, _, t, dl = line.strip().split(",")
                delays.append(float(dl))
                if into != "CAR":
                    continue
                cid = int(cid, 16)
                t_rx = float(t)                              # when the TCM frame was received
                t_out = t_rx + float(dl) / 1000.0            # when it was on the car bus
                delivered[cid] += 1
                if cid in last:
                    p_rx, p_out = last[cid]
                    maxgap[cid] = max(maxgap[cid], t_out - p_out)
                    srcgap[cid] = max(srcgap[cid], t_rx - p_rx)
                    # gap the GATEWAY added on top of the TCM's own timing
                    added[cid] = max(added[cid], (t_out - p_out) - (t_rx - p_rx))
                last[cid] = (t_rx, t_out)
    stop = {}
    with open(base + ".events.txt") as f:
        for line in f:
            if " stop " in line:
                stop = json.loads(line.split(" stop ", 1)[1])
    rep = {"ECM_0x411_TCM_missing_flag": "%d of %d frames" % (flag411, n411),
           "ECM_0x601_TCM_missing_flag": "%d of %d frames (plus %d during TCM cruise, normal)" % (flag601, n601, cruise601)}
    # TCM frames are every 10 ms. Stock logs show gaps up to ~46 ms that come from the TCM or the
    # logger, not from us, so the gate is on the gap the gateway ADDED (<= 20 ms, the same as the
    # delay alarm). The plain gap is still reported, with a warning over 30 ms.
    gaps_ok, worst = True, 0.0
    for cid in TCM_IDS:
        g = round(maxgap[cid] * 1000, 1)
        a = round(added[cid] * 1000, 1)
        worst = max(worst, g)
        rep["0x%03X" % cid] = "TCM sent %d, delivered to car %d, max gap %.1f ms (TCM's own %.1f, added by gateway %.1f)" % (
            rx[("can1", cid)], delivered[cid], g, srcgap[cid] * 1000, a)
        gaps_ok &= rx[("can1", cid)] > 0 and delivered[cid] == rx[("can1", cid)] and a <= LAT_ALARM_MS
    if worst > 30.0:
        rep["WARN"] = "a TCM frame reached the car %.1f ms after the previous one (normal is 10 ms)" % worst
    lost = (stop.get("lost") or 0) + (stop.get("overflows") or 0)
    rep["lost_frames"] = lost
    rep["stale"] = stop.get("stale")
    delays.sort()
    p99 = delays[max(0, int(len(delays) * 0.99) - 1)] if delays else None
    dmax = delays[-1] if delays else None
    rep["delay_p99_ms"] = round(p99, 3) if p99 is not None else None
    rep["delay_max_ms"] = round(dmax, 3) if dmax is not None else None
    rep["PASS"] = flag411 == 0 and flag601 == 0 and n411 > 0 and gaps_ok and lost == 0 and not stop.get("fatal")
    # extra gate before any idle run (README step 5): p99 < 5 ms and max < 50 ms, from tx.csv
    rep["IDLE_READY"] = bool(rep["PASS"] and p99 is not None and p99 < 5.0 and dmax < 50.0)
    return rep


def _windows_realtime(on):
    """Windows: 1 ms timer resolution + high priority. Linux: real-time (SCHED_FIFO 30) if root,
    else a better nice value. Both cut scheduling stalls."""
    if sys.platform.startswith("linux"):
        if not on:
            return
        try:
            os.sched_setscheduler(0, os.SCHED_FIFO, os.sched_param(30))
        except (AttributeError, PermissionError, OSError):
            try:
                os.nice(-10)
            except OSError:
                pass
        return
    if not sys.platform.startswith("win"):
        return
    try:
        import ctypes
        if on:
            ctypes.windll.winmm.timeBeginPeriod(1)
            ctypes.windll.kernel32.SetPriorityClass(ctypes.windll.kernel32.GetCurrentProcess(), 0x00000080)
        else:
            ctypes.windll.winmm.timeEndPeriod(1)
    except Exception:  # noqa: BLE001
        pass


# --------------------------------------------------------------------------- command line

def _beep(long=False):
    if sys.platform.startswith("win"):
        try:
            import winsound
            winsound.Beep(2200, 600 if long else 120)
        except Exception:  # noqa: BLE001
            pass
        return
    # Linux: terminal bell plus a sound through the speakers if a player is installed
    sys.stdout.write("\a")
    sys.stdout.flush()
    import shutil
    import subprocess
    snd = "/usr/share/sounds/freedesktop/stereo/%s.oga" % ("alarm-clock-elapsed" if long else "bell")
    for player in ("paplay", "pw-play"):
        if shutil.which(player) and os.path.exists(snd):
            try:
                subprocess.Popen([player, snd], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            except OSError:
                pass
            break


class _Keys:
    """Single-key reads without Enter. Linux: terminal in cbreak mode while running,
    restored before any typed question (input())."""

    def __init__(self):
        self.old = None

    def __enter__(self):
        if not sys.platform.startswith("win") and sys.stdin.isatty():
            import termios
            import tty
            self.old = termios.tcgetattr(sys.stdin)
            tty.setcbreak(sys.stdin.fileno())
        return self

    def pause(self):
        if self.old is not None:
            import termios
            termios.tcsetattr(sys.stdin, termios.TCSADRAIN, self.old)

    def resume(self):
        if self.old is not None:
            import tty
            tty.setcbreak(sys.stdin.fileno())

    def __exit__(self, *exc):
        self.pause()

    def get(self):
        if sys.platform.startswith("win"):
            import msvcrt
            if msvcrt.kbhit():
                return msvcrt.getwch()
            return None
        if self.old is None:
            return None
        import select
        if select.select([sys.stdin], [], [], 0)[0]:
            return sys.stdin.read(1)
        return None


def _need_root():
    if sys.platform.startswith("linux") and os.geteuid() != 0:
        sys.exit("On Linux this needs root to set up the CAN interfaces. Run:  sudo python3 gateway.py ...")


def _load_config():
    if not os.path.exists(CONFIG):
        sys.exit("No config yet. Run:  python gateway.py list   then   python gateway.py setup --car SERIAL --tcm SERIAL")
    with open(CONFIG) as f:
        cfg = json.load(f)
    if cfg["car"] == cfg["tcm"]:
        sys.exit("config.json: car and tcm are the same adapter")
    return cfg


FORWARD_CHECKLIST = """
FORWARD MODE - the laptop will SEND every frame it receives to the other side.
Before typing FORWARD, check:
  [ ] The bench test passed on these two adapters (python gateway.py bench ...).
  [ ] Bypass switch is on STOCK right now (flip it to LAPTOP after this starts).
  [ ] TCM-side adapter 120 ohm terminator ON; car-side adapter terminator OFF.
  [ ] Laptop on mains or charged; sleep, hibernate and USB power-saving OFF; RomRaider closed.
  [ ] Key on, ENGINE OFF. Engine runs only with the owner's go-ahead and a hand on the switch.
  [ ] Any beep: flip the switch to STOCK first, then stop the program.
"""


def main(argv=None):
    ap = argparse.ArgumentParser(description="Laptop CAN gateway (CAR <-> TCM).")
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("list")
    st = sub.add_parser("setup")
    st.add_argument("--car", required=True)
    st.add_argument("--tcm", required=True)
    bp = sub.add_parser("bench")
    bp.add_argument("--capture", required=True)
    bp.add_argument("--seconds", type=float, default=600)
    bp.add_argument("--speed", type=float, default=1.0)
    for name in ("listen", "forward"):
        p = sub.add_parser(name)
        p.add_argument("--duration", type=float, default=0, help="stop by itself after N seconds")
        p.add_argument("--no-beep", action="store_true")
    ck = sub.add_parser("check")
    ck.add_argument("logbase", help="log path without .log, e.g. logs\\gw-20261213-101500-forward")
    a = ap.parse_args(argv)

    if a.cmd == "list":
        devs = scan_ports()
        if not devs:
            print("No gs_usb (candleLight/CANable) adapters found."
                  + ("  (Linux: is the gs_usb kernel module loaded? try: sudo modprobe gs_usb)"
                     if sys.platform.startswith("linux") else ""))
        for serial, desc in devs:
            print("serial %s   %s" % (serial, desc))
        return 0
    if a.cmd == "setup":
        if a.car == a.tcm:
            sys.exit("car and tcm must be different adapters")
        with open(CONFIG, "w") as f:
            json.dump({"car": a.car, "tcm": a.tcm}, f, indent=2)
        print("Saved %s" % CONFIG)
        return 0
    if a.cmd == "check":
        base = a.logbase[:-4] if a.logbase.endswith(".log") else a.logbase
        print(json.dumps(check_run(base), indent=2))
        return 0

    cfg = _load_config()
    _need_root()
    _windows_realtime(True)
    import atexit
    atexit.register(_windows_realtime, False)
    if a.cmd == "bench":
        print("BENCH TEST: the two adapters must be wired ONLY to each other (H-H, L-L, GND),\n"
              "both terminators ON. NOT connected to the car.")
        if input("Type BENCH to start: ").strip() != "BENCH":
            return 1
        b = Bench(make_port("CAR", cfg["car"]), make_port("TCM", cfg["tcm"]),
                  load_capture(a.capture, a.seconds), a.speed)
        heard = b.probe_quiet()
        if heard:
            sys.exit("Heard %d frames I did not send: this is a live bus. Bench test refused." % heard)
        print("Quiet bus confirmed. Replaying %d car + %d TCM frames ..." % (len(b.plan["car"]), len(b.plan["tcm"])))
        print(json.dumps(b.run(), indent=2))
        return 0

    forward = a.cmd == "forward"
    if forward:
        print(FORWARD_CHECKLIST)
        if input("Type FORWARD to start: ").strip() != "FORWARD":
            print("Not started.")
            return 1
    gw = Gateway(make_port("CAR", cfg["car"]), make_port("TCM", cfg["tcm"]), forward,
                 log_dir=os.path.join(HERE, "logs"), beep=not a.no_beep)
    gw.start()
    print("Running in %s mode. Log: %s.log" % ("FORWARD" if forward else "LISTEN-ONLY", gw.log_base))
    if forward:
        print(">>> Now flip the bypass switch to LAPTOP. <<<")
    print("Press q to stop.")
    t_end = time.time() + a.duration if a.duration else None
    keys = _Keys()
    try:
        with keys:
            while True:
                time.sleep(1.0)
                line, alarms = gw.tick(1.0)
                print(line + ("   [OK]" if not alarms else ""))
                for al in alarms:
                    print("   !!! " + al)
                if alarms and gw.beep:
                    _beep(long=bool(gw.fatal))
                k = keys.get()
                if k in ("q", "Q"):
                    if forward:
                        keys.pause()
                        ans = input("Is the bypass switch on STOCK? Type y to stop forwarding: ")
                        keys.resume()
                        if ans.strip().lower() != "y":
                            print("Still forwarding.")
                            continue
                    break
                if t_end and time.time() >= t_end:
                    break
    except KeyboardInterrupt:
        print("\nStopped with Ctrl+C.")
        if forward:
            print("!!! FORWARDING STOPPED - FLIP THE SWITCH TO STOCK NOW !!!")
            for _ in range(3):
                _beep(long=True)
    finally:
        gw.stop()
        print(json.dumps(gw.summary(), indent=2))
        if forward:
            print("Forwarding stopped. The TCM only reaches the car with the switch on STOCK.")
            print("Check the run:  python gateway.py check %s" % gw.log_base)
    return 0


if __name__ == "__main__":
    sys.exit(main())
