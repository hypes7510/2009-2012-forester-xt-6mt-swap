#!/usr/bin/env python3
"""
Laptop CAN gateway: the laptop does the gateway box's job.

    CAR bus (ECM, ABS, cluster) -- adapter "car" --+
                                                   LAPTOP: copies every frame both ways
    TCM ----------------------- adapter "tcm" -----+

Rules this program keeps, always:
  * (FORWARD/LISTEN) It never makes up or changes a frame. Every frame it sends onto the car or the TCM is a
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

MIRROR MODE (2026-12-19, plan step d; "mirror" command). Car -> TCM is forwarded exactly as in
FORWARD. TCM -> car: every frame except 0x420/0x421/0x422 is forwarded as in FORWARD. Those
three are NOT copied through; the gateway sends its own, the way the stand-in will:
  * its own 10 ms clock (100/s each, in the TCM's order 420, 421, 422);
  * its own counters: 0x421 byte 3 starts at 01 and counts +1 (00..FF), 0x422 byte 4 top two
    bits cycle 0,1,2 (3F 7F BF), both starting with the first frame, as the TCM does at key-on;
  * every other byte is copied from the TCM's latest frame of that ID - nothing is invented
    (the plan's "if anything is unsure, mirror only does counter and timing");
  * torque requests are not delayed: when 0x420 byte 0 or 0x421 bytes 0-1 change, the next set
    goes out as soon as the TCM's set is complete (max 2 ms) and the clock restarts from there;
  * start-up: it starts once all three have been heard from the TCM; shut-down: if the TCM's
    data for any of them is older than 50 ms it stops sending (the car then sees exactly what it
    would see with the TCM gone) and starts again with counter 01 when the TCM is back;
  * the constant bytes the stand-in would build itself are compared with the TCM's (counted,
    never sent) so the stand-in's builder is proven without risk.

LINUX VERSION (v3-linux). Same gateway logic as the Windows v3; only the adapter layer changed:
  * Adapters are the kernel's gs_usb SocketCAN interfaces (can0, can1 ...), found by USB serial.
    Python's built-in CAN sockets are used: no pip packages at all.
  * A frame counts as "acknowledged" when the kernel hands our own frame back (MSG_CONFIRM):
    the adapter has put it on the bus. Frames another program on this laptop sends on the same
    interface (MSG_DONTROUTE) are never forwarded.
  * "Flush" = interface down/up, which empties the kernel queue and resets the adapter.
  * Mode changes and resets go through /usr/local/sbin/forester-can (root-owned helper, allowed
    without a password by /etc/sudoers.d/forester-can; it can ONLY switch a CAN adapter between
    listen-only and normal at 500k, reset it, or make the vcan test buses). So no command needs
    sudo any more. When the program ends, every adapter it touched is put back to LISTEN-ONLY.

Commands
  python3 gateway.py list                              show adapters, interfaces and serial numbers
  python3 gateway.py setup --car SERIAL --tcm SERIAL   remember which adapter is which side
  python3 gateway.py bench --capture FILE         BENCH ONLY: the two adapters wired to each other
  python3 gateway.py listen                            both adapters listen-only, nothing is sent
  python3 gateway.py forward                      forward both ways (bypass switch on LAPTOP)
  python3 gateway.py mirror                       as forward, but the gateway builds 0x420-422 (see above)
  python3 gateway.py check LOGBASE                     pass/fail report for a finished run
Keys while running: q then Enter = stop (asks first), Ctrl+C = stop now.
"""
import argparse
import collections
import datetime
import errno
import glob
import json
import os
import queue
import re
import select
import shutil
import socket
import struct
import subprocess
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
MIRROR_PERIOD_S = 0.010      # the TCM's own rate
MIRROR_HOLD_S = 0.050        # TCM data older than this -> mirror stops sending
MIRROR_KICK_S = 0.002        # a torque change waits at most this for the rest of the TCM's set
MIRROR_LATE_S = 0.005        # a mirror set later than this after its time counts as late
TORQUE_BYTES = {0x420: (0,), 0x421: (0, 1)}
# bytes the stand-in would build itself (constant in 319,905 TCM frames): compared, never sent
STANDIN_CONST = {0x420: {7: 0x80}, 0x421: {2: 0xFF, 4: 0x00, 6: 0x00, 7: 0x00},
                 0x422: {3: 0xFF, 6: 0x00, 7: 0x7D}}

# error frame: class bits in the id, controller detail in data[1] (Linux can/error.h)
ERR_CLASS = {0x1: "tx-timeout", 0x2: "lost-arbitration", 0x4: "controller", 0x8: "protocol",
             0x10: "transceiver", 0x20: "no-ACK", 0x40: "BUS-OFF", 0x80: "bus-error", 0x100: "restarted"}
CTRL_RX_OVERFLOW, CTRL_TX_OVERFLOW = 0x01, 0x02
CTRL_RX_PASSIVE, CTRL_TX_PASSIVE = 0x10, 0x20

HERE = os.path.dirname(os.path.abspath(__file__))
CONFIG = os.path.join(HERE, "config.json")


class PortError(Exception):
    pass


class TxBusy(Exception):
    """The kernel/adapter transmit queue is full right now: try this frame again later."""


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


# --------------------------------------------------------------------------- adapters (Linux SocketCAN)

CAN_FRAME = struct.Struct("=IB3x8s")          # struct can_frame
SO_RXQ_OVFL = 40                              # asm-generic/socket.h: count of frames the kernel dropped
CAN_ERR_MASK = 0x1FFFFFFF
GS_USB_IDS = {("1d50", "606f"), ("1209", "2323"), ("1cd2", "606f"), ("16d0", "10b8"), ("16d0", "0f30")}
IP = shutil.which("ip") or "/usr/sbin/ip"


def _sysfs(path):
    try:
        with open(path) as f:
            return f.read().strip()
    except OSError:
        return ""


