"""Custom footprints (gateway.pretty), project library tables and project file.

Relay_Panasonic_TQ2_THT: Panasonic TQ catalog "PC board pattern (Bottom view)": 2.54 mm pitch, rows 7.62 mm apart,
10 holes dia 1.0, body 14 x 9 mm. Bottom view rows read 1 2 3 4 5 / 10 9 8 7 6 -> MIRRORED here for the top side:
pin 1 at (0,0), pins 2..5 going -x; pin 10 below pin 1 at (0,7.62), 9..6 going -x.

Pololu_D36V28Fx_Socket: Pololu drill DXF (inches, top view, y up) EN 0.25 / VIN 0.35 / GND 0.45 / GND 0.55 / VOUT 0.65
at y=0.05, PG (0.25, 0.15), M2 holes (0.085,0.085) and (0.615,0.715), board 0.7 x 0.8 in. Order EN VIN GND GND VOUT with
PG inboard beside EN confirmed on Pololu's labelled pinout photo. Origin = EN pin.
"""
import os
PROJ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PRETTY = os.path.join(PROJ, 'gateway.pretty')
KFP = r'A:\AI-AppStorage-owner\Tools\KiCad\10.0\share\kicad\footprints'
os.makedirs(PRETTY, exist_ok=True)
IN = 25.4


def line(x0, y0, x1, y1, layer, w):
    return f'\t(fp_line (start {x0:.3f} {y0:.3f}) (end {x1:.3f} {y1:.3f}) (stroke (width {w}) (type solid)) (layer "{layer}"))'


def rect(x0, y0, x1, y1, layer, w):
    return f'\t(fp_rect (start {x0:.3f} {y0:.3f}) (end {x1:.3f} {y1:.3f}) (stroke (width {w}) (type solid)) (fill no) (layer "{layer}"))'


def text(t, x, y, layer, size=1.0):
    return (f'\t(fp_text user "{t}" (at {x:.3f} {y:.3f} 0) (layer "{layer}") '
            f'(effects (font (size {size} {size}) (thickness {size * 0.15:.3f}))))')


def pad(num, x, y, shape='circle', size=1.6, drill=1.0):
    return (f'\t(pad "{num}" thru_hole {shape} (at {x:.3f} {y:.3f}) (size {size} {size}) (drill {drill}) '
            f'(layers "*.Cu" "*.Mask") (remove_unused_layers no))')


def npth(x, y, d):
    return f'\t(pad "" np_thru_hole circle (at {x:.3f} {y:.3f}) (size {d} {d}) (drill {d}) (layers "*.Cu" "*.Mask"))'


def footprint(name, descr, ref_xy, val_xy, body):
    head = [f'(footprint "{name}"', '\t(version 20260206)', '\t(generator "gateway_gen")', '\t(layer "F.Cu")',
            f'\t(descr "{descr}")',
            f'\t(property "Reference" "REF**" (at {ref_xy[0]:.3f} {ref_xy[1]:.3f} 0) (layer "F.SilkS") (effects (font (size 1 1) (thickness 0.15))))',
            f'\t(property "Value" "{name}" (at {val_xy[0]:.3f} {val_xy[1]:.3f} 0) (layer "F.Fab") (effects (font (size 1 1) (thickness 0.15))))',
            '\t(attr through_hole)']
    return '\n'.join(head + body + ['\t(embedded_fonts no)', ')']) + '\n'


# ---------------- relay TQ2 (top view)
pos = {1: (0, 0), 2: (-2.54, 0), 3: (-5.08, 0), 4: (-7.62, 0), 5: (-10.16, 0),
       10: (0, 7.62), 9: (-2.54, 7.62), 8: (-5.08, 7.62), 7: (-7.62, 7.62), 6: (-10.16, 7.62)}
cx, cy = -5.08, 3.81
bx0, bx1, by0, by1 = cx - 7.0, cx + 7.0, cy - 4.5, cy + 4.5
# The pin rows sit only 0.69 mm inside the 9 mm body, so the silk outline is drawn 0.45 mm clear of the
# pads (not on the body edge, which would run through them). Review 2026-12-12.
sy0, sy1 = -0.8 - 0.45, 7.62 + 0.8 + 0.45
body = [rect(bx0, by0, bx1, by1, 'F.Fab', 0.1), rect(bx0 - 0.12, sy0, bx1 + 0.12, sy1, 'F.SilkS', 0.12),
        rect(bx0 - 0.5, sy0 - 0.25, bx1 + 0.5, sy1 + 0.25, 'F.CrtYd', 0.05),
        # pin-1 end stripe (Panasonic "direction indication") on silk and fab, clear of pads 1 and 10
        line(bx1 - 0.5, by0 + 0.4, bx1 - 0.5, by1 - 0.4, 'F.SilkS', 0.3),
        line(bx1 - 0.9, by0 + 0.4, bx1 - 0.9, by1 - 0.4, 'F.Fab', 0.3),
        text('1', 1.9, -1.4, 'F.SilkS', 0.9),
        text('TQ2 top view (Panasonic drawing is BOTTOM view)', cx, by1 + 1.4, 'F.Fab', 0.6)]
for n, (x, y) in pos.items():
    body.append(pad(n, x, y, 'rect' if n == 1 else 'circle'))
open(os.path.join(PRETTY, 'Relay_Panasonic_TQ2_THT.kicad_mod'), 'w', encoding='utf-8', newline='\n').write(
    footprint('Relay_Panasonic_TQ2_THT',
              'Panasonic TQ2 DPDT relay, standard PC board terminal, 2.54 x 7.62 mm, holes 1.0. Mirrored from catalog bottom view.',
              (cx, by0 - 1.4), (cx, cy), body))

