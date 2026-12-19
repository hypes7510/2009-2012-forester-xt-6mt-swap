"""Build gateway_carrier.kicad_pcb from KiCad's exported netlist (out/gateway_carrier.net).
Run with KiCad's Python:  A:\\AI-AppStorage-owner\\Tools\\KiCad\\10.0\\bin\\python.exe build_pcb.py [place|route|finish]
"""
import os, re, sys, subprocess
import pcbnew

PROJ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KFP = r'A:\AI-AppStorage-owner\Tools\KiCad\10.0\share\kicad\footprints'
NETF = os.path.join(PROJ, 'out', 'gateway_carrier.net')
PCB = os.path.join(PROJ, 'gateway_carrier.kicad_pcb')
FR = r'A:\AI-AppStorage-owner\Tools\freerouting-cli-2.6.0\freerouting-cli.exe'
W, H = 180.0, 104.0   # board size mm


def mm(v):
    return pcbnew.FromMM(v)


def V(x, y):
    return pcbnew.VECTOR2I(mm(x), mm(y))


# ----------------------------------------------------------------------------- netlist
def read_netlist():
    t = open(NETF, encoding='utf-8').read()
    comps = {}
    for m in re.finditer(r'\(comp \(ref "([^"]+)"\)(.*?)\n\s*\(tstamps|\(comp \(ref "([^"]+)"\)(.*?)\(sheetpath', t, re.S):
        pass
    # robust: split on '(comp (ref'
    for blk in re.split(r'\(comp\s+\(ref "', t)[1:]:
        ref = blk.split('"', 1)[0]
        val = re.search(r'\(value "((?:[^"\\]|\\.)*)"\)', blk)
        fp = re.search(r'\(footprint "([^"]*)"\)', blk)
        comps[ref] = dict(value=val.group(1) if val else '', fp=fp.group(1) if fp else '')
    nets = {}
    for blk in re.split(r'\(comp\s+\(ref "', t)[1:]:
        ref = blk.split('"', 1)[0]
        ts = re.search(r'\(tstamps "([0-9a-f-]{36})"\)', blk)
        mpn = re.search(r'\(property\s+\(name "MPN"\)\s+\(value "([^"]*)"\)', blk)
        comps[ref]['uuid'] = ts.group(1) if ts else None
        comps[ref]['mpn'] = mpn.group(1) if mpn else ''
    for blk in re.split(r'\(net\s+\(code ', t)[1:]:
        name = re.search(r'\(name "([^"]*)"\)', blk).group(1)   # keep KiCad's '/' prefix (schematic parity)
        for nm in re.finditer(r'\(node\s+\(ref "([^"]+)"\)\s+\(pin "([^"]+)"\)', blk):
            nets.setdefault(name, []).append((nm.group(1), nm.group(2)))
    print(f'netlist: {len(comps)} comps, {len(nets)} nets, {sum(len(v) for v in nets.values())} nodes')
    return comps, nets


