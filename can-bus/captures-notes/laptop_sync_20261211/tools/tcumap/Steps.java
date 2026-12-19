import java.io.*;
import java.util.*;

/** Every bit on the bus that changes rarely (1..maxT changes in the capture), with the times it changed. Reads files only. */
public class Steps {
    public static void main(String[] a) throws Exception {
        TcuMap.Cap c = TcuMap.load(new File(a[0]));
        int maxT = a.length > 1 ? Integer.parseInt(a[1]) : 40;
        double from = a.length > 2 ? Double.parseDouble(a[2]) : 0, to = a.length > 3 ? Double.parseDouble(a[3]) : 1e12;
        System.out.println("Capture " + c.name + "  bits with 1.." + maxT + " changes" + (from > 0 ? " between epoch " + from + " and " + to : ""));
        TreeMap<Double, String> all = new TreeMap<Double, String>();
        for (TcuMap.Series s : c.ids.values()) {
            if (s.id >= 0x7E0 && s.id <= 0x7EF) continue;
            for (int k = 0; k < 8; k++)
                for (int bit = 7; bit >= 0; bit--) {
                    List<Double> ts = new ArrayList<Double>();
                    List<Integer> to1 = new ArrayList<Integer>();
                    int prev = -1;
                    for (int i = 0; i < s.n; i++) {
                        if (s.t[i] < from || s.t[i] > to) continue;
                        int v = (s.b(i, k) >> bit) & 1;
                        if (prev >= 0 && v != prev) { ts.add(s.t[i]); to1.add(v); }
                        prev = v;
                    }
                    if (ts.isEmpty() || ts.size() > maxT) continue;
                    for (int j = 0; j < ts.size(); j++) {
                        double t = ts.get(j);
                        double hold = j + 1 < ts.size() ? ts.get(j + 1) - t : -1;
                        String key = String.format("0x%03X b%d bit%d -> %d", s.id, k, bit, to1.get(j))
                                + (hold >= 0 ? String.format("  (held %.2f s)", hold) : "  (to end)");
                        double tt = t;
                        while (all.containsKey(tt)) tt = Math.nextUp(tt);   // 1e-7 is below one step at epoch size
                        all.put(tt, key);
                    }
                }
        }
        for (Map.Entry<Double, String> e : all.entrySet())
            System.out.println("   " + TcuMap.hms(e.getKey()) + "  " + e.getValue());
    }
}
