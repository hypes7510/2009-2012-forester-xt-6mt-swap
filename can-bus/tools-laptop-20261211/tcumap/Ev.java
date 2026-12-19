import java.io.*;
import java.util.*;

/**
 * Who follows the gear lever? For every bit of every non-TCM message: is it a fixed function of the
 * TCM's lever byte (0x422 b2), and how long after (or before) the TCM's own change does it move?
 * A bit that moves BEFORE the TCM's frame cannot come from the TCM on CAN (own wire).
 * java Ev <capture.log> ...   (reads files only)
 */
public class Ev {
    public static void main(String[] a) throws Exception {
        for (String fn : a) {
            TcuMap.Cap c = TcuMap.load(new File(fn));
            TcuMap.Series lv = c.ids.get(0x422);
            if (lv == null) { System.out.println(c.name + ": no 0x422"); continue; }
            // events: lever settles on a new detent (ignoring the 08 "between detents" value)
            List<double[]> ev = new ArrayList<double[]>();   // {tLeave, tSettle, from, to}
            int last = lv.b(0, 2); double leave = -1;
            for (int i = 1; i < lv.n; i++) {
                int v = lv.b(i, 2);
                if (v == last) { leave = -1; continue; }
                if (leave < 0) leave = lv.t[i];
                if (v == 8) continue;
                // must hold 0.4 s
                int j = lv.at(lv.t[i] + 0.4);
                boolean hold = true;
                for (int q = i; q <= j && q < lv.n; q++) if (lv.b(q, 2) != v) { hold = false; break; }
                if (!hold) continue;
                ev.add(new double[] { leave, lv.t[i], last, v });
                last = v; leave = -1;
            }
            System.out.println("=== " + c.name + ": " + ev.size() + " lever events");
            StringBuilder es = new StringBuilder("   ");
            for (double[] e : ev) es.append(TcuMap.rangeName((int) e[2])).append(">").append(TcuMap.rangeName((int) e[3])).append(" ");
            System.out.println(es);
            if (ev.size() < 2) continue;
            for (TcuMap.Series s : c.ids.values()) {
                if (TcuMap.isTcu(s.id) || s.id >= 0x700) continue;
                for (int bit = 0; bit < 64; bit++) {
                    long m = 1L << (63 - bit);
                    // total toggles
                    // toggles near the events only (a bit may be busy elsewhere, e.g. with the engine running)
                    int tog = 0;
                    for (double[] e : ev) {
                        int q0 = Math.max(1, s.at(e[0] - 2.0)), q1 = s.at(e[1] + 2.0);
                        for (int i = q0; i <= q1 && i < s.n; i++) if (((s.d[i] ^ s.d[i - 1]) & m) != 0) tog++;
                    }
                    if (tog == 0 || tog > ev.size() * 3) continue;
                    int[][] cnt = new int[16][2];
                    int moved = 0;
                    List<Double> dl = new ArrayList<Double>();
                    for (double[] e : ev) {
                        int i0 = s.at(e[0] - 0.3), i1 = s.at(e[1] + 0.6);
                        if (i0 < 0 || i1 < 0) continue;
                        int v0 = (s.d[i0] & m) != 0 ? 1 : 0, v1 = (s.d[i1] & m) != 0 ? 1 : 0;
                        cnt[(int) e[2] & 15][v0]++;
                        cnt[(int) e[3] & 15][v1]++;
                        if (v0 != v1) {
                            moved++;
                            for (int i = i0 + 1; i <= i1; i++) if (((s.d[i] ^ s.d[i - 1]) & m) != 0) { dl.add((s.t[i] - e[1]) * 1000); break; }
                        }
                    }
                    if (moved < 2) continue;
                    boolean det = true; StringBuilder map = new StringBuilder();
                    for (int p = 4; p <= 7; p++) {
                        int n0 = cnt[p][0], n1 = cnt[p][1];
                        if (n0 + n1 == 0) continue;
                        if (Math.min(n0, n1) * 10 > (n0 + n1)) det = false;
                        map.append(TcuMap.rangeName(p)).append('=').append(n1 > n0 ? 1 : 0).append(n0 > 0 && n1 > 0 ? "?" : "").append(' ');
                    }
                    if (!det) map.append("(not fixed) ");
                    Collections.sort(dl);
                    System.out.printf("   0x%03X b%d bit%d  %-34s moved at %2d of %2d events; ms after the TCM's settled frame: min %+.0f median %+.0f max %+.0f%n",
                            s.id, bit / 8, 7 - bit % 8, map, moved, ev.size(), dl.get(0), dl.get(dl.size() / 2), dl.get(dl.size() - 1));
                }
            }
            // the ECM's own neutral input (SSM S4) for reference
            TcuMap.Ssm s4 = c.ssm.get("Neutral Position Switch");
            if (s4 != null) {
                StringBuilder sb = new StringBuilder("   SSM S4 (K-line, slow) at +1.5 s after each event: ");
                for (double[] e : ev) { int i = s4.at(e[1] + 1.5); sb.append(TcuMap.rangeName((int) e[3])).append('=').append(i < 0 ? "?" : String.valueOf((int) s4.v[i])).append(' '); }
                System.out.println(sb);
            }
        }
    }
}