# ----------------------------------------------------------------------------- placement plan
# fixed: ref -> (x, y, rotation_deg)   (x, y = footprint origin)
FIXED = {
    'H1': (4, 4, 0), 'H2': (W - 4, 4, 0), 'H3': (4, H - 4, 0), 'H4': (W - 4, H - 4, 0),
    'U3': (55, 8, 0),      # main Pico, pin 1 top-left, USB toward the top edge
    'U4': (82, 8, 0),      # backup Pico
    # MSTBA horizontal: plug opening is 10 mm in front of the pin row (+y in the library footprint).
    # Rotations below point every opening OUT through the board edge.
    'J1': (10.6, 50, 270),   # power in, left edge, opening faces -x
    'J2': (W - 10.6, 52, 90),  # X1 cable, right edge (near K1 and CAN A/B), opening faces +x
    'J4': (W - 10.6, 90, 90),  # CAN D expansion, right edge, opening faces +x
    'J7': (109, H - 10.6, 0),  # spare 12 V inputs, bottom edge, opening faces +y
}
# groups packed into regions (x0, y0, x1, y1), in this order
REGIONS = [
    # power chains and K1 + D2 are hand-placed (place_power / place_relay); only their small parts pack here
    (['J3', 'R13', 'D10', 'Q1', 'R14', 'R15'], (105.5, 14, 122, 29.5)),
    (['R1', 'R2', 'R3', 'R4', 'R5', 'R6', 'R7', 'D6', 'R8', 'D7', 'J6'], (53, 66, 104, 101)),
    # review changes 2026-12-12: strip under the relay, above J7
    (['SW5', 'R19', 'R20', 'R21', 'R22', 'Q2', 'R16', 'R17', 'R18',
      'R60', 'R61', 'C9', 'D11', 'R62', 'R63', 'C10', 'D12', 'R64', 'R65', 'C11', 'D13', 'R66', 'R67', 'C12', 'D14'],
     (105.5, 30, 123, 90)),
]
CAN_REG = {'A': (124, 3, 161, 27), 'B': (124, 28, 161, 52), 'D': (124, 53, 161, 77), 'C': (124, 78, 161, 102)}
# ESD diodes go right at the board connector their bus leaves by (review 2026-12-12); B's bus never leaves the board.
ESD_AT = {'A': ('J2', '1', '2'), 'C': ('J2', '3', '4'), 'D': ('J4', '1', '2')}


def can_roles(design_mod, ch):
    """Split a CAN channel into the hand-placed cluster (chip, crystal, caps, ESD) and the rest."""
    g = [c for c in design_mod.comps if c['group'] == f'can_{ch}']
    r = {'U': None, 'T': None, 'Y': None, 'load': [], 'dec3': [], 'dec5': None, 'bulk': None, 'E': None, 'rest': []}
    for c in g:
        ref, val = c['ref'], c['value']
        if ref.startswith('U'):
            r['T' if int(ref[1:]) >= 20 else 'U'] = ref   # U10-13 MCP2518FD controller, U20-23 TJA1051T/3
        elif ref.startswith('Y'):
            r['Y'] = ref
        elif ref.startswith('E'):
            r['E'] = ref
        elif ref.startswith('C') and val.startswith('18pF'):
            r['load'].append((ref, c['pins']['1']))
        elif ref.startswith('C') and val == '100nF' and c['pins']['1'].startswith('3V3'):
            r['dec3'].append(ref)
        elif ref.startswith('C') and val == '100nF':
            r['dec5'] = ref
        elif ref.startswith('C') and val.startswith('10uF'):
            r['bulk'] = ref
        else:
            r['rest'].append(ref)
    if ch not in ESD_AT:
        r['rest'].insert(0, r['E'])
    return r


def can_refs(design_mod, ch):
    return can_roles(design_mod, ch)['rest']


def _pad(fp, num):
    p = next(p for p in fp.Pads() if p.GetNumber() == num)
    return pcbnew.ToMM(p.GetPosition().x), pcbnew.ToMM(p.GetPosition().y)


def _near(fp, center, pairs, rots=(0, 90, 180, 270)):
    """Put fp at center, in whichever rotation brings its pads closest to their targets."""
    best = None
    for r in rots:
        fp.SetOrientationDegrees(r)
        fp.SetPosition(V(*center))
        s = sum(((a - tx) ** 2 + (b - ty) ** 2) ** 0.5 for mp, (tx, ty) in pairs for a, b in [_pad(fp, mp)])
        if best is None or s < best[0]:
            best = (s, r)
    fp.SetOrientationDegrees(best[1])
    fp.SetPosition(V(*center))


