import java.io.*;
import java.text.SimpleDateFormat;
import java.util.*;

/**
 * Offline analysis of candump captures: maps every byte of the TCM messages (0x420, 0x421, 0x422).
 * READS FILES ONLY. Never opens an adapter, never transmits.
 *
 * usage: java TcuMap <outDir> <capture.log> [more.log ...]
 */
public class TcuMap {
    static final int[] TCU = {0x420, 0x421, 0x422};
    static final SimpleDateFormat HMS = new SimpleDateFormat("HH:mm:ss.SSS");

    static String hms(double t) { return HMS.format(new Date((long) (t * 1000))); }
    static boolean isTcu(int id) { return id == 0x420 || id == 0x421 || id == 0x422; }
    static String hx(int v) { return String.format("%02X", v); }

    static class Series {
        int id, n, minDlc = 99, maxDlc = 0;
        double[] t = new double[4096];
        long[] d = new long[4096];
        void add(double ts, long v, int dlc) {
            if (n == t.length) { t = Arrays.copyOf(t, n * 2); d = Arrays.copyOf(d, n * 2); }
            t[n] = ts; d[n] = v; n++;
            if (dlc < minDlc) minDlc = dlc;
            if (dlc > maxDlc) maxDlc = dlc;
        }
        int b(int i, int k) { return (int) ((d[i] >>> (56 - 8 * k)) & 0xFF); }
        /** index of the last frame at or before ts, -1 if none */
        int at(double ts) {
            int lo = 0, hi = n - 1, r = -1;
            while (lo <= hi) { int m = (lo + hi) >>> 1; if (t[m] <= ts) { r = m; lo = m + 1; } else hi = m - 1; }
            return r;
        }
    }

    static class Ssm {
        String name, units; int n;
        double[] t = new double[512], v = new double[512];
        void add(double ts, double x) {
            if (n == t.length) { t = Arrays.copyOf(t, n * 2); v = Arrays.copyOf(v, n * 2); }
            t[n] = ts; v[n] = x; n++;
        }
        int at(double ts) {
            int lo = 0, hi = n - 1, r = -1;
            while (lo <= hi) { int m = (lo + hi) >>> 1; if (t[m] <= ts) { r = m; lo = m + 1; } else hi = m - 1; }
            return r;
        }
    }

    static class Cap {
        String name; double t0 = Double.MAX_VALUE, t1 = 0; long frames, skipped;
        TreeMap<Integer, Series> ids = new TreeMap<Integer, Series>();
        LinkedHashMap<String, Ssm> ssm = new LinkedHashMap<String, Ssm>();
        List<String> info = new ArrayList<String>();
    }

    static Cap load(File f) throws IOException {
        Cap c = new Cap();
        c.name = f.getName().replaceAll("\\.log$", "");
        BufferedReader r = new BufferedReader(new InputStreamReader(new FileInputStream(f), "US-ASCII"), 1 << 20);
        String line;
        while ((line = r.readLine()) != null) {
            try {
                int p = line.indexOf(')');
                if (p < 2 || line.charAt(0) != '(') continue;
                int h = line.indexOf('#', p);
                if (h < 0) { c.skipped++; continue; }
                int sp = line.lastIndexOf(' ', h);
                String ids = line.substring(sp + 1, h);
                if (ids.length() > 3) { c.skipped++; continue; }
                int id = Integer.parseInt(ids, 16);
                double ts = Double.parseDouble(line.substring(1, p));
                String hex = line.substring(h + 1).trim();
                int dlc = hex.length() / 2;
                long v = 0;
                for (int i = 0; i < 8; i++) { v <<= 8; if (i < dlc) v |= Integer.parseInt(hex.substring(2 * i, 2 * i + 2), 16); }
                Series s = c.ids.get(id);
                if (s == null) { s = new Series(); s.id = id; c.ids.put(id, s); }
                s.add(ts, v, dlc);
                if (ts < c.t0) c.t0 = ts;
                if (ts > c.t1) c.t1 = ts;
                c.frames++;
            } catch (RuntimeException e) { c.skipped++; }
        }
        r.close();
        File sf = new File(f.getPath().replaceAll("\\.log$", ".ssm.csv"));
        if (sf.exists()) {
            r = new BufferedReader(new FileReader(sf), 1 << 20);
            while ((line = r.readLine()) != null) {
                if (line.startsWith("#") || line.startsWith("epoch")) continue;
                String[] a = line.split(",");
                if (a.length < 5) continue;
                try {
                    double ts = Double.parseDouble(a[0]);
                    double v = Double.parseDouble(a[a.length - 1]);
                    String key = a[2];
                    Ssm s = c.ssm.get(key);
                    if (s == null) { s = new Ssm(); s.name = key; s.units = a[a.length - 2]; c.ssm.put(key, s); }
                    s.add(ts, v);
                } catch (RuntimeException e) { /* skip */ }
            }
            r.close();
        }
        File inf = new File(f.getPath().replaceAll("\\.log$", ".info.txt"));
        if (inf.exists()) {
            r = new BufferedReader(new FileReader(inf));
            while ((line = r.readLine()) != null) c.info.add(line);
            r.close();
        }
        return c;
    }