def scan_interfaces():
    """[(iface, serial, driver, usb_path)] for every CAN interface. Serial comes from the USB device."""
    out = []
    for net in sorted(glob.glob("/sys/class/net/*")):
        iface = os.path.basename(net)
        if _sysfs(net + "/type") != "280":            # ARPHRD_CAN
            continue
        dev = os.path.realpath(net + "/device")       # the USB interface, e.g. .../1-3/1-3:1.0
        usb = os.path.dirname(dev)
        driver = os.path.basename(os.path.realpath(dev + "/driver")) if os.path.exists(dev + "/driver") else "virtual"
        out.append((iface, _sysfs(usb + "/serial") or "-", driver, usb if driver != "virtual" else "-"))
    return out


def iface_for_serial(serial):
    for iface, ser, _drv, _usb in scan_interfaces():
        if ser == serial or iface == serial:          # an interface name also works (vcan tests)
            return iface
    return None


def link_state(iface):
    """(up, listen_only, bitrate) from `ip -d -j link show`."""
    try:
        j = json.loads(subprocess.run([IP, "-d", "-j", "link", "show", "dev", iface], capture_output=True,
                                      text=True, check=True).stdout)[0]
    except (subprocess.CalledProcessError, ValueError, IndexError, OSError):
        return None
    info = (j.get("linkinfo") or {}).get("info_data") or {}
    modes = info.get("ctrlmode") or []
    bitrate = (info.get("bittiming") or {}).get("bitrate")
    return ("UP" in j.get("flags", []), "LISTEN-ONLY" in modes, bitrate)


HELPER = "/usr/local/sbin/forester-can"


def _helper(*args):
    """Adapter mode changes go through the root-owned forester-can helper (sudo, no password,
    and it can only switch CAN modes / reset CAN adapters / make the vcan test buses)."""
    cmd = [HELPER] + list(args)
    if os.geteuid() != 0:
        cmd = ["sudo", "-n"] + cmd
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        hint = "" if os.path.exists(HELPER) else "  (helper not installed: sudo sh install-helper.sh)"
        raise PortError("forester-can %s failed: %s%s" % (" ".join(args), (r.stderr or r.stdout).strip(), hint))