# CAN cluster geometry (MCP2518FD SOIC-14 turned 180 deg so SPI pins 10-13 face the Picos on the left and
# TXCAN/RXCAN (1/2) + OSC2/OSC1 (5/6) face right). Offsets are from the controller centre (cx, cy).
CAN_CX = 5.2           # controller centre, mm right of the region's left edge
XTAL_AT = (7.0, -2.2)  # crystal centre, turned 180 deg: pad 1 top-right (OSC1), pad 3 bottom-left (OSC2)
TJA_AT = (8.0, 5.5)    # transceiver centre, unrotated: TXD (1) top-left lines up with TXCAN (1)


def place_can_cluster(fps, roles, ch):
    """Controller at the left of its region (turned 180), crystal + load caps right of OSC2/OSC1 (pins 5/6),
    TJA1051 below the crystal with TXD next to TXCAN; 100 nF at MCP VDD (14), TJA VIO (5) and VCC (3), 10 uF at VCC."""
    x0, y0, x1, y1 = CAN_REG[ch]
    cx, cy = x0 + CAN_CX, (y0 + y1) / 2
    u, tj, y = fps[roles['U']], fps[roles['T']], fps[roles['Y']]
    u.SetOrientationDegrees(180)
    u.SetPosition(V(cx, cy))
    y.SetOrientationDegrees(180)
    y.SetPosition(V(cx + XTAL_AT[0], cy + XTAL_AT[1]))
    tj.SetOrientationDegrees(0)
    tj.SetPosition(V(cx + TJA_AT[0], cy + TJA_AT[1]))
    _near(fps[roles['dec3'][0]], (cx - 2.5, cy + 6.6), [('1', _pad(u, '14'))], (0, 180))    # MCP VDD
    _near(fps[roles['dec3'][1]], (cx + 13.0, cy + 7.4), [('1', _pad(tj, '5'))], (90, 270))  # TJA VIO
    _near(fps[roles['dec5']], (cx + 5.5, cy + 9.6), [('1', _pad(tj, '3'))], (0, 180))       # TJA VCC
    _near(fps[roles['bulk']], (cx + 9.7, cy + 9.6), [('1', _pad(tj, '3'))], (0, 180))       # TJA VCC bulk
    # load caps go beside their OWN crystal pad (pads 1 and 3 are on opposite corners):
    # the pad on the far side gets a cap to its right, the pad on the chip side gets one above/below it.
    cb = y.GetCourtyard(pcbnew.F_CrtYd).BBox()
    yl, yt, yr, yb = (pcbnew.ToMM(v) for v in (cb.GetX(), cb.GetY(), cb.GetRight(), cb.GetBottom()))
    ymid_x, ymid_y = (yl + yr) / 2, (yt + yb) / 2
    for ref, net in roles['load']:
        t = _pad(y, '1') if net.startswith('OSC1') else _pad(y, '3')
        if t[0] > ymid_x:
            slot = (yr + 2.4, t[1])
        else:   # the chip-side pad: cap below (or above) it, nudged right to clear the controller
            slot = (t[0] + 0.3, yb + 1.4) if t[1] > ymid_y else (t[0] + 0.3, yt - 1.4)
        _near(fps[ref], slot, [('1', t)], (0, 180))
    return cx + 15.0   # right edge of the cluster: the rest of the channel packs to the right of this


# Power chain per domain, flowing top to bottom: fuse -> TVS -> input caps -> regulator VIN.
# The regulator is turned 180 deg so its pin row (VIN) faces the input parts above it.
POWER_CHAINS = {'M': dict(F='F1', D='D1', CB='C1', CI='C2', U='U1', CO='C3', DS='D3', dy=0,
                   rest=['R9', 'R10', 'C7', 'D8']),
         'B': dict(F='F2', D='D4', CB='C4', CI='C5', U='U2', CO='C6', DS='D5', dy=52,
                   rest=['R11', 'R12', 'C8', 'D9'])}


