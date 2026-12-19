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
orig=pins(root.parent/'Gateway-Original-Snapshot/out/gateway_carrier.net')
new=pins(root/'reports/gateway_carrier.net')
assert len(orig)==487, 'Unexpected pin count for the frozen V1 netlist'
with (root/'reports/probes.csv').open() as f:
    expected={(r['Ref'],'1'):'/'+r['Net'] for r in csv.DictReader(f)}
assert len(expected)==12 and not (set(orig)&set(expected))
combined=orig|expected
diff=[(k,combined.get(k),new.get(k)) for k in set(combined)|set(new) if combined.get(k)!=new.get(k)]
assert not diff,diff
report=f'PASS. All {len(orig)} baseline pins preserved. Only 12 added probe connections.\n'
for (ref,_),net in sorted(expected.items()):
    report+=f'{ref}  {net}  '+', '.join(f'{r}.{p}' for (r,p),n in sorted(orig.items()) if n==net)+'\n'
(root/'reports/net-comparison.txt').write_text(report,encoding='utf8')
print(report.splitlines()[0])
