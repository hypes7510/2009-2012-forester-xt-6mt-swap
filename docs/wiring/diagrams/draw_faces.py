"""Every connector, every pin: face drawings in the service-manual layout (our own drawings).

Each cell shows the pin number, wire colour code + swatch, and what the pin does. Cell fill
shows the job. Functions and colours were collected from the 2010 Forester wiring diagrams
WI-63/70/71/72/73/74 and the TCM and ECM I/O tables (facts only; no manual artwork copied).
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from draw_connectors import Canvas, WIRE, split_code, OUT, FOOT

CAT = {  # cell fill per job
    'can': '#ffd9d9', 'power': '#ff9b9b', 'gnd': '#e3d2f5', 'range': '#cfe0ff', 'rev': '#c9f2d4',
    'start': '#ffd8a8', 'sensor': '#e8f6ff', 'sol': '#fff5c2', 'sig': '#f2f2f2', 'none': '#d9d9d9', 'mt': '#b8f0c8'}
CAT_NAME = [('can', 'CAN bus'), ('power', 'power feed'), ('gnd', 'ground'), ('range', 'range / gear signal'),
            ('rev', 'reverse lights'), ('start', 'starter / neutral'), ('sensor', 'sensor'), ('sol', 'solenoid'),
            ('mt', '6MT swap uses this'), ('sig', 'other signal'), ('none', 'not used')]


def face(c, x0, y0, shape, pins, cw=100, ch=76):
    """shape: [(start_units, [(pin|None, width_units), ...]), ...]; pins: pin -> (code, label, cat)."""
    minx = min(s for s, _ in shape)
    for ri, (start, cells) in enumerate(shape):
        x = x0 + (start - minx) * cw
        y = y0 + ri * ch
        for pin, w in cells:
            if pin == 'X':
                c.rect(x, y, w * cw, ch, fill='#ffffff', stroke='#111', sw=1.4)
                c.line(x, y, x + w * cw, y + ch, stroke='#555', sw=1.2); c.line(x + w * cw, y, x, y + ch, stroke='#555', sw=1.2)
                x += w * cw; continue
            if pin is not None:
                code, label, cat = pins.get(pin, ('', 'not used', 'none'))
                c.rect(x, y, w * cw, ch, fill=CAT[cat], stroke='#111', sw=1.4)
                c.text(x + 6, y + 18, str(pin), size=15, bold=True)
                if code:
                    base, stripe = split_code(code)
                    c.rect(x + w * cw - 34, y + 6, 28, 11, fill=WIRE.get(base, '#ccc'), stroke='#333', sw=0.8)
                    if stripe:
                        c.rect(x + w * cw - 34 + 10, y + 7, 8, 9, fill=WIRE.get(stripe, '#ccc'), stroke='none', sw=0)
                    c.text(x + 6, y + 36, code, size=12, bold=True)
                words = label.split(' ')
                lines, cur = [], ''
                lim = int(w * cw / 7.2)
                for wd in words:
                    if len(cur) + len(wd) + 1 > lim and cur:
                        lines.append(cur); cur = wd
                    else:
                        cur = (cur + ' ' + wd).strip()
                lines.append(cur)
                for li, ln in enumerate(lines[:2]):
                    c.text(x + 6, y + (52 if code else 36) + li * 13, ln, size=11, fill='#222' if cat != 'none' else '#666')
            x += w * cw
    return y0 + len(shape) * ch


def legend(c, x, y, cats):
    for i, (k, name) in enumerate([cn for cn in CAT_NAME if cn[0] in cats]):
        c.rect(x + (i % 6) * 175, y + (i // 6) * 22 - 13, 18, 16, fill=CAT[k], stroke='#333', sw=1)
        c.text(x + (i % 6) * 175 + 24, y + (i // 6) * 22, name, size=12)


SYM_DIR = r'A:\AI-AppStorage-fredd\Temp\claude\s\760651468938\scratchpad\fsm'


def add_symbol(c, key, wi, W):
    """Small copy of the service manual's own connector symbol, top-right, for comparison."""
    import base64, io
    from PIL import Image
    p = os.path.join(SYM_DIR, f'sym_{key}.png')
    if not os.path.exists(p):
        return
    im = Image.open(p).convert('RGB')
    h = 96
    w = int(im.width * h / im.height)
    x, y = W - w - 30, 8
    small = im.resize((w * c.s, h * c.s), Image.LANCZOS)
    c.img.paste(small, (x * c.s, y * c.s))
    buf = io.BytesIO(); im.resize((w * 2, h * 2), Image.LANCZOS).save(buf, 'PNG')
    c.svg.append(f'<image x="{x}" y="{y}" width="{w}" height="{h}" href="data:image/png;base64,{base64.b64encode(buf.getvalue()).decode()}"/>')
    c.rect(x - 2, y - 2, w + 4, h + 4, fill='none', stroke='#999', sw=1)
    c.text(x + w, y + h + 14, f'Service manual symbol ({wi})', size=10, fill='#666', anchor='end')


