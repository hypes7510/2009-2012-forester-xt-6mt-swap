"""One pass over every capture that has the real TCM on it.
Writes dataset.csv: one row per real 0x420 frame (100/s) with the car-side inputs
(latest ECM/VDC values at that moment) and the real TCM's three frames.
Listen-only file reading; nothing is sent anywhere.

Usage: python -I extract_dataset.py out.csv log1 [log2 ...]
"""
import sys, csv, os, collections

def iter_frames(path):
    with open(path, errors='replace') as f:
        for line in f:
            p = line.split()
            if len(p) < 3 or '#' not in p[2] or not p[0].startswith('('):
                continue
            cid, data = p[2].split('#', 1)
            if 'R' in data[:1]:
                continue
            try:
                yield float(p[0][1:-1]), p[1], int(cid, 16), bytes.fromhex(data[:16])
            except ValueError:
                continue

def pick_interfaces(path):
    """TCM truth = interface with most 0x420; car = interface with most 0x410."""
    c420, c410 = collections.Counter(), collections.Counter()
    for n, (t, ifc, cid, d) in enumerate(iter_frames(path)):
        if cid == 0x420: c420[ifc] += 1
        elif cid == 0x410: c410[ifc] += 1
        if n > 400000:
            break
    if not c420 or not c410:
        return None, None
    return c420.most_common(1)[0][0], c410.most_common(1)[0][0]

COLS = ['file', 't', 'ton', 'rpm', 'mph', 'brake', 'pedal', 'tq_a', 'tq_b', 'f123', 'cruise',
        'cool', 'm410', 'm411', 'm412', 'v512', 's600',
        't420', 't421', 't422']

def main():
    out = sys.argv[1]
    w = csv.writer(open(out, 'w', newline=''))
    w.writerow(COLS)
    for path in sys.argv[2:]:
        tcm_if, car_if = pick_interfaces(path)
        if tcm_if is None:
            print('skip (no TCM or no ECM):', path); continue
        name = os.path.basename(path)
        last = {}
        t_first = None
        rows = 0
        cur421 = cur422 = None
        for t, ifc, cid, d in iter_frames(path):
            if t_first is None:
                t_first = t
            if ifc == tcm_if and cid in (0x420, 0x421, 0x422):
                if cid == 0x421: cur421 = d
                elif cid == 0x422: cur422 = d
                else:
                    m410, m411, m412 = last.get(0x410), last.get(0x411), last.get(0x412)
                    v512, s600 = last.get(0x512), last.get(0x600)
                    rpm = int.from_bytes(m410[5:7], 'little') if m410 and len(m410) >= 7 else ''
                    mph = round(int.from_bytes(v512[2:4], 'little') * 0.035, 2) if v512 and len(v512) >= 4 else ''
                    brk = (v512[4] >> 4) & 1 if v512 and len(v512) > 4 else ''
                    ped = m412[0] if m412 else ''
                    tqa = int.from_bytes(m412[1:3], 'little') if m412 and len(m412) >= 5 else ''
                    tqb = int.from_bytes(m412[3:5], 'little') if m412 and len(m412) >= 5 else ''
                    f123 = (m410[7] >> 5) & 1 if m410 and len(m410) >= 8 else ''
                    cru = m411[6] if m411 and len(m411) >= 7 else ''
                    cool = s600[3] if s600 and len(s600) > 3 else ''
                    hx = lambda b: b.hex() if b else ''
                    w.writerow([name, f'{t:.4f}', f'{t - t_first:.3f}', rpm, mph, brk, ped, tqa, tqb, f123, cru,
                                cool, hx(m410), hx(m411), hx(m412), hx(v512), hx(s600),
                                d.hex(), hx(cur421), hx(cur422)])
                    rows += 1
            elif ifc == car_if:
                last[cid] = d
        print(f'{rows:8d} rows  tcm={tcm_if} car={car_if}  {name}')

main()