class SocketCanPort:
    """A gs_usb (candleLight/CANable) adapter as a Linux SocketCAN interface, chosen by USB serial.
    TX acknowledgement: the kernel returns our own frame with MSG_CONFIRM once the adapter has
    sent it; those come back in send order, so a FIFO of echo ids matches them up."""

    def __init__(self, name, serial):
        self.name, self.serial = name, serial
        self.iface = None
        self.sock = None
        self.listen_only = True
        self.virtual = False
        self._echo = collections.deque()          # echo ids in the order frames were sent
        self._ovfl = 0
        self._wlock = threading.Lock()
        self._later = collections.deque()         # events to hand out on the next read
        self._touched = False                     # we changed the adapter mode -> restore on close

    def _configure(self, listen_only):
        st = link_state(self.iface)
        if st is None:
            raise PortError("%s: cannot read the state of %s" % (self.name, self.iface))
        up, lo, br = st
        if self.virtual:                           # vcan: no bitrate, no modes
            if not up:
                _helper("mode", self.iface, "listen")
            return
        if up and lo == listen_only and br == BITRATE:
            return                                 # already exactly right (e.g. the udev listen-only default)
        self._touched = True
        _helper("mode", self.iface, "listen" if listen_only else "normal")
        st = link_state(self.iface)
        if not st or not st[0] or st[1] != listen_only or st[2] != BITRATE:
            raise PortError("%s: %s did not come up as %s at 500 kbit/s (%s)" % (
                self.name, self.iface, "LISTEN-ONLY" if listen_only else "normal", st))

    def open(self, listen_only):
        self.iface = iface_for_serial(self.serial)
        if not self.iface:
            raise PortError("%s adapter %s not found (run: python3 gateway.py list)" % (self.name, self.serial))
        self.virtual = os.path.realpath("/sys/class/net/%s" % self.iface).startswith("/sys/devices/virtual")
        self.listen_only = listen_only
        self._configure(listen_only)
        if not listen_only and not self.virtual:
            try:
                self._clear_stuck_frame()
            except PortError:
                try:
                    _helper("mode", self.iface, "listen")    # refused: leave it in its safe default
                except Exception:  # noqa: BLE001
                    pass
                raise
        s = socket.socket(socket.AF_CAN, socket.SOCK_RAW, socket.CAN_RAW)
        s.setsockopt(socket.SOL_CAN_RAW, socket.CAN_RAW_RECV_OWN_MSGS, 1)
        s.setsockopt(socket.SOL_CAN_RAW, socket.CAN_RAW_ERR_FILTER, CAN_ERR_MASK)
        s.setsockopt(socket.SOL_SOCKET, SO_RXQ_OVFL, 1)
        s.setsockopt(socket.SOL_SOCKET, socket.SO_RCVBUF, 1 << 20)
        s.bind((self.iface,))
        s.setblocking(False)
        self.sock = s
        self._echo.clear()

    def _stuck_ack_errors(self, seconds=0.4):
        """Count no-ACK error frames in the first moment after switching to normal mode, before we
        have sent anything. Any means the adapter itself still holds a frame from an earlier run
        (it can survive an ip-link down/up; seen 2026-12-19) and is retrying it on a quiet bus."""
        t = socket.socket(socket.AF_CAN, socket.SOCK_RAW, socket.CAN_RAW)
        try:
            t.setsockopt(socket.SOL_CAN_RAW, socket.CAN_RAW_ERR_FILTER, CAN_ERR_MASK)
            t.bind((self.iface,))
            t.settimeout(0.05)
            n, end = 0, time.time() + seconds
            while time.time() < end:
                try:
                    can_id = CAN_FRAME.unpack(t.recv(CAN_FRAME.size))[0]
                except socket.timeout:
                    continue
                if can_id & CAN_ERR_FLAG and can_id & 0x20:      # CAN_ERR_ACK
                    n += 1
            return n
        finally:
            t.close()

    def _clear_stuck_frame(self):
        """A frame left in the adapter by an earlier run (it keeps retrying it: no-ACK errors).
        2026-12-19 06:28: the automatic USB reset (authorized 0/1) cleared the frame but left the
        candleLight DEAF - it received nothing at key-on, so the car got no TCM and no P. A real
        unplug fixed it at once. So: no software reset any more - stop and ask for a replug."""
        if not self._stuck_ack_errors():
            return
        raise PortError("%s adapter has a frame stuck in it from an earlier run. UNPLUG ITS USB, "
                        "wait 5 s, plug it back in, then start again (key off)." % self.name)

    def restart(self):
        """Reset the adapter: throws away every frame queued for transmit (kernel queue + adapter)."""
        with self._wlock:
            self._echo.clear()
            if self.virtual:
                return
            _helper("reset", self.iface)
            self._clear_sock_error()

    def _clear_sock_error(self):
        """A down/up leaves one pending ENETDOWN on the socket; the next send or read returns it.
        If a write came first the gateway used to stop with 'write failed (Network is down)'
        (2026-12-19 05:10, at a key-on). Reading SO_ERROR clears it."""
        if self.sock is not None:
            try:
                self.sock.getsockopt(socket.SOL_SOCKET, socket.SO_ERROR)
            except OSError:
                pass

    def read(self, timeout_s):
        if self._later:
            return self._later.popleft()
        try:
            r, _, _ = select.select([self.sock], [], [], timeout_s)
            if not r:
                return None
            data, anc, flags, _addr = self.sock.recvmsg(CAN_FRAME.size, socket.CMSG_SPACE(4))
        except BlockingIOError:
            return None
        except OSError as e:
            if e.errno in (errno.ENETDOWN, errno.EAGAIN):      # interface was just reset by a flush
                return None
            raise PortError("%s adapter read failed (%s) - unplugged?" % (self.name, e))
        t_mono, t_wall = time.perf_counter(), time.time()
        ovf = None
        for lvl, typ, val in anc:
            if lvl == socket.SOL_SOCKET and typ == SO_RXQ_OVFL and len(val) >= 4:
                n = struct.unpack("=I", val[:4])[0]
                if n > self._ovfl:                 # kernel dropped frames we were too slow to read
                    self._ovfl = n
                    ovf = ("rx", Frame(CAN_ERR_FLAG | 0x4, 8, bytes([0, 0x01, 0, 0, 0, 0, 0, 0]), t_wall, t_mono))
        ev = None
        if len(data) >= CAN_FRAME.size:
            can_id, dlc, payload = CAN_FRAME.unpack(data)
            if flags & socket.MSG_CONFIRM:         # our own frame, now on the bus
                with self._wlock:
                    eid = self._echo.popleft() if self._echo else None
                ev = None if eid is None else ("echo", eid, t_mono)
            elif self.virtual or not flags & socket.MSG_DONTROUTE:
                # MSG_DONTROUTE = sent by another program on THIS laptop, never forwarded from a real
                # adapter. (On a vcan test bus every frame is local, so there it is allowed.)
                ev = ("rx", Frame(can_id, dlc, payload[:min(dlc, 8)], t_wall, t_mono))
        if ovf:
            if ev:
                self._later.append(ev)
            return ovf
        return ev

    def write(self, frame, echo_id):
        if self.listen_only:
            raise PortError("%s: write attempted in listen-only mode (blocked)" % self.name)
        raw = CAN_FRAME.pack(frame.can_id, frame.dlc, frame.data.ljust(8, b"\0"))
        with self._wlock:
            for attempt in (1, 2):
                try:
                    self.sock.send(raw)
                    break
                except (BlockingIOError, InterruptedError):
                    raise TxBusy()
                except OSError as e:
                    if e.errno in (errno.ENOBUFS, errno.EAGAIN):
                        raise TxBusy()
                    if e.errno == errno.ENETDOWN and attempt == 1:
                        # left over from a reset (read side handles the same case): if the link
                        # is really up again, clear it and send once more
                        st = link_state(self.iface) if not self.virtual else (True,)
                        if st and st[0]:
                            self._clear_sock_error()
                            continue
                    raise PortError("%s adapter write failed (%s) - unplugged?" % (self.name, e))
            self._echo.append(echo_id)

    def close(self):
        if self.sock is not None:
            self.sock.close()
            self.sock = None
        if self._touched and not self.virtual:     # leave the adapter in its safe default: listen-only
            try:
                _helper("mode", self.iface, "listen")
            except PortError:
                pass


# --------------------------------------------------------------------------- in-process virtual bus (tests)

class MemBus:
    """A virtual CAN bus inside this process: every frame sent reaches every OTHER endpoint."""
    _buses = {}
    _lock = threading.Lock()

    def __init__(self, channel):
        with MemBus._lock:
            self.peers = MemBus._buses.setdefault(channel, [])
            self.q = queue.Queue()
            self.peers.append(self)

    def send(self, frame):
        with MemBus._lock:
            peers = [p for p in self.peers if p is not self]
        for p in peers:
            p.q.put(Frame(frame.can_id, frame.dlc, frame.data))

    def recv(self, timeout):
        try:
            return self.q.get(timeout=timeout)
        except queue.Empty:
            return None

    def shutdown(self):
        with MemBus._lock:
            if self in self.peers:
                self.peers.remove(self)


class VirtualPort:
    """In-process virtual bus port, for tests on a PC with no adapters. Emulates TX echoes."""

    def __init__(self, name, channel):
        self.name, self.channel = name, channel
        self.listen_only = True
        self._echo = collections.deque()

    def open(self, listen_only):
        self.listen_only = listen_only
        self.bus = MemBus(self.channel)

    def restart(self):
        self._echo.clear()

    def read(self, timeout_s):
        if self._echo:
            eid, t = self._echo.popleft()
            return ("echo", eid, t)
        m = self.bus.recv(min(timeout_s, 0.005))
        if m is None:
            return None
        return ("rx", Frame(m.can_id, m.dlc, m.data))

    def write(self, frame, echo_id):
        if self.listen_only:
            raise PortError("%s: write attempted in listen-only mode (blocked)" % self.name)
        self.bus.send(frame)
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
        self.errframes = self.overflows = self.txbusy = 0
        self.passive = self.busoff = False
        self.lat = []
        self.rx_mark = self.drops_mark = self.overflow_mark = 0


