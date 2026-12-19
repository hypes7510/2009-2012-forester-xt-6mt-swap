"""Build gateway_carrier.kicad_sch (+ gateway.kicad_sym) from design.py.

Every pin gets a short wire stub and a net label (connectivity by label), unused pins get a no-connect flag.
Run with any Python 3:  python build_sch.py
"""
import os, re, sys, uuid
sys.path.insert(0, os.path.dirname(__file__))
import design

KLIB = r'A:\AI-AppStorage-owner\Tools\KiCad\10.0\share\kicad\symbols'
PROJ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NAME = 'gateway_carrier'
NS = uuid.UUID('6f1c2a7e-0b8e-4d2a-9a51-5a3c1d2b7e10')
ROOT_UUID = str(uuid.uuid5(NS, 'root'))
SCH_VERSION = '20260306'
PAPER, PAPER_W, PAPER_H = 'A0', 1189, 841   # v2c/d: grew past A1


def uid(*parts):
    return str(uuid.uuid5(NS, '/'.join(str(p) for p in parts)))


# ----------------------------------------------------------------------------- library access
def top_blocks(txt):
    i = 0
    while True:
        j = txt.find('\n\t(symbol "', i)
        if j < 0:
            return
        k = j + 2
        depth = 0
        for p in range(k, len(txt)):
            c = txt[p]
            if c == '(':
                depth += 1
            elif c == ')':
                depth -= 1
                if depth == 0:
                    yield txt[k:p + 1]
                    i = p
                    break


_cache = {}


def lib_block(lib, name):
    if lib not in _cache:
        txt = open(os.path.join(KLIB, lib + '.kicad_sym'), encoding='utf-8').read()
        _cache[lib] = {re.match(r'\(symbol "([^"]+)"', b).group(1): b for b in top_blocks(txt)}
    b = _cache[lib][name]
    m = re.search(r'\(extends "([^"]+)"\)', b)
    if m:  # flatten: take the parent body, rename it, keep the child's properties
        parent = m.group(1)
        pb = _cache[lib][parent]
        pb = pb.replace(f'(symbol "{parent}_', f'(symbol "{name}_')
        pb = pb.replace(f'(symbol "{parent}"', f'(symbol "{name}"', 1)
        for prop in ('Value', 'Footprint', 'Datasheet', 'Description'):
            cm = re.search(r'\(property "%s" "((?:[^"\\]|\\.)*)"' % prop, b)
            if cm:
                pb = re.sub(r'(\(property "%s" ")((?:[^"\\]|\\.)*)(")' % prop,
                            lambda mm: mm.group(1) + cm.group(1) + mm.group(3), pb, count=1)
        b = pb
    return b


def set_pin_type(block, number, newtype):
    """Change the electrical type of pin <number> inside a symbol block."""
    out, n = [], 0
    for m in re.finditer(r'\(pin (\w+) (\w+)', block):
        start = m.start()
        depth, p = 0, start
        while True:
            if block[p] == '(':
                depth += 1
            elif block[p] == ')':
                depth -= 1
                if depth == 0:
                    break
            p += 1
        seg = block[start:p + 1]
        if re.search(r'\(number "%s"' % re.escape(number), seg):
            out.append((start, m.end(), f'(pin {newtype} {m.group(2)}'))
            n += 1
    for s, e, rep in reversed(out):
        block = block[:s] + rep + block[e:]
    assert n >= 1, f'pin {number} not found'
    return block


# ----------------------------------------------------------------------------- custom symbols
def _pin(t, x, y, a, name, num):
    return (f'(pin {t} line (at {x} {y} {a}) (length 2.54) '
            f'(name "{name}" (effects (font (size 1.27 1.27)))) '
            f'(number "{num}" (effects (font (size 1.27 1.27)))))')


def _sym(name, ref, value, fp, ds, desc, rect, pins):
    x0, y0, x1, y1 = rect
    return (f'(symbol "{name}" (pin_names (offset 1.016)) (exclude_from_sim no) (in_bom yes) (on_board yes)\n'
            f' (property "Reference" "{ref}" (at {x0} {y0 + 1.27} 0) (effects (font (size 1.27 1.27)) (justify left)))\n'
            f' (property "Value" "{value}" (at {x0} {y1 - 1.27} 0) (effects (font (size 1.27 1.27)) (justify left)))\n'
            f' (property "Footprint" "{fp}" (at 0 0 0) (hide yes) (effects (font (size 1.27 1.27))))\n'
            f' (property "Datasheet" "{ds}" (at 0 0 0) (hide yes) (effects (font (size 1.27 1.27))))\n'
            f' (property "Description" "{desc}" (at 0 0 0) (hide yes) (effects (font (size 1.27 1.27))))\n'
            f' (symbol "{name}_0_1" (rectangle (start {x0} {y0}) (end {x1} {y1}) '
            f'(stroke (width 0.254) (type default)) (fill (type background))))\n'
            f' (symbol "{name}_1_1" ' + ' '.join(pins) + '))')