def route_osc(board, ni, ch):
    """Hand-route both oscillator lines on F.Cu, locked, no vias (review 2026-12-12; redone for the MCP2518FD).
    Coordinates are relative to the controller centre (turned 180: OSC1 pin 6 at (2.475,-2.54), OSC2 pin 5 at
    (2.475,-1.27)); crystal at XTAL_AT turned 180 (pad 1 at +1.45,-1.15 / pad 3 at -1.45,+1.15, pads 2.1 x 1.8).
    OSC2 runs straight right into crystal pad 3. OSC1 runs right past the pin row, up between pin 7 (VSS) and
    crystal pad 2, over the top of pad 2 and down into pad 1. Hand clearances >= 0.35 mm; DRC checks again."""
    x0, y0, x1, y1 = CAN_REG[ch]
    cx, cy = x0 + CAN_CX, (y0 + y1) / 2
    xc, yc = XTAL_AT
    p1 = (xc + 1.45, yc - 1.15)   # crystal pad 1 (OSC1) centre
    p3 = (xc - 1.45, yc + 1.15)   # crystal pad 3 (OSC2) centre
    over = yc - 1.15 - 0.9 - 0.55  # 0.55 mm above the top of pads 1/2
    paths = {f'/OSC1_{ch}': [(2.475, -2.54), (3.9, -2.54), (3.9, over), (p1[0], over), (p1[0], p1[1] - 0.25)],
             f'/OSC2_{ch}': [(2.475, -1.27), (p3[0], -1.27)]}
    for net, pts in paths.items():
        for (ax, ay), (bx, by) in zip(pts, pts[1:]):
            t = pcbnew.PCB_TRACK(board)
            t.SetStart(V(cx + ax, cy + ay))
            t.SetEnd(V(cx + bx, cy + by))
            t.SetWidth(mm(0.2))
            t.SetLayer(pcbnew.F_Cu)
            t.SetNet(ni[net])
            t.SetLocked(True)
            board.Add(t)


def place_power(fps, p):
    dy = p['dy']
    u = fps[p['U']]
    u.SetOrientationDegrees(180)
    u.SetPosition(V(40, 27 + dy))
    vin, vout = _pad(u, '2'), _pad(u, '5')
    f = fps[p['F']]
    f.SetOrientationDegrees(0)
    f.SetPosition(V(19.4, 5.0 + dy))
    _near(fps[p['D']], (24.0, 14.5 + dy), [('1', vin)], (0, 180))
    _near(fps[p['CB']], (41.5, 15.5 + dy), [('1', vin)])
    _near(fps[p['CI']], (34.6, 22.0 + dy), [('1', vin)], (90, 270))   # clear of the regulator body and C1
    _near(fps[p['CO']], (29.8, 22.8 + dy), [('1', vout)], (90, 270))
    _near(fps[p['DS']], (22.0, 22.5 + dy), [('2', vout)], (0, 180))
    return (16.2, 25.6 + dy, 27.6, 49 + dy)


def place_relay(fps):
    k = fps['K1']
    k.SetOrientationDegrees(0)
    k.SetPosition(V(117.6, 4.24))
    p1, p10 = _pad(k, '1'), _pad(k, '10')
    _near(fps['D2'], (122.0, (p1[1] + p10[1]) / 2), [('1', p1), ('2', p10)], (90, 270))


def place_esd(fps, roles, ch):
    if ch not in ESD_AT:
        return
    j, ph, pl = ESD_AT[ch]
    jp_h, jp_l = _pad(fps[j], ph), _pad(fps[j], pl)
    _near(fps[roles['E']], (163.4, (jp_h[1] + jp_l[1]) / 2), [('1', jp_h), ('2', jp_l)])


def load_fp(spec):
    lib, name = spec.split(':', 1)
    path = os.path.join(PROJ, 'gateway.pretty') if lib == 'gateway' else os.path.join(KFP, lib + '.pretty')
    fp = pcbnew.FootprintLoad(path, name)
    if fp is None:
        raise SystemExit(f'footprint not found {spec}')
    return fp


