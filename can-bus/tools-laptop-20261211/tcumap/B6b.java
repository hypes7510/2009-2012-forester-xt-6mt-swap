import java.io.*;
import java.util.*;

/**
 * Offline file reader only. Second look at 0x420 byte 6 while moving (> 3 mph):
 *  - against CAN bytes: 0x410 b0, b4, b5-6 rpm; 0x412 b1-2, b3-4 torque; 0x501 b3
 *  - byte 6 signed, unsigned, and 16-bit with byte 5 / byte 7
 *  - per current gear (0x420 byte 1 low half): correlation with speed and the spread
 *  - around shifts (0x420 byte 1 changes): value 1 s before, at, 1 s after
 *   java -cp classes B6b <capture.log>
 */
public class B6b {
    static int u16le(TcuMap.Cap c, int id, double t, int k) {
        int lo = TcuMap.by(c, id, t, k), hi = TcuMap.by(c, id, t, k + 1);
        return lo < 0 || hi < 0 ? -1 : (hi << 8) | lo;
    }
    static double speed(TcuMap.Cap c, double t) { int v = u16le(c, 0x512, t, 2); return v < 0 ? Double.NaN : v * 0.035; }
    static double r(List<double[]> p) {
        double n = 0, sx = 0, sy = 0, sxx = 0, syy = 0, sxy = 0;
        for (double[] q : p) { if (Double.isNaN(q[0]) || Double.isNaN(q[1])) continue; n++; sx += q[0]; sy += q[1]; sxx += q[0]*q[0]; syy += q[1]*q[1]; sxy += q[0]*q[1]; }
        double v = (n * sxx - sx * sx) * (n * syy - sy * sy);
        return v <= 0 ? 0 : (n * sxy - sx * sy) / Math.sqrt(v);
    }
    interface F { double at(double t); }
    public static void main(String[] a) throws Exception {
        final TcuMap.Cap c = TcuMap.load(new File(a[0]));
        System.out.println(c.name + "  - 0x420 byte 6, samples every 100 ms while moving (> 3 mph)");
        LinkedHashMap<String, F> x = new LinkedHashMap<String, F>();
        x.put("b6 signed", new F() { public double at(double t) { int v = TcuMap.by(c, 0x420, t, 6); return v < 0 ? Double.NaN : (byte) v; } });
        x.put("b6 unsigned", new F() { public double at(double t) { return TcuMap.by(c, 0x420, t, 6); } });
        x.put("b5-6 LE", new F() { public double at(double t) { return u16le(c, 0x420, t, 5); } });
        x.put("b6-7 LE", new F() { public double at(double t) { return u16le(c, 0x420, t, 6); } });
        LinkedHashMap<String, F> y = new LinkedHashMap<String, F>();
        y.put("0x410 b0", new F() { public double at(double t) { return TcuMap.by(c, 0x410, t, 0); } });
        y.put("0x410 b4 (pedal?)", new F() { public double at(double t) { return TcuMap.by(c, 0x410, t, 4); } });
        y.put("0x410 b5-6 rpm", new F() { public double at(double t) { return u16le(c, 0x410, t, 5); } });
        y.put("0x412 b1-2 torque after cut", new F() { public double at(double t) { return u16le(c, 0x412, t, 1); } });
        y.put("0x412 b3-4 torque", new F() { public double at(double t) { return u16le(c, 0x412, t, 3); } });
        y.put("0x501 b3", new F() { public double at(double t) { return TcuMap.by(c, 0x501, t, 3); } });
        y.put("speed (0x512)", new F() { public double at(double t) { return speed(c, t); } });
        y.put("accel (d speed/dt)", new F() { public double at(double t) { return (speed(c, t + 0.1) - speed(c, t - 0.1)) / 0.2; } });
        System.out.println("\nCorrelations (best of lags 0..500 ms; |r| >= 0.3 shown):");
        for (Map.Entry<String, F> ex : x.entrySet()) for (Map.Entry<String, F> ey : y.entrySet()) {
            double best = 0; int bl = 0;
            for (int lag = 0; lag <= 500; lag += 100) {
                List<double[]> p = new ArrayList<double[]>();
                for (double t = c.t0 + 1; t < c.t1 - 1; t += 0.1) { if (!(speed(c, t) > 3)) continue; p.add(new double[] { ex.getValue().at(t), ey.getValue().at(t + lag / 1000.0) }); }
                double rr = r(p); if (Math.abs(rr) > Math.abs(best)) { best = rr; bl = lag; }
            }
            if (Math.abs(best) >= 0.3) System.out.printf("   %-10s vs %-28s r=%+.3f (lag %d ms)%n", ex.getKey(), ey.getKey(), best, bl);
        }
        System.out.println("\nPer current gear (0x420 byte 1 low half), byte 6 signed:");
        for (int g = 1; g <= 4; g++) {
            List<double[]> ps = new ArrayList<double[]>(), pt = new ArrayList<double[]>(), pp = new ArrayList<double[]>();
            double mn = 999, mx = -999, sum = 0; int n = 0;
            for (double t = c.t0 + 1; t < c.t1 - 1; t += 0.1) {
                if (!(speed(c, t) > 3)) continue;
                int gb = TcuMap.by(c, 0x420, t, 1); if (gb < 0 || (gb & 0x0F) != g || (gb >> 4) != g) continue;
                double v = (byte) TcuMap.by(c, 0x420, t, 6);
                ps.add(new double[] { v, speed(c, t) }); pt.add(new double[] { v, u16le(c, 0x412, t, 3) }); pp.add(new double[] { v, TcuMap.by(c, 0x410, t, 4) });
                mn = Math.min(mn, v); mx = Math.max(mx, v); sum += v; n++;
            }
            if (n > 0) System.out.printf("   gear %d: %5d samples  min %+4.0f  mean %+6.1f  max %+4.0f   r vs speed %+.2f  vs 0x412 torque %+.2f  vs 0x410 b4 %+.2f%n",
                    g, n, mn, sum / n, mx, r(ps), r(pt), r(pp));
        }
        System.out.println("\nAround gear changes (0x420 byte 1, settled gear to settled gear), byte 6 signed:");
        TcuMap.Series s = c.ids.get(0x420);
        int shown = 0, up = 0, dn = 0; double dUp = 0, dDn = 0;
        for (int i = 1; i < s.n; i++) {
            int b0 = s.b(i - 1, 1), b1 = s.b(i, 1);
            if (b0 == b1) continue;
            if ((b1 >> 4) != (b1 & 15) || (b0 >> 4) == (b0 & 15)) continue; // arriving at a settled gear
            int g = b1 & 15; if (g < 1 || g > 4) continue;
            double t = s.t[i];
            if (!(speed(c, t) > 3)) continue;
            double before = (byte) TcuMap.by(c, 0x420, t - 1.0, 6), at = (byte) TcuMap.by(c, 0x420, t, 6), after = (byte) TcuMap.by(c, 0x420, t + 1.0, 6);
            int from = TcuMap.by(c, 0x420, t - 1.0, 1) & 15;
            boolean isUp = g > from;
            if (isUp) { up++; dUp += after - before; } else { dn++; dDn += after - before; }
            if (shown++ < 20) System.out.printf("   %s  %d->%d  %5.1f mph   b6: -1 s %+4.0f   at %+4.0f   +1 s %+4.0f%n", TcuMap.hms(t), from, g, speed(c, t), before, at, after);
        }
        System.out.printf("   up-shifts %d, mean change (+1 s minus -1 s) %+.1f;  down-shifts %d, mean change %+.1f%n", up, up > 0 ? dUp / up : 0, dn, dn > 0 ? dDn / dn : 0);
    }
}
