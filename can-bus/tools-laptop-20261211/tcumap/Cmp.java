import java.io.*;
import java.util.*;

/**
 * Offline file reader only. Compares two candump captures over the same window
 * (seconds counted from the first data frame of each capture).
 *
 *   java -cp classes Cmp <A.log> <B.log> <fromSec> <toSec>
 *
 * Prints, for every CAN ID: frame counts, and every bit whose "share of frames with the
 * bit set" differs between A and B, plus the value lists of bytes that differ.
 */
public class Cmp {
    static class Cap {
        String name;
        double t0 = -1, tLast;
        TreeMap<Integer, long[]> n = new TreeMap<Integer, long[]>();            // id -> {count}
        TreeMap<Integer, long[][]> hist = new TreeMap<Integer, long[][]>();     // id -> [8][256]
        TreeMap<Integer, double[]> firstLast = new TreeMap<Integer, double[]>(); // id -> {first,last} (whole file)
        long errFrames;
    }

    static Cap load(String path, double from, double to) throws IOException {
        Cap c = new Cap();
        c.name = new File(path).getName().replace(".log", "");
        BufferedReader r = new BufferedReader(new FileReader(path), 1 << 20);
        String line;
        while ((line = r.readLine()) != null) {
            int p = line.indexOf(')');
            int h = line.indexOf('#');
            if (p < 0 || h < 0) continue;
            double t = Double.parseDouble(line.substring(1, p));
            int sp = line.lastIndexOf(' ', h);
            String ids = line.substring(sp + 1, h);
            if (ids.length() > 3) { c.errFrames++; continue; }
            int id = Integer.parseInt(ids, 16);
            if (c.t0 < 0) c.t0 = t;
            c.tLast = t;
            double[] fl = c.firstLast.get(id);
            if (fl == null) { fl = new double[] { t, t }; c.firstLast.put(id, fl); }
            fl[1] = t;
            double rel = t - c.t0;
            if (rel < from || rel >= to) continue;
            long[] cnt = c.n.get(id);
            if (cnt == null) { cnt = new long[1]; c.n.put(id, cnt); c.hist.put(id, new long[8][256]); }
            cnt[0]++;
            long[][] hh = c.hist.get(id);
            String d = line.substring(h + 1).trim();
            int len = Math.min(8, d.length() / 2);
            for (int k = 0; k < len; k++) hh[k][Integer.parseInt(d.substring(2 * k, 2 * k + 2), 16)]++;
        }
        r.close();
        return c;
    }

    static String vals(long[] h, long total) {
        List<int[]> l = new ArrayList<int[]>();
        for (int v = 0; v < 256; v++) if (h[v] > 0) l.add(new int[] { v, (int) Math.min(Integer.MAX_VALUE, h[v]) });
        Collections.sort(l, new Comparator<int[]>() { public int compare(int[] a, int[] b) { return b[1] - a[1]; } });
        StringBuilder sb = new StringBuilder();
        int shown = 0;
        for (int[] e : l) {
            if (shown == 8) { sb.append(" ... (" + l.size() + " values)"); break; }
            sb.append(String.format(" %02X=%.1f%%", e[0], 100.0 * e[1] / total));
            shown++;
        }
        return sb.toString();
    }

    public static void main(String[] a) throws Exception {
        double from = Double.parseDouble(a[2]), to = Double.parseDouble(a[3]);
        Cap A = load(a[0], from, to), B = load(a[1], from, to);
        System.out.println("COMPARE  A = " + A.name + "   B = " + B.name);
        System.out.printf("window %.0f..%.0f s after the first frame of each capture%n", from, to);
        System.out.printf("A: whole file %.1f s, error frames %d     B: whole file %.1f s, error frames %d%n%n",
                A.tLast - A.t0, A.errFrames, B.tLast - B.t0, B.errFrames);
        TreeSet<Integer> ids = new TreeSet<Integer>();
        ids.addAll(A.firstLast.keySet());
        ids.addAll(B.firstLast.keySet());
        for (int id : ids) {
            long na = A.n.containsKey(id) ? A.n.get(id)[0] : 0, nb = B.n.containsKey(id) ? B.n.get(id)[0] : 0;
            String fa = A.firstLast.containsKey(id) ? String.format("first +%.3f s", A.firstLast.get(id)[0] - A.t0) : "ABSENT";
            String fb = B.firstLast.containsKey(id) ? String.format("first +%.3f s", B.firstLast.get(id)[0] - B.t0) : "ABSENT";
            System.out.printf("0x%03X   A: %d frames (%.2f/s, %s)   B: %d frames (%.2f/s, %s)%n", id,
                    na, na / (to - from), fa, nb, nb / (to - from), fb);
            if (na == 0 || nb == 0) { System.out.println("        only in one capture\n"); continue; }
            long[][] ha = A.hist.get(id), hb = B.hist.get(id);
            boolean any = false;
            for (int k = 0; k < 8; k++) {
                StringBuilder bits = new StringBuilder();
                for (int b = 7; b >= 0; b--) {
                    long sa = 0, sb = 0;
                    for (int v = 0; v < 256; v++) if (((v >> b) & 1) == 1) { sa += ha[k][v]; sb += hb[k][v]; }
                    double pa = 100.0 * sa / na, pb = 100.0 * sb / nb;
                    if (Math.abs(pa - pb) >= 1.0) bits.append(String.format("  bit%d %.1f%% -> %.1f%%", b, pa, pb));
                }
                boolean setsDiffer = false;
                for (int v = 0; v < 256; v++) if ((ha[k][v] > 0) != (hb[k][v] > 0)) setsDiffer = true;
                if (bits.length() > 0 || setsDiffer) {
                    any = true;
                    System.out.println("        byte " + k + (bits.length() > 0 ? "  share of frames with bit set, A -> B:" + bits : "  (same bit shares, different value lists)"));
                    System.out.println("            A:" + vals(ha[k], na));
                    System.out.println("            B:" + vals(hb[k], nb));
                }
            }
            if (!any) System.out.println("        no difference");
            System.out.println();
        }
    }
}
