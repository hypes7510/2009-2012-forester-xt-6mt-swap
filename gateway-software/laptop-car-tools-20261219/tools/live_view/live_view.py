#!/usr/bin/env python3
"""Live CAN viewer for the Forester - everything it can read, numbers + scrolling graphs.

LISTEN ONLY: opens raw CAN sockets and only reads. It never sends a frame, so it is safe
with the adapters in listen-only mode or while gateway.py is forwarding.

  python3 live_view.py                # both adapters, picked from the gateway's config.json
  python3 live_view.py can1 can0      # car-side interface, then TCM-side interface
Then open http://127.0.0.1:8765

What it shows
  1. TCM / transmission panel, decoded from decoded/TCU-MAP/TCU-BYTE-MAP.txt (checked bytes):
     gear now / gear going to, lever, shift mode, lock-up, torque-down, dash lamps,
     manual-mode display, ATF temp, turbine rpm, counters.
  2. Engine / car basics with graphs (engine rpm, speed, throttle, coolant, ...).
  3. Every signal in decoded/library-all-signals.dbc (106 RomRaider-style guesses; many share
     the same bytes, so most of them are NOT right - shown greyed as "library, unverified").
  4. Every CAN ID seen on each adapter: rate, last bytes, changed bytes highlighted.
Writes the curated values 10x a second to ~/car/logs/live-YYYYmmdd-HHMMSS.csv.

Not shown: OBD-II PIDs (mode 01). Those need the laptop to SEND requests on the car bus,
which this viewer never does.
"""
import json, os, re, socket, struct, subprocess, sys, threading, time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

HERE = os.path.dirname(os.path.abspath(__file__))
CAR = os.path.abspath(os.path.join(HERE, "..", ".."))
GW = os.path.join(CAR, "tools", "laptop_gateway_linux")
DBC = os.path.join(CAR, "decoded", "library-all-signals.dbc")
PORT = 8765
FMT = "=IB3x8s"

NAMES = {0x002: "steering/VDC", 0x070: "VDC", 0x075: "VDC", 0x410: "ECM", 0x411: "ECM",
         0x412: "ECM", 0x420: "TCM", 0x421: "TCM", 0x422: "TCM", 0x501: "VDC",
         0x511: "VDC", 0x512: "VDC", 0x513: "VDC", 0x514: "BIU", 0x576: "VDC",
         0x600: "ECM", 0x601: "ECM", 0x620: "BIU"}


# ---------------------------------------------------------------- DBC library
def load_dbc(path):
    sigs = []
    if not os.path.exists(path):
        return sigs
    rx = re.compile(r'SG_ (\S+) : (\d+)\|(\d+)@([01])([+-]) \(([^,]+),([^)]+)\) \[[^]]*\] "([^"]*)"')
    vals = {}
    for line in open(path):
        if line.startswith("VAL_"):
            p = line.split(None, 3)
            vals[p[2]] = dict(re.findall(r'(\d+) "([^"]*)"', p[3]))
    for line in open(path):
        m = rx.search(line)
        if not m:
            continue
        name, start, length, order, sign, k, off, unit = m.groups()
        cid = int(name.rsplit("_0x", 1)[1].split("_")[0], 16) if "_0x" in name else None
        if cid is None:
            continue
        sigs.append({"name": name, "id": cid, "start": int(start), "len": int(length),
                     "intel": order == "1", "signed": sign == "-", "k": float(k),
                     "off": float(off), "unit": unit, "vals": vals.get(name, {})})
    return sigs