class Gateway:
    def __init__(self, car_port, tcm_port, forward, log_dir=None, beep=True, mirror=False):
        self.car = Side("CAR", car_port, "can0")
        self.tcm = Side("TCM", tcm_port, "can1")
        self.mirror = bool(mirror and forward)
        self.forward = forward
        self.mode = "MIRROR" if self.mirror else ("FORWARD" if forward else "LISTEN")
        # mirror state (guarded by _mlock)
        self._mlock = threading.Lock()
        self._mkick = threading.Event()
        self.m_latest = {}                    # cid -> (data bytes, t_mono received)
        self.m_kick_t = None                  # when a torque change arrived (waiting to go out)
        self.m_kick_seen = set()
        self.m_last_torque = {}
        self.m_active = False
        self.m_c421 = 1
        self.m_k422 = 0
        self.m_sent = collections.Counter()
        self.m_starts = self.m_stops = self.m_late = self.m_kicks = self.m_gated = 0
        self.m_late_mark = 0
        self.m_age = []
        self.m_age_max = 0.0
        self.m_const_diff = collections.Counter()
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
        self.log_base = os.path.join(self.log_dir, "gw-%s-%s" % (stamp, self.mode.lower()))
        self._log = open(self.log_base + ".log", "w", buffering=1 << 16)
        self._ev = open(self.log_base + ".events.txt", "w", buffering=1)
        if self.forward:
            self._tx = open(self.log_base + ".tx.csv", "w", buffering=1 << 16)
            self._tx.write("into,id,data,rx_wall,delay_ms\n")
        self._event("start mode=%s car=%s tcm=%s bitrate=%d" % (
            self.mode, getattr(self.car.port, "serial", self.car.port.name),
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
        if self.mirror:
            th = threading.Thread(target=self._mirror_loop, daemon=True, name="mirror")
            th.start()
            self._threads.append(th)

    def stop(self):
        self.running = False
        self._mkick.set()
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
        if self.log_base:
            _give_back([self.log_dir] + glob.glob(self.log_base + ".*"))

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
            if self.mirror and src is self.tcm and fr.arb_id in TCM_IDS and not fr.is_ext:
                self._mirror_in(fr)                        # mirror builds its own; never copied through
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
            except TxBusy:                                # kernel queue full: keep order, retry on next echo
                side.pending.pop(eid, None)
                side.free.appendleft(eid)
                side.backlog.appendleft((t, fr))
                side.txbusy += 1
                return None
            except PortError as e:
                side.pending.pop(eid, None)
                side.free.append(eid)
                return str(e)
        return None

    # ---- MIRROR: the gateway's own 0x420/0x421/0x422 (see the header)
    def _mirror_in(self, fr):
        cid = fr.arb_id
        with self._mlock:
            self.m_latest[cid] = (bytes(fr.data), fr.t_mono)
            if cid in TORQUE_BYTES:
                tb = tuple(fr.data[i] for i in TORQUE_BYTES[cid] if i < len(fr.data))
                if self.m_active and self.m_last_torque.get(cid, tb) != tb and self.m_kick_t is None:
                    self.m_kick_t = fr.t_mono
                    self.m_kick_seen = set()
            if self.m_kick_t is not None:
                self.m_kick_seen.add(cid)
                if cid == 0x422 or len(self.m_kick_seen) == 3:     # 0x422 ends the TCM's set
                    self._mkick.set()

    def _mirror_ready(self, now):
        """True if fresh TCM data for all three IDs, the car side present and no fault."""
        if self.fatal or len(self.m_latest) < 3:
            return False, "no TCM data"
        old = [c for c, (_, t) in self.m_latest.items() if now - t > MIRROR_HOLD_S]
        if old:
            return False, "TCM data for %s older than %d ms" % (
                "/".join("%03X" % c for c in sorted(old)), MIRROR_HOLD_S * 1000)
        if self.car.last_rx is None or now - self.car.last_rx > HEARD_S:
            return False, "car side not heard"
        return True, ""

    def _mirror_loop(self):
        next_t = None
        why_off = ""
        while self.running:
            now = time.perf_counter()
            with self._mlock:
                ok, why = self._mirror_ready(now)
                if not ok:
                    if self.m_active:
                        self.m_active = False
                        self.m_stops += 1
                        self.m_kick_t = None
                        self._event("MIRROR stopped sending (%s)" % why)
                    elif why == "car side not heard" and len(self.m_latest) == 3:
                        self.m_gated += 1
                    why_off = why
                    next_t = None
                if ok and not self.m_active:
                    self.m_active = True
                    self.m_starts += 1
                    self.m_c421, self.m_k422 = 1, 0       # as the TCM at key-on: 01 and 3F
                    self.m_last_torque = {}
                    self.m_kick_t = None
                    next_t = now
                    self._event("MIRROR started sending (was off: %s)" % (why_off or "start"))
                kick = (self.m_active and self.m_kick_t is not None and
                        (now - self.m_kick_t >= MIRROR_KICK_S or 0x422 in self.m_kick_seen
                         or len(self.m_kick_seen) == 3))
            if not self.m_active:
                self._mkick.wait(0.002)
                self._mkick.clear()
                continue
            if kick:
                self.m_kicks += 1
                self._mirror_send(now)
                next_t = now + MIRROR_PERIOD_S
                continue
            if now >= next_t:
                with self._mlock:
                    pend = self.m_kick_t
                if pend is not None and now - pend < MIRROR_KICK_S:
                    # the TCM's set is arriving right now with a torque change: send it whole
                    self._mkick.wait(max(0.0, pend + MIRROR_KICK_S - now))
                    self._mkick.clear()
                    continue
                if now - next_t > MIRROR_LATE_S:
                    self.m_late += 1
                    next_t = now                          # never send a burst to catch up
                self._mirror_send(now)
                next_t += MIRROR_PERIOD_S
                continue
            wait = next_t - now
            with self._mlock:
                if self.m_kick_t is not None:
                    wait = min(wait, max(0.0, self.m_kick_t + MIRROR_KICK_S - now))
            self._mkick.wait(wait)
            self._mkick.clear()

    def _mirror_send(self, now):
        frames = []
        t_wall = time.time()
        with self._mlock:
            for cid in TCM_IDS:
                data, t_rx = self.m_latest[cid]
                d = bytearray(data)
                for i, v in STANDIN_CONST.get(cid, {}).items():
                    if i < len(d) and d[i] != v:
                        self.m_const_diff["%03X b%d" % (cid, i)] += 1
                if cid == 0x421 and len(d) > 3:
                    d[3] = self.m_c421
                    self.m_c421 = (self.m_c421 + 1) & 0xFF
                if cid == 0x422 and len(d) > 4:
                    if d[4] & 0x3F != 0x3F:
                        self.m_const_diff["422 b4 low bits"] += 1
                    d[4] = (d[4] & 0x3F) | (self.m_k422 << 6)
                    self.m_k422 = (self.m_k422 + 1) % 3
                if cid in TORQUE_BYTES:
                    self.m_last_torque[cid] = tuple(data[i] for i in TORQUE_BYTES[cid] if i < len(data))
                age = (now - t_rx) * 1000.0
                self.m_age.append(age)
                self.m_age_max = max(self.m_age_max, age)
                self.m_sent[cid] += 1
                frames.append(Frame(cid, len(d), bytes(d), t_wall, now))
            self.m_kick_t = None
            self.m_kick_seen = set()
        side = self.car
        with side.lock:
            for fr in frames:
                side.backlog.append((now, fr))
                if len(side.backlog) > BACKLOG_MAX:
                    side.backlog.popleft()
                    side.drops += 1
            err = self._drain(side)
        if err:
            self._set_fatal(err)

    def mirror_stats(self):
        age = sorted(self.m_age)
        return {"active": self.m_active, "sent": {"%03X" % k: v for k, v in sorted(self.m_sent.items())},
                "starts": self.m_starts, "stops": self.m_stops, "late_sets": self.m_late,
                "torque_fast_sends": self.m_kicks,
                "data_age_p99_ms": round(age[max(0, int(len(age) * 0.99) - 1)], 3) if age else None,
                "data_age_max_ms": round(self.m_age_max, 3),
                "standin_constant_differs": dict(self.m_const_diff)}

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
        if self.mirror:
            if self.m_late != self.m_late_mark:
                alarms.append("MIRROR timing: %d sets late (>5 ms)" % (self.m_late - self.m_late_mark))
            self.m_late_mark = self.m_late
            with self._mlock:
                ready = self._mirror_ready(time.perf_counter())[0]
            if ready and not self.m_active and now - self.t0 > 1.0:
                alarms.append("MIRROR not sending although the TCM's data is fresh")
        if self.forward:
            line = "%s  CAR->TCM %4d/s  TCM->CAR %4d/s  delay avg %.2f p99 %.2f max %.2f ms  lost %d  stale %d  held %d" % (
                datetime.datetime.now().strftime("%H:%M:%S"),
                (self.car.rx - self.car.rx_mark) / interval, (self.tcm.rx - self.tcm.rx_mark) / interval,
                lavg, lp99, lmax, self.car.drops + self.tcm.drops + self.car.overflows + self.tcm.overflows,
                self.car.stale + self.tcm.stale, self.car.gated + self.tcm.gated)
            if self.mirror:
                sent = sum(self.m_sent.values())
                line += "  MIRROR %s %d/s" % ("ON" if self.m_active else "off",
                                              (sent - getattr(self, "_m_sent_mark", 0)) / interval)
                self._m_sent_mark = sent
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
                "tx_queue_full_retries": self.car.txbusy + self.tcm.txbusy,
                "err_car": self.car.errframes, "err_tcm": self.tcm.errframes,
                "delay_avg_ms": round(sum(lat) / len(lat), 3) if lat else None,
                "delay_p99_ms": round(lat[max(0, int(len(lat) * 0.99) - 1)], 3) if lat else None,
                "delay_max_ms": round(self.lat_max_ms, 3), "fatal": self.fatal, "alarms": len(self.alarms),
                "mode": self.mode, **({"mirror": self.mirror_stats()} if self.mirror else {})}


# --------------------------------------------------------------------------- bench test (no car!)

def load_capture(path, seconds=None):
    out, t0 = [], None
    with open(path) as f:
        for line in f:
            m = re.match(r"\((\d+\.\d+)\) \S+ ([0-9A-F]+)#([0-9A-F]*)", line)
            if not m or len(m.group(2)) > 3:
                continue
            t = float(m.group(1))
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
        self.tx_busy = {"car": 0, "tcm": 0}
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
                for _try in range(200):
                    try:
                        p.write(Frame(cid, len(data), data), eid)
                        break
                    except TxBusy:
                        self.tx_busy[k] += 1
                        time.sleep(0.0005)
                    except PortError as e:
                        self.err.append(str(e))
                        return
                else:
                    self.err.append("%s: transmit queue stayed full for 100 ms" % k)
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
                "echoes": self.echoes, "slot_waits": self.slot_waits, "tx_queue_full_retries": self.tx_busy,
                "sender_late_max_ms": {k: round(v, 2) for k, v in self.late_ms.items()},
                "errors": self.err, "PASS": ok_c2t and ok_t2c and not self.err}


