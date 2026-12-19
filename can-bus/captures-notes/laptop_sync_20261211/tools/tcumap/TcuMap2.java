import java.io.*;
import java.util.*;

/** Targeted follow-up tables for the TCM byte map. Reads capture files only. */
public class TcuMap2 {
    static String hx(int v) { return TcuMap.hx(v); }

    static void joint(PrintWriter o, TcuMap.Cap c, String title, int[][] cols) {
        o.println(title + " - " + c.name);
        TcuMap.Series s = c.ids.get(0x420);
        LinkedHashMap<String, double[]> m = new LinkedHashMap<String, double[]>();
        for (int i = 0; i < s.n; i++) {
            double t = s.t[i] + 0.002;
            StringBuilder k = new StringBuilder();
            for (int[] col : cols) k.append(hx(TcuMap.by(c, col[0], t, col[1]))).append("  ");
            double[] e = m.get(k.toString());
            if (e == null) { e = new double[]{0, s.t[i], 0}; m.put(k.toString(), e); }
            e[0]++; e[2] = s.t[i];
        }
        StringBuilder h = new StringBuilder("   ");
        for (int[] col : cols) h.append(String.format("%03X.b%d ", col[0], col[1]));
        o.println(h + "  seconds   first seen     at that moment");
        List<Map.Entry<String, double[]>> l = new ArrayList<Map.Entry<String, double[]>>(m.entrySet());
        Collections.sort(l, new Comparator<Map.Entry<String, double[]>>() { public int compare(Map.Entry<String, double[]> a, Map.Entry<String, double[]> b) { return Double.compare(b.getValue()[0], a.getValue()[0]); } });
        for (Map.Entry<String, double[]> e : l)
            o.printf("   %s %9.2f   %s   %s%n", e.getKey().replace("  ", "      "), e.getValue()[0] / 100.0, TcuMap.hms(e.getValue()[1]), TcuMap.ctx(c, e.getValue()[1]));
        o.println();
    }

    static double ssm(TcuMap.Cap c, String name, double t) {
        TcuMap.Ssm s = c.ssm.get(name); if (s == null) return Double.NaN;
        int j = s.at(t + 0.15); if (j < 0 || t + 0.15 - s.t[j] > 1.0) return Double.NaN;
        return s.v[j];
    }

    static void excerpt(PrintWriter o, TcuMap.Cap c, double from, double to, double step) {
        o.println("TIME SERIES " + TcuMap.hms(from) + " .. " + TcuMap.hms(to) + " - " + c.name);
        o.println("   time          420:b0 b1 b2 b3 b4 b6  421:b0 b1 b5  422:b0 b1 b2 |  mph   rpm  ped% brk | turb  lockup xfer line  hiCl loCl brCl LRB | 410 payload       411 payload");
        TcuMap.Series a = c.ids.get(0x420), b = c.ids.get(0x421), d = c.ids.get(0x422), e0 = c.ids.get(0x410), e1 = c.ids.get(0x411);
        for (double t = from; t <= to; t += step) {
            int i = a.at(t), j = b.at(t), k = d.at(t), m = e0.at(t), n = e1.at(t);
            if (i < 0 || j < 0 || k < 0 || m < 0 || n < 0) continue;
            int sp = TcuMap.le16(c, 0x512, t, 2), rpm = TcuMap.le16(c, 0x410, t, 5), ped = TcuMap.by(c, 0x412, t, 0), brk = TcuMap.by(c, 0x512, t, 4);
            o.printf("   %s      %s %s %s %s %s %s      %s %s %s      %s %s %s | %5.1f %5d %4.0f  %s  | %5.0f %5.0f %4.0f %4.0f  %4.0f %4.0f %4.0f %4.0f | %016X  %016X%n",
                    TcuMap.hms(t), hx(a.b(i, 0)), hx(a.b(i, 1)), hx(a.b(i, 2)), hx(a.b(i, 3)), hx(a.b(i, 4)), hx(a.b(i, 6)),
                    hx(b.b(j, 0)), hx(b.b(j, 1)), hx(b.b(j, 5)), hx(d.b(k, 0)), hx(d.b(k, 1)), hx(d.b(k, 2)),
                    sp * 0.035, rpm, ped * 0.39, (brk & 0x10) != 0 ? "B" : ".",
                    ssm(c, "Turbine Revolution Speed", t), ssm(c, "Lock Up Duty Ratio", t), ssm(c, "Transfer Duty Ratio", t), ssm(c, "Line Pressure Duty Ratio", t),
                    ssm(c, "High Clutch Duty", t), ssm(c, "Low Clutch Duty", t), ssm(c, "Brake Clutch Duty Ratio", t), ssm(c, "Load and Reverse Brake (L and RB) Duty", t),
                    e0.d[m], e1.d[n]);
        }
        o.println();
    }