def dbc_raw(sig, data):
    n = sig["len"]
    if sig["intel"]:
        v = (int.from_bytes(data, "little") >> sig["start"]) & ((1 << n) - 1)
    else:
        s = sig["start"]
        msb = (s // 8) * 8 + (7 - s % 8)
        sh = 64 - (msb + n)
        if sh < 0:
            return None
        v = (int.from_bytes(data, "big") >> sh) & ((1 << n) - 1)
    if sig["signed"] and v & (1 << (n - 1)):
        v -= 1 << n
    return v


# ---------------------------------------------------------------- checked TCM decode
GEAR = {0: "N", 1: "1", 2: "2", 3: "3", 4: "4", 7: "R", 8: "P"}
LEVER = {7: "P", 6: "R", 5: "N", 4: "D / sport gate", 8: "MANUAL (+/-)"}
MODE = {0xB: "normal", 0x8: "first 123 s after key-on", 0x1: "SPORT", 0x4: "MANUAL",
        0xD: "sport full throttle / kick-down", 0x6: "CRUISE active", 0x0: "unknown (00)"}
LOCK = {1: "open", 2: "engaging / slipping", 4: "LOCKED"}
TQ = {0: "none", 2: "kick-down", 3: "kick-down", 4: "shift", 7: "high-rpm shift"}


def tcm_decode(f):
    out = {}
    a, b, c = f.get(0x420), f.get(0x421), f.get(0x422)
    if a:
        hi, lo = a[1] >> 4, a[1] & 0x0F
        out["Gear now"] = GEAR.get(lo, "?%X" % lo)
        out["Gear going to"] = GEAR.get(hi, "?%X" % hi)
        out["Shifting"] = "YES" if hi != lo else "no"
        out["Driving range (engine running)"] = "yes" if a[2] & 0x80 else "no"
        out["Normal shift pattern"] = "yes" if a[2] & 0x40 else "no"
        out["Sport gate flag"] = "yes" if a[2] & 0x08 else "no"
        out["Torque converter"] = LOCK.get(a[2] & 0x07, "%d" % (a[2] & 7))
        out["Torque-down request"] = TQ.get(a[0], "%02X" % a[0])
        out["Turbine rpm"] = ">2040 (max)" if a[4] == 0xFF else int(a[4] * 8)
        b6 = a[6] - 256 if a[6] > 127 else a[6]
        out["Road load / slope estimate (unproven)"] = b6
    if b:
        out["Torque-down amount"] = "%.0f %%" % (b[1] / 2.55)
        out["Torque limit"] = "none" if b[0] == 0xFF else "%02X" % b[0]
        out["Shift mode"] = MODE.get(b[5] >> 4, "%02X" % b[5])
    if c:
        out["Lever"] = LEVER.get(c[2], "%02X" % c[2])
        lamps = {0x45: "bulb check (engine off)", 0x00: "none lit", 0x01: "SPORT lamp"}
        out["TCM dash lamps"] = lamps.get(c[0], "%02X" % c[0])
        if c[1]:
            g = c[1] & 7
            ud = ("up " if c[1] & 8 else "") + ("down" if c[1] & 0x10 else "")
            out["Manual display"] = "%d  (shift allowed: %s)" % (g, ud.strip() or "none")
        else:
            out["Manual display"] = "off"
        atf_c = c[5] - 50
        out["ATF temp"] = "%d F  (%d C)" % (round(atf_c * 9 / 5 + 32), atf_c)
    return out


def car_decode(f):
    out = {}
    yn = lambda x: "ON" if x else "off"
    e0, e1, e2 = f.get(0x410), f.get(0x411), f.get(0x412)
    if e0:
        out["Engine rpm"] = e0[5] | (e0[6] << 8)
        out["ECM key-on timer (first 123 s)"] = "running" if e0[7] & 0x20 else "done"
    if e1:
        out["Brake pedal (ECM)"] = "PRESSED" if e1[6] & 0x10 else "released"
        out["Cruise (ECM)"] = "ACTIVE" if e1[6] & 0x82 else "off"
    if e2:
        out["Throttle plate"] = "%.0f %%" % (e2[5] * 0.4)
    v = f.get(0x512)
    if v:
        out["Speed"] = "%.0f mph" % ((v[2] | (v[3] << 8)) * 0.035)
        out["Brake (VDC)"] = "PRESSED" if v[4] & 0x10 else "released"
    c = f.get(0x600)
    if c:
        out["Coolant"] = "%.0f F" % (c[3] * 1.8 - 39.5)
        out["Blower (ECM)"] = yn(c[6] & 1)
    b = f.get(0x620)
    if b:
        out["P switch (BIU)"] = "P" if b[2] & 0x04 else "not P"
        out["Driver door"] = "OPEN" if b[0] & 0x20 else "closed"
        sp = (b[0] >> 1) & 7
        out["Blower speed"] = sp if sp else "off"
    l = f.get(0x514)
    if l:
        out["Headlights / DRL"] = yn(l[3] & 0x04)
        out["Parking / tail lamps"] = yn(l[3] & 0x02)
        out["Rear defrost"] = yn(l[3] & 0x01)
    return out


# name: (id, fn, unit, lo, hi)  - graphed
GRAPHS = {
    "Engine rpm":   (0x410, lambda b: b[5] | (b[6] << 8), "rpm", 0, 7000),
    "Turbine rpm":  (0x420, lambda b: b[4] * 8, "rpm", 0, 2100),
    "Speed":        (0x512, lambda b: (b[2] | (b[3] << 8)) * 0.035, "mph", 0, 100),
    "Throttle":     (0x412, lambda b: b[5] * 0.4, "%", 0, 100),
    "Coolant":      (0x600, lambda b: b[3] * 1.8 - 39.5, "F", 0, 230),
    "ATF temp":     (0x422, lambda b: (b[5] - 50) * 1.8 + 32, "F", 0, 230),
    "Torque-down":  (0x421, lambda b: b[1] / 2.55, "%", 0, 100),
    "Slope estimate (unproven)": (0x420, lambda b: b[6] - 256 if b[6] > 127 else b[6], "", -40, 80),
}

LIB = load_dbc(DBC)
MUTE_FILE = os.path.join(GW, "MUTE-BEEPS")
STATUS_FILE = os.path.join(GW, "STATUS.json")


def mode_banner():
    """Which way the switch is (worked out from the buses) and whether the gateway is forwarding."""
    car, tcm = buses.get("car"), buses.get("tcm")
    car_fps = car["fps"] if car else 0
    tcm_fps = tcm["fps"] if tcm else 0
    car_420 = car["rate"].get(0x420, 0) if car else 0
    tcm_420 = tcm["rate"].get(0x420, 0) if tcm else 0
    gw = None
    try:
        st = json.load(open(STATUS_FILE))
        if st.get("state") == "running" and time.time() - st.get("t", 0) < 3:
            gw = st
    except (OSError, ValueError):
        pass
    fwd = gw is not None and gw.get("mode") in ("FORWARD", "MIRROR")
    mir = gw is not None and gw.get("mode") == "MIRROR"
    alarms = (gw or {}).get("alarms") or []
    fatal = (gw or {}).get("fatal")
    gtxt = (("gateway MIRRORING" if mir else "gateway FORWARDING") if fwd else "gateway running (listen only)") if gw else "gateway NOT running"
    if car_fps < 50 and tcm_fps < 50:
        return {"color": "grey", "title": "KEY OFF - bus asleep",
                "detail": gtxt + ". Switch position shows once the key is on."}
    if tcm_420 > 0:                      # the TCM is talking on the laptop's TCM-side wires -> LAPTOP
        if not fwd:
            return {"color": "red", "title": "LAPTOP MODE - GATEWAY NOT RUNNING",
                    "detail": "The car cannot hear its TCM. Park, then flip to STOCK."}
        if fatal:
            return {"color": "red", "title": "LAPTOP MODE - GATEWAY STOPPED WITH A FAULT",
                    "detail": fatal + "  -> Park, then flip to STOCK."}
        if car_fps < 50:
            return {"color": "red", "title": "LAPTOP MODE - LAPTOP HEARS NOTHING FROM THE CAR",
                    "detail": "Car side (OBD tap adapter) silent: OBD wires unplugged? The car gets no TCM. "
                              "Key off, flip to STOCK, check the car-side adapter's wires."}
        if car_420 < 80:
            return {"color": "red", "title": "LAPTOP MODE - TCM NOT REACHING THE CAR",
                    "detail": "TCM messages to the car: %d/s (normal 100). Park, then flip to STOCK." % car_420}
        if alarms:
            return {"color": "yellow", "title": "LAPTOP MODE - forwarding, with an alarm",
                    "detail": alarms[0]}
        return {"color": "green", "title": "LAPTOP MODE - " + ("MIRROR OK (laptop builds TCM messages)" if mir else "FORWARDING OK"),
                "detail": "TCM -> car %d/s, car -> TCM %d frames/s. %s" % (car_420, tcm_fps, (gw or {}).get("line", "")[10:])}
    if car_420 > 0:
        if fwd and not os.path.exists(MUTE_FILE):
            # STOCK while the gateway still forwards: its alarms now only say "TCM side quiet",
            # which is expected - mute them (cleared again at the next gateway start)
            try:
                open(MUTE_FILE, "w").write("auto-muted: STOCK seen while forwarding %s\n" % time.ctime())
            except OSError:
                pass
        return {"color": "blue", "title": "STOCK MODE" + (" (beeps auto-muted)" if fwd else ""),
                "detail": "TCM wired straight to the car. " + gtxt +
                          (" - flip back or stop it" if fwd else ", laptop only listening.")}
    return {"color": "red", "title": "NO TCM HEARD",
            "detail": "Car bus is awake but no TCM messages on either side. TCM unplugged or no power? " + gtxt}
lock = threading.Lock()
buses = {}   # role -> {"iface", "frames": {id: bytes}, "prev": {id: bytes}, "chg": {id:[t]*8}, "cnt": {id:n}, "rate": {id:hz}, "fps": n}


def ifaces_from_config():
    car, tcm = "can1", "can0"
    try:
        cfg = json.load(open(os.path.join(GW, "config.json")))
        out = subprocess.run([sys.executable, os.path.join(GW, "gateway.py"), "list"],
                             capture_output=True, text=True).stdout
        for line in out.splitlines():
            p = line.split()
            if len(p) > 2 and p[2] == cfg["car"]:
                car = p[0]
            if len(p) > 2 and p[2] == cfg["tcm"]:
                tcm = p[0]
    except Exception:
        pass
    return car, tcm


sys.path.insert(0, GW)
try:
    import gateway as _gw
except Exception:
    _gw = None


def serial_of(role):
    try:
        return json.load(open(os.path.join(GW, "config.json")))[role]
    except Exception:
        return None


def reader(role, iface):
    serial = serial_of(role) if _gw else None
    bus = {"iface": iface, "frames": {}, "chg": {}, "cnt": {}, "rate": {}, "fps": 0}
    with lock:
        buses[role] = bus
    s, t0, total = None, time.time(), 0
    while True:
        if s is None:
            if serial:                     # adapters can change name after a replug / USB reset
                iface = _gw.iface_for_serial(serial) or iface
                with lock:
                    bus["iface"] = iface
            try:
                s = socket.socket(socket.AF_CAN, socket.SOCK_RAW, socket.CAN_RAW)
                s.bind((iface,)); s.settimeout(0.5)
            except OSError:
                s = None; time.sleep(1); continue
        try:
            frame = s.recv(16)
        except socket.timeout:
            frame = None
        except OSError:
            s = None; time.sleep(1); continue
        now = time.time()
        if frame:
            cid, dlc, data = struct.unpack(FMT, frame)
            if cid & 0x20000000:   # error frame
                continue
            cid &= 0x7FF
            total += 1
            with lock:
                old = bus["frames"].get(cid)
                ch = bus["chg"].setdefault(cid, [0.0] * 8)
                if old:
                    for i in range(8):
                        if old[i] != data[i]:
                            ch[i] = now
                bus["frames"][cid] = data
                bus["cnt"][cid] = bus["cnt"].get(cid, 0) + 1
        if now - t0 >= 1.0:
            with lock:
                bus["fps"] = int(total / (now - t0))
                bus["rate"] = {k: round(v / (now - t0)) for k, v in bus["cnt"].items()}
                bus["cnt"] = {}
                for k in list(bus["frames"]):
                    if k not in bus["rate"] or bus["rate"][k] == 0:
                        bus["rate"][k] = 0
            t0, total = now, 0


def merged_frames():
    """Car side first; TCM-side frames fill in (TCM IDs) when the car side lacks them."""
    f = {}
    for role in ("tcm", "car"):
        b = buses.get(role)
        if b:
            for k, v in b["frames"].items():
                if b["rate"].get(k, 1) > 0 or k not in f:
                    f[k] = v
    return f


def snapshot():
    with lock:
        f = merged_frames()
        graphs = {}
        for n, (cid, fn, *_r) in GRAPHS.items():
            if cid in f:
                try:
                    graphs[n] = round(fn(f[cid]), 1)
                except Exception:
                    pass
        lib = []
        for s in LIB:
            if s["id"] in f:
                r = dbc_raw(s, f[s["id"]])
                if r is None:
                    continue
                if s["vals"]:
                    v = s["vals"].get(str(r), str(r))
                else:
                    v = round(r * s["k"] + s["off"], 3)
                lib.append([s["name"], v, s["unit"]])
        now = time.time()
        raw = {}
        for role, b in buses.items():
            raw[role] = {"iface": b["iface"], "fps": b["fps"], "ids": [
                ["%03X" % k, NAMES.get(k, ""), b["rate"].get(k, 0), b["frames"][k].hex(" ").upper(),
                 [1 if now - t < 0.5 else 0 for t in b["chg"].get(k, [0] * 8)]]
                for k in sorted(b["frames"])]}
        return {"t": now, "tcm": tcm_decode(f), "car": car_decode(f), "graphs": graphs, "lib": lib, "raw": raw,
                "meta": {n: [u, lo, hi] for n, (_, _, u, lo, hi) in GRAPHS.items()},
                "muted": os.path.exists(MUTE_FILE), "banner": mode_banner()}


def logger():
    path = os.path.expanduser("~/car/logs/live-%s.csv" % time.strftime("%Y%m%d-%H%M%S"))
    gn = list(GRAPHS)
    tn = ["Gear now", "Gear going to", "Lever", "Shift mode", "Torque converter", "Torque-down request"]
    with open(path, "w") as fh:
        fh.write("time,car_fps,tcm_fps," + ",".join(gn + tn) + "\n")
        while True:
            time.sleep(0.1)
            d = snapshot()
            fps = [str(d["raw"].get(r, {}).get("fps", "")) for r in ("car", "tcm")]
            row = [str(d["graphs"].get(n, "")) for n in gn] + [str(d["tcm"].get(n, "")) for n in tn]
            fh.write("%.1f,%s,%s\n" % (d["t"], ",".join(fps), ",".join(row)))
            fh.flush()


PAGE = r"""<!DOCTYPE html><html><head><meta charset="utf-8"><title>Forester live</title>
<style>
body{margin:0;background:#111;color:#ddd;font:13px system-ui,sans-serif}
header{display:flex;gap:16px;align-items:center;padding:8px 12px;background:#1b1b1b;flex-wrap:wrap;position:sticky;top:0;z-index:2}
.big{font-size:38px;font-weight:700;color:#7fd17f;text-align:center;line-height:1}
.small{color:#999;font-size:11px;text-align:center}
.st{color:#999}.ok{color:#7fd17f}.bad{color:#ff6b6b}
h2{font-size:14px;margin:14px 12px 6px;color:#9ecbff}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(230px,1fr));gap:4px 14px;padding:0 12px}
.kv{display:flex;justify-content:space-between;border-bottom:1px solid #222;padding:3px 0}
.kv b{color:#fff}
.row{display:grid;grid-template-columns:160px 1fr;align-items:center;border-top:1px solid #222}
.lab{padding:3px 12px}.num{font-size:22px;font-weight:600;color:#fff}.unit{color:#888;font-size:12px}
canvas.g{width:100%;height:60px;display:block}
table{border-collapse:collapse;margin:0 12px;font:12px ui-monospace,monospace}
td,th{padding:2px 8px;border-bottom:1px solid #222;text-align:left}
th{color:#999;font-weight:normal}
.hot{background:#6b4a00;color:#fff}
.lib td{color:#888}
@keyframes blink{50%{filter:brightness(1.6)}}
details{margin:0 0 10px}summary{cursor:pointer;padding:4px 12px;color:#9ecbff}
.cols{display:flex;gap:20px;flex-wrap:wrap}
</style></head><body>
<header>
 <div><div class="big" id="gear">-</div><div class="small">gear now</div></div>
 <div><div class="big" id="lever" style="color:#ffb74d">-</div><div class="small">lever</div></div>
 <div><div class="big" id="rpm" style="color:#4fc3f7">-</div><div class="small">engine rpm</div></div>
 <div><div class="big" id="mph" style="color:#fff">-</div><div class="small">mph</div></div>
 <div><div><b>Forester live</b> <span class="st">listen only - sends nothing</span></div>
  <div id="bus_car" class="st">car side: waiting</div><div id="bus_tcm" class="st">TCM side: waiting</div></div>
 <button id="mute" onclick="toggleMute()" style="font-size:16px;padding:8px 14px;border-radius:6px;border:0;background:#c62828;color:#fff;cursor:pointer">MUTE BEEPS</button>
 <div class="st">graph window <select id="win"><option>30</option><option selected>60</option><option>120</option><option>300</option></select> s</div>
</header>
<div id="banner" style="margin:8px 12px;padding:14px 18px;border-radius:8px;background:#333">
 <div id="b_title" style="font-size:30px;font-weight:800">-</div><div id="b_detail" style="font-size:15px;margin-top:4px">-</div></div>
<h2>Transmission (TCM) - decoded from the checked byte map</h2><div class="grid" id="tcm"></div>
<h2>Car / engine - decoded</h2><div class="grid" id="car"></div>
<h2>Graphs</h2><div id="rows"></div>
<script>
const COLORS=["#4fc3f7","#ffb74d","#81c784","#e57373","#ba68c8","#fff176","#90a4ae","#f48fb1"];
let meta=null,hist=[];
function build(m){meta=m;const box=document.getElementById('rows');
 Object.keys(m).forEach((n,i)=>{const r=document.createElement('div');r.className='row';
  r.innerHTML=`<div class="lab">${n}<br><span class="num" id="v${i}">-</span> <span class="unit">${m[n][0]}</span></div><canvas class="g" id="c${i}"></canvas>`;
  box.appendChild(r);});}
function draw(){if(!meta)return;const W=+document.getElementById('win').value,now=Date.now()/1000,dp=devicePixelRatio;
 Object.keys(meta).forEach((n,i)=>{const c=document.getElementById('c'+i),w=c.width=c.clientWidth*dp,h=c.height=c.clientHeight*dp,x=c.getContext('2d');
  const [u,lo,hi]=meta[n];x.strokeStyle='#2a2a2a';x.beginPath();for(let k=1;k<4;k++){x.moveTo(0,h*k/4);x.lineTo(w,h*k/4);}x.stroke();
  x.fillStyle='#666';x.font=(10*dp)+'px sans-serif';x.fillText(hi,3,11*dp);x.fillText(lo,3,h-3);
  x.strokeStyle=COLORS[i%COLORS.length];x.lineWidth=1.6*dp;x.beginPath();let s=false;
  for(const p of hist){const v=p.v[n];if(v===undefined)continue;const px=w*(1-(now-p.t)/W);if(px<0)continue;
   const py=h-(Math.max(lo,Math.min(hi,v))-lo)/(hi-lo)*h;if(!s){x.moveTo(px,py);s=true}else x.lineTo(px,py);}x.stroke();});}
function esc(s){return String(s).replace(/[&<>]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;'}[c]))}
function rawTable(id,r){const t=document.getElementById(id);if(!r){t.innerHTML='<tr><td>no adapter</td></tr>';return;}
 let h='<tr><th>ID</th><th>from</th><th>Hz</th><th>bytes 0..7</th></tr>';
 for(const [cid,who,hz,hex,chg] of r.ids){const b=hex.split(' ').map((x,i)=>`<span class="${chg[i]?'hot':''}">${x}</span>`).join(' ');
  h+=`<tr><td>${cid}</td><td>${who}</td><td>${hz}</td><td>${b}</td></tr>`;}
 t.innerHTML=h;}
async function tick(){try{const d=await (await fetch('/data')).json();if(!meta)build(d.meta);
 hist.push({t:d.t,v:d.graphs});while(hist.length&&hist[0].t<d.t-310)hist.shift();
 const T=d.tcm;document.getElementById('gear').textContent=T['Gear now']||'-';
 document.getElementById('lever').textContent=(T['Lever']||'-').split(' ')[0];
 document.getElementById('rpm').textContent=d.graphs['Engine rpm']??'-';
 document.getElementById('mph').textContent=d.graphs['Speed']!==undefined?Math.round(d.graphs['Speed']):'-';
 showMute(d.muted);
 {const B=d.banner,C={green:['#1b5e20','#fff'],yellow:['#f9a825','#000'],red:['#b71c1c','#fff'],blue:['#0d47a1','#fff'],grey:['#333','#ccc']}[B.color]||['#333','#fff'];
  const el=document.getElementById('banner');el.style.background=C[0];el.style.color=C[1];
  document.getElementById('b_title').textContent=B.title;document.getElementById('b_detail').textContent=B.detail;
  el.style.animation=B.color==='red'?'blink 1s step-start infinite':'none';}
 document.getElementById('tcm').innerHTML=Object.entries(T).map(([k,v])=>`<div class="kv"><span>${esc(k)}</span><b>${esc(v)}</b></div>`).join('')||'<span class="st">no TCM messages</span>';
 for(const role of ['car','tcm']){const r=d.raw[role],el=document.getElementById('bus_'+role);
  if(!r){el.textContent=role+' side: no adapter';continue;}
  const live=r.fps>50;el.className=live?'ok':'st';
  el.textContent=`${role==='car'?'car side (OBD2 tap)':'TCM side'} ${r.iface}: ${r.fps} frames/s, ${r.ids.length} IDs`+(live?'':(role==='tcm'?' (quiet - normal on STOCK)':' (quiet - key off?)'));
}
 Object.keys(meta).forEach((n,i)=>{const v=d.graphs[n];document.getElementById('v'+i).textContent=v===undefined?'-':v;});
 document.getElementById('car').innerHTML=Object.entries(d.car).map(([k,v])=>`<div class="kv"><span>${esc(k)}</span><b>${esc(v)}</b></div>`).join('')||'<span class="st">no car messages</span>';
}catch(e){document.getElementById('bus_car').textContent='viewer not reachable';}draw();}
async function toggleMute(){await fetch('/mute',{method:'POST'});}
function showMute(m){const b=document.getElementById('mute');b.textContent=m?'BEEPS MUTED (tap to unmute)':'MUTE BEEPS';b.style.background=m?'#555':'#c62828';}
setInterval(tick,100);window.onresize=draw;
</script></body></html>"""


class H(BaseHTTPRequestHandler):
    def log_message(self, *a):
        pass

    def do_POST(self):
        if self.path.startswith("/mute"):
            if os.path.exists(MUTE_FILE):
                os.remove(MUTE_FILE)
            else:
                open(MUTE_FILE, "w").write("muted from the live viewer %s\n" % time.ctime())
        self.send_response(204)
        self.end_headers()

    def do_GET(self):
        if self.path.startswith("/data"):
            body = json.dumps(snapshot()).encode(); ctype = "application/json"
        else:
            body = PAGE.encode(); ctype = "text/html; charset=utf-8"
        self.send_response(200)
        self.send_header("Content-Type", ctype)
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)


def main():
    if len(sys.argv) > 1:
        car = sys.argv[1]; tcm = sys.argv[2] if len(sys.argv) > 2 else None
    else:
        car, tcm = ifaces_from_config()
    threading.Thread(target=reader, args=("car", car), daemon=True).start()
    if tcm:
        threading.Thread(target=reader, args=("tcm", tcm), daemon=True).start()
    threading.Thread(target=logger, daemon=True).start()
    print("Live viewer (listen only): car side %s, TCM side %s, %d library signals -> http://127.0.0.1:%d"
          % (car, tcm, len(LIB), PORT), flush=True)
    ThreadingHTTPServer(("127.0.0.1", PORT), H).serve_forever()


if __name__ == "__main__":
    main()