# --------------------------------------------------------------------------- check a finished run

def _run_mode(base):
    try:
        with open(base + ".events.txt") as f:
            m = re.search(r"start mode=(\w+)", f.readline())
            return m.group(1) if m else "FORWARD"
    except OSError:
        return "FORWARD"


def check_mirror(base):
    """Pass/fail for a MIRROR run: every 0x420/421/422 the gateway sent carries the TCM's latest
    data (counters aside), counters run without a miss, 100/s with no gap over 50 ms while on,
    torque changes went out within 5 ms, ECM never flagged the TCM missing, nothing lost."""
    tcm = collections.defaultdict(list)          # cid -> [(t_wall, data)]
    flag411 = flag601 = n411 = n601 = 0
    with open(base + ".log") as f:
        for line in f:
            m = re.match(r"\((\d+\.\d+)\) (can\d) ([0-9A-F]+)#([0-9A-F]*)", line)
            if not m:
                continue
            ch, cid, d = m.group(2), int(m.group(3), 16), m.group(4)
            if ch == "can1" and cid in TCM_IDS:
                tcm[cid].append((float(m.group(1)), bytes.fromhex(d)))
            if ch == "can0" and cid == 0x411 and len(d) >= 16:
                n411 += 1
                flag411 += int(d[14:16], 16) & 0x01
            if ch == "can0" and cid == 0x601 and len(d) >= 2:
                n601 += 1
                flag601 += 0 if int(d[0:2], 16) & 0x08 else 1
    sent = collections.defaultdict(list)         # cid -> [(t_wall built, data)]
    delays = []
    with open(base + ".tx.csv") as f:
        next(f)
        for line in f:
            into, cid, data, t, dl = line.strip().split(",")
            delays.append(float(dl))
            cid = int(cid, 16)
            if into == "CAR" and cid in TCM_IDS:
                sent[cid].append((float(t), bytes.fromhex(data)))
    stop = {}
    with open(base + ".events.txt") as f:
        for line in f:
            if " stop " in line:
                stop = json.loads(line.split(" stop ", 1)[1])

    def strip(cid, d):
        d = bytearray(d)
        if cid == 0x421 and len(d) > 3:
            d[3] = 0
        if cid == 0x422 and len(d) > 4:
            d[4] &= 0x3F
        return bytes(d)

    import bisect
    rep = {"mode": "MIRROR", "ECM_0x411_TCM_missing_flag": "%d of %d frames" % (flag411, n411),
           "ECM_0x601_TCM_missing_flag": "%d of %d frames" % (flag601, n601)}
    mismatch = counter_err = restarts = 0
    worst_gap = 0.0
    rate_ok = True
    for cid in TCM_IDS:
        src, out = tcm[cid], sent[cid]
        ts = [t for t, _ in src]
        prev_t = prev_c = None
        for t, d in out:
            i = bisect.bisect_right(ts, t) - 1
            cands = [src[j][1] for j in (i, i - 1) if 0 <= j < len(src)
                     and (j == i or t - src[i][0] < 0.002)]
            if not any(strip(cid, c) == strip(cid, d) for c in cands):
                mismatch += 1
            new_seg = prev_t is None or t - prev_t > MIRROR_HOLD_S
            if cid == 0x421:
                c = d[3]
                if new_seg:
                    restarts += 1
                    counter_err += c != 1
                elif c != (prev_c + 1) & 0xFF:
                    counter_err += 1
                prev_c = c
            if cid == 0x422:
                k = d[4] >> 6
                if new_seg:
                    counter_err += k != 0
                elif k != (prev_c + 1) % 3:
                    counter_err += 1
                prev_c = k
            if not new_seg:
                worst_gap = max(worst_gap, t - prev_t)
            prev_t = t
        n_in, n_out = len(src), len(out)
        rep["0x%03X" % cid] = "TCM sent %d, gateway sent its own %d" % (n_in, n_out)
        rate_ok &= n_in > 0 and abs(n_out - n_in) <= max(10, 0.02 * n_in)
    # torque changes: time from the TCM's changed frame to the first own frame carrying it
    tq = []
    superseded = 0
    for cid, idx in TORQUE_BYTES.items():
        src, out = tcm[cid], sent[cid]
        st = [t for t, _ in out]
        for j in range(1, len(src)):
            a = tuple(src[j][1][i] for i in idx)
            if a == tuple(src[j - 1][1][i] for i in idx):
                continue
            t0 = src[j][0]
            t_next = src[j + 1][0] if j + 1 < len(src) else float("inf")
            k = bisect.bisect_left(st, t0 - 0.0005)
            while k < len(out) and tuple(out[k][1][i] for i in idx) != a and out[k][0] < t_next:
                k += 1
            if k < len(out) and tuple(out[k][1][i] for i in idx) == a:
                tq.append((out[k][0] - t0) * 1000.0)
            else:
                superseded += 1
    tq.sort()
    ms = stop.get("mirror") or {}
    lost = (stop.get("lost") or 0) + (stop.get("overflows") or 0)
    delays.sort()
    p99 = delays[max(0, int(len(delays) * 0.99) - 1)] if delays else None
    dmax = delays[-1] if delays else None
    rep.update({
        "data_mismatches": mismatch, "counter_errors": counter_err, "mirror_starts": restarts,
        "max_gap_while_on_ms": round(worst_gap * 1000, 1),
        "torque_changes": len(tq), "torque_delay_max_ms": round(tq[-1], 2) if tq else None,
        "torque_changes_superseded": superseded,
        "data_age_p99_ms": ms.get("data_age_p99_ms"), "data_age_max_ms": ms.get("data_age_max_ms"),
        "late_sets": ms.get("late_sets"), "standin_constant_differs": ms.get("standin_constant_differs"),
        "lost_frames": lost, "stale": stop.get("stale"),
        "delay_p99_ms": round(p99, 3) if p99 is not None else None,
        "delay_max_ms": round(dmax, 3) if dmax is not None else None})
    rep["PASS"] = bool(flag411 == 0 and flag601 == 0 and n411 > 0 and rate_ok and mismatch == 0
                       and counter_err == 0 and worst_gap <= 0.050 and (not tq or tq[-1] <= 5.0)
                       and lost == 0 and not stop.get("fatal"))
    rep["IDLE_READY"] = bool(rep["PASS"] and p99 is not None and p99 < 5.0 and dmax < 50.0
                             and worst_gap <= 0.030)
    return rep


