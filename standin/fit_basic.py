"""Fits from the dataset: rpm/mph per gear, turbine scale, lock-up vs slip, b3 and b6 tables."""
import sys, csv, collections, statistics as st

path = sys.argv[1]
ratio = collections.defaultdict(list)       # (gear, lockbits) -> rpm/mph
turb_pn = []                                # (rpm, b4) in P/N
turb_gear = collections.defaultdict(list)   # gear -> b4*8 / mph
lock_slip = collections.defaultdict(collections.Counter)
b3_tab = collections.defaultdict(collections.Counter)
n = 0
for r in csv.DictReader(open(path, newline='')):
    if '-listen' in r['file'] or not r['rpm'] or not r['mph']:
        continue
    n += 1
    if n % 3:
        continue
    t420 = bytes.fromhex(r['t420'])
    rpm = int(r['rpm']); mph = float(r['mph'])
    g = t420[1]
    lock = t420[2] & 7
    if g in (0x88, 0x00) and rpm > 500 and t420[4] < 250:
        turb_pn.append((rpm, t420[4]))
    hi, lo = g >> 4, g & 15
    if hi == lo and 1 <= hi <= 4 and mph > 12 and rpm > 600:
        ratio[(hi, lock)].append(rpm / mph)
        if t420[4] < 250:
            turb_gear[hi].append(t420[4] * 8.0 / mph)
        # slip vs lock bits, using the locked ratio found below (second pass would be cleaner)
    if hi == lo and 1 <= hi <= 4:
        spd = 'stop' if mph < 1 else ('slow' if mph < 20 else ('mid' if mph < 45 else 'fast'))
        tq = r['tq_b'] and int(r['tq_b'])
        tqb = 'tq0' if not tq or tq < 100 else ('tqlo' if tq < 800 else ('tqmid' if tq < 1800 else 'tqhi'))
        b3_tab[(hi, spd, tqb, r['brake'])][t420[3]] += 1

print('rows used', n // 3)
print('\nrpm per mph by (gear, lock bits):')
for k in sorted(ratio):
    v = ratio[k]
    if len(v) > 50:
        print(f'  gear {k[0]} lock {k[1]}: n={len(v):6d} median {st.median(v):6.1f}  p10 {sorted(v)[len(v)//10]:6.1f}  p90 {sorted(v)[len(v)*9//10]:6.1f}')
print('\nturbine b4 in P/N: rpm per count')
v = [rpm / b for rpm, b in turb_pn if b > 0]
print(f'  n={len(v)} median {st.median(v):.3f}  p10 {sorted(v)[len(v)//10]:.3f} p90 {sorted(v)[len(v)*9//10]:.3f}')
print('\nturbine (b4*8)/mph by gear:')
for k in sorted(turb_gear):
    v = turb_gear[k]
    print(f'  gear {k}: n={len(v)} median {st.median(v):.1f}')
print('\nb3 by (gear, speed, torque, brake): most common values')
for k in sorted(b3_tab):
    c = b3_tab[k]
    tot = sum(c.values())
    if tot > 200:
        print(f'  {k}: n={tot:6d}  ' + ' '.join(f'{v:02X}:{100*cnt/tot:.0f}%' for v, cnt in c.most_common(5)))