def bbox_mm(fp):
    try:
        b = fp.GetCourtyard(pcbnew.F_CrtYd).BBox()
        if b.GetWidth() == 0:
            raise Exception
    except Exception:
        b = fp.GetBoundingBox(False, False)
    return pcbnew.ToMM(b.GetX()), pcbnew.ToMM(b.GetY()), pcbnew.ToMM(b.GetRight()), pcbnew.ToMM(b.GetBottom())


def place():
    sys.path.insert(0, os.path.dirname(__file__))
    import design
    comps, nets = read_netlist()
    for c in design.comps:  # pinless parts (mounting holes) are not in the netlist
        if not c['ref'].startswith('#') and c['ref'] not in comps and c.get('fp'):
            comps[c['ref']] = dict(value=c['value'], fp=c['fp'], uuid=None, mpn=c.get('mpn', ''))
    dnp = {c['ref'] for c in design.comps if c.get('dnp')}
    sch = open(os.path.join(PROJ, 'gateway_carrier.kicad_sch'), encoding='utf-8').read()
    sch_uuid = {}
    for blk in sch.split('(lib_id "')[1:]:
        u = re.search(r'\(uuid "([0-9a-f-]{36})"\)', blk)
        r = re.search(r'\(property "Reference" "([^"]+)"', blk)
        if u and r:
            sch_uuid.setdefault(r.group(1), u.group(1))
    board = pcbnew.BOARD()
    ds = board.GetDesignSettings()
    ds.m_TrackMinWidth = mm(0.2)
    ds.m_ViasMinSize = mm(0.6)
    ds.m_MinThroughDrill = mm(0.3)
    ds.SetCopperLayerCount(2)
    # nets
    ni = {}
    for name in sorted(nets):
        item = pcbnew.NETINFO_ITEM(board, name)
        board.Add(item)
        ni[name] = item
    pad_net = {}
    for name, nodes in nets.items():
        for ref, pin in nodes:
            pad_net[(ref, pin)] = name
    fps = {}
    for ref, c in comps.items():
        if not c['fp']:
            continue
        fp = load_fp(c['fp'])
        fp.SetReference(ref)
        fp.SetValue(c['value'])
        lib, name = c['fp'].split(':', 1)
        fp.SetFPID(pcbnew.LIB_ID(lib, name))
        uid = c.get('uuid') or sch_uuid.get(ref)
        if uid:
            fp.SetPath(pcbnew.KIID_PATH('/' + uid))
        else:
            print('WARNING no schematic uuid for', ref)
        fp.SetField('MPN', c.get('mpn', ''))
        mf = fp.GetField('MPN')
        mf.SetVisible(False)
        mf.SetLayer(pcbnew.F_Fab)
        fp.GetField(pcbnew.FIELD_T_VALUE).SetVisible(False)   # values live on F.Fab only
        if ref in dnp:
            fp.SetDNP(True)

        board.Add(fp)
        for pad in fp.Pads():
            n = pad_net.get((ref, pad.GetNumber()))
            if n:
                pad.SetNet(ni[n])
        fps[ref] = fp
    # fixed
    for ref, (x, y, r) in FIXED.items():
        fp = fps[ref]
        fp.SetOrientationDegrees(r)
        fp.SetPosition(V(x, y))
    # CAN channels: hand-placed cluster first, then the rest packs to its right
    can_regions = []
    for ch in 'ABDC':
        roles = can_roles(design, ch)
        right = place_can_cluster(fps, roles, ch)
        place_esd(fps, roles, ch)
        route_osc(board, ni, ch)
        x0, y0, x1, y1 = CAN_REG[ch]
        can_regions.append((roles['rest'], (right + 0.6, y0, x1, y1)))
    power_regions = [(p['rest'], place_power(fps, p)) for p in POWER_CHAINS.values()]
    place_relay(fps)
    # packed regions
    regions = list(REGIONS) + power_regions + can_regions
    for refs, (x0, y0, x1, y1) in regions:
        cx, cy, rowh = x0, y0, 0.0
        for ref in refs:
            fp = fps[ref]
            fp.SetPosition(V(0, 0))
            bx0, by0, bx1, by1 = bbox_mm(fp)
            w, h = bx1 - bx0, by1 - by0
            if cx + w > x1 and cx > x0:
                cx, cy, rowh = x0, cy + rowh + 0.8, 0.0
            fp.SetPosition(V(cx - bx0, cy - by0))
            cx += w + 0.8
            rowh = max(rowh, h)
        if cy + rowh > y1:
            print(f'WARNING region {refs[0]}.. overflows: needs y up to {cy + rowh:.1f} > {y1}')
    # outline
    for (a, b) in (((0, 0), (W, 0)), ((W, 0), (W, H)), ((W, H), (0, H)), ((0, H), (0, 0))):
        s = pcbnew.PCB_SHAPE(board)
        s.SetShape(pcbnew.SHAPE_T_SEGMENT)
        s.SetStart(V(*a)); s.SetEnd(V(*b))
        s.SetLayer(pcbnew.Edge_Cuts); s.SetWidth(mm(0.1))
        board.Add(s)
    pcbnew.SaveBoard(PCB, board)
    print(f'placed {len(fps)} footprints, {len(ni)} nets -> {PCB}')