def page(name, title, view, shape, pins, notes, cw=100, ch=76, W=1300, sym=None):
    rows = len(shape)
    H = 170 + rows * ch + 70 + len(notes) * 20 + 40
    c = Canvas(W, H)
    c.text(30, 40, title, size=22, bold=True)
    c.text(30, 66, view, size=13, fill='#b00')
    if sym:
        add_symbol(c, sym[0], sym[1], W)
    top = 125 if sym else 95
    end = face(c, 40, top, shape, pins, cw, ch)
    legend(c, 40, end + 34, {v[2] for v in pins.values()} | {'none'})
    y = end + 34 + 22 * 2 + 10
    for n in notes:
        c.text(40, y, n, size=12, fill='#333'); y += 20
    c.text(30, H - 14, FOOT, size=11, fill='#666')
    c.save(name)


# ---------------------------------------------------------------- shapes (harness plug face, as the WI pages draw them)
S35_B55 = [(0.5, [(1, 1.5), (2, 1.5), (3, 1.5), (4, 1.5), (None, 1.0), (5, 1.5), (6, 1.5)]),
           (0.5, [(p, 1) for p in range(7, 17)]),
           (-0.5, [(p, 1) for p in range(17, 28)]),
           (-0.5, [(28, 1), (29, 1), (30, 1), (None, 3), (31, 1), (32, 1), (33, 1), (34, 1), (35, 1)])]
S35_B54 = [(-0.5, [(1, 1.5), (2, 1.5), (None, 1.5), (3, 1.5), (4, 1.5), (5, 1.5), (6, 1.5), (7, 1.5)]),
           (-0.5, [(p, 1) for p in range(8, 20)]),
           (-0.5, [(20, 1), (21, 1), (22, 1), (23, 1), (None, 2), (24, 1), (25, 1), (None, 2), (26, 1), (27, 1)]),
           (-0.5, [(28, 1), (29, 1), (30, 1), (31, 1), (None, 2), (32, 1), (33, 1), (None, 2), (34, 1), (35, 1)])]
S_B12 = [(0, [(1, 1), (2, 1), (3, 1), (4, 1)]), (0, [(5, 1), (6, 1), (7, 1), (8, 1)]), (0, [(9, 1), (10, 1), (11, 1), (12, 1)])]
S_T3 = [(0, [(4, 1), (3, 1), (2, 1), (1, 1)]), (0, [(8, 1), (7, 1), (6, 1), (5, 1)]), (0, [(12, 1), (11, 1), (10, 1), (9, 1)])]
S_T7 = [(0, [(1, 1), (2, 1), (3, 1), (4, 1), (5, 1)]), (0, [(6, 1), (7, 1), (8, 1), (9, 1)])]
S_B117 = [(0, [(1, 1), (2, 1), (None, 1), (3, 1), (4, 1)]), (0, [(5, 1), (6, 1), (7, 1), (8, 1), (9, 1), (10, 1)])]
S_AT4 = [(0, [(1, 1), (2, 1), (3, 1)])]
S_B11 = [(0.5, [(1, 1), (2, 1), (None, 1), (3, 1), (4, 1)]),
         (0, [(5, 1), ('X', 1), (6, 1), (7, 1), ('X', 1), (8, 1)]),
         (0.5, [(9, 1), (10, 1), ('X', 1), (11, 1), (12, 1)]),
         (0, [(13, 1), ('X', 1), (14, 1), (15, 1), ('X', 1), (16, 1)]),
         (0.5, [(17, 1), (18, 1), (None, 1), (19, 1), (20, 1)])]
