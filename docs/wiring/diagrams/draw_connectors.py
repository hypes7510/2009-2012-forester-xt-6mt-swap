"""Draw our own connector-face diagrams and a harness map for the repo (SVG + PNG).

Original drawings: cavity numbers, functions and wire colours are facts collected in
docs/wiring/CONNECTORS-AND-PINOUTS.md. Nothing here is copied from the service manual.
"""
import os
from PIL import Image, ImageDraw, ImageFont

OUT = r'A:\fredd\Documents\ChatGPT\forester-xt-6mt-swap\docs\wiring\diagrams'
os.makedirs(OUT, exist_ok=True)

# Subaru colour codes -> display colours
WIRE = {'R': '#d62728', 'L': '#1f5fd6', 'G': '#2ca02c', 'Y': '#e6c700', 'W': '#ffffff', 'B': '#222222',
        'Br': '#8c564b', 'Or': '#ff8c1a', 'P': '#ff7fbf', 'V': '#8a2be2', 'Sb': '#6ecbff', 'Lg': '#a8e06e',
        'Gr': '#9a9a9a'}


def split_code(code):
    """'GL' -> ('G','L'); 'Sb' -> ('Sb',None); 'OrG' -> ('Or','G'); 'YW' -> ('Y','W')."""
    parts = []
    i = 0
    while i < len(code):
        two = code[i:i + 2]
        if two in WIRE and len(two) == 2:
            parts.append(two); i += 2
        else:
            parts.append(code[i]); i += 1
    return (parts[0], parts[1] if len(parts) > 1 else None)