    // ---------------------------------------------------------------- context
    static int by(Cap c, int id, double t, int k) {
        Series s = c.ids.get(id); if (s == null) return -1;
        int i = s.at(t); if (i < 0) return -1;
        return s.b(i, k);
    }
    static int le16(Cap c, int id, double t, int k) {
        Series s = c.ids.get(id); if (s == null) return -1;
        int i = s.at(t); if (i < 0) return -1;
        return s.b(i, k) | (s.b(i, k + 1) << 8);
    }
    static String rangeName(int v) {
        switch (v) { case 7: return "P"; case 6: return "R"; case 5: return "N"; case 4: return "D"; case 8: return "M"; default: return v < 0 ? "?" : hx(v); }
    }
    static String ctx(Cap c, double t) {
        int rg = by(c, 0x422, t, 2);
        int sp = le16(c, 0x512, t, 2);
        int rpm = le16(c, 0x410, t, 5);
        int ped = by(c, 0x412, t, 0);
        int brk = by(c, 0x512, t, 4);
        int g = by(c, 0x420, t, 1);
        return String.format("rng %-2s g420 %s  %5.1f mph  %4d rpm  pedal %3.0f%%  %s",
                rangeName(rg), g < 0 ? "??" : hx(g), sp < 0 ? 0 : sp * 0.035, rpm < 0 ? 0 : rpm,
                ped < 0 ? 0 : ped * 0.39, (brk >= 0 && (brk & 0x10) != 0) ? "BRAKE" : "     ");
    }