S_B40 = [(0, [(p, 1) for p in range(1, 9)]), (0, [(p, 1) for p in range(9, 17)])]

# ---------------------------------------------------------------- pin data (colour at the module/car side)
B55 = {1: ('R', 'turbine speed sensor', 'sensor'), 2: ('G', 'turbine sensor ground', 'gnd'),
       3: ('RW', 'line pressure solenoid -', 'sol'), 4: ('LR', 'line pressure solenoid +', 'sol'),
       5: ('YG', 'transfer (AWD) duty solenoid', 'sol'), 6: ('RY', 'lock-up duty solenoid', 'sol'),
       10: ('LG', 'range switch D', 'range'), 11: ('BG', 'range switch N', 'range'), 12: ('YW', 'ATF temp ground', 'gnd'),
       13: ('RG', 'range switch R', 'range'), 14: ('WG', 'range switch P', 'range'), 15: ('Or', 'rear speed ground', 'gnd'),
       16: ('R', 'front speed ground', 'gnd'), 17: ('L', 'CAN-L', 'can'), 18: ('R', 'CAN-H', 'can'),
       23: ('Br', 'ATF temp sensor', 'sensor'), 26: ('Sb', 'rear speed sensor', 'sensor'), 27: ('L', 'front speed sensor', 'sensor')}
B54 = {1: ('GL', 'IG power (fuse 12)', 'power'), 2: ('GW', 'IG power (fuse 12)', 'power'),
       4: ('WL', '2-4 brake duty solenoid', 'sol'), 5: ('YL', 'low & reverse duty sol.', 'sol'),
       6: ('BrY', 'high clutch duty sol.', 'sol'), 7: ('BW', 'low clutch duty sol.', 'sol'),
       8: ('VR', 'SSM K-line (diag)', 'sig'), 10: ('BG', 'FWD fuse switch', 'sig'),
       17: ('OrB', 'sport mode switch', 'sig'), 18: ('Sb', 'sport shift down (-)', 'sig'), 19: ('W', 'sport shift up (+)', 'sig'),
       20: ('Or', 'ground', 'gnd'), 21: ('OrG', 'ground', 'gnd'), 22: ('PW', 'ground', 'gnd'), 23: ('PL', 'ground', 'gnd'),
       25: ('YG', 'battery backup', 'power'), 26: ('YW', 'battery backup', 'power'), 27: ('YB', 'battery backup', 'power')}
B12 = {1: ('BG', 'TCM N (B55-11)', 'range'), 2: ('RG', 'TCM R (B55-13)', 'range'), 3: ('WG', 'TCM P (B55-14)', 'range'),
       4: ('B', 'range switch ground', 'gnd'), 5: ('', 'not on range-switch page', 'none'), 6: ('', 'not on range-switch page', 'none'),
       7: ('', 'not on range-switch page', 'none'), 8: ('LG', 'TCM D (B55-10)', 'range'),
       9: ('GL', 'reverse lamp feed (IG)', 'rev'), 10: ('BrY', 'to reverse lamps', 'rev'),
       11: ('WB', 'to starter solenoid', 'start'), 12: ('WR', 'start / ECU neutral B136-31', 'start')}
T3 = {1: ('WL', 'N', 'range'), 2: ('WR', 'R', 'range'), 3: ('GW', 'P', 'range'), 4: ('YR', 'switch common (ground)', 'gnd'),
      5: ('', 'not used', 'none'), 6: ('', 'not used', 'none'), 7: ('', 'not used', 'none'), 8: ('W', 'D', 'range'),
      9: ('LW', 'reverse (6MT reverse switch here)', 'mt'), 10: ('L', 'reverse (6MT reverse switch here)', 'mt'),
      11: ('BW', 'starter (clutch-start switch here)', 'mt'), 12: ('BY', 'starter (clutch-start switch here)', 'mt')}