    static void bins(PrintWriter o, String title, List<double[]> xy, double binW) {
        o.println(title);
        TreeMap<Integer, List<Double>> m = new TreeMap<Integer, List<Double>>();
        for (double[] p : xy) { int k = (int) Math.floor(p[0] / binW); List<Double> l = m.get(k); if (l == null) { l = new ArrayList<Double>(); m.put(k, l); } l.add(p[1]); }
        for (Map.Entry<Integer, List<Double>> e : m.entrySet()) {
            List<Double> l = e.getValue(); if (l.size() < 5) continue; Collections.sort(l);
            o.printf("      %8.1f..%-8.1f n=%6d   p10 %6.1f  median %6.1f  p90 %6.1f%n", e.getKey() * binW, (e.getKey() + 1) * binW, l.size(), l.get(l.size() / 10), l.get(l.size() / 2), l.get(l.size() * 9 / 10));
        }
        o.println();
    }

    static void analog(PrintWriter o, TcuMap.Cap c) {
        TcuMap.Series s = c.ids.get(0x420), t2 = c.ids.get(0x422);
        List<double[]> b4rpmPN = new ArrayList<double[]>(), b4rpmD = new ArrayList<double[]>(), b4turb = new ArrayList<double[]>(), atf = new ArrayList<double[]>();
        Map<String, List<Double>> b3 = new TreeMap<String, List<Double>>(), b6 = new TreeMap<String, List<Double>>();
        List<double[]> b3xfer = new ArrayList<double[]>(), b3ped = new ArrayList<double[]>(), b3spd = new ArrayList<double[]>(), b6slip = new ArrayList<double[]>(), b6acc = new ArrayList<double[]>();
        for (double t = c.t0 + 1; t < c.t1 - 1; t += 0.1) {
            int i = s.at(t); if (i < 0) continue;
            int rng = TcuMap.by(c, 0x422, t, 2), rpm = TcuMap.le16(c, 0x410, t, 5), sp = TcuMap.le16(c, 0x512, t, 2), ped = TcuMap.by(c, 0x412, t, 0);
            if (rpm < 0 || sp < 0) continue;
            int v4 = s.b(i, 4), v3 = s.b(i, 3), v6 = (byte) s.b(i, 6), g = s.b(i, 1);
            if (rng == 7 || rng == 5) b4rpmPN.add(new double[]{rpm, v4}); else b4rpmD.add(new double[]{rpm, v4});
            double tu = ssm(c, "Turbine Revolution Speed", t);
            if (!Double.isNaN(tu)) b4turb.add(new double[]{tu, v4});
            TcuMap.add(b3, "range " + TcuMap.rangeName(rng) + " gear " + hx(g), (double) v3);
            TcuMap.add(b6, "range " + TcuMap.rangeName(rng) + " gear " + hx(g), (double) v6);
            if (rng == 4 || rng == 8) {
                double xf = ssm(c, "Transfer Duty Ratio", t);
                if (!Double.isNaN(xf)) b3xfer.add(new double[]{xf, v3});
                b3ped.add(new double[]{ped * 0.39, v3});
                b3spd.add(new double[]{sp * 0.035, v3});
                if (!Double.isNaN(tu)) b6slip.add(new double[]{rpm - tu, v6});
                double acc = (TcuMap.le16(c, 0x512, t + 0.25, 2) - TcuMap.le16(c, 0x512, t - 0.25, 2)) * 0.035 / 0.5;
                b6acc.add(new double[]{acc, v6});
            }
            int k = t2.at(t);
            double a = ssm(c, "ATF Temperature", t);
            if (k >= 0 && !Double.isNaN(a)) atf.add(new double[]{t2.b(k, 5), a});
        }
        o.println("ANALOG BYTES - " + c.name);
        bins(o, "   0x420 byte 4 against engine rpm, lever in P or N (turbine turns with the engine):", b4rpmPN, 250);
        bins(o, "   0x420 byte 4 against engine rpm, lever in R/D/manual:", b4rpmD, 500);
        bins(o, "   0x420 byte 4 against turbine rpm read from the TCU:", b4turb, 250);
        bins(o, "   ATF temperature read from the TCU (F) for each value of 0x422 byte 5:", atf, 4);
        o.println("   0x420 byte 3 by range and gear:"); TcuMap.dump(o, b3); o.println();
        bins(o, "   0x420 byte 3 against transfer duty (%), lever in D/manual:", b3xfer, 10);
        bins(o, "   0x420 byte 3 against pedal (%), lever in D/manual:", b3ped, 10);
        bins(o, "   0x420 byte 3 against speed (mph), lever in D/manual:", b3spd, 10);
        o.println("   0x420 byte 6 (read as signed) by range and gear:"); TcuMap.dump(o, b6); o.println();
        bins(o, "   0x420 byte 6 (signed) against engine rpm minus turbine rpm, D/manual:", b6slip, 200);
        bins(o, "   0x420 byte 6 (signed) against acceleration (mph/s), D/manual:", b6acc, 1);
    }