    // ---------------------------------------------------------------- section A
    static void sectionA(PrintWriter o, Cap c, Map<String, BitSet> allVals) {
        o.println("A. BYTE / BIT / COUNTER / CHECKSUM STATISTICS - " + c.name);
        o.printf("   %d frames, %.1f s, %s .. %s, skipped lines %d%n%n", c.frames, c.t1 - c.t0, hms(c.t0), hms(c.t1), c.skipped);
        for (Series s : c.ids.values()) {
            boolean tcu = isTcu(s.id);
            double[] df = new double[Math.max(0, s.n - 1)];
            for (int i = 1; i < s.n; i++) df[i - 1] = (s.t[i] - s.t[i - 1]) * 1000;
            Arrays.sort(df);
            o.printf("ID 0x%03X  n=%d  dlc %d..%d  %.2f Hz  period ms: min %.2f p1 %.2f median %.2f p99 %.2f max %.2f  first +%.3f s  last -%.3f s%n",
                    s.id, s.n, s.minDlc, s.maxDlc, s.n / Math.max(0.001, s.t[s.n - 1] - s.t[0]),
                    df.length == 0 ? 0 : df[0], pct(df, 0.01), pct(df, 0.5), pct(df, 0.99), df.length == 0 ? 0 : df[df.length - 1],
                    s.t[0] - c.t0, c.t1 - s.t[s.n - 1]);
            int[][] hist = new int[8][256];
            int[] changes = new int[8];
            int[][] bitSet = new int[8][8], bitTog = new int[8][8];
            int[][] sumRes = new int[8][256], xorRes = new int[8][256];
            int[][][] inc = new int[8][8][9];
            HashSet<Long> uniq = new HashSet<Long>();
            for (int i = 0; i < s.n; i++) {
                int sum = 0, xr = 0;
                if (uniq.size() < 200000) uniq.add(s.d[i]);
                for (int k = 0; k < 8; k++) { int v = s.b(i, k); sum += v; xr ^= v; }
                for (int k = 0; k < 8; k++) {
                    int v = s.b(i, k);
                    hist[k][v]++;
                    sumRes[k][(v - (sum - v)) & 0xFF]++;
                    xorRes[k][(v ^ (xr ^ v)) & 0xFF]++;
                    for (int j = 0; j < 8; j++) if ((v >> j & 1) != 0) bitSet[k][j]++;
                    if (i > 0) {
                        int pv = s.b(i - 1, k);
                        if (pv != v) changes[k]++;
                        int x = pv ^ v;
                        for (int j = 0; j < 8; j++) if ((x >> j & 1) != 0) bitTog[k][j]++;
                        for (int st = 0; st < 8; st++) for (int w = 2; st + w <= 8; w++) {
                            int m = (1 << w) - 1;
                            if ((((v >> st) & m) - ((pv >> st) & m) & m) == 1) inc[k][st][w]++;
                        }
                    }
                }
            }
            o.printf("   distinct payloads: %d%s%n", uniq.size(), uniq.size() >= 200000 ? "+" : "");
            for (int k = 0; k < 8; k++) {
                int distinct = 0, mn = 256, mx = -1;
                for (int v = 0; v < 256; v++) if (hist[k][v] > 0) { distinct++; if (v < mn) mn = v; if (v > mx) mx = v; }
                if (tcu) {
                    String key = String.format("0x%03X b%d", s.id, k);
                    BitSet bs = allVals.get(key);
                    if (bs == null) { bs = new BitSet(256); allVals.put(key, bs); }
                    for (int v = 0; v < 256; v++) if (hist[k][v] > 0) bs.set(v);
                }
                StringBuilder sb = new StringBuilder();
                sb.append(String.format("   byte %d: %3d values, %6d changes", k, distinct, changes[k]));
                if (distinct <= 20) {
                    sb.append("  ");
                    for (int v = 0; v < 256; v++) if (hist[k][v] > 0) sb.append(' ').append(hx(v)).append('x').append(hist[k][v]);
                } else {
                    sb.append(String.format("   range %s..%s", hx(mn), hx(mx)));
                }
                // counter?
                String best = null; int bw = 0;
                for (int st = 0; st < 8; st++) for (int w = 2; st + w <= 8; w++) {
                    double fr = inc[k][st][w] / (double) Math.max(1, s.n - 1);
                    if (fr >= 0.97 && w > bw) { bw = w; best = String.format("  COUNTER bits %d-%d (+1 in %.2f%% of frames)", st, st + w - 1, fr * 100); }
                }
                if (best != null) sb.append(best);
                // checksum?
                if (distinct > 8) {
                    int ts = 0, tv = 0, tx = 0, txv = 0;
                    for (int v = 0; v < 256; v++) { if (sumRes[k][v] > ts) { ts = sumRes[k][v]; tv = v; } if (xorRes[k][v] > tx) { tx = xorRes[k][v]; txv = v; } }
                    if (ts >= 0.9 * s.n) sb.append(String.format("  CHECKSUM: byte = sum(other bytes) + 0x%02X in %.2f%%", tv, 100.0 * ts / s.n));
                    if (tx >= 0.9 * s.n) sb.append(String.format("  CHECKSUM: byte = xor(other bytes) ^ 0x%02X in %.2f%%", txv, 100.0 * tx / s.n));
                }
                o.println(sb);
                if (tcu || distinct > 1) {
                    StringBuilder bb = new StringBuilder("           bits 7..0  %set:");
                    for (int j = 7; j >= 0; j--) bb.append(String.format(" %5.1f", 100.0 * bitSet[k][j] / s.n));
                    bb.append("   toggles:");
                    for (int j = 7; j >= 0; j--) bb.append(String.format(" %d", bitTog[k][j]));
                    if (tcu) o.println(bb);
                }
            }
            o.println();
        }
    }
    static double pct(double[] sorted, double p) { if (sorted.length == 0) return 0; return sorted[(int) Math.min(sorted.length - 1, Math.floor(p * sorted.length))]; }