def check_run(base):
    """Pass/fail for a FORWARD run (a MIRROR run goes to check_mirror)"""
    if _run_mode(base) == "MIRROR":
        return check_mirror(base)
    # FORWARD: TCM-present flags in the ECM frames, TCM frames delivered to the car with no gaps,
    # nothing lost.
    rx = collections.Counter()
    flag411 = flag601 = n411 = n601 = 0
    with open(base + ".log") as f:
        for line in f:
            m = re.match(r"\((\d+\.\d+)\) (can\d) ([0-9A-F]+)#([0-9A-F]*)", line)
            if not m:
                continue
            ch, cid, d = m.group(2), int(m.group(3), 16), m.group(4)
            rx[(ch, cid)] += 1
            if ch == "can0" and cid == 0x411 and len(d) >= 16:
                n411 += 1
                flag411 += int(d[14:16], 16) & 0x01          # set = ECM says TCM missing
            if ch == "can0" and cid == 0x601 and len(d) >= 2:
                n601 += 1
                flag601 += 0 if int(d[0:2], 16) & 0x08 else 1  # bit3 clear = ECM says TCM missing
    delivered = collections.Counter()
    last, maxgap = {}, collections.defaultdict(float)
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
                t = float(t)
                delivered[cid] += 1
                if cid in last:
                    maxgap[cid] = max(maxgap[cid], t - last[cid])
                last[cid] = t
    stop = {}
    with open(base + ".events.txt") as f:
        for line in f:
            if " stop " in line:
                stop = json.loads(line.split(" stop ", 1)[1])
    rep = {"ECM_0x411_TCM_missing_flag": "%d of %d frames" % (flag411, n411),
           "ECM_0x601_TCM_missing_flag": "%d of %d frames" % (flag601, n601)}
    # TCM frames are every 10 ms. Stock-car logs already show gaps up to ~33 ms (logger timing),
    # so: pass <= 50 ms, but flag anything over 30 ms for a look.
    gaps_ok, worst = True, 0.0
    for cid in TCM_IDS:
        g = round(maxgap[cid] * 1000, 1)
        worst = max(worst, g)
        rep["0x%03X" % cid] = "TCM sent %d, delivered to car %d, max gap %.1f ms" % (rx[("can1", cid)], delivered[cid], g)
        gaps_ok &= rx[("can1", cid)] > 0 and delivered[cid] == rx[("can1", cid)] and g <= 50.0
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