T7 = {1: ('YR', 'common (ground)', 'gnd'), 2: ('GW', 'P', 'range'), 3: ('WL', 'N', 'range'), 4: ('W', 'D', 'range'),
      5: ('WR', 'R', 'range'), 6: ('BY', 'starter interlock', 'start'), 7: ('L', 'reverse lights', 'rev'),
      8: ('LW', 'reverse lights', 'rev'), 9: ('BW', 'starter interlock', 'start')}
B117 = {5: ('W', 'shift up (+) to B54-19', 'sig'), 7: ('OrB', 'sport mode to B54-17', 'sig'), 9: ('Sb', 'shift down (-) to B54-18', 'sig'),
        6: ('BY', 'ground', 'gnd'), 8: ('BY', 'ground', 'gnd'), 10: ('BY', 'ground', 'gnd'),
        1: ('LY', 'P-range switch to BIU C4', 'mt'), 2: ('BY', 'P-range switch ground', 'gnd'),
        3: ('R', 'shift-lock solenoid from BIU D12', 'mt'), 4: ('B', 'shift-lock solenoid ground', 'gnd')}
AT4 = {1: ('B', 'rear speed ground (B55-15)', 'gnd'), 2: ('LB', 'rear speed signal (B55-26)', 'sensor'), 3: ('RB', 'IG power (10 V min)', 'power')}
B11 = {1: ('LR', 'line pressure sol. + (T4 R)', 'sol'), 2: ('RW', 'line pressure sol. - (T4 G)', 'sol'),
       3: ('WL', '2-4 brake sol. (T4 Gr)', 'sol'), 4: ('BW', 'low clutch sol. (T4 L)', 'sol'),
       5: ('R', 'turbine sensor (T4 Y)', 'sensor'), 6: ('YL', 'low & rev. sol. (T4 YG)', 'sol'),
       7: ('BrY', 'high clutch sol. (T4 BY)', 'sol'), 8: ('YG', 'transfer sol. (T4 Br)', 'sol'),
       9: ('GB', 'rear sensor IG power (T4 RB)', 'power'), 10: ('Y', 'turbine sensor ground (T4 W)', 'gnd'),
       11: ('Br', 'ATF temp sensor (T4 Or)', 'sensor'), 12: ('RY', 'lock-up sol. (T4 Y)', 'sol'),
       13: ('Sb', 'rear speed signal (T4 LB)', 'sensor'), 14: ('L', 'front speed signal (T4 Y)', 'sensor'),
       15: ('YW', 'ATF temp ground (T4 W)', 'gnd'), 16: ('', 'not used', 'none'),
       17: ('Or', 'rear speed ground (T4 B)', 'gnd'), 18: ('G', 'front speed ground (T4 W)', 'gnd'),
       19: ('PB', 'gearbox ground (T4 BW)', 'gnd'), 20: ('OrB', 'gearbox ground (T4 B)', 'gnd')}
B136 = {1: ('LR', 'throttle motor power', 'power'), 2: ('WR', 'front A/F heater 2', 'sig'), 3: ('WR', 'front A/F heater 1', 'sig'),
        4: ('RW', 'rear O2 heater', 'sig'), 6: ('BL', 'ground (body) / APP shield', 'gnd'), 7: ('V', 'purge solenoid 2', 'sig'),
        8: ('RG', 'sec. air pump relay', 'sig'), 9: ('LOr', 'A/C relay', 'sig'), 11: ('LgB', 'check engine light', 'sig'),
        12: ('G', 'diagnosis signal', 'sig'), 15: ('', 'AT/MT ID - LEAVE ALONE', 'power'), 16: ('VR', 'SSM K-line', 'sig'),
        17: ('LgB', 'drain valve', 'sig'), 18: ('RL', 'radiator fan relay 1', 'sig'), 20: ('BL', 'starter relay drive', 'start'),
        21: ('RL', 'throttle motor relay', 'sig'), 22: ('GrR', 'tach (engine speed out)', 'sig'), 23: ('Lg', 'self-shutoff', 'sig'),
        24: ('P', 'A/C switch', 'sig'), 25: ('GY', 'CLUTCH switch input', 'mt'), 26: ('WL', 'immobilizer 1', 'sig'),
        27: ('R', 'CAN-H', 'can'), 28: ('R', 'pressure control sol.', 'sig'), 29: ('BR', 'radiator fan relay 2', 'sig'),
        31: ('WR', 'NEUTRAL input', 'mt'), 32: ('WB', 'starter (key START)', 'start'),
        33: ('YB', 'A/C mid-pressure switch', 'sig'), 34: ('BR', 'immobilizer 2', 'sig'), 35: ('L', 'CAN-L', 'can')}
