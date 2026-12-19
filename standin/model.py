"""TCM STAND-IN MODEL (draft, offline only - nothing here transmits).

Builds the TCM's three frames 0x420 / 0x421 / 0x422 every 10 ms from:
  - what the car says on CAN (ECM 0x410/0x411/0x412/0x600, VDC 0x512), and
  - the wired inputs a TCM has: lever position (P/R/N/D/M), sport gate, manual mode, and
    the gear actually engaged. In the car with the 6MT these come from the neutral and
    reverse switches and the exact rpm/speed ratio (no torque converter, so the ratio IS
    the gear while the clutch is engaged). When scoring against the 4EAT logs they are
    taken from the real TCM's own report (score.py), because the 4EAT's converter slip
    hides the gear from rpm/speed.

Rules come from the byte map (design-docs/decoded/TCU-MAP/TCU-BYTE-MAP.txt) and the fits
in standin/FIT-NOTES.md. score.py measures every byte against every real-TCM capture.
"""
import math

# rpm per mph, measured with the converter locked (fit_basic.py, all captures)
RATIO_4EAT = {1: 156.0, 2: 80.7, 3: 53.6, 4: 36.1}
# 2018 STI 6MT: gear x final drive 3.900, 225/55R17 (~755 rev/mile) -> rpm per mph.
# NOT measured on the car yet - calibrate from the first drive after the swap.
RATIO_6MT = {1: 178.5, 2: 116.6, 3: 86.5, 4: 66.1, 5: 47.7, 6: 37.1}

LEVER_CODE = {'P': 0x07, 'R': 0x06, 'N': 0x05, 'D': 0x04, 'M': 0x08}
GEAR_BYTE = {'P': 0x88, 'R': 0x77, 'N': 0x00}


class Params:
    ratios = RATIO_4EAT
    report_gear = {1: 1, 2: 2, 3: 3, 4: 4, 5: 4, 6: 4}   # what 0x420 b1 says for each real gear
    turbine_rpm_per_count = 8.35     # 0x420 b4, fit 8.35 (P/N, 165k frames)
    lamp_off_after_start_s = 2.2     # 0x422 b0 45 -> 00 after the engine starts
    start_rpm = 300
    shift_show_s = 0.0               # 4EAT shows (target,current) 1.0-1.7 s while shifting; a manual has no
                                     # commanded shift, so the stand-in reports the engaged gear only
    gear_hyst = 0.12
    # lock-up (0x420 b2 bits 0-2), fit_more.py: locked only in top gear, >= 40 mph, light pedal
    lock_on_mph = 40.0
    lock_off_mph = 36.0
    # ATF: follows coolant; faster when driving (converter heat)
    atf_tau_idle_s = 900.0           # fit_atf_b6.py grid: mean |err| 3.0 C (was 5.0)
    atf_tau_drive_s = 550.0
    atf_rpm_gain = 0.2               # C per minute per 1000 rpm while running
    # 0x420 b6: filtered target (signed), time constant ~1 s (byte map review)
    b6_tau_s = 1.0
    # 0x421 b5 D0 (sport + heavy throttle)
    sport_kick_pedal = 250          # fit: D0 at full pedal (median 255)


B6_TARGET_MOVING = {  # median signed b6 while moving, by gear: (accelerating, coasting)
    1: (25, 9), 2: (23, 17), 3: (14, 16), 4: (7, 4), 5: (7, 4), 6: (7, 4)}


