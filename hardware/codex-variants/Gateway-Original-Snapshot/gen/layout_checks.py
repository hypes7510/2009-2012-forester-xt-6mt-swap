"""Physical-layout checks on the board itself (the netlist checks can't see placement).
Run with KiCad's Python:  ...\\KiCad\\10.0\\bin\\python.exe layout_checks.py
Distances are pad centre to pad centre in mm. Limits come from review 2026-12-12.
"""
import math, os, sys
import pcbnew

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import design
from build_pcb import can_roles, ESD_AT, PCB

LIMITS = {
    'crystal -> OSC pin': 7.0,
    'load cap -> crystal pad': 5.0,
    '100nF -> VIO/VDD/VCC pin': 5.0,
    '10uF -> VCC pin': 9.0,
    'ESD -> connector pad': 9.0,
    'regulator input cap -> VIN pad': 15.0,
    'TVS -> regulator VIN pad': 20.0,
    'relay flyback diode -> coil pad': 8.0,
    'controller TX/RX -> transceiver': 8.0,
    # all copper on the net: chip -> crystal (hand-routed, ~8 mm for OSC1) plus the branch to its load cap
    'oscillator track length (routed)': 14.0,
    'oscillator vias': 0,
}

b = pcbnew.LoadBoard(PCB)
F = {fp.GetReference(): fp for fp in b.GetFootprints()}


def pad(ref, num):
    p = next(p for p in F[ref].Pads() if p.GetNumber() == num)
    return pcbnew.ToMM(p.GetPosition().x), pcbnew.ToMM(p.GetPosition().y)


def dist(a, c):
    return math.hypot(a[0] - c[0], a[1] - c[1])


rows, fails = [], []


def check(kind, what, d):
    ok = d <= LIMITS[kind]
    rows.append(f'{"OK  " if ok else "FAIL"} {kind:32s} {what:34s} {d:5.1f} mm (limit {LIMITS[kind]})')
    if not ok:
        fails.append(what)


for ch in 'ABCD':
    r = can_roles(design, ch)
    u, tj, y = r['U'], r['T'], r['Y']   # MCP2518FD (SOIC-14), TJA1051T/3 (SO8), crystal
    check('crystal -> OSC pin', f'{y}.1 -> {u}.6 (OSC1)', dist(pad(y, '1'), pad(u, '6')))
    check('crystal -> OSC pin', f'{y}.3 -> {u}.5 (OSC2)', dist(pad(y, '3'), pad(u, '5')))
    for ref, net in r['load']:
        yp = '1' if net.startswith('OSC1') else '3'
        check('load cap -> crystal pad', f'{ref} -> {y}.{yp}', dist(pad(ref, '1'), pad(y, yp)))
    check('100nF -> VIO/VDD/VCC pin', f'{r["dec3"][0]} -> {u}.14 (MCP VDD)', dist(pad(r['dec3'][0], '1'), pad(u, '14')))
    check('100nF -> VIO/VDD/VCC pin', f'{r["dec3"][1]} -> {tj}.5 (TJA VIO)', dist(pad(r['dec3'][1], '1'), pad(tj, '5')))
    check('100nF -> VIO/VDD/VCC pin', f'{r["dec5"]} -> {tj}.3 (TJA VCC)', dist(pad(r['dec5'], '1'), pad(tj, '3')))
    check('10uF -> VCC pin', f'{r["bulk"]} -> {tj}.3 (TJA VCC)', dist(pad(r['bulk'], '1'), pad(tj, '3')))
    check('controller TX/RX -> transceiver', f'{u}.1 TXCAN -> {tj}.1 TXD', dist(pad(u, '1'), pad(tj, '1')))
    check('controller TX/RX -> transceiver', f'{u}.2 RXCAN -> {tj}.4 RXD', dist(pad(u, '2'), pad(tj, '4')))
    if ch in ESD_AT:
        j, ph, pl = ESD_AT[ch]
        check('ESD -> connector pad', f'{r["E"]}.1 -> {j}.{ph}', dist(pad(r['E'], '1'), pad(j, ph)))
        check('ESD -> connector pad', f'{r["E"]}.2 -> {j}.{pl}', dist(pad(r['E'], '2'), pad(j, pl)))
# power: input caps and TVS near each Pololu VIN (pin 2); relay flyback diode at the coil
for reg, caps, tvs in (('U1', ('C1', 'C2'), 'D1'), ('U2', ('C4', 'C5'), 'D4')):
    for c in caps:
        check('regulator input cap -> VIN pad', f'{c} -> {reg}.2', dist(pad(c, '1'), pad(reg, '2')))
    check('TVS -> regulator VIN pad', f'{tvs}.1 -> {reg}.2', dist(pad(tvs, '1'), pad(reg, '2')))
check('relay flyback diode -> coil pad', 'D2.1 -> K1.1', dist(pad('D2', '1'), pad('K1', '1')))
check('relay flyback diode -> coil pad', 'D2.2 -> K1.10', dist(pad('D2', '2'), pad('K1', '10')))

# routed copper on the oscillator nets: short, and never through a via
olen, ovia = {}, {}
for t in b.Tracks():
    n = t.GetNetname()
    if '/OSC' not in n:
        continue
    if t.GetClass() == 'PCB_VIA':
        ovia[n] = ovia.get(n, 0) + 1
    else:
        olen[n] = olen.get(n, 0.0) + pcbnew.ToMM(t.GetLength())
for ch in 'ABCD':
    for o in ('OSC1', 'OSC2'):
        n = f'/{o}_{ch}'
        if n in olen:   # only once the board is routed
            check('oscillator track length (routed)', n, olen[n])
            check('oscillator vias', n, ovia.get(n, 0))

print('\n'.join(rows))
print(f'layout checks: {len(rows)} measured, {len(fails)} over the limit')
if fails:
    print('LAYOUT CHECKS FAILED'); sys.exit(1)
print('ALL LAYOUT CHECKS PASSED')