    // ---------------------------------------------------------------- section B
    static class Fld { String name; int id; float[] z; double mean, sd; boolean bit; }

    static void addFld(List<Fld> out, String name, int id, float[] raw, boolean bit) {
        int n = raw.length; double m = 0;
        for (int i = 0; i < n; i++) m += raw[i];
        m /= n;
        double v = 0;
        for (int i = 0; i < n; i++) { double x = raw[i] - m; v += x * x; }
        double sd = Math.sqrt(v / n);
        if (sd < 1e-9) return;
        Fld f = new Fld(); f.name = name; f.id = id; f.mean = m; f.sd = sd; f.bit = bit;
        f.z = new float[n];
        for (int i = 0; i < n; i++) f.z[i] = (float) ((raw[i] - m) / sd);
        out.add(f);
    }

    static double dot(float[] a, float[] b) { double s = 0; for (int i = 0; i < a.length; i++) s += a[i] * b[i]; return s / a.length; }

    static void sectionB(PrintWriter o, Cap c) {
        o.println("B. WHAT EACH TCM FIELD MOVES WITH - " + c.name);
        o.println("   r = correlation (-1..1). 'fit' turns the raw TCM value into the other signal: other = raw * a + b.");
        o.println("   Sampled 10 times a second. Bits are numbered 0 = lowest (0x01) .. 7 = highest (0x80).");
        o.println();
        // grid: only where every ID is alive
        double step = 0.1;
        List<Double> gl = new ArrayList<Double>();
        for (double t = c.t0 + 1.0; t < c.t1; t += step) {
            boolean ok = true;
            for (Series s : c.ids.values()) { int i = s.at(t); if (i < 0 || t - s.t[i] > 0.3) { ok = false; break; } }
            if (ok) gl.add(t);
        }
        int n = gl.size();
        if (n < 200) { o.println("   (too short)"); return; }
        double[] g = new double[n];
        for (int i = 0; i < n; i++) g[i] = gl.get(i);
        List<Fld> tcu = new ArrayList<Fld>(), oth = new ArrayList<Fld>();
        for (Series s : c.ids.values()) {
            int[] idx = new int[n];
            for (int i = 0; i < n; i++) idx[i] = s.at(g[i]);
            List<Fld> dst = isTcu(s.id) ? tcu : oth;
            String p = String.format("0x%03X ", s.id);
            for (int k = 0; k < 8; k++) {
                float[] r = new float[n];
                for (int i = 0; i < n; i++) r[i] = s.b(idx[i], k);
                addFld(dst, p + "byte " + k, s.id, r, false);
            }
            for (int k = 0; k < 7; k++) {
                float[] le = new float[n], be = new float[n];
                boolean v0 = false, v1 = false;
                int a0 = s.b(idx[0], k), b0 = s.b(idx[0], k + 1);
                for (int i = 0; i < n; i++) {
                    int a = s.b(idx[i], k), b = s.b(idx[i], k + 1);
                    if (a != a0) v0 = true;
                    if (b != b0) v1 = true;
                    le[i] = a | (b << 8); be[i] = (a << 8) | b;
                }
                if (v0 && v1) {
                    addFld(dst, p + "bytes " + k + "-" + (k + 1) + " LE", s.id, le, false);
                    addFld(dst, p + "bytes " + k + "-" + (k + 1) + " BE", s.id, be, false);
                }
            }
            for (int k = 0; k < 8; k++) for (int j = 0; j < 8; j++) {
                float[] r = new float[n];
                for (int i = 0; i < n; i++) r[i] = (s.b(idx[i], k) >> j) & 1;
                addFld(dst, p + "byte " + k + " bit " + j, s.id, r, true);
            }
        }
        // derived: acceleration and rpm rate
        Series sp = c.ids.get(0x512), en = c.ids.get(0x410);
        if (sp != null && en != null) {
            float[] acc = new float[n], rr = new float[n];
            for (int i = 0; i < n; i++) {
                double t = g[i];
                acc[i] = (float) ((le16(c, 0x512, t + 0.25, 2) - le16(c, 0x512, t - 0.25, 2)) * 0.035 / 0.5);
                rr[i] = (float) ((le16(c, 0x410, t + 0.25, 5) - le16(c, 0x410, t - 0.25, 5)) / 0.5);
            }
            addFld(oth, "DERIVED acceleration (mph/s, from 0x512)", 0, acc, false);
            addFld(oth, "DERIVED engine speed rate (rpm/s, from 0x410)", 0, rr, false);
        }
        o.printf("   %d samples, %d TCM fields that change, %d fields from other modules%n%n", n, tcu.size(), oth.size());

        for (Fld f : tcu) {
            // skip 16-bit words and bits unless they tell more: printed anyway, compact
            List<String> lines = new ArrayList<String>();
            // SSM
            List<Object[]> best = new ArrayList<Object[]>();
            for (Ssm s : c.ssm.values()) {
                double br = 0, ba = 0, bb = 0, bl = 0; int bn = 0;
                for (int li = 0; li <= 4; li++) {
                    double lag = li * 0.1;
                    double sx = 0, sy = 0, sxx = 0, syy = 0, sxy = 0; int m = 0;
                    for (int i = 0; i < n; i++) {
                        int j = s.at(g[i] + lag);
                        if (j < 0 || g[i] + lag - s.t[j] > 1.5) continue;
                        double x = f.z[i] * f.sd + f.mean, y = s.v[j];
                        sx += x; sy += y; sxx += x * x; syy += y * y; sxy += x * y; m++;
                    }
                    if (m < 100) continue;
                    double vx = sxx / m - (sx / m) * (sx / m), vy = syy / m - (sy / m) * (sy / m);
                    if (vx < 1e-9 || vy < 1e-9) continue;
                    double cov = sxy / m - (sx / m) * (sy / m);
                    double r = cov / Math.sqrt(vx * vy);
                    if (Math.abs(r) > Math.abs(br)) { br = r; ba = cov / vx; bb = sy / m - ba * sx / m; bl = lag; bn = m; }
                }
                if (Math.abs(br) >= 0.6) best.add(new Object[]{Math.abs(br), String.format("TCU-read %-38s r=%+.3f  fit a=%.5g b=%.5g  (reading lags %.0f ms, %d samples)", s.name + " (" + s.units + ")", br, ba, bb, bl * 1000, bn)});
            }
            top(best, lines, 4);
            best.clear();
            for (Fld q : oth) {
                if (f.bit != q.bit && !q.name.startsWith("DERIVED")) continue; // bits with bits, numbers with numbers
                double r = dot(f.z, q.z);
                if (Math.abs(r) >= 0.6) {
                    double a = r * q.sd / f.sd, b = q.mean - a * f.mean;
                    best.add(new Object[]{Math.abs(r), String.format("CAN      %-38s r=%+.3f  fit a=%.5g b=%.5g", q.name, r, a, b)});
                }
            }
            top(best, lines, 4);
            best.clear();
            for (Fld q : tcu) {
                if (q == f || f.bit != q.bit) continue;
                if (q.name.substring(0, 12).equals(f.name.substring(0, 12))) continue; // same byte
                double r = dot(f.z, q.z);
                if (Math.abs(r) >= 0.8) best.add(new Object[]{Math.abs(r), String.format("TCM-own  %-38s r=%+.3f", q.name, r)});
            }
            top(best, lines, 3);
            o.printf("%s   (mean %.2f, sd %.2f)%n", f.name, f.mean, f.sd);
            if (lines.isEmpty()) o.println("      nothing above r=0.6");
            for (String l : lines) o.println("      " + l);
        }
        o.println();
    }
    static void top(List<Object[]> best, List<String> lines, int k) {
        Collections.sort(best, new Comparator<Object[]>() { public int compare(Object[] a, Object[] b) { return Double.compare((Double) b[0], (Double) a[0]); } });
        for (int i = 0; i < best.size() && i < k; i++) lines.add((String) best.get(i)[1]);
    }