class StandIn:
    def __init__(self, p=Params, atf_start_c=None):
        self.p = p
        # car inputs
        self.rpm = 0
        self.mph = 0.0
        self.brake = 0
        self.pedal = 0
        self.torque = 0
        self.flag123 = None
        self.cruise = False
        self.coolant_c = None
        # wired inputs
        self.lever = 'P'
        self.sport = False
        self.manual = False
        self.gear_in = None      # gear engaged, if given (6MT switches/ratio or scoring)
        # state
        self.n = 0
        self.t_last = None
        self.t_running = None
        self.gear = 1
        self.shift_from = None
        self.shift_until = 0.0
        self.locked = False
        self.b6 = -6.0
        self.acc = 0.0           # mph/s, from VDC speed over ~1 s
        self._spd_hist = []
        self.atf_c = atf_start_c
        self.ctr421 = 0
        self.ctr422 = 0

    # ---------------- inputs ----------------
    def on_car(self, cid, d):
        if cid == 0x410 and len(d) >= 8:
            self.rpm = d[5] | (d[6] << 8)
            self.flag123 = (d[7] >> 5) & 1
        elif cid == 0x411 and len(d) >= 7:
            self.cruise = bool(d[6] & 0x02)
        elif cid == 0x412 and len(d) >= 5:
            self.pedal = d[0]
            self.torque = d[3] | (d[4] << 8)
        elif cid == 0x512 and len(d) >= 5:
            self.mph = (d[2] | (d[3] << 8)) * 0.035
            self.brake = (d[4] >> 4) & 1
        elif cid == 0x600 and len(d) >= 4:
            self.coolant_c = (d[3] * 1.8 - 71.5) / 1.8

    def set_wired(self, lever, sport=False, manual=False, gear=None):
        self.lever = lever
        self.sport = sport
        self.manual = manual
        self.gear_in = gear

    # ---------------- helpers ----------------
    def _ratio_gear(self):
        r = self.rpm / max(self.mph, 0.1)
        best = min(self.p.ratios, key=lambda g: abs(math.log(r / self.p.ratios[g])))
        cur = self.gear if self.gear in self.p.ratios else best
        if best != cur and abs(math.log(r / self.p.ratios[cur])) - abs(math.log(r / self.p.ratios[best])) < self.p.gear_hyst:
            best = cur
        return best

    def _update_gear(self, t):
        if self.lever not in ('D', 'M'):
            new = 1
        elif self.gear_in:
            new = self.gear_in
        elif self.mph < 3 or self.rpm < self.p.start_rpm:
            new = 1
        else:
            new = self._ratio_gear()
        if new != self.gear:
            self.shift_from = self.gear
            self.shift_until = t + self.p.shift_show_s
            self.gear = new

    def _turbine_rpm(self):
        if self.rpm < self.p.start_rpm:
            return 0
        if self.lever in ('P', 'N'):
            return self.rpm
        if self.mph < 0.5:
            return 0
        # moving: (b4 x 8) / mph matched the gear ratios (fit_basic.py), so counts = mph x ratio / 8.0;
        # returned here pre-scaled to the P/N count size (8.35)
        return self.mph * self.p.ratios.get(self.gear, 36.0) * self.p.turbine_rpm_per_count / 8.0

    def _lockup(self):
        top = max(self.p.ratios)
        if self.lever not in ('D', 'M') or self.gear < min(4, top) or self.rpm < self.p.start_rpm:
            self.locked = False
        elif not self.locked:
            if self.mph >= self.p.lock_on_mph and 8 <= self.pedal < 38:
                self.locked = True
        else:
            if self.mph < self.p.lock_off_mph or self.pedal >= 100 or (self.mph < 60 and self.pedal >= 60):
                self.locked = False
        return 4 if self.locked else 1

    def _b3(self):
        """0x420 b3 (fit_b3.py): 40 in P/N and when braking at speed in 3rd/4th; in top gears
        under part load it rises with road speed; otherwise 32."""
        if self.lever in ('P', 'N'):
            return 0x40
        if self.gear >= 3 and self.mph >= 30 and self.brake and self.torque < 400:
            return 0x40
        if self.gear == 2 and self.mph >= 30 and not self.brake and self.torque < 400:
            return 0x40
        if self.gear >= 4 and 400 <= self.torque < 2000 and self.mph >= 25:
            return 0x32 + int(round(max(0.0, min(9.0, (self.mph - 20.0) / 6.0))))
        if self.gear == 3 and 400 <= self.torque < 1200 and self.mph >= 15:
            return 0x32 + 3
        return 0x32

    def _b6_target(self):
        lev = self.lever
        if lev in ('P', 'R', 'N') or self.mph < 0.5:
            if lev == 'N' and self.brake and self.rpm >= self.p.start_rpm:
                return -10
            if self.brake and (lev in ('D', 'M') or self.rpm >= self.p.start_rpm):
                return -7
            if lev in ('D', 'M') and self.gear == 2:
                return 4
            return -6
        # moving: road-load estimate, least-squares fit on all drives (fit_atf_b6.py, r = 0.79)
        g = self.gear
        wheel_tq = self.torque * self.p.ratios.get(g, 36.0) / 100.0
        v = self.mph
        est = (13.6348 + 0.0335 * wheel_tq - 8.5969 * self.acc - 0.5236 * v + 0.2057 * v * v / 100.0
               - 2.6590 * self.brake + {1: -17.7327, 2: -3.1505, 3: -0.6420}.get(g, 0.0))
        return max(-60.0, min(100.0, est))

    # ---------------- output ----------------
    def frames(self, t):
        dt = 0.0 if self.t_last is None else max(0.0, t - self.t_last)
        self.t_last = t
        self.n += 1
        running = self.rpm >= self.p.start_rpm
        if running and self.t_running is None:
            self.t_running = t
        if self.rpm == 0:
            self.t_running = None
        self._update_gear(t)
        self._spd_hist.append((t, self.mph))
        while self._spd_hist and t - self._spd_hist[0][0] > 1.0:
            self._spd_hist.pop(0)
        if len(self._spd_hist) > 1 and t - self._spd_hist[0][0] > 0.3:
            self.acc = (self.mph - self._spd_hist[0][1]) / (t - self._spd_hist[0][0])

        # ATF
        if self.atf_c is None:
            self.atf_c = self.coolant_c if self.coolant_c is not None else 20.0
        elif self.coolant_c is not None and dt > 0 and running:
            tau = self.p.atf_tau_drive_s if self.mph > 3 else self.p.atf_tau_idle_s
            if self.coolant_c > self.atf_c:
                self.atf_c += (self.coolant_c - self.atf_c) * min(1.0, dt / tau)
            self.atf_c += self.p.atf_rpm_gain * self.rpm / 1000.0 * dt / 60.0

        # b6 filter
        if dt > 0:
            self.b6 += (self._b6_target() - self.b6) * min(1.0, dt / self.p.b6_tau_s)

        lev = self.lever
        # ---- 0x420
        if lev in GEAR_BYTE:
            b1 = GEAR_BYTE[lev]
        else:
            g = self.p.report_gear.get(self.gear, 4)
            if self.shift_from is not None and t < self.shift_until:
                b1 = (g << 4) | self.p.report_gear.get(self.shift_from, 4)
            else:
                b1 = (g << 4) | g
        flag_window = (self.flag123 == 1)
        normal = not (flag_window or self.sport or self.manual or self.cruise)
        if self.n <= 2 and self.flag123 is None:
            normal = True
        b2 = self._lockup()
        if normal:
            b2 |= 0x40
        if self.sport:
            b2 |= 0x08
        if running and lev in ('R', 'D', 'M'):
            b2 |= 0x80
        b4 = min(255, int(round(self._turbine_rpm() / self.p.turbine_rpm_per_count)))
        b6 = int(round(self.b6)) & 0xFF
        f420 = bytes([0x00, b1, b2, self._b3(), b4, 0x40, b6, 0x80])

        # ---- 0x421
        self.ctr421 = (self.ctr421 + 1) & 0xFF
        if self.n <= 2:
            mode = 0xB0
        elif self.cruise:
            mode = 0x60
        elif self.manual:
            mode = 0x40
        elif self.sport:
            mode = 0xD0 if self.pedal >= self.p.sport_kick_pedal else 0x10
        elif flag_window:
            mode = 0x80
        else:
            mode = 0xB0
        f421 = bytes([0xFF, 0x00, 0xFF, self.ctr421, 0x00, mode, 0x00, 0x00])

        # ---- 0x422
        if not running or self.t_running is None or t - self.t_running < self.p.lamp_off_after_start_s:
            lamps = 0x45
        else:
            lamps = 0x01 if self.sport else 0x00
        disp = 0
        if self.manual and lev == 'M':
            g = self.gear
            disp = g & 7
            v = self.mph
            up = {1: True, 2: v >= 21.5, 3: v >= 28.0}.get(g, False)
            down = {2: v < 37.0, 3: v < 70.0, 4: True}.get(g, g > 4)
            disp |= (0x08 if up else 0) | (0x10 if down else 0)
        ctr = (0x3F, 0x7F, 0xBF)[self.ctr422 % 3]
        self.ctr422 += 1
        atf = max(0, min(255, int(round(self.atf_c + 50))))
        f422 = bytes([lamps, disp, LEVER_CODE.get(lev, 0x07), 0xFF, ctr, atf, 0x00, 0x7D])
        return f420, f421, f422