def route(passes=60):
    board = pcbnew.LoadBoard(PCB)
    dsn = os.path.join(PROJ, 'out', 'gateway_carrier.dsn')
    ses = os.path.join(PROJ, 'out', 'gateway_carrier.ses')
    ok = pcbnew.ExportSpecctraDSN(board, dsn)
    print('DSN export', ok)
    power_class(dsn)
    r = subprocess.run([FR, '-de', dsn, '-do', ses, '-mp', str(passes)], capture_output=True, text=True, timeout=3600)
    print(r.stdout[-3000:]); print(r.stderr[-2000:])
    ok = pcbnew.ImportSpecctraSES(board, ses)
    print('SES import', ok)
    pcbnew.SaveBoard(PCB, board)


POWER = ['/VIN12', '/V12_M', '/V12_B', '/5V_M', '/5V_B', '/VSYS_M', '/VSYS_B', '/3V3_M', '/3V3_B', '/COIL_P', '/COIL_N']


def power_class(dsn):
    """Give supply nets 0.4 mm tracks in Freerouting (a 'power' class), and a 0.22 mm clearance everywhere."""
    t = open(dsn, encoding='utf-8').read()
    i = t.index('(class kicad_default')
    depth, j = 0, i
    for j in range(i, len(t)):
        depth += {'(': 1, ')': -1}.get(t[j], 0)
        if depth == 0:
            break
    cls = t[i:j + 1]
    k = cls.index('(circuit')
    head, tail = cls[:k], cls[k:]
    toks = re.findall(r'"[^"]*"|\S+', head)[2:]
    pw = [n for n in toks if n.strip('"') in POWER]
    rest = [n for n in toks if n.strip('"') not in POWER]
    missing = set(POWER) - {n.strip('"') for n in pw}
    if missing:
        print('WARNING power nets not found in DSN:', missing)
    newdef = '(class kicad_default ' + ' '.join(rest) + '\n      ' + tail
    ptail = re.sub(r'\(width [\d.]+\)', '(width 400)', tail)
    newpw = '(class power ' + ' '.join(pw) + '\n      ' + ptail
    t = t[:i] + newdef + '\n    ' + newpw + t[j + 1:]
    t = re.sub(r'\(clearance 200(\.\d+)?\)', '(clearance 250)', t)   # 0.25 mm: margin over the 0.2 mm DRC rule (0.22 let two tracks cut corners)
    open(dsn, 'w', encoding='utf-8').write(t)
    print(f'power class: {len(pw)} nets at 0.4 mm')