class Canvas:
    """Draw once, write SVG and PNG."""
    def __init__(self, w, h, scale=2):
        self.w, self.h, self.s = w, h, scale
        self.svg = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" '
                    f'font-family="Segoe UI, Arial, sans-serif">', f'<rect width="{w}" height="{h}" fill="#ffffff"/>']
        self.img = Image.new('RGB', (w * scale, h * scale), 'white')
        self.d = ImageDraw.Draw(self.img)
        self.fonts = {}

    def font(self, size, bold=False):
        key = (size, bold)
        if key not in self.fonts:
            names = ['segoeuib.ttf', 'arialbd.ttf'] if bold else ['segoeui.ttf', 'arial.ttf']
            for n in names:
                try:
                    self.fonts[key] = ImageFont.truetype(n, size * self.s); break
                except OSError:
                    continue
            else:
                self.fonts[key] = ImageFont.load_default()
        return self.fonts[key]

    def rect(self, x, y, w, h, fill='none', stroke='#333', sw=1.5, rx=0):
        self.svg.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')
        s = self.s
        self.d.rounded_rectangle([x * s, y * s, (x + w) * s, (y + h) * s], radius=rx * s,
                                 fill=None if fill == 'none' else fill, outline=stroke if stroke != 'none' else None,
                                 width=max(1, int(sw * s)))

    def line(self, x1, y1, x2, y2, stroke='#333', sw=1.5, dash=False):
        da = ' stroke-dasharray="6,4"' if dash else ''
        self.svg.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{stroke}" stroke-width="{sw}"{da}/>')
        s = self.s
        if dash:
            import math
            L = math.hypot(x2 - x1, y2 - y1); n = int(L // 10) or 1
            for i in range(n):
                a, b = i / n, (i + 0.6) / n
                self.d.line([(x1 + (x2 - x1) * a) * s, (y1 + (y2 - y1) * a) * s, (x1 + (x2 - x1) * b) * s, (y1 + (y2 - y1) * b) * s],
                            fill=stroke, width=max(1, int(sw * s)))
        else:
            self.d.line([x1 * s, y1 * s, x2 * s, y2 * s], fill=stroke, width=max(1, int(sw * s)))

    def text(self, x, y, t, size=12, fill='#111', anchor='start', bold=False):
        esc = t.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')
        a = {'start': 'start', 'middle': 'middle', 'end': 'end'}[anchor]
        wgt = ' font-weight="bold"' if bold else ''
        self.svg.append(f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}" text-anchor="{a}"{wgt}>{esc}</text>')
        f = self.font(size, bold)
        pa = {'start': 'ls', 'middle': 'ms', 'end': 'rs'}[anchor]
        self.d.text((x * self.s, y * self.s), t, fill=fill, font=f, anchor=pa)

    def wire_swatch(self, x, y, code, w=26, h=10):
        base, stripe = split_code(code)
        self.rect(x, y, w, h, fill=WIRE.get(base, '#ccc'), stroke='#444', sw=1)
        if stripe:
            self.rect(x + w * 0.35, y + 1, w * 0.3, h - 2, fill=WIRE.get(stripe, '#ccc'), stroke='none', sw=0)

    def save(self, name):
        self.svg.append('</svg>')
        open(os.path.join(OUT, name + '.svg'), 'w', encoding='utf-8').write('\n'.join(self.svg))
        self.img.save(os.path.join(OUT, name + '.png'))


FOOT = 'Drawn for this repo from our own notes and photos. Prove every wire with a meter by cavity number.'


def legend(c, x, y, items):
    for i, (code, label) in enumerate(items):
        c.wire_swatch(x, y + i * 18 - 9, code)
        c.text(x + 34, y + i * 18, f'{code:<4} {label}', size=12)


def manual_face(c, x0, y0, rows, marks, u=40, h=34):
    """Draw a connector face in service-manual style: touching cells, wide cells where the manual has them.
    rows: [(start, [(pin|None, width), ...]), ...] in cell units. marks: pin -> (colour code, label)."""
    minx = min(r[0] for r in rows)
    for ri, (start, cells) in enumerate(rows):
        x = x0 + (start - minx) * u
        y = y0 + ri * h
        for pin, w in cells:
            if pin is not None:
                m = marks.get(pin)
                fill = '#fff'
                if m:
                    base, stripe = split_code(m[0]) if m[0] else (None, None)
                    fill = '#ffe9a8'
                c.rect(x, y, w * u, h, fill=fill, stroke='#111', sw=1.3)
                if m and m[0]:
                    c.rect(x + 4, y + h - 9, w * u - 8, 6, fill=WIRE.get(base, '#ccc'), stroke='#444', sw=0.5)
                    if stripe:
                        c.rect(x + 4 + (w * u - 8) * 0.35, y + h - 8, (w * u - 8) * 0.3, 4, fill=WIRE.get(stripe, '#ccc'), stroke='none', sw=0)
                c.text(x + w * u / 2, y + h / 2 + 3, str(pin), size=13, anchor='middle', bold=bool(m))
            x += w * u
    return y0 + len(rows) * h


# Face shapes measured from the wiring-diagram connector drawings (harness plug face).
SHAPE_35_B55 = [(0.5, [(1, 1.5), (2, 1.5), (3, 1.5), (4, 1.5), (None, 1.0), (5, 1.5), (6, 1.5)]),
                (0.5, [(p, 1) for p in range(7, 17)]),
                (-0.5, [(p, 1) for p in range(17, 28)]),
                (-0.5, [(28, 1), (29, 1), (30, 1), (None, 3), (31, 1), (32, 1), (33, 1), (34, 1), (35, 1)])]
SHAPE_35_B54 = [(-0.5, [(1, 1.5), (2, 1.5), (None, 1.5), (3, 1.5), (4, 1.5), (5, 1.5), (6, 1.5), (7, 1.5)]),
                (-0.5, [(p, 1) for p in range(8, 20)]),
                (-0.5, [(20, 1), (21, 1), (22, 1), (23, 1), (None, 2), (24, 1), (25, 1), (None, 2), (26, 1), (27, 1)]),
                (-0.5, [(28, 1), (29, 1), (30, 1), (31, 1), (None, 2), (32, 1), (33, 1), (None, 2), (34, 1), (35, 1)])]
SHAPE_B12 = [(0, [(1, 1), (2, 1), (3, 1), (4, 1)]), (0, [(5, 1), (6, 1), (7, 1), (8, 1)]), (0, [(9, 1), (10, 1), (11, 1), (12, 1)])]
SHAPE_T7 = [(0, [(1, 1), (2, 1), (3, 1), (4, 1), (5, 1)]), (0, [(6, 1), (7, 1), (8, 1), (9, 1)])]


# ------------------------------------------------------------------ TCM plugs
def tcm_plug(name, title, shape, known, note):
    W, H = 1000, 620
    c = Canvas(W, H)
    c.text(30, 40, title, size=22, bold=True)
    c.text(30, 64, 'View: HARNESS PLUG face, as the wiring diagrams draw it. The TCM\'s own socket is the mirror image.', size=13, fill='#b00')
    end = manual_face(c, 60, 100, shape, {p: (k[1], k[0]) for p, k in known.items()}, u=44, h=40)
    tx, ty = 40, end + 50
    c.text(tx, ty - 8, 'Pins we use or know (colour at the TCM end):', size=14, bold=True)
    for i, (p, (func, code, hot)) in enumerate(sorted(known.items())):
        cx = tx + (i // 8) * 470
        cy = ty + 16 + (i % 8) * 24
        c.wire_swatch(cx, cy - 9, code)
        c.text(cx + 34, cy, f'{p:>2}  {code:<4} {func}', size=12, bold=hot, fill='#b00' if hot else '#111')
    c.text(30, H - 32, note, size=12, fill='#333')
    c.text(30, H - 14, FOOT, size=11, fill='#666')
    c.save(name)

B55_ROWS = [[6, 5, None, 4, 3, 2, 1],
            list(range(16, 6, -1)),
            list(range(27, 16, -1)),
            [35, 34, 33, 32, 31, None, 30, 29, 28]]
B55_KNOWN = {18: ('CAN-H  (our gateway cut)', 'R', True), 17: ('CAN-L  (our gateway cut)', 'L', True),
             1: ('Turbine speed signal', 'R', False), 2: ('Turbine speed return', 'G', False),
             27: ('Front speed signal', 'L', False), 16: ('Front speed return', 'R', False),
             26: ('Rear speed signal', 'Sb', False), 15: ('Rear speed return', 'Or', False),
             23: ('ATF temp sensor', 'Br', False), 12: ('ATF temp return', 'YW', False),
             14: ('Range switch P', 'WG', False), 13: ('Range switch R', 'RG', False),
             11: ('Range switch N', 'BG', False), 10: ('Range switch D', 'LG', False)}
tcm_plug('B55-TCM-plug', 'TCM connector B55: sensors, CAN, range switch (35-way, 6 big cavities)',
         SHAPE_35_B55, B55_KNOWN,
         'CAN: B55-18 red = CAN-H, B55-17 blue = CAN-L. Prove with a meter: 18 to OBD 6 and 17 to OBD 14 about 0 ohm, OBD 6-14 about 60 ohm.')

B54_ROWS = [[7, 6, 5, 4, 3, None, 2, 1],
            list(range(19, 7, -1)),
            [27, 26, None, 25, 24, None, 23, 22, 21, 20],
            [35, 34, None, 33, 32, None, 31, 30, 29, 28]]
B54_KNOWN = {1: ('IG supply, fuse 12 (gateway box power)', 'GL', True), 2: ('IG supply', 'GW', False),
             25: ('Battery backup', 'YG', False), 26: ('Battery backup', 'YB', False), 27: ('Battery backup', 'YW', False),
             20: ('Ground', 'Or', False), 21: ('Ground', 'OrG', False), 22: ('Ground', 'PW', False), 23: ('Ground', 'PL', False),
             8: ('SSM K-line diagnostics (not CAN)', 'VR', False)}
tcm_plug('B54-TCM-plug', 'TCM connector B54: power, grounds, diagnostics (35-way, 7 big cavities)',
         SHAPE_35_B54, B54_KNOWN,
         'Tell them apart: B54 has 7 big cavities in its top row (2 + gap + 5); B55 has 6 (4 + gap + 2).')


# ------------------------------------------------------------------ OBD
def obd():
    W, H = 760, 420
    c = Canvas(W, H)
    c.text(30, 40, 'OBD port B40 (SAE J1962, 16-pin): CAN tap', size=22, bold=True)
    c.text(30, 64, 'View: looking INTO the car\'s port (driver footwell). Pin 1 top-left, pin 9 bottom-left.', size=13, fill='#b00')
    x0, y0 = 120, 100
    c.rect(x0 - 30, y0 - 25, 8 * 56 + 60, 150, fill='#f4f4f4', stroke='#555', sw=2, rx=30)
    pins = {6: ('CAN-H', 'R'), 14: ('CAN-L', 'L'), 4: ('Chassis ground', 'B'), 5: ('Signal ground', 'B'), 16: ('Battery +12 V', 'R'), 7: ('K-line (SSM)', 'Gr')}
    for i in range(16):
        p = i + 1
        row = 0 if p <= 8 else 1
        col = (p - 1) % 8
        x, y = x0 + col * 56, y0 + row * 60
        k = pins.get(p)
        hot = p in (6, 14)
        c.rect(x, y, 44, 40, fill='#fff', stroke='#c00' if hot else '#333', sw=3 if hot else 1.5, rx=5)
        if k:
            c.rect(x + 4, y + 28, 36, 8, fill=WIRE.get(split_code(k[1])[0], '#ccc'), stroke='#444', sw=0.8)
        c.text(x + 22, y + 22, str(p), size=14, anchor='middle', bold=bool(k))
    ty = 290
    c.text(40, ty, 'Pins used:', size=14, bold=True)
    rows = [('6', 'R', 'CAN-H  - high-speed CAN, same bus as TCM B55-18 (car-side CAN adapter clips here)'),
            ('14', 'L', 'CAN-L  - same bus as TCM B55-17'),
            ('4 / 5', 'B', 'Chassis / signal ground (standard)'),
            ('16', 'R', 'Battery +12 V (standard)'),
            ('7', 'Gr', 'K-line (Subaru Select Monitor) - used by the Tactrix for ECU logging')]
    for i, (p, code, t) in enumerate(rows):
        c.wire_swatch(40, ty + 14 + i * 20 - 9, code)
        c.text(76, ty + 14 + i * 20, f'{p:<6} {t}', size=12, bold=p in ('6', '14'))
    c.text(30, H - 14, FOOT, size=11, fill='#666')
    c.save('B40-OBD-port')


# ------------------------------------------------------------------ pin-list style connectors
def pinlist(name, title, subtitle, rows, notes, W=900, face=None):
    face_h = 0 if not face else 70 + len(face[1]) * 44
    H = 120 + len(rows) * 30 + len(notes) * 20 + 40 + face_h
    c = Canvas(W, H)
    c.text(30, 40, title, size=22, bold=True)
    c.text(30, 64, subtitle, size=13, fill='#b00')
    y = 100
    c.text(40, y, 'Pins', size=13, bold=True); c.text(150, y, 'Wire', size=13, bold=True); c.text(260, y, 'Function', size=13, bold=True)
    c.text(640, y, 'Closed / state', size=13, bold=True)
    for i, (pins, code, func, state, hot) in enumerate(rows):
        yy = y + 28 + i * 30
        c.rect(32, yy - 20, W - 64, 26, fill='#fff3f3' if hot else ('#f7f7f7' if i % 2 else '#ffffff'), stroke='#ddd', sw=1)
        c.text(40, yy, pins, size=14, bold=True)
        if code:
            for j, cc in enumerate(code.split('-')):
                c.wire_swatch(150 + j * 34, yy - 11, cc)
            c.text(150 + len(code.split('-')) * 34, yy, code, size=11, fill='#444')
        c.text(260, yy, func, size=13, bold=hot)
        c.text(640, yy, state, size=13)
    yy = y + 28 + len(rows) * 30 + 10
    for n in notes:
        c.text(40, yy, n, size=12, fill='#333'); yy += 20
    if face:
        draw_face(c, 40, yy + 20, *face)
    c.text(30, H - 14, FOOT, size=11, fill='#666')
    c.save(name)


def draw_face(c, x0, y0, label, rows, marks, view):
    """Connector face as a grid. rows: lists of pin numbers / None (gap). marks: pin -> (colour code or '', short label)."""
    c.text(x0, y0, label, size=14, bold=True)
    c.text(x0, y0 + 18, view, size=11, fill='#b00')
    cell = 40
    width = max(len(r) for r in rows) * cell
    c.rect(x0 - 8, y0 + 28, width + 16, len(rows) * 44 + 12, fill='#f4f4f4', stroke='#555', sw=2, rx=6)
    for ri, row in enumerate(rows):
        x = x0
        for p in row:
            if p is None:
                x += cell; continue
            y = y0 + 36 + ri * 44
            m = marks.get(p)
            c.rect(x, y, cell - 6, 36, fill='#fff', stroke='#c00' if m else '#333', sw=3 if m else 1.2, rx=3)
            if m and m[0]:
                base, stripe = split_code(m[0])
                c.rect(x + 3, y + 25, cell - 12, 7, fill=WIRE.get(base, '#ccc'), stroke='#444', sw=0.6)
                if stripe:
                    c.rect(x + 3 + (cell - 12) * 0.35, y + 26, (cell - 12) * 0.3, 5, fill=WIRE.get(stripe, '#ccc'), stroke='none', sw=0)
            c.text(x + (cell - 6) / 2, y + 19, str(p), size=12, anchor='middle', bold=bool(m))
            x += cell
    # legend of marks
    lx = x0 + width + 40
    for i, (p, (code, lab)) in enumerate(sorted(marks.items())):
        c.text(lx, y0 + 50 + i * 18, f'{p:>2}  {code:<4} {lab}', size=12)


pinlist('B12-T3-range-switch-plug', 'Range-switch plug B12 (car, gray) / T3 (gearbox, black), 12-pin',
        'On top of the bell housing at the firewall; intercooler off to reach it. Meter on the black T3 half; faces are mirror images.',
        [('11 - 12', 'BW-BY', 'Starter interlock (inhibitor P/N contacts)', 'closed in P and N only', True),
         ('9 - 10', 'LW-L', 'Reverse lights', 'closed in R only', True),
         ('4 - 3', 'YR-GW', 'TCM range input "P"', 'closed in P', False),
         ('4 - 2', 'YR-WR', 'TCM range input "R"', 'closed in R', False),
         ('4 - 1', 'YR-WL', 'TCM range input "N"', 'closed in N', False),
         ('4 - 8', 'YR-W', 'TCM range input "D"', 'closed in D (+ sport, +/-)', False),
         ('B12-9', 'GL', 'Car side: fused ignition feed to reverse lamp circuit', 'IG on', False),
         ('B12-10', 'BrY', 'Car side: to the reverse lamps', '+12 V in R', False),
         ('B12-12', 'WR', 'Car side: same wire as ECU neutral input B136-31', '~0 V in P/N', True)],
        ['6MT SWAP: cut T3 off the OLD gearbox cord with 15-20 cm of wire and plug it back into B12.',
         'Wire the clutch-start switch across T3 pins 11/12 and the 6MT reverse switch across pins 9/10 - no cuts to the car harness.'],
        face=('B12 (gray, car side) face', [[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12]],
              {9: ('GL', 'reverse lamp feed (IG)'), 10: ('BrY', 'to reverse lamps'), 11: ('WB', 'starter interlock'), 12: ('WR', 'starter interlock / ECU neutral')},
              'Mating face as the manual draws it. T3 (black, gearbox side) is the mirror image.'))

pinlist('T7-inhibitor-switch-plug', 'Inhibitor (range) switch plug T7, 9-pin, on the side of the 4EAT',
        'The harder way in (centre exhaust pipe off). Same signals as B12/T3.',
        [('1', 'YR', 'Common for the range contacts', '-', False),
         ('1 - 2', '', 'P', 'closed in P', False),
         ('1 - 5', '', 'R', 'closed in R', False),
         ('1 - 3', '', 'N', 'closed in N', False),
         ('1 - 4', '', 'D', 'closed in D', False),
         ('9 - 6', '', 'Starter interlock', 'closed in P/N', True),
         ('8 - 7', '', 'Reverse lights', 'closed in R', True)],
        ['Pin numbers per the service manual switch test; check the numbers moulded on the housing.'],
        face=('T7 (black) face', [[1, 2, 3, 4, 5], [6, 7, 8, 9]],
              {1: ('YR', 'common'), 2: ('', 'P'), 3: ('', 'N'), 4: ('', 'D'), 5: ('', 'R'), 6: ('', 'starter'), 9: ('', 'starter'), 7: ('', 'reverse lamps'), 8: ('', 'reverse lamps')},
              'Mating face as the manual draws it. The mating half is the mirror image.'))

pinlist('ECU-neutral-input-B136', 'ECU neutral input: B136 pin 31 (WR) and the starter interlock loop',
        'One wire: starter relay output -> ECM C31 (B136-31) and -> B12-12 -> inhibitor P/N contacts -> B12-11 (WB) -> starter solenoid.',
        [('B136-31', 'WR', 'ECU "neutral position" input (RomRaider S4)', 'about 0 V in P/N, high in R/D', True),
         ('B12-12', 'WR', 'Same wire at the range-switch plug', '-', False),
         ('B12-11', 'WB', 'To the starter solenoid', '-', False),
         ('B136-15', '', 'AT/MT identification pin - LEAVE ALONE', '-', True)],
        ['With a clutch-start switch across B12-11/12 the ECU sees "neutral" whenever the clutch is pressed;',
         'the TCM stand-in should then report N on CAN (keeps P0851/P0852 quiet).',
         'Check without probing: log RomRaider S4 Neutral Position Switch, key on, engine off, P/R/N/D 5 s each.'],
        face=('ECU plug C (B136) face', [[None, 1, 2, 3, 4, None, None, None, None, 5, 6], [None, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16], [17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27], [28, 29, 30, None, None, None, 31, 32, 33, 34, 35]],
              {31: ('WR', 'neutral position input'), 15: ('', 'AT/MT ID - leave alone')},
              'Mating face as the manual draws it. Back-probing from the wire side is the mirror image.'))

pinlist('6MT-gearbox-switches', '2015-2018 STI 6MT: gearbox switches and how a factory MT car wires them',
        'From the 2015 STI service manual (TY85 gearbox, EJ engine). METER YOUR 2018 BOX BEFORE WIRING.',
        [('T9 2 - 5', '', 'Neutral position switch (brown plug on the box)', '< 1 ohm in neutral only, >= 1 Mohm otherwise', True),
         ('T9 3 - 6', 'V-Br', 'Back-up light switch, via T1 (gray plug) pins 1 G/W - 2 G', 'closed in reverse', True),
         ('T9 / B128 3', 'V', 'Car side: IG feed from F/B fuse 18 to the back-up light switch', 'IG on', False),
         ('T9 / B128 6', 'Br', 'Car side: to the back-up lamps (and BIU B12)', '+12 V in reverse', False),
         ('T9 1 - 4', '', 'DCCD centre-diff coil (to the standalone DCCD controller)', 'about 1-3 ohm', False),
         ('B106 1 - 2', 'WL-Lg', 'STI clutch-start switch, in the starter relay coil feed', 'closed with pedal down', False)],
        ['ON THIS 2010 FORESTER: the 6MT back-up switch goes across T3 pins 9/10 (old range-switch plug) -> reverse lights.',
         'The clutch-start switch goes across T3 pins 11/12: it then does the job of the old P/N contacts in the starter feed,',
         'and the ECU neutral input (B136-31, same WR wire) reads "neutral" whenever the clutch is pressed.',
         'The 6MT neutral switch (T9 2-5) is then free for the TCM stand-in (report N on CAN when in neutral).'], W=1100)

pinlist('BIU-shifter-and-shift-lock', 'Automatic shifter plug B117 (gray, 10-pin) and the body module (BIU)',
        'From WI-75 (AT shift lock) and WI-73 (sport switch). The BIU drives the shift-lock solenoid and reads the P switch.',
        [('B117 3 - 4', 'R-B', 'Shift-lock solenoid: 3 R from BIU D12, 4 B ground', 'BIU watches this circuit', True),
         ('B117 1 - 2', 'LY-BY', 'P-range switch: 1 LY to BIU C4, 2 BY ground', 'closed in P', True),
         ('B117 5 / 9', 'W / Sb', 'Sport shift up (+) to B54-19 / down (-) to B54-18', 'TCM only', False),
         ('B117 7', 'OrB', 'Sport mode switch to B54-17', 'TCM only', False),
         ('B117 6, 8, 10', 'BY', 'Grounds', '-', False),
         ('Key lock', 'BL', 'Key lock solenoid B350, driven by the BIU from the P switch', 'needs "P" to release the key', False)],
        ['After the AT shifter comes out (harness side of B117): put a load across 3 (R) and 4 (B) in place of the solenoid,',
         'or the BIU sets B1106 and the AT OIL TEMP light blinks. Jumping 1 (LY) to 2 (BY) makes the BIU see P permanently',
         '(key always releases; note the DRL logic also uses "left P"). Our earlier note "join red-red, black-blue" refers to these pairs.'], W=1100)

# ------------------------------------------------------------------ Deutsch DT joint + switch
def rig_wiring():
    W, H = 1100, 640
    c = Canvas(W, H)
    c.text(30, 40, 'Our laptop-gateway rig: TCM CAN wires cut at B55, taps, DPDT bypass switch, CAN adapters', size=20, bold=True)
    c.text(30, 64, 'B55-18 (red, CAN-H) and B55-17 (blue, CAN-L) are cut near the TCM plug and joined with wire taps/splices.', size=13, fill='#b00')
    # left boxes
    c.rect(40, 110, 230, 110, fill='#eef3ff', stroke='#335', sw=2, rx=8)
    c.text(50, 135, 'Car harness side', size=14, bold=True)
    c.text(50, 157, 'B55-18 red  CAN-H', size=12); c.text(50, 176, 'B55-17 blue CAN-L', size=12)
    c.text(50, 198, '(to ECU / VDC / BIU / OBD)', size=11, fill='#555')
    c.rect(40, 330, 230, 110, fill='#fff3e6', stroke='#335', sw=2, rx=8)
    c.text(50, 355, 'TCM side (B55 plug)', size=14, bold=True)
    c.text(50, 377, 'B55-18 red  CAN-H', size=12); c.text(50, 396, 'B55-17 blue CAN-L', size=12)
    c.text(50, 418, '(to the TCM)', size=11, fill='#555')
    # switch: three terminal groups, each a red pin above a blue pin
    sx, sy = 470, 120
    c.rect(sx, sy, 220, 360, fill='#f4f4f4', stroke='#555', sw=2, rx=10)
    c.text(sx + 110, sy - 12, 'DPDT on-on bypass switch (C&K 7201SYZGE)', size=13, anchor='middle', bold=True)
    groups = {'STOCK': sy + 45, 'COMMON (middle)': sy + 165, 'LAPTOP': sy + 285}
    pins = {}
    for lab, y in groups.items():
        c.text(sx + 110, y - 14, lab, size=12, anchor='middle', bold=True)
        for j, col in enumerate(('R', 'L')):
            py = y + j * 30
            c.rect(sx + 80, py - 10, 60, 22, fill='#fff', stroke='#333', sw=1.5, rx=4)
            c.rect(sx + 88, py - 2, 44, 7, fill=WIRE[col], stroke='#444', sw=0.6)
            pins[(lab, col)] = py
    # harness -> STOCK (enter from the left)
    for j, col in enumerate(('R', 'L')):
        y_from = 157 + j * 19 - 4
        y_to = pins[('STOCK', col)]
        c.line(270, y_from, 400 + j * 20, y_from, stroke=WIRE[col], sw=3)
        c.line(400 + j * 20, y_from, 400 + j * 20, y_to, stroke=WIRE[col], sw=3)
        c.line(400 + j * 20, y_to, sx + 80, y_to, stroke=WIRE[col], sw=3)
    # TCM -> COMMON (enter from the left)
    for j, col in enumerate(('R', 'L')):
        y_from = 377 + j * 19 - 4
        y_to = pins[('COMMON (middle)', col)]
        c.line(270, y_from, 350 + j * 20, y_from, stroke=WIRE[col], sw=3)
        c.line(350 + j * 20, y_from, 350 + j * 20, y_to, stroke=WIRE[col], sw=3)
        c.line(350 + j * 20, y_to, sx + 80, y_to, stroke=WIRE[col], sw=3)
    c.text(285, 140, 'harness ends -> STOCK', size=11)
    c.text(285, 465, 'TCM ends -> COMMON', size=11)
    # LAPTOP -> TCM-side adapter (exit right)
    ax, ay = 800, 360
    c.rect(ax, ay, 270, 130, fill='#e9ffe9', stroke='#335', sw=2, rx=8)
    c.text(ax + 10, ay + 24, 'TCM-side CAN adapter (candleLight)', size=13, bold=True)
    c.text(ax + 10, ay + 46, '3-pin terminal:  CAN-H  CAN-L  GND', size=12)
    c.text(ax + 10, ay + 68, '120 ohm terminator ON (stub end)', size=12, bold=True)
    c.text(ax + 10, ay + 90, 'USB to the laptop (gateway TCM port)', size=12)
    for j, col in enumerate(('R', 'L')):
        y = pins[('LAPTOP', col)]
        c.line(sx + 140, y, 760 + j * 15, y, stroke=WIRE[col], sw=3)
        c.line(760 + j * 15, y, 760 + j * 15, ay + 40 + j * 16, stroke=WIRE[col], sw=3)
        c.line(760 + j * 15, ay + 40 + j * 16, ax, ay + 40 + j * 16, stroke=WIRE[col], sw=3)
    # car-side adapter
    cx, cy = 800, 110
    c.rect(cx, cy, 270, 130, fill='#e9ffe9', stroke='#335', sw=2, rx=8)
    c.text(cx + 10, cy + 24, 'Car-side CAN adapter', size=13, bold=True)
    c.text(cx + 10, cy + 46, '3-pin terminal on OBD pin 6 (H) / 14 (L)', size=12)
    c.text(cx + 10, cy + 68, '+ ground; terminator OFF', size=12, bold=True)
    c.text(cx + 10, cy + 90, 'USB to the laptop (gateway car port)', size=12)
    # notes
    ny = 530
    c.text(40, ny, 'STOCK: TCM straight on the car bus (exactly stock).   LAPTOP: the TCM only talks through the laptop gateway.', size=12, bold=True)
    c.text(40, ny + 20, 'Check: switch on STOCK, key off -> OBD 6-14 about 60 ohm (about 40 ohm = a terminator wrongly ON on the car side).', size=12)
    c.text(40, ny + 40, 'Use: key OFF -> LAPTOP -> start gateway -> key ON.   Finish: key OFF first, then STOCK.', size=12, bold=True)
    c.text(40, ny + 60, 'Future Pico box: same cut, optionally ending in a Deutsch DT04-4P/DT06-4S plug (1/2 harness H/L, 3/4 TCM H/L) with a 1-3 / 2-4 loop-back plug.', size=11, fill='#555')
    c.text(30, H - 10, FOOT, size=11, fill='#666')
    c.save('rig-wiring-cut-taps-switch')

# ------------------------------------------------------------------ harness map
def harness_map():
    W, H = 1400, 900
    c = Canvas(W, H)
    c.text(30, 40, 'Harness map: 2010 Forester XT, what connects to what (CAN, TCM, range switch, 6MT swap wiring)', size=20, bold=True)
    c.text(30, 64, 'Solid = factory wiring today.  Dashed = planned for the 6MT swap.  Red/blue pair = high-speed CAN (500 kbit/s).', size=13, fill='#b00')

    def box(x, y, w, h, title, lines, fill='#eef3ff'):
        c.rect(x, y, w, h, fill=fill, stroke='#335', sw=2, rx=8)
        c.text(x + 10, y + 22, title, size=14, bold=True)
        for i, l in enumerate(lines):
            c.text(x + 10, y + 42 + i * 17, l, size=11)

    # CAN bus backbone
    by = 170
    c.line(80, by, 1320, by, stroke=WIRE['R'], sw=4)
    c.line(80, by + 10, 1320, by + 10, stroke=WIRE['L'], sw=4)
    c.text(1325, by + 4, 'CAN-H', size=11, fill=WIRE['R']); c.text(1325, by + 18, 'CAN-L', size=11, fill=WIRE['L'])
    nodes = [(90, 'ECU (ECM)', ['B136: 0x410/411/412/600/601', 'B136-31 neutral input (WR)', 'B136-15 AT/MT ID - leave']),
             (330, 'ABS / VDC', ['0x501/511/512/513', 'Needs TCM msgs, else C0044', 'ABS + VDC off']),
             (560, 'BIU (body)', ['0x514 / 0x620', 'Own "P" wire from shifter', 'U1222 without TCM']),
             (790, 'Cluster', ['Gear letter from TCM CAN', 'Blank without TCM', '']),
             (1020, 'OBD port B40', ['pin 6 CAN-H (red)', 'pin 14 CAN-L (blue)', 'car-side CAN adapter here'])]
    for x, t, ls in nodes:
        box(x, 200, 210, 86, t, ls)
        c.line(x + 105, by + 10, x + 105, 200, stroke='#555', sw=2)

    # TCM + DT joint
    box(1060, 330, 300, 120, 'TCM (under dash)', ['B55-18 CAN-H red, B55-17 CAN-L blue', 'B55: speed sensors, ATF temp, range', 'B54-1 IG (fuse 12), grounds, K-line', 'Sends 0x420 / 0x421 / 0x422 every 10 ms'], fill='#fff3e6')
    box(1060, 490, 300, 110, 'CAN cut at B55-18/17 + bypass switch', ['Harness ends -> STOCK side', 'TCM ends -> switch COMMON', 'LAPTOP side -> TCM-side adapter', '(future Pico box: optional DT plug)'], fill='#fff9d6')
    c.line(1300, by + 10, 1300, 330, stroke='#555', sw=2)
    c.text(1294, 312, 'via the cut + switch', size=11, anchor='end')
    c.line(1210, 450, 1210, 490, stroke='#555', sw=2)
    box(1060, 640, 300, 100, 'Gateway (laptop rig / Pico box)', ['Car side = OBD 6/14 adapter, term. OFF', 'TCM side = switch LAPTOP, term. ON', 'Forward / mirror / stand-in', 'Switch on STOCK = car is stock'], fill='#e9ffe9')
    c.line(1210, 600, 1210, 640, stroke='#555', sw=2, dash=True)

    # Range switch / starter
    box(80, 360, 330, 150, 'Range-switch plug B12 / T3 (bell housing)', ['11-12 (BW-BY) starter interlock, P/N', '9-10 (LW-L) reverse lights, R', '4-3/2/1/8 (YR-..) TCM P/R/N/D', 'B12-12 = WR = ECU B136-31', 'T7 = the switch\'s own 9-pin plug'], fill='#f0f0f0')
    box(80, 560, 330, 100, 'Starter relay / solenoid', ['WR wire: relay out -> ECU C31 + B12-12', 'P/N contacts -> B12-11 (WB) -> solenoid', 'P/N = ~0 V on B136-31'], fill='#f0f0f0')
    c.line(245, 510, 245, 560, stroke='#555', sw=2)
    c.line(195, 286, 195, 360, stroke='#555', sw=2)
    c.text(200, 330, 'B136-31 (WR)', size=11)
    box(470, 360, 260, 100, 'Reverse lamps', ['B12-9 GL fused IG', 'B12-10 BrY to lamps', 'closed in R by the switch'], fill='#f0f0f0')
    c.line(410, 400, 470, 400, stroke='#555', sw=2)
    box(470, 500, 260, 110, 'TCM range inputs', ['B55-14 RG  P', 'B55-13 WG  R', 'B55-11 BG  N', 'B55-10 LG  D'], fill='#f0f0f0')
    c.line(410, 470, 470, 540, stroke='#555', sw=2)
    c.line(730, 555, 1060, 400, stroke='#555', sw=2)

    # 6MT swap plan
    box(80, 720, 420, 140, '6MT swap: planned wiring (dashed)', ['Clutch-start switch -> T3 pins 11/12 (old plug kept)', '6MT reverse switch (T9 3-6) -> T3 pins 9/10', '6MT neutral switch (T9 2-5) -> neutral logic / stand-in N', 'DCCD coil (T9 1-4) -> standalone DCCD controller', 'Shift-lock wire: keep a load; shifter plug R-R, B-L'], fill='#fffbe6')
    c.line(290, 720, 290, 660, stroke='#a60', sw=2, dash=True)
    c.line(500, 790, 1060, 700, stroke='#a60', sw=2, dash=True)
    c.text(570, 805, 'stand-in reports N / R / gear from the 6MT switches', size=11, fill='#a60')
    box(560, 650, 260, 70, 'BIU / AT shifter 10-pin plug', ['Join red-red and black-blue after the', 'shifter comes out; load on shift lock'], fill='#f0f0f0')
    c.line(750, 286, 750, 650, stroke='#555', sw=1.5, dash=True)

    c.text(30, H - 14, FOOT + '  Details and colours: docs/wiring/CONNECTORS-AND-PINOUTS.md', size=11, fill='#666')
    c.save('harness-map')


obd()
rig_wiring()
harness_map()
print(sorted(os.listdir(OUT)))