def _realtime(on):
    """Linux: run the gateway threads at real-time priority (SCHED_FIFO) when started as root,
    so desktop activity can't delay a frame. Threads started afterwards inherit it."""
    if not on or not hasattr(os, "sched_setscheduler"):
        return
    try:
        os.sched_setscheduler(0, os.SCHED_FIFO, os.sched_param(50))
    except (PermissionError, OSError):
        pass                                       # normal user: ordinary priority (fine for listen)


# --------------------------------------------------------------------------- command line

def _invoking_uid():
    """The desktop user behind sudo or pkexec (None when not running as root)."""
    for k in ("PKEXEC_UID", "SUDO_UID"):
        v = os.environ.get(k)
        if v and v.isdigit():
            return int(v)
    return None


def _give_back(paths):
    """Files written as root (logs, config) are handed back to the desktop user."""
    uid = _invoking_uid()
    if os.geteuid() != 0 or not uid:
        return
    import pwd
    gid = pwd.getpwuid(uid).pw_gid
    for p in paths:
        try:
            os.chown(p, uid, gid)
        except OSError:
            pass


_SOUNDS = "/usr/share/sounds/freedesktop/stereo/"
_PLAYERS = ("pw-play", "paplay", "canberra-gtk-play")


MUTE_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "MUTE-BEEPS")
STATUS_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "STATUS.json")


def write_status(state, mode, line="", alarms=(), fatal=None):
    """Live status for the live viewer's LAPTOP/STOCK banner: rewritten every second while running,
    'stopped' at the end. The viewer treats a file older than 3 s as 'gateway not running'."""
    try:
        tmp = STATUS_FILE + ".tmp"
        with open(tmp, "w") as f:
            json.dump({"t": time.time(), "state": state, "mode": mode, "line": line,
                       "alarms": list(alarms), "fatal": fatal, "pid": os.getpid()}, f)
        os.replace(tmp, STATUS_FILE)
    except OSError:
        pass


def beeps_muted():
    """The live viewer's MUTE button creates MUTE-BEEPS; every forward/listen start removes it,
    so a mute only lasts for the run it was pressed in. Alarms still print on screen and in the log."""
    return os.path.exists(MUTE_FILE)