def finish():
    txt = open(PCB, encoding='utf-8').read()   # zero-length stubs left by the SES import
    txt, n = re.subn(r'\n\t\(segment\s+\(start ([-\d.]+) ([-\d.]+)\)\s+\(end \1 \2\).*?\n\t\)', '', txt, flags=re.S)
    def _widen(m):
        return re.sub(r'\(width 0\.1\d*\)', '(width 0.2)', m.group(0))
    txt, nw = re.subn(r'\n\t\(segment\b.*?\n\t\)', lambda m: _widen(m) if '(width 0.1' in m.group(0) else m.group(0), txt, flags=re.S)
    nw = len(re.findall(r'\n\t\(segment\b[^)]*?\(start[^\n]*\n[^\n]*\n\t\t\(width 0\.2\)', txt))  # informational only
    print('neck-downs below 0.2 mm widened (copper segments only)')
    txt, nz = re.subn(r'\n\t\(zone\b.*?\n\t\)', '', txt, flags=re.S)   # idempotent: drop pours from an earlier run
    txt, nt = re.subn(r'\n\t\(gr_text\b.*?\n\t\)', '', txt, flags=re.S)  # ...and labels
    open(PCB, 'w', encoding='utf-8', newline='\n').write(txt)
    print(f'removed {n} zero-length track(s), {nz} old zone(s)')
    board = pcbnew.LoadBoard(PCB)
    # dangling stubs left by the SES import: a track end touching nothing. Remove them (unlocked ones only).
    board.BuildConnectivity()
    conn = board.GetConnectivity()
    stubs = [t for t in board.Tracks() if t.GetClass() == 'PCB_TRACK' and not t.IsLocked()
             and conn.TestTrackEndpointDangling(t, False)]
    for t in stubs:
        board.Remove(t)
    print(f'removed {len(stubs)} dangling track stub(s)')
    gnd = board.FindNet('/GND') or board.FindNet('GND')
    for layer in (pcbnew.F_Cu, pcbnew.B_Cu):
        z = pcbnew.ZONE(board)
        z.SetLayer(layer)
        z.SetNet(gnd)
        z.SetLocalClearance(mm(0.3))
        z.SetMinThickness(mm(0.25))
        z.SetIslandRemovalMode(pcbnew.ISLAND_REMOVAL_MODE_ALWAYS)
        ol = z.Outline()
        ol.NewOutline()
        for x, y in ((0.5, 0.5), (W - 0.5, 0.5), (W - 0.5, H - 0.5), (0.5, H - 0.5)):
            ol.Append(mm(x), mm(y))
        board.Add(z)
    pcbnew.ZONE_FILLER(board).Fill(board.Zones())
    add_labels(board)
    pcbnew.SaveBoard(PCB, board)
    print('zones added and filled, labels added')


LEGEND = [   # what wire lands on each terminal (matches INSTALL-WIRING.md and the DT joint at B55)
    'WIRING - gateway carrier v1 (draft 2026-12-12)',
    'J1-1 +12V KEY-ON <- add-a-fuse in fuse No.12, 2A',
    'J1-2 GND <- own wire to a body bolt (not TCM grounds)',
    'J2-1 CAR-H <- DT pin1: harness-side RED  (B55-18 cut)',
    'J2-2 CAR-L <- DT pin2: harness-side BLUE (B55-17 cut)',
    'J2-3 TCM-H <- DT pin3: B55-plug-side RED',
    'J2-4 TCM-L <- DT pin4: B55-plug-side BLUE   J2-5 shield only',
    'J7-1 IN1 <- reverse-lamp feed (after swap only)',
    'J4 (CAN D) and J7-2: spare, leave empty',
    'TERM  SW1 A OFF  SW2 B ON  SW3 C OFF  SW4 D OFF',
    'SW5 6MT: OFF = AT fitted   J3 open = bypass   F2 out',
]
PIN_LABELS = {'J1': {'1': '+12V', '2': 'GND'},
              'J2': {'1': 'CAR-H', '2': 'CAR-L', '3': 'TCM-H', '4': 'TCM-L', '5': 'GND'},
              'J4': {'1': 'D-H', '2': 'D-L', '3': 'GND'},
              'J7': {'1': 'IN1', '2': 'IN2', '3': 'GND'}}