CUSTOM = {
    'TQ2-4.5V': _sym(
        'TQ2-4.5V', 'K', 'TQ2-4.5V', 'gateway:Relay_Panasonic_TQ2_THT',
        'https://industry.panasonic.com/global/en/products/control/relay/signal/number/atq206',
        'Panasonic TQ2 DPDT signal relay, single side stable. Pin numbers per Panasonic schematic (bottom view)',
        (-7.62, 10.16, 7.62, -10.16),
        [_pin('passive', -10.16, 7.62, 0, 'COIL+', '1'), _pin('passive', -10.16, 2.54, 0, 'COIL-', '10'),
         _pin('passive', -10.16, -5.08, 0, 'n.c.', '5'), _pin('passive', -10.16, -7.62, 0, 'n.c.', '6'),
         _pin('passive', 10.16, 7.62, 180, 'COM1', '3'), _pin('passive', 10.16, 5.08, 180, 'NC1', '2'),
         _pin('passive', 10.16, 2.54, 180, 'NO1', '4'), _pin('passive', 10.16, -2.54, 180, 'COM2', '8'),
         _pin('passive', 10.16, -5.08, 180, 'NC2', '9'), _pin('passive', 10.16, -7.62, 180, 'NO2', '7')]),
    'Pololu_D36V28F5': _sym(
        'Pololu_D36V28F5', 'U', 'D36V28F5', 'gateway:Pololu_D36V28Fx_Socket',
        'https://www.pololu.com/product/3782',
        'Pololu 5V 3.2A step-down regulator module, plugged into sockets. Edge pins EN VIN GND GND VOUT, PG inboard',
        (-7.62, 5.08, 7.62, -5.08),
        [_pin('power_in', -10.16, 2.54, 0, 'VIN', '2'), _pin('input', -10.16, -2.54, 0, 'EN', '1'),
         _pin('power_out', 10.16, 2.54, 180, 'VOUT', '5'), _pin('open_collector', 10.16, -2.54, 180, 'PG', '6'),
         _pin('power_in', -2.54, -7.62, 90, 'GND', '3'), _pin('power_in', 2.54, -7.62, 90, 'GND', '4')]),
    'TPS3824-33': _sym(
        'TPS3824-33', 'U', 'TPS3824-33', 'Package_TO_SOT_SMD:SOT-23-5_HandSoldering',
        'https://www.ti.com/lit/ds/symlink/tps3823.pdf',
        'TI supervisor + watchdog, DBV: 1 RESET (active low), 2 GND, 3 RESET (active high), 4 WDI, 5 VDD. -33: VIT- 2.93 V typ, td ~200 ms, watchdog ~1.6 s',
        (-5.08, 5.08, 5.08, -5.08),
        [_pin('power_in', -7.62, 2.54, 0, 'VDD', '5'), _pin('input', -7.62, -2.54, 0, 'WDI', '4'),
         _pin('output', 7.62, 2.54, 180, '~{RESET}', '1'), _pin('output', 7.62, -2.54, 180, 'RESET', '3'),
         _pin('power_in', 0, -7.62, 90, 'GND', '2')]),
    'CAN_ESD_SOT23': _sym(
        'CAN_ESD_SOT23', 'E', 'ESD2CAN24-Q1', 'Package_TO_SOT_SMD:SOT-23_Handsoldering',
        'https://www.ti.com/lit/ds/symlink/esd2can24-q1.pdf',
        'Dual bidirectional CAN ESD protection, SOT-23: 1 IO (CANH), 2 IO (CANL), 3 GND',
        (-5.08, 5.08, 5.08, -5.08),
        [_pin('passive', -7.62, 2.54, 0, 'IO1', '1'), _pin('passive', -7.62, -2.54, 0, 'IO2', '2'),
         _pin('passive', 0, -7.62, 90, 'GND', '3')]),
}


def write_custom_lib():
    with open(os.path.join(PROJ, 'gateway.kicad_sym'), 'w', encoding='utf-8', newline='\n') as f:
        f.write('(kicad_symbol_lib (version 20251024) (generator "gateway_gen") (generator_version "10.0")\n')
        for b in CUSTOM.values():
            f.write(b + '\n')
        f.write(')\n')


