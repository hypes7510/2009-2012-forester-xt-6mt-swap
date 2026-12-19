"""Compare exported KiCad netlists by component and pin, ignoring net numbers."""
import csv, re
from pathlib import Path
root=Path(__file__).resolve().parent
def pins(path):
    data={}
    for part in path.read_text(encoding='utf8').split('\n\t\t(net\n')[1:]:
        name=re.search(r'\(name "(.*?)"\)',part)[1]
        for ref,pin in re.findall(r'\(node\s+\(ref "(.*?)"\)\s+\(pin "(.*?)"\)',part):
            assert (ref,pin) not in data
            data[ref,pin]=name
    return data
import collections, hashlib, json
orig=pins(root/'baseline/out/gateway_carrier.net')
new=pins(root/'reports/gateway_carrier.net')
assert len(orig)==588, len(orig)
wanted='RELAY_DRV COIL_P COIL_N RUN_M ALIVE_M GND 3V3_M 3V3_B HBTX_M HBTX_B GND GND QG PUMP_A TXEN_M QR QG_B TXEN_B RSTH_M'.split()
expected={(f'TP{i:02}','1'):'/'+name for i,name in enumerate(wanted,1)}
assert not set(orig)&set(expected)
assert new==orig|expected, set(new.items())^set((orig|expected).items())
def readfile(path):return path.read_text(encoding='utf8')
def details(path):
    text=readfile(path)
    def chunks(key):
        return (p.split('\n\t)')[0] for p in text.split('\n\t('+key)[1:])
    fps={}
    for fp in chunks('footprint '):
        ref=re.search(r'"Reference" "([^"]+)',fp)[1]
        assert ref not in fps
        fps[ref]=fp
    routes=collections.Counter(p for k in ['segment\n','via\n'] for p in chunks(k))
    return fps,routes
board='gateway_carrier.kicad_pcb'
fps,routes=details(root/'baseline'/board)
after,afterroutes=details(root/board)
assert len(fps)==185 and set(after)-set(fps)=={t[0] for t in expected}
assert not [r for r in fps if fps[r]!=after.get(r)], [r for r in fps if fps[r]!=after.get(r)][:8]
assert not routes-afterroutes, len(routes-afterroutes)
extra=afterroutes-routes
tracknets=collections.Counter(re.search(r'\(net "/([^"]+)',p)[1] for p in extra if '(start ' in p)
vianets=collections.Counter(re.search(r'\(net "/([^"]+)',p)[1] for p in extra if '(drill ' in p)
assert tracknets=={'QG':1,'PUMP_A':1,'RSTH_M':2} and vianets=={'QG':1,'PUMP_A':1},(tracknets,vianets)
rows=list(csv.DictReader((root/'reports/probes.csv').open()))
assert len(rows)==19
for row in rows:
    ref=row['Ref']
    fp=after[ref]
    assert expected[ref,'1']=='/'+row['Net'] and '(net "/'+row['Net']+'")' in fp
    assert '(layer "B.Cu")' in fp and '"B.Mask"' in fp and 'Paste' not in fp
    assert '(attr exclude_from_pos_files exclude_from_bom)' in fp
    assert list(map(float,re.search(r'\(at ([^)]+)',fp)[1].split()[:2]))==[float(row['X_mm_from_left_top_view']),float(row['Y_mm_from_top'])]
def load(folder,name):return json.loads(readfile(root/folder/(name+'.json')))
def warnings(report):
    assert not report['schematic_parity'] and not report['unconnected_items']
    assert all(v['severity']=='warning' for v in report['violations'])
    return collections.Counter((v['type'],tuple(sorted(i['uuid'] for i in v['items']))) for v in report['violations'])
original=warnings(load('baseline/out','drc'))
assert warnings(load('reports','drc'))==original
assert not any(s['violations'] for s in load('reports','erc')['sheets'])
if (root/'reports/as-saved.json').is_file():
    assert warnings(load('reports','as-saved'))==original
def digest(path):return hashlib.sha256(path.read_bytes()).hexdigest().upper()
report=f'''v2f-P | Optional rear probe board | Isolated bench
Original SHA-256  {digest(root/'baseline'/board)}
Variant SHA-256   {digest(root/board)}
KiCad 10.0.8 | ERC 0, DRC 0 errors, 0 unconnected, 0 schematic parity issues.
The same {sum(original.values())} warning records as the post-label board (by type and item UUID).
{len(orig)} original pin assignments and {len(fps)} footprint blocks preserved.
All {sum(routes.values())} original segments and vias retained. New copper includes 19 test pads,
two vias (QG, PUMP_A) and four short segments (QG, PUMP_A and two on RSTH_M).
All test pads are on the rear without paste and excluded from BOM and placement.
The ground zones were refilled. No electrical or timing measurements performed.

'''
for (ref,_),net in sorted(expected.items()):
    report+=f'{ref}  {net}  '+', '.join(f'{r}.{p}' for (r,p),n in sorted(orig.items()) if n==net)+'\n'
(root/'reports/net-comparison.txt').write_text(report,encoding='utf8')
print(report.split('\n\n')[0])
