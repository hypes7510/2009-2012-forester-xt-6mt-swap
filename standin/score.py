"""Score the stand-in model against the real TCM, byte by byte, on every capture.

Reads data/dataset.csv (from extract_dataset.py). For every real 0x420 frame the model is fed
the car's latest ECM/VDC frames and the wired inputs (lever, sport, manual - taken from the
real TCM's own report, as the switches would give them), then its frames are compared with
the real ones. Counters are compared for correct stepping, not absolute value.

Usage: python -I score.py data/dataset.csv [report.txt] [--file substring]
"""
import sys, csv, collections, importlib

sys.path.insert(0, __file__.rsplit('\\', 1)[0] if '\\' in __file__ else '.')
import model as M

LEV = {0x07: 'P', 0x06: 'R', 0x05: 'N', 0x04: 'D', 0x08: 'M'}
NAMES = {
    (0x420, 0): 'torque-down level', (0x420, 1): 'gear', (0x420, 2): 'flags/lock-up', (0x420, 3): 'b3 (transfer?)',
    (0x420, 4): 'turbine', (0x420, 5): 'const 40', (0x420, 6): 'b6 (road load?)', (0x420, 7): 'const 80',
    (0x421, 0): 'torque limit', (0x421, 1): 'torque-down amount', (0x421, 2): 'const FF', (0x421, 3): 'counter',
    (0x421, 4): 'const 00', (0x421, 5): 'shift mode', (0x421, 6): 'const 00', (0x421, 7): 'const 00',
    (0x422, 0): 'lamps', (0x422, 1): 'manual display', (0x422, 2): 'lever', (0x422, 3): 'const FF',
    (0x422, 4): 'counter', (0x422, 5): 'ATF temp', (0x422, 6): 'const 00', (0x422, 7): 'const 7D',
}
COUNTERS = {(0x421, 3), (0x422, 4)}
# numeric bytes: also count 'close' (within this many counts); b6 is signed
NUMERIC = {(0x420, 3): 2, (0x420, 4): 2, (0x420, 6): 3, (0x422, 5): 2}


def sx(v, key):
    return v - 256 if key == (0x420, 6) and v > 127 else v


def situation(rpm, mph):
    if rpm is None or rpm < 300:
        return 'engine-off'
    if mph is None or mph < 1:
        return 'idle'
    return 'moving'