def _text(board, s, x, y, size, layer, mirrored=False, rot=0, just='left'):
    t = pcbnew.PCB_TEXT(board)
    t.SetText(s)
    t.SetLayer(layer)
    t.SetTextSize(pcbnew.VECTOR2I(mm(size), mm(size)))
    t.SetTextThickness(mm(max(0.15, size * 0.15)))
    t.SetHorizJustify({'left': pcbnew.GR_TEXT_H_ALIGN_LEFT, 'center': pcbnew.GR_TEXT_H_ALIGN_CENTER,
                       'right': pcbnew.GR_TEXT_H_ALIGN_RIGHT}[just])
    t.SetMirrored(mirrored)
    t.SetTextAngleDegrees(rot)
    t.SetPosition(V(x, y))
    board.Add(t)


def add_labels(board):
    """Top: a legend in the free area below the links row, MAIN/BACKUP under the Picos.
    Bottom (mirrored, read with the board flipped): the name of every connector pin, beside the pin."""
    for i, s in enumerate(LEGEND):
        _text(board, s, 48.2, 80.6 + i * 1.95, 1.2 if i == 0 else 1.0, pcbnew.F_SilkS)
    _text(board, 'MAIN', 63.9, 61.2, 1.5, pcbnew.F_SilkS, just='center')
    _text(board, 'BACKUP', 90.9, 61.2, 1.5, pcbnew.F_SilkS, just='center')
    F = {f.GetReference(): f for f in board.GetFootprints()}
    for ref, names in PIN_LABELS.items():
        fp = F[ref]
        for p in fp.Pads():
            if p.GetNumber() not in names:
                continue
            s = names[p.GetNumber()]
            x, y = pcbnew.ToMM(p.GetPosition().x), pcbnew.ToMM(p.GetPosition().y)
            if ref == 'J1':      # left edge, plug faces -x: labels inboard (+x), both sides
                _text(board, s, x + 2.8, y, 0.9, pcbnew.F_SilkS, just='left')
                _text(board, s, x + 5.6, y, 1.0, pcbnew.B_SilkS, True, just='right')
            elif ref == 'J7':    # bottom edge, plug faces +y: labels inboard (-y), above the J7 reference
                _text(board, s, x, y - 5.2, 0.9, pcbnew.F_SilkS, just='center')
                _text(board, s, x, y - 3.6, 1.0, pcbnew.B_SilkS, True, just='center')
            else:                # J2/J4, right edge, plug faces +x: labels just inboard of the connector body
                cb = fp.GetCourtyard(pcbnew.F_CrtYd).BBox()   # (the body hides anything printed under it)
                _text(board, s, pcbnew.ToMM(cb.GetX()) - 0.3, y, 0.9, pcbnew.F_SilkS, just='right')
                _text(board, s, x - 3.0, y, 1.0, pcbnew.B_SilkS, True, just='left')
    # the ESD diodes sit right beside those labels: their tiny reference text moves to the fab layer
    for ref in ('E1', 'E3', 'E4'):
        F[ref].Reference().SetLayer(pcbnew.F_Fab)
    # J2/J4 reference marks: into the clear space just above each connector, upright
    for ref in ('J2', 'J4'):
        cb = F[ref].GetCourtyard(pcbnew.F_CrtYd).BBox()
        rf = F[ref].Reference()
        rf.SetTextAngleDegrees(0)
        rf.SetPosition(V((pcbnew.ToMM(cb.GetX()) + pcbnew.ToMM(cb.GetRight())) / 2, pcbnew.ToMM(cb.GetY()) - 1.2))


if __name__ == '__main__':
    step = sys.argv[1] if len(sys.argv) > 1 else 'place'
    {'place': place, 'route': route, 'finish': finish}[step]()