    static void timing(PrintWriter o, TcuMap.Cap c) {
        o.println("TIMING AND COUNTERS - " + c.name);
        TcuMap.Series a = c.ids.get(0x420), b = c.ids.get(0x421), d = c.ids.get(0x422), e = c.ids.get(0x410);
        // gaps inside the TCM burst
        double[] g1 = new double[a.n], g2 = new double[a.n]; int n = 0;
        for (int i = 0; i < a.n; i++) {
            int j = b.at(a.t[i] + 0.005), k = d.at(a.t[i] + 0.005);
            if (j < 0 || k < 0) continue;
            g1[n] = (b.t[j] - a.t[i]) * 1000; g2[n] = (d.t[k] - a.t[i]) * 1000; n++;
        }
        g1 = Arrays.copyOf(g1, n); g2 = Arrays.copyOf(g2, n); Arrays.sort(g1); Arrays.sort(g2);
        o.printf("   0x421 follows 0x420 by: p1 %.3f median %.3f p99 %.3f ms;   0x422 follows 0x420 by: p1 %.3f median %.3f p99 %.3f ms%n",
                TcuMap.pct(g1, .01), TcuMap.pct(g1, .5), TcuMap.pct(g1, .99), TcuMap.pct(g2, .01), TcuMap.pct(g2, .5), TcuMap.pct(g2, .99));
        // phase against the ECM's 0x410, once a minute
        o.println("   Delay of 0x420 after the ECM's 0x410 (ms), median for each minute - a steady value means the two modules are in step:");
        StringBuilder sb = new StringBuilder("     ");
        for (double t = c.t0; t < c.t1 - 60; t += 60) {
            List<Double> l = new ArrayList<Double>();
            for (int i = Math.max(0, a.at(t)); i < a.n && a.t[i] < t + 60; i++) { int m = e.at(a.t[i]); if (m >= 0) l.add((a.t[i] - e.t[m]) * 1000); }
            if (l.isEmpty()) continue; Collections.sort(l);
            sb.append(String.format(" %.2f", l.get(l.size() / 2)));
        }
        o.println(sb);
        // counters
        int skip421 = 0, bad422 = 0; int[][] rel = new int[3][3];
        for (int i = 1; i < b.n; i++) if (((b.b(i, 3) - b.b(i - 1, 3)) & 0xFF) != 1) skip421++;
        for (int i = 1; i < d.n; i++) { int p = d.b(i - 1, 4) >> 6, q = d.b(i, 4) >> 6; if (q != (p + 1) % 3) bad422++; }
        long tot = 0;
        for (int i = 0; i < d.n; i++) { int j = b.at(d.t[i]); if (j >= 0) { rel[(int) (j % 3)][d.b(i, 4) >> 6]++; tot++; } }
        o.printf("   0x421 byte 3 counter: %d frames, %d steps that were not +1%n", b.n, skip421);
        o.printf("   0x422 byte 4 top two bits: sequence 0,1,2,0,1,2 broken %d times in %d frames (value 3 never used)%n", bad422, d.n);
        o.printf("   0x421 byte 3 starts at %s, 0x422 byte 4 starts at %s%n", hx(b.b(0, 3)), hx(d.b(0, 4)));
        o.println();
    }

    public static void main(String[] a) throws Exception {
        File outDir = new File(a[0]);
        PrintWriter o = new PrintWriter(new File(outDir, "FOLLOWUP-" + a[1] + ".txt"), "UTF-8");
        int i = 2;
        List<String[]> windows = new ArrayList<String[]>();
        while (i < a.length && a[i].startsWith("win=")) { windows.add(a[i].substring(4).split(",")); i++; }
        for (; i < a.length; i++) {
            TcuMap.Cap c = TcuMap.load(new File(a[i]));
            joint(o, c, "MODE FLAGS TOGETHER", new int[][]{{0x420, 2}, {0x421, 5}, {0x422, 0}, {0x422, 2}});
            joint(o, c, "GEAR DISPLAY", new int[][]{{0x422, 1}, {0x422, 2}, {0x420, 1}});
            joint(o, c, "TORQUE REQUEST PAIR", new int[][]{{0x420, 0}, {0x421, 1}, {0x421, 0}});
            if (c.ssm.size() > 0) analog(o, c);
            timing(o, c);
            for (String[] w : windows) {
                if (!c.name.contains(w[0])) continue;
                double from = c.t0 + Double.parseDouble(w[1]), to = c.t0 + Double.parseDouble(w[2]);
                excerpt(o, c, from, to, Double.parseDouble(w[3]));
            }
        }
        o.close();
    }
}