    // ---------------------------------------------------------------- section C
    static void sectionC(PrintWriter o, Cap c, int maxLines) {
        o.println("C. TIMELINES OF THE SLOW TCM BYTES - " + c.name);
        o.println("   Each line: when the byte changed, old -> new, how long the old value lasted, and what the car was doing.");
        o.println();
        for (int id : TCU) {
            Series s = c.ids.get(id); if (s == null) continue;
            for (int k = 0; k < 8; k++) {
                int ch = 0;
                for (int i = 1; i < s.n; i++) if (s.b(i, k) != s.b(i - 1, k)) ch++;
                if (ch == 0) { o.printf("0x%03X byte %d: constant %s%n%n", id, k, hx(s.b(0, k))); continue; }
                if (ch > maxLines) { o.printf("0x%03X byte %d: %d changes (analog or counter, see sections A and B)%n%n", id, k, ch); continue; }
                o.printf("0x%03X byte %d: %d changes, starts %s%n", id, k, ch, hx(s.b(0, k)));
                int last = 0;
                for (int i = 1; i < s.n; i++) {
                    if (s.b(i, k) != s.b(i - 1, k)) {
                        o.printf("   %s  %s -> %s  (%s = %8s after %7.2f s)   %s%n", hms(s.t[i]), hx(s.b(i - 1, k)), hx(s.b(i, k)),
                                hx(s.b(i, k)), bin(s.b(i, k)), s.t[i] - s.t[last], ctx(c, s.t[i]));
                        last = i;
                    }
                }
                o.println();
            }
        }
    }
    static String bin(int v) { String b = Integer.toBinaryString(v | 0x100).substring(1); return b; }