def symbol_def(lib_id):
    lib, name = lib_id.split(':', 1)
    b = CUSTOM[name] if lib == 'gateway' else lib_block(lib, name)
    # pin type fixes found during review (see CARRIER-BOARD-SPEC / chat log)
    if lib_id == 'Interface_CAN_LIN:MCP251863T-H-SS':
        b = set_pin_type(b, '23', 'input')          # TXD is the transceiver INPUT
        b = set_pin_type(b, '11', 'tri_state')      # SDO is high-Z when nCS is high (DS p.70): A and D share MISO
    if lib_id == 'Interface_CAN_LIN:MCP2517FD-xSL':  # used for the MCP2518FD (identical SOIC-14 pinout, DS20006027B Table 1-1)
        b = set_pin_type(b, '12', 'tri_state')      # SDO: "SDO High Z: nCS rising to SDO Z" (DS20006027B SPI timing): A and D share MISO
    if lib_id == 'MCU_Module:RaspberryPi_Pico':
        for p in ('3', '33', '40'):                  # GND / AGND / VBUS: passive so two Picos may share GND
            b = set_pin_type(b, p, 'passive')
    return b


def pins_of(block):
    pins = []
    for m in re.finditer(r'\(pin (\w+) \w+\s*\(at ([-\d.]+) ([-\d.]+) (\d+)\)', block):
        seg = block[m.start(): block.find('(number', m.start()) + 60]
        num = re.search(r'\(number "([^"]*)"', seg).group(1)
        pins.append(dict(type=m.group(1), num=num, x=float(m.group(2)), y=float(m.group(3)), a=int(m.group(4))))
    return pins


def body_rect(block, pins):
    xs, ys = [p['x'] for p in pins], [p['y'] for p in pins]
    for m in re.finditer(r'\(rectangle\s*\(start ([-\d.]+) ([-\d.]+)\)\s*\(end ([-\d.]+) ([-\d.]+)\)', block):
        xs += [float(m.group(1)), float(m.group(3))]
        ys += [float(m.group(2)), float(m.group(4))]
    if not xs:
        xs, ys = [-2.54, 2.54], [-2.54, 2.54]
    return min(xs), min(ys), max(xs), max(ys)


# ----------------------------------------------------------------------------- placement
STUB = 2.54
CH = 1.15  # mm per label character (1.27 mm font)
DIRS = {0: (-1, 0), 180: (1, 0), 90: (0, 1), 270: (0, -1)}  # pin angle -> outward direction in SCHEMATIC coords (y down)


def g(v):  # snap to 1.27 grid
    return round(round(v / 1.27) * 1.27, 4)