def main():
    path = sys.argv[1]
    report = sys.argv[2] if len(sys.argv) > 2 and not sys.argv[2].startswith('--') else None
    only = sys.argv[sys.argv.index('--file') + 1] if '--file' in sys.argv else None
    global EST
    EST = '--estimate-gear' in sys.argv

    ok = collections.Counter()
    tot = collections.Counter()
    sit_ok = collections.Counter()
    sit_tot = collections.Counter()
    miss = collections.defaultdict(collections.Counter)
    abserr = collections.defaultdict(float)
    near = collections.Counter()
    per_file = collections.defaultdict(lambda: [0, 0])
    examples = collections.defaultdict(list)

    rows = csv.DictReader(open(path, newline=''))
    cur_file = None
    m = None
    prev_t = None
    pending = None      # model's 421/422 from the previous group
    prev_ctr = {}

    def new_model(r, keyon):
        mm = M.StandIn()
        if not keyon:
            mm.n = 1000
            mm.flag123 = None
        return mm

    for r in rows:
        if only and only not in r['file']:
            continue
        if '-listen' in r['file']:
            continue          # listen-only gateway runs: TCM unACKed retries, car without TCM
        t = float(r['t'])
        t420 = bytes.fromhex(r['t420'])
        t421 = bytes.fromhex(r['t421']) if r['t421'] else None
        t422 = bytes.fromhex(r['t422']) if r['t422'] else None
        newseg = r['file'] != cur_file or prev_t is None or t - prev_t > 0.5
        if newseg:
            cur_file = r['file']
            keyon = bool(t421) and t421[3] in (1, 2, 3)
            m = new_model(r, keyon)
            pending = None
            prev_ctr = {}
            atf_seeded = False
        prev_t = t
        # car inputs
        for col, cid in (('m410', 0x410), ('m411', 0x411), ('m412', 0x412), ('v512', 0x512), ('s600', 0x600)):
            if r[col]:
                m.on_car(cid, bytes.fromhex(r[col]))
        if newseg and m.n == 1000 and m.rpm >= 300:
            m.t_running = t - 60
        # wired inputs from the real TCM's report
        lever = LEV.get(t422[2], 'P') if t422 else 'P'
        mode = t421[5] & 0xF0 if t421 else 0xB0
        manual = mode == 0x40
        sport = mode in (0x10, 0xD0)
        if lever == 'M' and not manual:
            lever = 'D'            # 08 flashing between detents
        gear_in = None
        if lever in ('D', 'M') and not EST and 1 <= (t420[1] & 15) <= 4:
            gear_in = t420[1] & 15        # gear engaged (the 6MT gives this exactly)
        m.set_wired(lever, sport=sport, manual=manual, gear=gear_in)
        if not atf_seeded and t422:
            m.atf_c = t422[5] - 50          # ATF start = the real reading (no sensor after the swap)
            atf_seeded = True

        rpm = int(r['rpm']) if r['rpm'] else None
        mph = float(r['mph']) if r['mph'] else None
        sit = situation(rpm, mph)

        # compare the previous group's 421/422 with what just arrived (same group as last 420)
        if pending is not None and t421 and t422:
            for cid, mf, tf in ((0x421, pending[0], t421), (0x422, pending[1], t422)):
                for i in range(8):
                    key = (cid, i)
                    if key in COUNTERS:
                        mask = 0xC0 if cid == 0x422 else 0xFF
                        pc = prev_ctr.get(cid)
                        if pc is not None:
                            step = ((tf[i] & mask) - (pc & mask)) & 0xFF
                            good = step == (1 if cid == 0x421 else 0x40) or (cid == 0x422 and (pc & mask, tf[i] & mask) == (0x80, 0x00))
                        else:
                            good = True
                        prev_ctr[cid] = tf[i]
                    else:
                        good = mf[i] == tf[i]
                        if key in NUMERIC:
                            abserr[key] += abs(sx(mf[i], key) - sx(tf[i], key))
                            near[key] += abs(sx(mf[i], key) - sx(tf[i], key)) <= NUMERIC[key]
                    tot[key] += 1; sit_tot[(key, sit)] += 1
                    if good:
                        ok[key] += 1; sit_ok[(key, sit)] += 1
                    else:
                        miss[key][(tf[i], mf[i])] += 1
                        if len(examples[key]) < 6:
                            examples[key].append(f"{r['file']} +{float(r['ton']):.1f}s {sit} rpm={rpm} mph={mph}")
        f420, f421, f422 = m.frames(t)
        for i in range(8):
            key = (0x420, i)
            good = f420[i] == t420[i]
            if key in NUMERIC:
                abserr[key] += abs(sx(f420[i], key) - sx(t420[i], key))
                near[key] += abs(sx(f420[i], key) - sx(t420[i], key)) <= NUMERIC[key]
            tot[key] += 1; sit_tot[(key, sit)] += 1
            if good:
                ok[key] += 1; sit_ok[(key, sit)] += 1
            else:
                miss[key][(t420[i], f420[i])] += 1
                if len(examples[key]) < 6:
                    examples[key].append(f"{r['file']} +{float(r['ton']):.1f}s {sit} rpm={rpm} mph={mph}")
        pf = per_file[r['file']]
        pf[0] += sum(f420[i] == t420[i] for i in range(8)); pf[1] += 8
        pending = (f421, f422)

    out = []
    out.append('STAND-IN vs REAL TCM - byte match (exact) per byte, all captures')
    out.append(f"{'byte':12} {'name':22} {'ALL':>7} {'eng-off':>8} {'idle':>7} {'moving':>7}   top mismatches real->model (count)")
    for cid in (0x420, 0x421, 0x422):
        for i in range(8):
            key = (cid, i)
            if not tot[key]:
                continue
            pct = lambda s: (f"{100.0 * sit_ok[(key, s)] / sit_tot[(key, s)]:6.1f}%" if sit_tot[(key, s)] else '     - ')
            top = ', '.join(f"{a:02X}->{b:02X}({c})" for (a, b), c in miss[key].most_common(5))
            extra = f"  within+-{NUMERIC[key]}: {100.0 * near[key] / tot[key]:.1f}%  mean|err|={abserr[key] / tot[key]:.2f}" if key in NUMERIC else ''
            out.append(f"0x{cid:03X} b{i}      {NAMES[key]:22} {100.0 * ok[key] / tot[key]:6.2f}% {pct('engine-off'):>8} {pct('idle'):>7} {pct('moving'):>7}   {top}{extra}")
    out.append('')
    out.append('frames compared: ' + str(tot[(0x420, 0)]))
    out.append('')
    out.append('0x420 bytes matching per file:')
    for f, (a, b) in sorted(per_file.items()):
        out.append(f"  {100.0 * a / b:6.2f}%  {b // 8:8d} frames  {f}")
    out.append('')
    out.append('first mismatches per byte:')
    for key in sorted(examples):
        out.append(f"  0x{key[0]:03X} b{key[1]} {NAMES[key]}:")
        for e in examples[key]:
            out.append('      ' + e)
    text = '\n'.join(out)
    print(text)
    if report:
        open(report, 'w').write(text + '\n')


main()