    // ---------------------------------------------------------------- section G
    static void sectionG(PrintWriter o, Cap c) {
        o.println("G. GEAR: engine rpm per mph, grouped by the two halves of 0x420 byte 1 - " + c.name);
        Series s = c.ids.get(0x420);
        Ssm tur = c.ssm.get("Turbine Revolution Speed");
        if (s == null) return;
        Map<String, List<Double>> hiE = new TreeMap<String, List<Double>>(), loE = new TreeMap<String, List<Double>>(), full = new TreeMap<String, List<Double>>(), fullT = new TreeMap<String, List<Double>>();
        for (double t = c.t0 + 1; t < c.t1; t += 0.1) {
            int i = s.at(t); if (i < 0) continue;
            int sp = le16(c, 0x512, t, 2), rpm = le16(c, 0x410, t, 5);
            if (sp < 0 || rpm < 0) continue;
            double mph = sp * 0.035;
            if (mph < 8) continue;
            int g = s.b(i, 1);
            add(hiE, "hi " + Integer.toHexString(g >> 4), rpm / mph);
            add(loE, "lo " + Integer.toHexString(g & 15), rpm / mph);
            add(full, hx(g), rpm / mph);
            if (tur != null) { int j = tur.at(t); if (j >= 0 && t - tur.t[j] < 0.6) add(fullT, hx(g), tur.v[j] / mph); }
        }
        o.println("   engine rpm / mph (above 8 mph):");
        dump(o, hiE); dump(o, loE); dump(o, full);
        o.println("   turbine rpm (read from the TCU) / mph:");
        dump(o, fullT);
        o.println();
    }
    static void add(Map<String, List<Double>> m, String k, double v) { List<Double> l = m.get(k); if (l == null) { l = new ArrayList<Double>(); m.put(k, l); } l.add(v); }
    static void dump(PrintWriter o, Map<String, List<Double>> m) {
        for (Map.Entry<String, List<Double>> e : m.entrySet()) {
            List<Double> l = e.getValue(); Collections.sort(l);
            o.printf("      %-6s n=%6d  p10 %7.1f  median %7.1f  p90 %7.1f%n", e.getKey(), l.size(), l.get(l.size() / 10), l.get(l.size() / 2), l.get(l.size() * 9 / 10));
        }
    }