# ---------------- Pololu D36V28Fx socket (top view), origin = EN
def p(xi, yi):  # DXF inches (y up) -> mm relative to EN (0.25, 0.05), KiCad y down
    return ((xi - 0.25) * IN, -(yi - 0.05) * IN)

pins = {1: p(0.25, 0.05), 2: p(0.35, 0.05), 3: p(0.45, 0.05), 4: p(0.55, 0.05), 5: p(0.65, 0.05), 6: p(0.25, 0.15)}
names = {1: 'EN', 2: 'VIN', 3: 'GND', 4: 'GND', 5: 'VOUT', 6: 'PG'}
ox0, oy0 = p(0.0, 0.0)
ox1, oy1 = p(0.7, 0.8)
body = [rect(ox0, oy1, ox1, oy0, 'F.Fab', 0.1), rect(ox0 - 0.12, oy1 - 0.12, ox1 + 0.12, oy0 + 0.12, 'F.SilkS', 0.12),
        rect(ox0 - 0.5, oy1 - 0.5, ox1 + 0.5, oy0 + 0.5, 'F.CrtYd', 0.05)]
for n, (x, y) in pins.items():
    body.append(pad(n, x, y, 'rect' if n == 2 else 'circle', size=1.7))
    body.append(text(names[n], x, y + (2.2 if n != 6 else -2.2), 'F.SilkS', 0.7))
for hx, hy in ((0.085, 0.085), (0.615, 0.715)):
    x, y = p(hx, hy)
    body.append(npth(x, y, 2.2))
body.append(text('Pololu D36V28Fx (top view)', (ox0 + ox1) / 2, (oy0 + oy1) / 2, 'F.Fab', 0.7))
open(os.path.join(PRETTY, 'Pololu_D36V28Fx_Socket.kicad_mod'), 'w', encoding='utf-8', newline='\n').write(
    footprint('Pololu_D36V28Fx_Socket',
              'Socket footprint for Pololu D36V28Fx step-down module (#3781-#3784 family). Pads on 0.1 in grid, M2 holes per Pololu DXF.',
              ((ox0 + ox1) / 2, oy1 - 1.4), ((ox0 + ox1) / 2, oy0 + 1.6), body))

# v2f-P final review (Claude + Codex, 2026-12-17): KiCad's IM footprint drills 0.70 mm, TE 108-98001 asks >= 0.75 mm for
# IM..TS (THT standard). Project copy with 0.85 mm drills and 1.5 mm pads (annular 0.325 mm; 2.2 mm pin rows -> 0.7 mm gap).
_im = open(os.path.join(KFP, 'Relay_THT.pretty', 'Relay_DPDT_AXICOM_IMSeries_Pitch5.08mm.kicad_mod'), encoding='utf-8').read()
_im = _im.replace('(drill 0.7)', '(drill 0.85)').replace('(size 1.4 1.4)', '(size 1.5 1.5)')
_im = _im.replace('"Relay_DPDT_AXICOM_IMSeries_Pitch5.08mm"', '"Relay_IM_THT_Std_D0.85"', 1)
assert _im.count('(drill 0.85)') == 8
open(os.path.join(PRETTY, 'Relay_IM_THT_Std_D0.85.kicad_mod'), 'w', encoding='utf-8', newline='\n').write(_im)

# ---------------- library tables + project
SYMS = ['Device', 'Connector', 'Connector_Generic', 'MCU_Module', 'Interface_CAN_LIN', 'Transistor_BJT', 'Transistor_FET', '74xGxx', 'Relay', 'Diode', 'Switch',
        'power', 'Mechanical']
FPS = ['Resistor_SMD', 'Capacitor_SMD', 'LED_SMD', 'Diode_SMD', 'Package_TO_SOT_SMD', 'Crystal', 'Package_SO', 'Module',
       'Fuse', 'Relay_THT', 'TestPoint', 'NetTie', 'Button_Switch_THT', 'Connector_Phoenix_MSTB', 'Connector_PinHeader_2.54mm', 'MountingHole']
with open(os.path.join(PROJ, 'sym-lib-table'), 'w', encoding='utf-8', newline='\n') as f:
    f.write('(sym_lib_table\n  (version 7)\n')
    for s in SYMS:
        f.write(f'  (lib (name "{s}")(type "KiCad")(uri "${{KICAD10_SYMBOL_DIR}}/{s}.kicad_sym")(options "")(descr ""))\n')
    f.write('  (lib (name "gateway")(type "KiCad")(uri "${KIPRJMOD}/gateway.kicad_sym")(options "")(descr "project symbols"))\n)\n')
with open(os.path.join(PROJ, 'fp-lib-table'), 'w', encoding='utf-8', newline='\n') as f:
    f.write('(fp_lib_table\n  (version 7)\n')
    for s in FPS:
        f.write(f'  (lib (name "{s}")(type "KiCad")(uri "${{KICAD10_FOOTPRINT_DIR}}/{s}.pretty")(options "")(descr ""))\n')
    f.write('  (lib (name "gateway")(type "KiCad")(uri "${KIPRJMOD}/gateway.pretty")(options "")(descr "project footprints"))\n)\n')
pro = os.path.join(PROJ, 'gateway_carrier.kicad_pro')
if not os.path.exists(pro):
    open(pro, 'w', encoding='utf-8', newline='\n').write('{\n  "meta": {\n    "filename": "gateway_carrier.kicad_pro",\n    "version": 3\n  }\n}\n')
print('libs, tables and project written')
