"""Full-assembly helper (owner, 2026-12-17: "full assemble"). Run with KiCad's Python after the board is final.

JLC places one part per designator. The Picos (U3/U4) and Pololus (U1/U2) are plug-in modules, so JLC solders
SOCKETS in their place: each Pico gets two 1x20 sockets (U3A/U3B, U4A/U4B), each Pololu one 1x5 socket on its
EN-VIN-GND-GND-VOUT row (U1A/U2A; PG pin 6 is unconnected on this board, so it needs no socket).
Positions are the centres of the real pad rows, in the same coordinates as KiCad's pos export (Y negated).
Writes out/jlc/sockets.csv: Designator, Comment, LCSC, X, Y, Rotation.
"""
import csv, os
import pcbnew

HERE = os.path.dirname(os.path.abspath(__file__))
PCB = os.path.join(HERE, '..', 'gateway_carrier.kicad_pcb')
b = pcbnew.LoadBoard(PCB)
F = {f.GetReference(): f for f in b.GetFootprints()}

PICO_SOCKET = ('Samtec SSW-120-01-G-S 1x20 female socket, gold (Pico 2 plugs in)', 'C5930900')
POLOLU_SOCKET = ('HCTL PM254-1-05-Z-8.5 1x5 female socket (Pololu D36V28F5 plugs in)', 'C2897368')
rows = []


def row_of(ref, pads):
    pts = [F[ref].FindPadByNumber(str(n)).GetPosition() for n in pads]
    xs = [pcbnew.ToMM(p.x) for p in pts]
    ys = [pcbnew.ToMM(p.y) for p in pts]
    cx, cy = sum(xs) / len(xs), sum(ys) / len(ys)
    vertical = (max(ys) - min(ys)) > (max(xs) - min(xs))
    return cx, -cy, 90.0 if vertical else 0.0


for ref in ('U3', 'U4'):
    for suf, pads in (('A', range(1, 21)), ('B', range(21, 41))):
        x, y, rot = row_of(ref, pads)
        rows.append((ref + suf, *PICO_SOCKET, x, y, rot))
for ref in ('U1', 'U2'):
    x, y, rot = row_of(ref, range(1, 6))
    rows.append((ref + 'A', *POLOLU_SOCKET, x, y, rot))

os.makedirs(os.path.join(HERE, '..', 'out', 'jlc'), exist_ok=True)
with open(os.path.join(HERE, '..', 'out', 'jlc', 'sockets.csv'), 'w', newline='', encoding='utf-8') as f:
    w = csv.writer(f)
    w.writerow(['Designator', 'Comment', 'LCSC', 'X', 'Y', 'Rotation'])
    for r in rows:
        w.writerow([r[0], r[1], r[2], f'{r[3]:.3f}', f'{r[4]:.3f}', f'{r[5]:.1f}'])
for r in rows:
    print(r[0], r[2], f'({r[3]:.2f}, {r[4]:.2f}) rot {r[5]}')