    // ---------------------------------------------------------------- section E
    static void sectionE(PrintWriter o, Cap c) {
        o.println("E. START AND END OF THE CAPTURE - " + c.name);
        for (String l : c.info) if (l.contains("MARK") || l.startsWith("#")) o.println("   info: " + l);
        o.println();
        o.println("   First and last frame of every ID:");
        for (Series s : c.ids.values())
            o.printf("   0x%03X  first %s (+%.3f s)  %016X    last %s (-%.3f s before the end)  %016X%n", s.id, hms(s.t[0]), s.t[0] - c.t0, s.d[0], hms(s.t[s.n - 1]), c.t1 - s.t[s.n - 1], s.d[s.n - 1]);
        o.println();
        for (int pass = 0; pass < 2; pass++) {
            double a = pass == 0 ? c.t0 : c.t1 - 40, b = pass == 0 ? c.t0 + 5 : c.t1;
            o.println(pass == 0 ? "   Every TCM payload change in the first 5 s:" : "   Every TCM payload change in the last 40 s (counter bytes hidden):");
            for (int id : TCU) {
                Series s = c.ids.get(id); if (s == null) continue;
                long mask = id == 0x421 ? ~(0xFFL << (56 - 8 * 3)) : id == 0x422 ? ~(0xC0L << (56 - 8 * 4)) : ~0L;
                int lines = 0;
                int i0 = Math.max(0, s.at(a));
                o.printf("   0x%03X starts %016X at %s%n", id, s.d[i0], hms(s.t[i0]));
                for (int i = i0 + 1; i < s.n && s.t[i] <= b; i++) {
                    if ((s.d[i] & mask) != (s.d[i - 1] & mask)) {
                        if (++lines > 150) { o.println("      ... more"); break; }
                        o.printf("      %s  %016X   %s%n", hms(s.t[i]), s.d[i], ctx(c, s.t[i]));
                    }
                }
            }
            o.println();
        }
    }

    public static void main(String[] a) throws Exception {
        File outDir = new File(a[0]);
        outDir.mkdirs();
        Map<String, BitSet> allVals = new TreeMap<String, BitSet>();
        for (int i = 1; i < a.length; i++) {
            File f = new File(a[i]);
            long t = System.currentTimeMillis();
            Cap c = load(f);
            System.out.printf("%s: %d frames, %d SSM params, loaded in %d ms%n", c.name, c.frames, c.ssm.size(), System.currentTimeMillis() - t);
            PrintWriter o = new PrintWriter(new File(outDir, c.name + ".A-bytes.txt"), "UTF-8");
            sectionA(o, c, allVals); o.close();
            o = new PrintWriter(new File(outDir, c.name + ".B-moves-with.txt"), "UTF-8");
            sectionB(o, c); o.close();
            o = new PrintWriter(new File(outDir, c.name + ".C-timelines.txt"), "UTF-8");
            sectionC(o, c, 600); sectionG(o, c); o.close();
            o = new PrintWriter(new File(outDir, c.name + ".E-start-end.txt"), "UTF-8");
            sectionE(o, c); o.close();
            System.out.printf("   done in %d ms%n", System.currentTimeMillis() - t);
        }
        PrintWriter o = new PrintWriter(new File(outDir, "ALL-values-seen.txt"), "UTF-8");
        o.println("Every value each TCM byte took, over all captures analysed:");
        for (Map.Entry<String, BitSet> e : allVals.entrySet()) {
            BitSet bs = e.getValue();
            StringBuilder sb = new StringBuilder();
            if (bs.cardinality() > 40) sb.append(bs.cardinality()).append(" values ").append(hx(bs.nextSetBit(0))).append("..").append(hx(bs.length() - 1));
            else for (int v = bs.nextSetBit(0); v >= 0; v = bs.nextSetBit(v + 1)) sb.append(hx(v)).append(' ');
            o.println(e.getKey() + ": " + sb);
        }
        o.close();
    }
}
