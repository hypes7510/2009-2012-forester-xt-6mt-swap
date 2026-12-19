"""ATF warm-up time constants (grid search) and a least-squares fit of 0x420 b6 while moving."""
import sys, csv, collections, math

path = sys.argv[1]
RATIO = {1: 156.0, 2: 80.7, 3: 53.6, 4: 36.1}
seq = collections.defaultdict(list)   # file -> [(t, atf, cool, rpm, mph)] at 10 Hz
mov = []                              # (b6, wheel_tq, accel, mph, brake, gear) moving, 10 Hz
last_mph = {}
n = 0
for r in csv.DictReader(open(path, newline='')):
    if '-listen' in r['file'] or not r['rpm'] or not r['mph'] or not r['t422'] or not r['cool']:
        continue
    n += 1
    if n % 10:
        continue
    t = float(r['t'])
    t420 = bytes.fromhex(r['t420']); t422 = bytes.fromhex(r['t422'])
    rpm = int(r['rpm']); mph = float(r['mph'])
    cool = (int(r['cool']) * 1.8 - 71.5) / 1.8
    seq[r['file']].append((t, t422[5] - 50, cool, rpm, mph))
    g = t420[1] & 15
    lm = last_mph.get(r['file'])
    last_mph[r['file']] = (t, mph)
    if 1 <= g <= 4 and (t420[1] >> 4) == g and mph > 5 and lm and 0 < t - lm[0] < 0.2:
        acc = (mph - lm[1]) / (t - lm[0])
        tq = int(r['tq_b']) if r['tq_b'] else 0
        b6 = t420[6] - 256 if t420[6] > 127 else t420[6]
        mov.append((b6, tq * RATIO[g] / 100.0, acc, mph, int(r['brake'] or 0), g))

# ---- ATF grid
def sim(tau_i, tau_d, gain_rpm):
    err = 0.0; cnt = 0
    for f, s in seq.items():
        atf = s[0][1]
        for i in range(1, len(s)):
            t, real, cool, rpm, mph = s[i]
            dt = t - s[i - 1][0]
            if dt <= 0 or dt > 5:
                atf = real; continue
            if rpm > 300:
                tau = tau_d if mph > 3 else tau_i
                if cool > atf:
                    atf += (cool - atf) * min(1.0, dt / tau)
                atf += gain_rpm * rpm / 1000.0 * dt / 60.0
            err += abs(atf - real); cnt += 1
    return err / max(cnt, 1)

best = None
for ti in (600, 900, 1200, 1800, 2500):
    for td in (200, 300, 400, 550, 700):
        for gr in (0.0, 0.2, 0.5):
            e = sim(ti, td, gr)
            if best is None or e < best[0]:
                best = (e, ti, td, gr)
print(f'ATF best mean |err| {best[0]:.2f} C with tau_idle {best[1]} s, tau_drive {best[2]} s, rpm gain {best[3]} C/min per 1000 rpm')
print(f'   (old 2500/700/0: {sim(2500, 700, 0):.2f} C)')

# ---- b6 linear fit on smoothed signals: b6 ~ a + b*wheel_tq + c*acc + d*mph + e*brake
def lstsq(X, y):
    k = len(X[0])
    A = [[0.0] * k for _ in range(k)]; b = [0.0] * k
    for xi, yi in zip(X, y):
        for i in range(k):
            b[i] += xi[i] * yi
            for j in range(k):
                A[i][j] += xi[i] * xi[j]
    # gaussian elimination
    for i in range(k):
        p = max(range(i, k), key=lambda r: abs(A[r][i]))
        A[i], A[p] = A[p], A[i]; b[i], b[p] = b[p], b[i]
        for r in range(i + 1, k):
            f = A[r][i] / A[i][i]
            for c in range(i, k):
                A[r][c] -= f * A[i][c]
            b[r] -= f * b[i]
    x = [0.0] * k
    for i in reversed(range(k)):
        x[i] = (b[i] - sum(A[i][c] * x[c] for c in range(i + 1, k))) / A[i][i]
    return x

# smooth acc over ~1 s (10 samples) per run
sm = []
for i in range(len(mov)):
    lo = max(0, i - 9)
    acc = sum(m[2] for m in mov[lo:i + 1]) / (i + 1 - lo)
    tqs = sum(m[1] for m in mov[lo:i + 1]) / (i + 1 - lo)
    sm.append((mov[i][0], tqs, acc, mov[i][3], mov[i][4], mov[i][5]))
X = [[1.0, s[1], s[2], s[3], s[3] ** 2 / 100, s[4]] + [1.0 if s[5] == g else 0.0 for g in (1, 2, 3)] for s in sm]
y = [s[0] for s in sm]
coef = lstsq(X, y)
pred = [sum(c * x for c, x in zip(coef, xi)) for xi in X]
my = sum(y) / len(y); mp = sum(pred) / len(pred)
cov = sum((a - my) * (b - mp) for a, b in zip(y, pred))
r = cov / math.sqrt(sum((a - my) ** 2 for a in y) * sum((b - mp) ** 2 for b in pred))
within3 = 100 * sum(abs(a - b) <= 3 for a, b in zip(y, pred)) / len(y)
print(f'b6 moving fit: n={len(y)} r={r:.3f} within+-3 {within3:.1f}%  mean|err| {sum(abs(a-b) for a, b in zip(y, pred))/len(y):.2f}')
print('   coef [1, wheel_tq/100, acc mph/s, mph, mph^2/100, brake, g1, g2, g3] =', ' '.join(f'{c:.4f}' for c in coef))
