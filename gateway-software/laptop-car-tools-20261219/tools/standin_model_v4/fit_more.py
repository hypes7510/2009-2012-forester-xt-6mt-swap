"""Second set of fits: lock-up vs gear/speed/torque, b6 vs state, ATF vs coolant, manual display bits."""
import sys, csv, collections, statistics as st

path = sys.argv[1]
lock = collections.defaultdict(collections.Counter)
b6 = collections.defaultdict(collections.Counter)
disp = collections.defaultdict(collections.Counter)
atf_first = {}
atf_track = collections.defaultdict(list)
mode00 = collections.Counter()
n = 0
for r in csv.DictReader(open(path, newline='')):
    if '-listen' in r['file'] or not r['rpm'] or not r['mph']:
        continue
    n += 1
    t420 = bytes.fromhex(r['t420'])
    t421 = bytes.fromhex(r['t421']) if r['t421'] else None
    t422 = bytes.fromhex(r['t422']) if r['t422'] else None
    rpm = int(r['rpm']); mph = float(r['mph'])
    tq = int(r['tq_b']) if r['tq_b'] else 0
    ped = int(r['pedal']) if r['pedal'] else 0
    g = t420[1]; hi, lo = g >> 4, g & 15
    if t422 and r['cool']:
        f = r['file']
        cool_c = (int(r['cool']) * 1.8 - 71.5) / 1.8
        atf_c = t422[5] - 50
        if f not in atf_first:
            atf_first[f] = (atf_c, cool_c, float(r['ton']))
        if n % 500 == 0:
            atf_track[f].append((float(r['ton']), atf_c, cool_c, rpm))
    if n % 3:
        continue
    if hi == lo and 1 <= hi <= 4 and rpm > 500:
        sb = int(min(mph, 79) // 10) * 10
        pb = 'p0' if ped < 3 else ('p<15' if ped < 38 else ('p<40' if ped < 100 else 'p40+'))
        lock[(hi, sb, pb)][t420[2] & 7] += 1
    # b6
    if g in (0x88, 0x77, 0x00):
        state = 'rest-' + {0x88: 'P', 0x77: 'R', 0x00: 'N'}[g] + ('-brk' if r['brake'] == '1' else '') + ('-run' if rpm > 300 else '-off')
    elif mph < 0.5:
        state = f'stop-g{lo}' + ('-brk' if r['brake'] == '1' else '')
    else:
        state = f'move-g{lo}-' + ('acc' if ped > 10 else 'coast')
    b6[state][t420[6]] += 1
    # manual display
    if t422 and t422[1]:
        d = t422[1]
        gear = d & 7
        if gear:
            ratio = {1: 156, 2: 80.7, 3: 53.6, 4: 36.1}
            up = rpm * ratio.get(gear + 1, 1) / ratio[gear] if gear < 4 else None
            dn = rpm * ratio.get(gear - 1, 1) / ratio[gear] if gear > 1 else None
            key = ('UP' if d & 8 else 'up-no', 'DOWN' if d & 0x10 else 'down-no')
            disp[(gear, key)][(int(up // 250 * 250) if up else -1, int(dn // 500 * 500) if dn else -1, int(mph // 5 * 5))] += 1
    if t421 and t421[5] == 0x00:
        mode00[(r['file'], int(float(r['ton'])))] += 1

def sgn(v):
    return v - 256 if v > 127 else v

print('LOCK-UP bits (1 open, 2 engaging, 4 locked) by gear / speed band / pedal:')
for k in sorted(lock):
    c = lock[k]; tot = sum(c.values())
    if tot > 150:
        print(f'  g{k[0]} {k[1]:>2}-{k[1]+9:<2}mph {k[2]:5}: n={tot:6d}  ' + ' '.join(f'{v}:{100*x/tot:.0f}%' for v, x in sorted(c.items())))
print('\nB6 (signed) by state:')
for k in sorted(b6):
    c = b6[k]; tot = sum(c.values())
    if tot > 300:
        vals = []
        for v, x in c.items():
            vals += [sgn(v)] * x
        print(f'  {k:22} n={tot:6d} median {st.median(vals):5.1f}  top ' + ' '.join(f'{sgn(v)}:{100*x/tot:.0f}%' for v, x in c.most_common(4)))
print('\nATF at capture start vs coolant (C):')
for f, (a, c, t) in sorted(atf_first.items()):
    tr = atf_track[f]
    last = tr[-1] if tr else None
    print(f'  {f[:45]:45} start ATF {a:4d} cool {c:6.1f} at +{t:.0f}s   end ATF {last[1] if last else "-"} cool {last[2]:.1f} at +{last[0]:.0f}s' if last else f'  {f}')
print('\nMANUAL DISPLAY bits: (gear, flags) -> (rpm after up-shift bucket, rpm after down-shift bucket, mph)')
for k in sorted(disp):
    c = disp[k]; tot = sum(c.values())
    ups = sorted({u for (u, d, m) in c}); dns = sorted({d for (u, d, m) in c})
    print(f'  {k}: n={tot}  up-rpm buckets {ups[:3]}..{ups[-3:]}  down-rpm buckets {dns[:3]}..{dns[-3:]}')
print('\nshift mode 00 seconds (file, second):', len(mode00))
fs = collections.Counter(f for f, s in mode00)
print('  ', fs.most_common(6))