def build():
    write_custom_lib()
    defs, pinmap = {}, {}
    for c in design.comps:
        if c['lib_id'] not in defs:
            defs[c['lib_id']] = symbol_def(c['lib_id'])
            pinmap[c['lib_id']] = pins_of(defs[c['lib_id']])
    # ------- strict checks: every symbol pin listed, no unknown pins, nets >= 2 pins
    errors, nets = [], {}
    for c in design.comps:
        sym_pins = {p['num'] for p in pinmap[c['lib_id']]}
        listed = set(c['pins'])
        if sym_pins - listed:
            errors.append(f"{c['ref']}: pins not listed {sorted(sym_pins - listed)}")
        if listed - sym_pins:
            errors.append(f"{c['ref']}: unknown pins {sorted(listed - sym_pins)}")
        for p, n in c['pins'].items():
            if n:
                nets.setdefault(n, []).append(f"{c['ref']}.{p}")
    for n, ps in nets.items():
        if len(ps) < 2:
            errors.append(f'net {n} has only {ps}')
    refs = [c['ref'] for c in design.comps]
    dup = {r for r in refs if refs.count(r) > 1}
    if dup:
        errors.append(f'duplicate refs {dup}')
    if errors:
        print('DESIGN ERRORS:'); print('\n'.join(errors)); sys.exit(1)

    # ------- per-component footprint on the sheet
    items = []
    for c in design.comps:
        pins = pinmap[c['lib_id']]
        bx0, by0, bx1, by1 = body_rect(defs[c['lib_id']], pins)
        # schematic coords: x same, y = -y
        X0, X1, Y0, Y1 = bx0, bx1, -by1, -by0
        for p in pins:
            n = c['pins'].get(p['num'])
            dx, dy = DIRS[p['a']]
            px, py = p['x'], -p['y']
            L = STUB + (CH * len(n) + 1.5 if n else 1.5)
            ex, ey = px + dx * L, py + dy * L
            X0, X1, Y0, Y1 = min(X0, ex, px), max(X1, ex, px), min(Y0, ey, py), max(Y1, ey, py)
        X0 -= 3; X1 += 3; Y0 -= 5; Y1 += 6
        items.append(dict(c=c, pins=pins, bb=(X0, Y0, X1, Y1)))

    groups = {}
    for it in items:
        groups.setdefault(it['c']['group'], []).append(it)
    order = ['power', 'flags', 'pico_main', 'links', 'leds', 'sense', 'pico_backup', 'relay', 'conn', 'mech',
             'reset', 'strap', 'inputs', 'cpulse', 'testpoints', 'nettie', 'can_A', 'can_B', 'can_C', 'can_D']
    titles = {'power': 'POWER: two independent paths (F1/D1/U1 main, F2/D4/U2 backup)',
              'flags': 'ERC power flags', 'pico_main': 'MAIN Pico 2 (U3)', 'pico_backup': 'BACKUP Pico 2 (U4)',
              'links': 'Pico <-> Pico links (series R each: 4.7k UART, 2.2k on pulled-down lines)', 'leds': 'Status LEDs',
              'sense': '12 V sense (100k/15k + BAT54S)', 'cpulse': 'v2c: channel C automatic TX inhibit (backup GP9 pulse -> pump -> Schmitt U6 -> Q6)', 'testpoints': 'v2f-P test points TP01-TP19 (bare pads, not assembled)', 'nettie': 'ESD flow-through 0R links R90-R95 (connector -> ESD pad -> 0R -> board)', 'relay': 'Bypass relay K1 TQ2-4.5V + PULSE drive (holds only while GP2 toggles)',
              'conn': 'Connectors J2 (X1 cable), J4 (CAN D), J6 (spare GPIO)', 'mech': 'Mounting holes',
              'reset': 'Backup -> main RUN reset, open-drain, ALL DNP on v1 (fit all four or none)',
              'strap': '6MT FITTED strap: one pole per Pico, OFF = automatic fitted (safe)',
              'inputs': 'Spare 12 V inputs IN1/IN2 to both Picos (22k/6.8k + BAT54S each)',
              'can_A': 'CAN A: car side (main Pico SPI0) - term OFF', 'can_B': 'CAN B: TCM side via K1 NO (main SPI1) - term ON',
              'can_C': 'CAN C: backup (backup Pico SPI0) - term OFF', 'can_D': 'CAN D: SPARE expansion (main SPI0) - term user'}
    GW = {'pico_main': 150, 'pico_backup': 150, 'power': 300}
    SHEET_W, MARGIN = PAPER_W, 20
    gx, gy, row_h = MARGIN, MARGIN + 15, 0
    placed = []
    texts = []
    for gname in order:
        its = groups.get(gname, [])
        if not its:
            continue
        maxw = GW.get(gname, 280)
        # shelf pack inside group
        x, y, sh, gw = 0, 0, 0, 0
        local = []
        for it in its:
            X0, Y0, X1, Y1 = it['bb']
            w, h = X1 - X0, Y1 - Y0
            if x > 0 and x + w > maxw:
                x, y, sh = 0, y + sh, 0
            local.append((it, x - X0, y - Y0))
            x += w; sh = max(sh, h); gw = max(gw, x)
        gh = y + sh
        gw = max(gw, len(titles.get(gname, gname)) * 2.3)
        if gx + gw > SHEET_W - MARGIN:
            gx, gy, row_h = MARGIN, gy + row_h + 25, 0
        texts.append((titles.get(gname, gname), gx, gy - 6))
        for it, ox, oy in local:
            placed.append((it, g(gx + ox), g(gy + oy)))
        gx += gw + 25
        row_h = max(row_h, gh)
    sheet_h = gy + row_h + MARGIN
    paper = PAPER
    if sheet_h > PAPER_H:
        print(f'WARNING: content height {sheet_h:.0f} mm exceeds {PAPER} ({PAPER_H} mm)')

    # ------- write schematic
    out = []
    w = out.append
    w(f'(kicad_sch (version {SCH_VERSION}) (generator "eeschema") (generator_version "10.0")')
    w(f' (uuid "{ROOT_UUID}") (paper "{paper}")')
    w(' (title_block (title "Gateway carrier board v2d (pulse relay drive + automatic TX inhibit)") (date "2026-12-16") (rev "v2d-draft")'
      ' (company "2010 Forester XT 6MT swap") (comment 1 "Generated from gen/design.py - edit there, not here")'
      ' (comment 2 "Spec: gateway_plans_20261211/CARRIER-BOARD-SPEC.md"))')
    w(' (lib_symbols')
    for lib_id, b in defs.items():
        name = lib_id.split(':', 1)[1]
        w('  ' + b.replace(f'(symbol "{name}"', f'(symbol "{lib_id}"', 1))
    w(' )')
    for t, x, y in texts:
        w(f' (text "{t}" (exclude_from_sim no) (at {g(x)} {g(y)} 0) (effects (font (size 2.54 2.54) (bold yes)) (justify left bottom)) (uuid "{uid("t", t)}"))')
    for it, X, Y in placed:
        c = it['c']
        lib_id = c['lib_id']
        is_flag = lib_id.startswith('power:')
        b = defs[lib_id]
        w(f' (symbol (lib_id "{lib_id}") (at {X} {Y} 0) (unit 1) (exclude_from_sim no)'
          f' (in_bom {"no" if is_flag or lib_id.startswith("Mechanical:") or c["group"] == "testpoints" else "yes"}) (on_board {"no" if is_flag else "yes"}) (dnp {"yes" if c.get("dnp") else "no"})'
          f' (uuid "{uid("sym", c["ref"])}")')
        # property positions: from the library definition, moved to the instance
        for prop, val in (('Reference', c['ref']), ('Value', c['value']), ('Footprint', c['fp']),
                          ('Datasheet', ''), ('Description', ''), ('MPN', c.get('mpn', ''))):
            m = re.search(r'\(property "%s" "(?:[^"\\]|\\.)*"\s*\(at ([-\d.]+) ([-\d.]+) ([-\d.]+)\)' % prop, b)
            px, py, pa = (float(m.group(1)), float(m.group(2)), m.group(3)) if m else (0, 0, '0')
            hide = '' if prop in ('Reference', 'Value') and not is_flag else ' (hide yes)'
            if prop == 'Reference' and is_flag:
                hide = ' (hide yes)'
            if prop == 'Value' and is_flag:
                hide = ' (hide yes)'
            v = val.replace('"', '\\"')
            w(f'  (property "{prop}" "{v}" (at {g(X + px)} {g(Y - py)} {pa}){hide} (effects (font (size 1.27 1.27))))')
        for p in it['pins']:
            w(f'  (pin "{p["num"]}" (uuid "{uid("pin", c["ref"], p["num"])}"))')
        w(f'  (instances (project "{NAME}" (path "/{ROOT_UUID}" (reference "{c["ref"]}") (unit 1)))))')
        # stubs, labels, no-connects (one per unique pin location)
        done = {}
        for p in it['pins']:
            n = c['pins'].get(p['num'])
            px, py = g(X + p['x']), g(Y - p['y'])
            key = (px, py)
            if key in done:
                if done[key] != n:
                    raise SystemExit(f"{c['ref']}: stacked pins at {key} on different nets {done[key]} / {n}")
                continue
            done[key] = n
            if not n:
                w(f' (no_connect (at {px} {py}) (uuid "{uid("nc", c["ref"], p["num"])}"))')
                continue
            dx, dy = DIRS[p['a']]
            ex, ey = g(px + dx * STUB), g(py + dy * STUB)
            w(f' (wire (pts (xy {px} {py}) (xy {ex} {ey})) (stroke (width 0) (type default)) (uuid "{uid("w", c["ref"], p["num"])}"))')
            ang = {(-1, 0): 180, (1, 0): 0, (0, -1): 90, (0, 1): 270}[(dx, dy)]
            just = 'left bottom' if ang in (0, 90) else 'right bottom'
            w(f' (label "{n}" (at {ex} {ey} {ang}) (effects (font (size 1.27 1.27)) (justify {just})) (uuid "{uid("l", c["ref"], p["num"])}"))')
    w(' (sheet_instances (path "/" (page "1")))')
    w(' (embedded_fonts no)')
    w(')')
    path = os.path.join(PROJ, NAME + '.kicad_sch')
    with open(path, 'w', encoding='utf-8', newline='\n') as f:
        f.write('\n'.join(out) + '\n')
    print(f'wrote {path}: {len(design.comps)} parts, {len(nets)} nets, sheet height {sheet_h:.0f} mm')
    return nets


if __name__ == '__main__':
    build()
