#!/usr/bin/env python3
"""Quick look at the newest (or a given) RomRaider CSV log.
  python3 rr_status.py                 newest ~/car/logs/romraiderlog_*.csv: latest values + alerts
  python3 rr_status.py FILE            same for FILE
  python3 rr_status.py FILE --all      scan the whole file for alerts (not just the last 60 s)
  python3 rr_status.py --since HH:MM:SS  alerts from that time on

Alerts (only for columns the log has):
  KNOCK   feedback knock < 0, fine learning knock < 0, knock correction advance drop, IAM < 1
  LEAN    A/F > 11.8 above 5 psi boost, or > 13.0 above 2 psi
  RICH    A/F < 10.5
  DIP     rpm drop > 250 in one sample at steady pedal/throttle with no shift (turbine if logged)
  TRIM    A/F correction or learning beyond +/-10 %
  HOT     coolant > 220 F, IAT > 140 F
"""
import csv, glob, os, sys

LOGS = os.path.expanduser('~/car/logs')


def newest():
    f = sorted(glob.glob(os.path.join(LOGS, 'romraiderlog_*.csv')), key=os.path.getmtime)
    return f[-1] if f else None


def col(h, *keys):
    for k in keys:
        for i, n in enumerate(h):
            if n.startswith(k):
                return i
    return None


def num(r, i):
    try:
        return float(r[i]) if i is not None and i < len(r) else None
    except ValueError:
        return None


def main():
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    whole = '--all' in sys.argv
    since = None
    if '--since' in sys.argv:
        since = sys.argv[sys.argv.index('--since') + 1]
        args = [a for a in args if a != since]
    path = args[0] if args else newest()
    if not path:
        print('no RomRaider log found'); return
    rows = list(csv.reader(open(path, newline='', errors='ignore')))
    if len(rows) < 2:
        print(path, 'has no data yet'); return
    h, data = rows[0], [r for r in rows[1:] if len(r) == len(rows[0])]
    age = os.path.getmtime(path)
    import time
    print(f'{os.path.basename(path)}: {len(data)} rows, {len(h)-1} readings, last write {int(time.time()-age)} s ago')
    C = dict(t=0, rpm=col(h, 'Engine Speed'), mph=col(h, 'Vehicle Speed'), ped=col(h, 'Accelerator Pedal'),
             thr=col(h, 'Throttle Opening'), afr=col(h, 'A/F Sensor #1'), map=col(h, 'Manifold Absolute'),
             mrp=col(h, 'Manifold Relative Pressure (Corrected)', 'Manifold Relative'),
             fbk=col(h, 'Feedback Knock'), flk=col(h, 'Fine Learning Knock'), kca=col(h, 'Knock Correction Advance'),
             iam=col(h, 'IAM'), afc=col(h, 'A/F Correction #1'), afl=col(h, 'A/F Learning #1'),
             ect=col(h, 'Coolant Temp'), iat=col(h, 'Intake Air Temp'), tur=col(h, 'Turbine'),
             tim=col(h, 'Ignition Total Timing'), load=col(h, 'Engine Load'))
    last = data[-1]
    keep = ['rpm', 'mph', 'ped', 'thr', 'load', 'map', 'mrp', 'afr', 'tim', 'fbk', 'flk', 'kca', 'iam', 'afc', 'afl', 'ect', 'iat']
    print('latest', last[0] + ': ' + '  '.join(f'{k}={last[C[k]]}' for k in keep if C[k] is not None))
    if since:
        scan = [r for r in data if r[0] >= since]
    elif whole:
        scan = data
    else:
        scan = data[-200:]
    alerts, prev, maxkca = [], None, None
    for r in scan:
        g = {k: num(r, i) for k, i in C.items() if k != 't'}
        boost = g['mrp'] if g['mrp'] is not None else (g['map'] - 14.7 if g['map'] is not None else None)
        if g['fbk'] is not None and g['fbk'] < 0:
            alerts.append((r[0], 'KNOCK', f"feedback knock {g['fbk']} at {g['rpm']} rpm, boost {boost}"))
        if g['flk'] is not None and g['flk'] < 0:
            alerts.append((r[0], 'KNOCK', f"fine learning knock {g['flk']} at {g['rpm']} rpm"))
        if g['iam'] is not None and g['iam'] < 1:
            alerts.append((r[0], 'KNOCK', f"IAM {g['iam']}"))
        if g['kca'] is not None:
            if maxkca is not None and g['kca'] < maxkca - 0.5:
                alerts.append((r[0], 'KNOCK', f"knock correction advance fell {maxkca}->{g['kca']}"))
            maxkca = g['kca'] if maxkca is None else max(maxkca, g['kca'])
        if g['afr'] is not None and boost is not None and ((boost > 5 and g['afr'] > 11.8) or (boost > 2 and g['afr'] > 13.0)):
            alerts.append((r[0], 'LEAN', f"AFR {g['afr']} at {boost:.1f} psi boost, {g['rpm']} rpm"))
        if g['afr'] is not None and 0 < g['afr'] < 10.5:
            alerts.append((r[0], 'RICH', f"AFR {g['afr']} at {g['rpm']} rpm"))
        for k in ('afc', 'afl'):
            if g[k] is not None and abs(g[k]) > 10:
                alerts.append((r[0], 'TRIM', f"{h[C[k]]} = {g[k]}"))
        if g['ect'] is not None and g['ect'] > 220:
            alerts.append((r[0], 'HOT', f"coolant {g['ect']}"))
        if g['iat'] is not None and g['iat'] > 140:
            alerts.append((r[0], 'HOT', f"intake air {g['iat']}"))
        if prev and g['rpm'] is not None and prev['rpm'] is not None and prev['rpm'] - g['rpm'] > 250:
            steady = all(g[k] is None or prev[k] is None or abs(g[k] - prev[k]) < 5 for k in ('ped', 'thr'))
            noshift = g['tur'] is None or prev['tur'] is None or prev['tur'] - g['tur'] < 150
            if steady and noshift and ((g['ped'] if g['ped'] is not None else g['thr']) or 0) > 3:
                alerts.append((r[0], 'DIP', f"rpm {prev['rpm']:.0f}->{g['rpm']:.0f} at pedal {g['ped']} thr {g['thr']}"))
        prev = g
    # collapse repeats: same type within 2 s keeps the first line plus a count
    out, last_key = [], None
    for t, typ, msg in alerts:
        key = (typ, t[:7])
        if out and out[-1][1] == typ and key == last_key:
            out[-1][3] += 1
        else:
            out.append([t, typ, msg, 1])
        last_key = key
    span = 'whole log' if whole else (f'since {since}' if since else 'last ~60 s')
    if not out:
        print(f'alerts ({span}): none')
    else:
        print(f'alerts ({span}): {len(alerts)}')
        for t, typ, msg, n in out[-25:]:
            print(f'  {t} {typ:5} {msg}' + (f'  (x{n})' if n > 1 else ''))


if __name__ == '__main__':
    main()
