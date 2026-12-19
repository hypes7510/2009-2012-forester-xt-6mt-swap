"""Write JLCPCB assembly files from KiCad's exports.

out/jlc/gateway_carrier_BOM_JLC.csv  : Comment, Designator, Footprint, LCSC Part #  (DNP parts left out)
out/jlc/gateway_carrier_CPL_JLC.csv  : Designator, Mid X, Mid Y, Layer, Rotation   (all placed parts, mm)
LCSC numbers come from gen/lcsc_map.csv (value,footprint -> Cxxxx) once it exists; blank otherwise.
Run:  python -I jlc_files.py   (after kicad-cli has written out/gateway_carrier_bom.csv and a full pos file)
"""
import csv, os

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, '..', 'out')
JLC = os.path.join(OUT, 'jlc')
os.makedirs(JLC, exist_ok=True)

lcsc = {}
mp = os.path.join(HERE, 'lcsc_map.csv')
if os.path.exists(mp):
    for r in csv.DictReader(open(mp, encoding='utf-8-sig')):   # -sig: tolerate a BOM from Windows tools
        lcsc[(r['value'], r['footprint'])] = r['lcsc']


def expand(refs):
    out = []
    for part in refs.split(','):
        part = part.strip()
        if '-' in part:
            a, b = part.split('-')
            pre = a.rstrip('0123456789')
            for n in range(int(a[len(pre):]), int(b[len(pre):]) + 1):
                out.append(f'{pre}{n}')
        elif part:
            out.append(part)
    return out


rows = list(csv.DictReader(open(os.path.join(OUT, 'gateway_carrier_bom.csv'), encoding='utf-8')))
dnp = set()
with open(os.path.join(JLC, 'gateway_carrier_BOM_JLC.csv'), 'w', newline='', encoding='utf-8') as f:
    w = csv.writer(f)
    w.writerow(['Comment', 'Designator', 'Footprint', 'LCSC Part #'])
    for r in rows:
        refs = expand(r['Reference'])
        if r.get('DNP') or all(x.startswith(('TP', 'NT')) for x in refs):   # test points: bare pads, nothing to place
            dnp.update(refs)
            continue
        fp = r['Footprint'].split(':', 1)[-1]
        w.writerow([r['Value'], ','.join(refs), fp, lcsc.get((r['Value'], fp), '')])

pos = list(csv.DictReader(open(os.path.join(OUT, 'gateway_carrier_pos_all.csv'), encoding='utf-8')))
with open(os.path.join(JLC, 'gateway_carrier_CPL_JLC.csv'), 'w', newline='', encoding='utf-8') as f:
    w = csv.writer(f)
    w.writerow(['Designator', 'Mid X', 'Mid Y', 'Layer', 'Rotation'])
    n = 0
    for r in pos:
        if r['Ref'] in dnp or r['Ref'].startswith(('H', 'TP', 'NT')):
            continue
        w.writerow([r['Ref'], f"{float(r['PosX']):.3f}mm", f"{float(r['PosY']):.3f}mm",
                    'Top' if r['Side'] == 'top' else 'Bottom', f"{float(r['Rot']):.1f}"])
        n += 1
print(f'BOM lines: {sum(1 for r in rows if not r.get("DNP"))}, CPL placements: {n}, DNP left out: {sorted(dnp)}')

# v2f-P final review (Codex): SMD-only files for JLC assembly; the through-hole parts are hand-soldered by the owner.
THT = ('J', 'K', 'SW', 'F', 'H', 'TP', 'NT')
def _tht(ref):
    return ref.startswith(THT) or ref in ('U1', 'U2', 'U3', 'U4')
bom = list(csv.reader(open(os.path.join(JLC, 'gateway_carrier_BOM_JLC.csv'), encoding='utf-8')))
with open(os.path.join(JLC, 'gateway_carrier_BOM_JLC_SMD.csv'), 'w', newline='', encoding='utf-8') as f:
    w = csv.writer(f); w.writerow(bom[0]); k = 0
    for r in bom[1:]:
        refs = [x for x in r[1].split(',') if not _tht(x)]
        if refs:
            w.writerow([r[0], ','.join(refs), r[2], r[3]]); k += len(refs)
cpl = list(csv.reader(open(os.path.join(JLC, 'gateway_carrier_CPL_JLC.csv'), encoding='utf-8')))
with open(os.path.join(JLC, 'gateway_carrier_CPL_SMD.csv'), 'w', newline='', encoding='utf-8') as f:
    w = csv.writer(f); w.writerow(cpl[0]); m = 0
    for r in cpl[1:]:
        if not _tht(r[0]):
            w.writerow(r); m += 1
print(f'SMD-only: BOM {k} parts, CPL {m} placements')

# Full assembly (owner, 2026-12-17: "full assemble"): JLC Standard PCBA solders the SMD AND the through-hole parts.
# The Pico/Pololu modules are replaced by the sockets from jlc_sockets.py (U3A/U3B, U4A/U4B, U1A, U2A).
sk = os.path.join(JLC, 'sockets.csv')
if os.path.exists(sk):
    socks = list(csv.DictReader(open(sk, encoding='utf-8')))
    MODULES = ('U1', 'U2', 'U3', 'U4')
    with open(os.path.join(JLC, 'gateway_carrier_BOM_JLC_FULL.csv'), 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f); w.writerow(bom[0]); k = 0; missing = []
        for r in bom[1:]:
            refs = [x for x in r[1].split(',') if x not in MODULES]
            if refs:
                w.writerow([r[0], ','.join(refs), r[2], r[3]]); k += len(refs)
                if not r[3]:
                    missing.append(','.join(refs))
        groups = {}
        for s in socks:
            groups.setdefault((s['Comment'], s['LCSC']), []).append(s['Designator'])
        for (c, l), refs in groups.items():
            w.writerow([c, ','.join(refs), 'socket', l]); k += len(refs)
    with open(os.path.join(JLC, 'gateway_carrier_CPL_JLC_FULL.csv'), 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f); w.writerow(cpl[0]); m = 0
        for r in cpl[1:]:
            if r[0] not in MODULES:
                w.writerow(r); m += 1
        for s in socks:
            w.writerow([s['Designator'], f"{float(s['X']):.3f}mm", f"{float(s['Y']):.3f}mm", 'Top', s['Rotation']]); m += 1
    print(f'FULL assembly: BOM {k} parts, CPL {m} placements; lines without LCSC: {missing}')
