"""Quick probe: print candidate car-side signals next to the TCM's own frames, once per second.
Usage: python -I probe_signals.py <candump.log> [start_s] [seconds]"""
import sys

path = sys.argv[1]
t_from = float(sys.argv[2]) if len(sys.argv) > 2 else 0
dur = float(sys.argv[3]) if len(sys.argv) > 3 else 120
last = {}
t0 = None
next_print = None
with open(path, errors='replace') as f:
    for line in f:
        p = line.split()
        if len(p) < 3 or '#' not in p[2]:
            continue
        t = float(p[0].strip('()'))
        cid, data = p[2].split('#', 1)
        try:
            last[cid.upper()] = bytes.fromhex(data[:16])
        except ValueError:
            continue
        if t0 is None:
            t0 = t
            next_print = t0 + t_from
        if t >= next_print:
            if t - t0 > t_from + dur:
                break
            next_print += 1.0
            g = lambda c: last.get(c)
            m410, m411, m412, v512, s600, a = g('410'), g('411'), g('412'), g('512'), g('600'), g('420')
            b = g('421'); c = g('422')
            rpm = int.from_bytes(m410[5:7], 'little') if m410 and len(m410) >= 7 else -1
            spd = int.from_bytes(v512[2:4], 'little') * 0.035 if v512 and len(v512) >= 4 else -1
            brk = (v512[4] >> 4) & 1 if v512 and len(v512) > 4 else -1
            tq1 = int.from_bytes(m412[1:3], 'little') if m412 and len(m412) >= 5 else -1
            tq3 = int.from_bytes(m412[3:5], 'little') if m412 and len(m412) >= 5 else -1
            ped = m412[0] * 0.39 if m412 else -1
            flag = (m410[7] >> 5) & 1 if m410 and len(m410) >= 8 else -1
            cool = s600[3] if s600 and len(s600) > 3 else -1
            print(f"{t - t0:7.1f} rpm={rpm:5d} mph={spd:5.1f} brk={brk} ped={ped:5.1f} tq={tq1:5d}/{tq3:5d} "
                  f"f123={flag} cool={cool:3d} | 420={a.hex() if a else '-'} 421={b.hex() if b else '-'} 422={c.hex() if c else '-'}")
