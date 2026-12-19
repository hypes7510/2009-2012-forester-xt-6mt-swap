"""b3 vs torque/speed/gear; sport-mode bit 3 and D0 rule; lock-up 'engaging' (2) conditions."""
import sys, csv, collections, statistics as st

path = sys.argv[1]
b3 = collections.defaultdict(list)          # (gear, tq bucket, speed bucket) -> b3 values
sport_bit3 = collections.Counter()
d0_ped = collections.defaultdict(list)
eng = collections.defaultdict(collections.Counter)
prev_b3_change = collections.Counter()
n = 0
for r in csv.DictReader(open(path, newline='')):
    if '-listen' in r['file'] or not r['rpm'] or not r['mph'] or not r['t421']:
        continue
    n += 1
    if n % 2:
        continue
    t420 = bytes.fromhex(r['t420']); t421 = bytes.fromhex(r['t421'])
    rpm = int(r['rpm']); mph = float(r['mph'])
    tq = int(r['tq_b']) if r['tq_b'] else 0
    ped = int(r['pedal']) if r['pedal'] else 0
    g = t420[1]; hi, lo = g >> 4, g & 15
    mode = t421[5] & 0xF0
    if hi == lo and 1 <= lo <= 4 and mph > 2:
        b3[(lo, min(tq // 400, 8), min(int(mph // 15), 5), r['brake'])].append(t420[3])
    if mode in (0x10, 0xD0):
        sport_bit3[(mode, bool(t420[2] & 8), rpm > 300, mph > 1)] += 1
        d0_ped[mode].append(ped)
    if hi == lo and 2 <= lo <= 4 and mph > 10:
        eng[(lo, int(mph // 10) * 10, 'p<8' if ped < 8 else ('p<38' if ped < 38 else 'p38+'))][t420[2] & 7] += 1

print('b3 mean by (gear, torque/400, speed/15mph, brake)  [value-0x32]:')
for k in sorted(b3):
    v = b3[k]
    if len(v) > 300:
        print(f'  g{k[0]} tq{k[1]*400:>4}+ {k[2]*15:>2}mph+ brk{k[3]}: n={len(v):6d} mean {st.mean(v) - 0x32:5.2f}  median {st.median(v) - 0x32:4.0f}  share40 {100 * sum(1 for x in v if x == 0x40) / len(v):4.0f}%')
print('\nsport/D0: (mode, bit3, running, moving) counts')
for k, c in sorted(sport_bit3.items()):
    print(f'  {k}: {c}')
for m_, v in d0_ped.items():
    v = sorted(v)
    print(f'  mode {m_:#04x} pedal p10 {v[len(v)//10]} p50 {v[len(v)//2]} p90 {v[len(v)*9//10]} min {v[0]} max {v[-1]} n={len(v)}')
print('\nlock bits 1/2/4 by (gear, speed, pedal) where 2 appears:')
for k in sorted(eng):
    c = eng[k]; tot = sum(c.values())
    if tot > 200 and c[2] / tot > 0.05:
        print(f'  {k}: n={tot} ' + ' '.join(f'{b}:{100*x/tot:.0f}%' for b, x in sorted(c.items())))
