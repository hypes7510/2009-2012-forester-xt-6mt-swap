"""Event fits: shift-mode 00 stretches, gear-change display timing, manual display vs speed."""
import sys, csv, collections, statistics as st

path = sys.argv[1]
runs = []                # (file, start ton, dur, context)
cur = None
trans = collections.defaultdict(list)   # (from,to) -> duration of mixed halves
tr_cur = None
disp_mph = collections.defaultdict(list)
prev_mode = None
prev = None
for r in csv.DictReader(open(path, newline='')):
    if '-listen' in r['file'] or not r['t421']:
        continue
    t = float(r['t']); ton = float(r['ton'])
    t420 = bytes.fromhex(r['t420']); t421 = bytes.fromhex(r['t421']); t422 = bytes.fromhex(r['t422']) if r['t422'] else b''
    mode = t421[5]
    mph = float(r['mph']) if r['mph'] else 0
    ped = int(r['pedal']) if r['pedal'] else 0
    if prev is None or prev[0] != r['file'] or t - prev[1] > 0.5:
        cur = None; tr_cur = None; prev_mode = None
    # shift mode 00 runs
    if mode == 0x00 and cur is None:
        cur = [r['file'], ton, t, prev_mode, f"mph={mph:.0f} ped={ped} brk={r['brake']} b2={t420[2]:02X} g={t420[1]:02X} cru={r['cruise']}"]
    elif mode != 0x00 and cur is not None:
        runs.append((cur[0], cur[1], t - cur[2], cur[3], mode, cur[4]))
        cur = None
    # gear transitions
    g = t420[1]; hi, lo = g >> 4, g & 15
    if 1 <= hi <= 4 and 1 <= lo <= 4:
        if hi != lo and tr_cur is None:
            tr_cur = (lo, hi, t)
        elif hi == lo and tr_cur is not None:
            trans[(tr_cur[0], tr_cur[1])].append(t - tr_cur[2]); tr_cur = None
    if t422 and t422[1] & 7:
        disp_mph[(t422[1] & 7, bool(t422[1] & 8), bool(t422[1] & 0x10))].append(mph)
    prev_mode = mode
    prev = (r['file'], t)

print('SHIFT MODE 00 stretches (file, start, duration, mode before -> after, context at start):')
for f, s, d, b, a, c in runs:
    print(f'  {f[:40]:40} +{s:7.1f}s  {d:6.2f}s  {b if b is None else hex(b)} -> {a:#04x}  {c}')
print('\nGEAR CHANGE display (mixed halves) duration, seconds:')
for k in sorted(trans):
    v = trans[k]
    print(f'  {k[0]}->{k[1]}: n={len(v):4d} median {st.median(v):.3f}  p10 {sorted(v)[len(v)//10]:.3f}  p90 {sorted(v)[len(v)*9//10]:.3f}')
print('\nMANUAL DISPLAY: mph range per (gear, up-allowed, down-allowed):')
for k in sorted(disp_mph):
    v = sorted(disp_mph[k])
    print(f'  gear {k[0]} up={k[1]!s:5} down={k[2]!s:5}: n={len(v):6d}  mph p1 {v[len(v)//100]:5.1f}  p50 {v[len(v)//2]:5.1f}  p99 {v[len(v)*99//100]:5.1f}  min {v[0]:5.1f} max {v[-1]:5.1f}')
