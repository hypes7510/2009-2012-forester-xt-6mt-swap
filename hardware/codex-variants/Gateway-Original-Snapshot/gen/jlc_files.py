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
        if r.get('DNP'):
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
        if r['Ref'] in dnp or r['Ref'].startswith('H'):
            continue
        w.writerow([r['Ref'], f"{float(r['PosX']):.3f}mm", f"{float(r['PosY']):.3f}mm",
                    'Top' if r['Side'] == 'top' else 'Bottom', f"{float(r['Rot']):.1f}"])
        n += 1
print(f'BOM lines: {sum(1 for r in rows if not r.get("DNP"))}, CPL placements: {n}, DNP left out: {sorted(dnp)}')
