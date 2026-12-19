#!/usr/bin/env python3
"""Virtual mouse + keyboard via /dev/uinput. Works on Wayland (and X11), any window.
Run with sudo. Coordinates are in the 1920x1080 screenshot frame (screenshot.sh).

Actions (chain several with ';'):
  move X Y            move the pointer
  click X Y           left click            rclick X Y   right click
  dclick X Y          double click
  scroll X Y N        wheel at X,Y: N>0 up, N<0 down (notches)
  type TEXT...        type plain text (US layout, printable ASCII)
  key COMBO           e.g. key enter | key esc | key ctrl+a | key ctrl+end | key pagedown
  wait SECONDS

Example:
  sudo python3 wl_input.py "click 970 893 ; type hello there ; key enter"

Rules for Claude: never use this to approve permission prompts, sign in, type
passwords or press send/submit without the owner's say-so.
"""
import fcntl, os, struct, sys, time

W, H, MAX = 1920, 1080, 32767
UI_SET_EVBIT, UI_SET_KEYBIT, UI_SET_RELBIT, UI_SET_ABSBIT = 0x40045564, 0x40045565, 0x40045566, 0x40045567
UI_DEV_CREATE, UI_DEV_DESTROY = 0x5501, 0x5502
EV_SYN, EV_KEY, EV_REL, EV_ABS = 0, 1, 2, 3
BTN_LEFT, BTN_RIGHT, BTN_MIDDLE = 0x110, 0x111, 0x112
REL_WHEEL, ABS_X, ABS_Y = 8, 0, 1

# Linux input key codes
K = {'esc': 1, 'backspace': 14, 'tab': 15, 'enter': 28, 'ctrl': 29, 'shift': 42, 'alt': 56,
     'space': 57, 'super': 125, 'home': 102, 'up': 103, 'pageup': 104, 'left': 105, 'right': 106,
     'end': 107, 'down': 108, 'pagedown': 109, 'delete': 111, 'f1': 59, 'f2': 60, 'f3': 61, 'f4': 62,
     'f5': 63, 'f6': 64, 'f7': 65, 'f8': 66, 'f9': 67, 'f10': 68, 'f11': 87, 'f12': 88}
for i, c in enumerate('1234567890'):
    K[c] = 2 + i
for row, start in (('qwertyuiop', 16), ('asdfghjkl', 30), ('zxcvbnm', 44)):
    for i, c in enumerate(row):
        K[c] = start + i
PUNCT = {'-': (12, 0), '=': (13, 0), '[': (26, 0), ']': (27, 0), ';': (39, 0), "'": (40, 0), '`': (41, 0),
         '\\': (43, 0), ',': (51, 0), '.': (52, 0), '/': (53, 0), ' ': (57, 0), '\n': (28, 0), '\t': (15, 0),
         '_': (12, 1), '+': (13, 1), '{': (26, 1), '}': (27, 1), ':': (39, 1), '"': (40, 1), '~': (41, 1),
         '|': (43, 1), '<': (51, 1), '>': (52, 1), '?': (53, 1),
         '!': (2, 1), '@': (3, 1), '#': (4, 1), '$': (5, 1), '%': (6, 1), '^': (7, 1), '&': (8, 1),
         '*': (9, 1), '(': (10, 1), ')': (11, 1)}


def ev(fd, t, c, v):
    os.write(fd, struct.pack('llHHi', 0, 0, t, c, v))


def syn(fd):
    ev(fd, EV_SYN, 0, 0)


def make():
    fd = os.open('/dev/uinput', os.O_WRONLY | os.O_NONBLOCK)
    for e in (EV_KEY, EV_REL, EV_ABS, EV_SYN):
        fcntl.ioctl(fd, UI_SET_EVBIT, e)
    for k in list(range(1, 128)) + [BTN_LEFT, BTN_RIGHT, BTN_MIDDLE]:
        fcntl.ioctl(fd, UI_SET_KEYBIT, k)
    fcntl.ioctl(fd, UI_SET_RELBIT, REL_WHEEL)
    for a in (ABS_X, ABS_Y):
        fcntl.ioctl(fd, UI_SET_ABSBIT, a)
    absmax = [0] * 64; absmax[ABS_X] = MAX; absmax[ABS_Y] = MAX
    dev = b'claude-virtual-input'.ljust(80, b'\0') + struct.pack('HHHHI', 0x06, 0x1234, 0x5679, 1, 0) \
        + struct.pack('64i', *absmax) + struct.pack('64i', *([0] * 64)) * 3
    os.write(fd, dev)
    fcntl.ioctl(fd, UI_DEV_CREATE)
    time.sleep(1.0)
    return fd


def move(fd, x, y):
    ev(fd, EV_ABS, ABS_X, int(float(x) * MAX / (W - 1)))
    ev(fd, EV_ABS, ABS_Y, int(float(y) * MAX / (H - 1)))
    syn(fd); time.sleep(0.08)


def tap(fd, code, shift=False, mods=()):
    for m in mods:
        ev(fd, EV_KEY, m, 1); syn(fd)
    if shift:
        ev(fd, EV_KEY, K['shift'], 1); syn(fd)
    ev(fd, EV_KEY, code, 1); syn(fd); time.sleep(0.012)
    ev(fd, EV_KEY, code, 0); syn(fd)
    if shift:
        ev(fd, EV_KEY, K['shift'], 0); syn(fd)
    for m in reversed(mods):
        ev(fd, EV_KEY, m, 0); syn(fd)
    time.sleep(0.012)


def button(fd, b, n=1):
    for _ in range(n):
        ev(fd, EV_KEY, b, 1); syn(fd); time.sleep(0.05)
        ev(fd, EV_KEY, b, 0); syn(fd); time.sleep(0.08)


def type_text(fd, text):
    for ch in text:
        if ch.lower() in K and (ch.isalpha() or ch.isdigit()):
            tap(fd, K[ch.lower()], shift=ch.isupper())
        elif ch in PUNCT:
            code, sh = PUNCT[ch]; tap(fd, code, shift=bool(sh))
        else:
            print('skipped unsupported char', repr(ch), file=sys.stderr)


def combo(fd, spec):
    parts = spec.lower().split('+')
    mods = [K[p] for p in parts[:-1]]
    tap(fd, K[parts[-1]], mods=mods)


def main():
    script = ' '.join(sys.argv[1:])
    fd = make()
    try:
        for cmd in script.split(' ; '):
            cmd = cmd.strip()
            if not cmd:
                continue
            op, _, rest = cmd.partition(' ')
            a = rest.split()
            if op == 'move':
                move(fd, a[0], a[1])
            elif op in ('click', 'rclick', 'dclick'):
                move(fd, a[0], a[1])
                button(fd, BTN_RIGHT if op == 'rclick' else BTN_LEFT, 2 if op == 'dclick' else 1)
            elif op == 'scroll':
                move(fd, a[0], a[1])
                n = int(a[2])
                for _ in range(abs(n)):
                    ev(fd, EV_REL, REL_WHEEL, 1 if n > 0 else -1); syn(fd); time.sleep(0.04)
            elif op == 'type':
                type_text(fd, rest)
            elif op == 'key':
                combo(fd, rest.strip())
            elif op == 'wait':
                time.sleep(float(rest))
            else:
                print('unknown action', op, file=sys.stderr); continue
            time.sleep(0.2)
            print('done', cmd)
    finally:
        time.sleep(0.2)
        fcntl.ioctl(fd, UI_DEV_DESTROY)
        os.close(fd)


if __name__ == '__main__':
    main()
