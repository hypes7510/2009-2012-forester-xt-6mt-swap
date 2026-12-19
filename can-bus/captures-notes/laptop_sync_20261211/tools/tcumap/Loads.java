import java.io.*;
import java.util.*;

/**
 * Before/after compare around each owner mark (marks file: "HH:mm:ss.fff  epoch <s>  <label>").
 * For every CAN ID/byte and every SSM value: what differs between [e-5, e-0.5] and [e+3, min(e+12, next-0.5)].
 * Reads files only.
 */
public class Loads {
    static double[] stats(TcuMap.Series s, int k, double a, double b) {
        int i0 = s.at(a) + 1, i1 = s.at(b);
        double sum = 0, sq = 0; int n = 0, mn = 999, mx = -1;
        for (int i = Math.max(0, i0); i <= i1; i++) { int v = s.b(i, k); sum += v; sq += v * (double) v; n++; mn = Math.min(mn, v); mx = Math.max(mx, v); }
        if (n == 0) return null;
        double m = sum / n;
        return new double[] { m, Math.sqrt(Math.max(0, sq / n - m * m)), mn, mx, n };
    }
    static double bitFrac(TcuMap.Series s, int k, int bit, double a, double b) {
        int i0 = s.at(a) + 1, i1 = s.at(b), n = 0, on = 0;
        for (int i = Math.max(0, i0); i <= i1; i++) { n++; if (((s.b(i, k) >> bit) & 1) != 0) on++; }
        return n == 0 ? -1 : on / (double) n;
    }

    public static void main(String[] a) throws Exception {
        TcuMap.Cap c = TcuMap.load(new File(a[0]));
        List<double[]> ev = new ArrayList<double[]>();
        List<String> lab = new ArrayList<String>();
        BufferedReader r = new BufferedReader(new InputStreamReader(new FileInputStream(a[1]), "UTF-8"));
        String line;
        while ((line = r.readLine()) != null) {
            int p = line.indexOf("epoch ");
            if (p < 0) continue;
            String rest = line.substring(p + 6).trim();
            int sp = rest.indexOf(' ');
            ev.add(new double[] { Double.parseDouble(rest.substring(0, sp)) });
            lab.add(line.substring(0, 12) + " " + rest.substring(sp).trim());
        }
        r.close();
        // counters / noisy bytes: changes in > 60 % of frames over the whole capture
        Set<String> skip = new HashSet<String>();
        for (TcuMap.Series s : c.ids.values())
            for (int k = 0; k < 8; k++) {
                int ch = 0;
                for (int i = 1; i < s.n; i++) if (s.b(i, k) != s.b(i - 1, k)) ch++;
                if (s.n > 10 && ch > 0.6 * s.n) skip.add(s.id + ":" + k);
            }
        System.out.println("Capture " + c.name + "; counter-like bytes left out: " + skip.size());
        for (int e = 0; e < ev.size(); e++) {
            double t = ev.get(e)[0];
            double next = e + 1 < ev.size() ? ev.get(e + 1)[0] : t + 30;
            double b0 = t - 5, b1 = t - 0.5, a0 = t + 3, a1 = Math.min(t + 12, next - 0.5);
            if (e > 0) b0 = Math.max(b0, ev.get(e - 1)[0] + 3);
            System.out.println();
            System.out.printf("=== %s   (before %.1f s, after %.1f s)%n", lab.get(e), b1 - b0, a1 - a0);
            if (a1 - a0 < 1 || b1 - b0 < 1) { System.out.println("   windows too short"); continue; }
            for (TcuMap.Series s : c.ids.values()) {
                if (s.id >= 0x7E0 && s.id <= 0x7EF) continue;
                for (int k = 0; k < 8; k++) {
                    if (skip.contains(s.id + ":" + k)) continue;
                    double[] x = stats(s, k, b0, b1), y = stats(s, k, a0, a1);
                    if (x == null || y == null) continue;
                    boolean disjoint = y[2] > x[3] || y[3] < x[2];
                    double d = y[0] - x[0];
                    boolean big = Math.abs(d) > Math.max(1.5, 4 * x[1]);
                    if (!(disjoint || big)) continue;
                    StringBuilder bits = new StringBuilder();
                    for (int bit = 7; bit >= 0; bit--) {
                        double f0 = bitFrac(s, k, bit, b0, b1), f1 = bitFrac(s, k, bit, a0, a1);
                        if (Math.abs(f1 - f0) > 0.6) bits.append(String.format(" bit%d %s", bit, f1 > f0 ? "SET" : "clr"));
                    }
                    System.out.printf("   0x%03X b%d  before %5.1f (%02X..%02X)  after %5.1f (%02X..%02X)  %+.1f%s%n",
                            s.id, k, x[0], (int) x[2], (int) x[3], y[0], (int) y[2], (int) y[3], d, bits);
                }
            }
            for (Map.Entry<String, TcuMap.Ssm> me : c.ssm.entrySet()) {
                TcuMap.Ssm s = me.getValue();
                double sx = 0, sxx = 0, sy = 0; int nx = 0, ny = 0;
                for (int i = 0; i < s.n; i++) {
                    if (s.t[i] >= b0 && s.t[i] <= b1) { sx += s.v[i]; sxx += s.v[i] * s.v[i]; nx++; }
                    if (s.t[i] >= a0 && s.t[i] <= a1) { sy += s.v[i]; ny++; }
                }
                if (nx == 0 || ny == 0) continue;
                double mx = sx / nx, my = sy / ny, sd = Math.sqrt(Math.max(0, sxx / nx - mx * mx));
                double d = my - mx;
                if (Math.abs(d) > Math.max(4 * sd, 0.02 * Math.max(1, Math.abs(mx))) && Math.abs(d) > 1e-6)
                    System.out.printf("   SSM %-45s before %9.3f  after %9.3f  %+.3f%n", me.getKey(), mx, my, d);
            }
        }
    }
}