B40 = {4: ('BW', 'chassis ground', 'gnd'), 5: ('B', 'signal ground (adapter GND)', 'gnd'), 6: ('R', 'CAN-H', 'can'),
       7: ('VR', 'K-line (SSM)', 'sig'), 8: ('GY', 'IG (F/B fuse 4) - do not short', 'power'), 14: ('L', 'CAN-L', 'can'),
       16: ('W', '+12 V battery (M/B 13)', 'power')}


def all_pages():
    page('B55-TCM-plug', 'TCM connector B55 (35-way): every pin',
         'View: HARNESS PLUG face as the wiring diagrams draw it. The TCM\'s own socket is the mirror image.',
         S35_B55, B55, ['CAN: 18 red = CAN-H, 17 blue = CAN-L (cut + switched on our rig). Prove 18-OBD 6 and 17-OBD 14 about 0 ohm.',
                        'Correction: P is WG (pin 14) and R is RG (pin 13) - an older table had these two colours swapped.'], cw=110, sym=('B55', 'WI-74'))
    page('B54-TCM-plug', 'TCM connector B54 (35-way): every pin',
         'View: HARNESS PLUG face as the wiring diagrams draw it. The TCM\'s own socket is the mirror image.',
         S35_B54, B54, ['Gateway box key-on power: fuse 12 (add-a-fuse) or B54-1 GL with a 2 A fuse. 8 VR is the old K-line, not CAN.'], cw=100, sym=('B54', 'WI-71'))
    page('B12-T3-range-switch-plug', 'Range-switch plug B12 (car, GRAY, 12-pin): every pin',
         'View: B12 face as the wiring diagram draws it (latch on top between 2 and 3). T3 is on the next drawing.',
         S_B12, B12, ['6MT: keep the old T3 plug. Clutch-start switch across T3 11/12, 6MT reverse switch across T3 9/10.'], cw=200, W=1000, sym=('B12', 'WI-73'))
    page('T3-range-switch-plug-gearbox-side', 'Range-switch plug T3 (gearbox side, BLACK, 12-pin): every pin',
         'View: T3 drawn as the MIRROR of B12, for metering the gearbox-side half.',
         S_T3, T3, ['Closed in: 11-12 P/N only, 9-10 R only; 4 to 3 = P, 4 to 2 = R, 4 to 1 = N, 4 to 8 = D (sport and +/- read D).'], cw=200, W=1000)
    page('T7-inhibitor-switch-plug', 'Inhibitor switch plug T7 (BLACK, 9-pin, side of the 4EAT): every pin',
         'View: T7 face as the wiring diagram draws it.', S_T7, T7, ['Common is pin 1. Starter pair 6-9 (P/N), reverse pair 7-8 (R).'], cw=170, W=1000, sym=('T7', 'WI-73'))
    page('B11-T4-gearbox-main-plug', 'Gearbox main plug B11 (car, GRAY) / T4 (gearbox), 20-pin: every pin',
         'View: B11 face as the wiring diagram draws it. Colours: car side, (T4 gearbox-side colour in brackets).',
         S_B11, B11, ['Carries the 4EAT solenoids and speed sensors. After the swap this plug and the TCM outputs are unused.'], cw=190, W=1300, sym=('B11', 'WI-74'))
    page('B117-sport-shift-switch', 'Select lever plug B117 (GRAY, 10-pin): sport-shift switch', 'View: B117 face as the wiring diagram draws it.',
         S_B117, B117, ['Sources: WI-73 (sport switch) and WI-75 (shift lock). After the AT shifter comes out, on the HARNESS side of B117:', 'keep a load across 3 (R) and 4 (B) in place of the shift-lock solenoid, and decide on 1 (LY) - 2 (BY): closed = the BIU sees P.'], cw=150, W=1100, sym=('B117', 'WI-73'))
    page('AT4-rear-speed-sensor', 'Rear vehicle speed sensor plug AT4 (BLACK, 3-pin)', 'View: AT4 face as the wiring diagram draws it.',
         S_AT4, AT4, ['Inside the gearbox harness, through B11/T4 pins 9/13/17 to the TCM.'], cw=230, W=1000, sym=('AT4', 'WI-74'))
    page('ECU-plug-C-B136', 'ECU plug C (B136, 35-way): every pin', 'View: HARNESS PLUG face as the wiring diagrams draw it.',
         S35_B55, B136, ['Colours from the 2010 turbo engine wiring pages (WI-44 to WI-59), starter (WI-63), AT (WI-71/72). 5, 10, 13, 14, 15, 19, 30: no wire on those pages.',
                         '6MT: 25 = clutch switch input and 31 = neutral input. 15 = AT/MT identification - leave it alone.'], cw=110, sym=('B136', 'WI-71'))
    page('B40-OBD-port', 'OBD port B40 (16-pin): every pin', 'View: looking INTO the port. CAN adapter: H -> 6, L -> 14, GND -> 5.',
         S_B40, B40, ['Never touch 16 (+12 V battery) or 8 (ignition) with the adapter leads.'], cw=140, W=1300, sym=('B40', 'WI-71'))
    # shifter plug, as the body-module (BIU) side sees it after the AT shifter comes out
    page('BIU-shifter-and-shift-lock', 'Automatic shifter plug B117 (GRAY, 10-pin) and the body module (BIU)',
         'View: B117 harness plug face as the wiring diagram draws it. Shift lock + P switch from WI-75, sport switch from WI-73.',
         S_B117, B117,
         ['The BIU drives the shift-lock solenoid (3 R from BIU D12, 4 B ground) and reads the P switch (1 LY to BIU C4, 2 BY ground).',
          'After the AT shifter comes out (harness side): put a load across 3-4 in place of the solenoid, or the BIU sets B1106',
          'and the AT OIL TEMP light blinks. Jumping 1 to 2 makes the BIU see P all the time (key always releases; DRL logic uses "left P").',
          'Our earlier note "join red-red, black-blue" is about these two pairs. 5/7/9 (sport switch) only go to the TCM.'],
         cw=150, W=1150, sym=('B117', 'WI-75'))
    # 6MT gearbox harness plug, from the 2015 STI manual
    T9 = {2: ('', 'NEUTRAL switch', 'mt'), 5: ('', 'NEUTRAL switch', 'mt'),
          3: ('V', 'back-up light switch (IG, F/B fuse 18)', 'rev'), 6: ('Br', 'back-up light switch (to lamps)', 'rev'),
          1: ('', 'DCCD coil', 'sol'), 4: ('', 'DCCD coil', 'sol')}
    page('6MT-gearbox-switches', '2015-2018 STI 6MT: gearbox harness plug T9 / B128 (6-pin)',
         'View: as the 2015 STI manual draws it for metering (MT-00947). METER YOUR 2018 BOX BEFORE WIRING.',
         [(0, [(3, 1), (2, 1), (1, 1)]), (0, [(6, 1), (5, 1), (4, 1)])], T9,
         ['2-5 neutral: < 1 ohm in neutral only. 3-6 reverse: closed in R (switch on the gray T1 plug, pins 1 G/W - 2 G). 1-4 DCCD coil ~1-3 ohm.',
          'Colours V / Br are the STI car-side wires (B128). On THIS Forester: 6MT reverse switch -> T3 pins 9/10 (reverse lights);',
          'clutch-start switch -> T3 pins 11/12 (STI uses B106 in the starter relay coil feed; ours sits in the solenoid feed instead),',
          'so the ECU neutral input B136-31 reads "neutral" with the clutch down. The 6MT neutral switch is then free for the TCM stand-in.'],
         cw=260, W=1150, sym=('T9', '2015 STI manual'))


if __name__ == '__main__':
    all_pages()
    print('done')