def _beep(long=False):
    """Terminal bell + a desktop sound (PipeWire pw-play, else paplay / canberra), played as the
    desktop user also when running as root. Never raises. Silent while MUTE-BEEPS exists."""
    if beeps_muted():
        return
    try:
        sys.stdout.write("\a")
        sys.stdout.flush()
    except (OSError, ValueError):
        pass
    sound = _SOUNDS + ("alarm-clock-elapsed.oga" if long else "dialog-warning.oga")
    if not os.path.exists(sound):
        sound = _SOUNDS + "bell.oga"
    player = next((p for p in (shutil.which(x) for x in _PLAYERS) if p), None)
    if not player or not os.path.exists(sound):
        return
    cmd = [player, "-f", sound] if player.endswith("canberra-gtk-play") else [player, sound]
    uid = _invoking_uid()
    if os.geteuid() == 0 and uid:
        try:
            import pwd
            user = pwd.getpwuid(uid).pw_name
            cmd = ["sudo", "-u", user, "env", "XDG_RUNTIME_DIR=/run/user/%d" % uid] + cmd
        except KeyError:
            pass
    try:
        subprocess.Popen(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    except OSError:
        pass


def _key():
    """A line typed in the terminal or sent by the app (q then Enter), without blocking."""
    try:
        if select.select([sys.stdin], [], [], 0)[0]:
            return sys.stdin.readline().strip()[:1] or None
    except (OSError, ValueError):
        pass
    return None


def _load_config():
    if not os.path.exists(CONFIG):
        sys.exit("No config yet. Run:  python3 gateway.py list   then   python3 gateway.py setup --car SERIAL --tcm SERIAL")
    with open(CONFIG) as f:
        cfg = json.load(f)
    if cfg["car"] == cfg["tcm"]:
        sys.exit("config.json: car and tcm are the same adapter")
    return cfg


FORWARD_CHECKLIST = """
FORWARD MODE - the laptop will SEND every frame it receives to the other side.
Before typing FORWARD, check:
  [ ] The bench test passed on these two adapters (python3 gateway.py bench ...).
  [ ] KEY OFF and the bypass switch already on LAPTOP (learned 2026-12-19: starting on STOCK
      and flipping later makes the TCM restart and the dash P go blank). Key on only after
      this says Running.
  [ ] TCM-side adapter 120 ohm terminator ON; car-side adapter terminator OFF.
  [ ] Laptop on mains or charged, lid open; RomRaider and candump closed (they would hold the adapters).
  [ ] Engine runs only with the owner's go-ahead and a hand on the switch.
  [ ] Never flip the switch while moving. To finish: Park, flip to STOCK, then stop the program.
  [ ] Any beep or red banner: Park, flip the switch to STOCK first, then stop the program.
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
    for name in ("listen", "forward", "mirror"):
        p = sub.add_parser(name)
        p.add_argument("--duration", type=float, default=0, help="stop by itself after N seconds")
        p.add_argument("--no-beep", action="store_true")
    ck = sub.add_parser("check")
    ck.add_argument("logbase", help="log path without .log, e.g. logs/gw-20261213-101500-forward")
    a = ap.parse_args(argv)

    if a.cmd == "list":
        devs = scan_interfaces()
        if not devs:
            print("No CAN interfaces found. Plug in the candleLight adapter(s).")
        for iface, serial, driver, usb in devs:
            st = link_state(iface)
            mode = "-" if not st else "%s %s %s" % ("UP" if st[0] else "DOWN",
                                                     "LISTEN-ONLY" if st[1] else "NORMAL", st[2] or "")
            print("%-6s serial %-26s driver %-8s %s" % (iface, serial, driver, mode))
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
    _realtime(True)
    import atexit
    atexit.register(_realtime, False)
    if a.cmd == "bench":
        print("BENCH TEST: the two adapters must be wired ONLY to each other (H-H, L-L, GND),\n"
              "both terminators ON. NOT connected to the car.")
        if input("Type BENCH to start: ").strip() != "BENCH":
            return 1
        b = Bench(SocketCanPort("CAR", cfg["car"]), SocketCanPort("TCM", cfg["tcm"]),
                  load_capture(a.capture, a.seconds), a.speed)
        heard = b.probe_quiet()
        if heard:
            sys.exit("Heard %d frames I did not send: this is a live bus. Bench test refused." % heard)
        print("Quiet bus confirmed. Replaying %d car + %d TCM frames ..." % (len(b.plan["car"]), len(b.plan["tcm"])))
        print(json.dumps(b.run(), indent=2))
        return 0

    mirror = a.cmd == "mirror"
    forward = a.cmd in ("forward", "mirror")
    if forward:
        print(FORWARD_CHECKLIST)
        word = "MIRROR" if mirror else "FORWARD"
        if mirror:
            print("MIRROR: the gateway sends its OWN 0x420/0x421/0x422 to the car (own counter and\n"
                  "timing, data copied from the TCM). Engine-off, key-on first. Same switch rules.")
        if input("Type %s to start: " % word).strip() != word:
            print("Not started.")
            return 1
    gw = Gateway(SocketCanPort("CAR", cfg["car"]), SocketCanPort("TCM", cfg["tcm"]), forward,
                 log_dir=os.path.join(HERE, "logs"), beep=not a.no_beep, mirror=mirror)
    try:
        os.remove(MUTE_FILE)                       # a mute from an earlier run does not carry over
    except OSError:
        pass
    gw.start()
    print("Running in %s mode. Log: %s.log" % (gw.mode if forward else "LISTEN-ONLY", gw.log_base))
    if forward:
        print(">>> Running. The switch should already be on LAPTOP: now turn the key on. <<<")
    t_end = time.time() + a.duration if a.duration else None
    try:
        while True:
            time.sleep(1.0)
            line, alarms = gw.tick(1.0)
            write_status("running", gw.mode, line, alarms, gw.fatal)
            print(line + ("   [OK]" if not alarms else ""))
            for al in alarms:
                print("   !!! " + al)
            if alarms and gw.beep:
                _beep(long=bool(gw.fatal))
            k = _key()
            if k in ("q", "Q"):
                if forward:
                    ans = input("Is the bypass switch on STOCK? Type y to stop forwarding: ")
                    if ans.strip().lower() != "y":
                        print("Still forwarding.")
                        continue
                break
            if t_end and time.time() >= t_end:
                now = time.perf_counter()
                awake = any(x.last_rx is not None and now - x.last_rx < SILENT_S for x in (gw.car, gw.tcm))
                if forward and awake:
                    # owner 2026-12-19: never stop by a timer while the car is on - the car would lose
                    # its TCM. Keep going; stop only by hand (q / Ctrl+C) or once the bus is asleep.
                    if not getattr(gw, "_time_up_said", False):
                        print("   --duration is up but the car is awake: STILL RUNNING. "
                              "Stops when the key is off, or by hand.")
                        gw._event("duration reached with the car awake - kept running")
                        gw._time_up_said = True
                    continue
                break
    except KeyboardInterrupt:
        print("\nStopped with Ctrl+C.")
        if forward:
            print("!!! FORWARDING STOPPED - FLIP THE SWITCH TO STOCK NOW !!!")
            for _ in range(3):
                _beep(long=True)
    finally:
        gw.stop()
        write_status("stopped", gw.mode, fatal=gw.fatal)
        print(json.dumps(gw.summary(), indent=2))
        if forward:
            print("Forwarding stopped. The TCM only reaches the car with the switch on STOCK.")
            print("Check the run:  python3 gateway.py check %s" % gw.log_base)
    return 0


if __name__ == "__main__":
    sys.exit(main())
