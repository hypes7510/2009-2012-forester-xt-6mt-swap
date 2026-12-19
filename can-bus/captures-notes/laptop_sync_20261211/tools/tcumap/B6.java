import java.io.*;
import java.util.*;

/**
 * Offline file reader only. What does 0x420 byte 6 (read as SIGNED) and byte 3 move with while driving?
 * Correlates against derived CAN signals (acceleration from VDC 0x512 speed, engine rpm minus turbine)
 * and every TCU reading in the .ssm.csv, at lags 0..600 ms, only while the car moves (> 3 mph).
 *   java -cp classes B6 <capture.log>
 */
public class B6 {
    static double speed(TcuMap.Cap c, double t) {          // VDC 0x512 bytes 2-3 LE x 0.035 mph
        int lo = TcuMap.by(c, 0x512, t, 2), hi = TcuMap.by(c, 0x512, t, 3);
        return lo < 0 ? Double.NaN : ((hi << 8) | lo) * 0.035;
    }
    static double rpm(TcuMap.Cap c, double t) {            // ECM 0x410 bytes 5-6 LE
        int lo = TcuMap.by(c, 0x410, t, 5), hi = TcuMap.by(c, 0x410, t, 6);
        return lo < 0 ? Double.NaN : ((hi << 8) | lo);
    }
    static double ssm(TcuMap.Ssm s, double t) { int i = s.at(t); return i < 0 ? Double.NaN : s.v[i]; }
    static double r(List<double[]> p) {
        double n = 0, sx = 0, sy = 0, sxx = 0, syy = 0, sxy = 0;
        for (double[] q : p) { if (Double.isNaN(q[0]) || Double.isNaN(q[1])) continue; n++; sx += q[0]; sy += q[1]; sxx += q[0]*q[0]; syy += q[1]*q[1]; sxy += q[0]*q[1]; }
        double v = (n * sxx - sx * sx) * (n * syy - sy * sy);
        return v <= 0 ? 0 : (n * sxy - sx * sy) / Math.sqrt(v);
    }
    public static void main(String[] a) throws Exception {
        TcuMap.Cap c = TcuMap.load(new File(a[0]));
        System.out.println(c.name + "  - samples every 100 ms while moving (> 3 mph)");
        String[] names = { "accel mph/s (d speed/dt, 0x512)", "engine rpm - turbine (0x410 vs TCU P99)", "speed mph (0x512)", "engine rpm (0x410)" };
        List<String> lab = new ArrayList<String>(Arrays.asList(names));
        for (TcuMap.Ssm s : c.ssm.values()) lab.add("TCU " + s.name);
        for (int fld = 0; fld < 2; fld++) {
            int k = fld == 0 ? 6 : 3;
            System.out.printf("%n0x420 byte %d%s%n", k, k == 6 ? " (signed)" : "");
            for (int li = 0; li < lab.size(); li++) {
                double best = 0; int bestLag = 0;
                for (int lag = 0; lag <= 600; lag += 100) {
                    List<double[]> p = new ArrayList<double[]>();
                    for (double t = c.t0 + 1; t < c.t1 - 1; t += 0.1) {
                        double v = speed(c, t); if (!(v > 3)) continue;
                        int raw = TcuMap.by(c, 0x420, t, k); if (raw < 0) continue;
                        double x = k == 6 ? (byte) raw : raw, tt = t + lag / 1000.0, y;
                        if (li == 0) y = (speed(c, tt + 0.1) - speed(c, tt - 0.1)) / 0.2;
                        else if (li == 1) { TcuMap.Ssm tu = c.ssm.get("Turbine Revolution Speed"); y = tu == null ? Double.NaN : rpm(c, t) - ssm(tu, tt); }
                        else if (li == 2) y = speed(c, tt);
                        else if (li == 3) y = rpm(c, tt);
                        else { TcuMap.Ssm s = new ArrayList<TcuMap.Ssm>(c.ssm.values()).get(li - 4); y = ssm(s, tt); }
                        p.add(new double[] { x, y });
                    }
                    double rr = r(p);
                    if (Math.abs(rr) > Math.abs(best)) { best = rr; bestLag = lag; }
                }
                if (Math.abs(best) >= 0.3) System.out.printf("   %-45s r=%+.3f  (lag %d ms)%n", lab.get(li), best, bestLag);
            }
        }
    }
}
