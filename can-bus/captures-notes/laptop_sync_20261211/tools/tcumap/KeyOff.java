import java.io.*;
import java.util.*;

/** At every key-off (the whole bus going silent for > 1 s, or before the capture's end): the order in which IDs stop. Reads files only. */
public class KeyOff {
    public static void main(String[] a) throws Exception {
        for (String fn : a) {
            TcuMap.Cap c = TcuMap.load(new File(fn));
            // merge all timestamps to find silences
            int total = 0;
            for (TcuMap.Series s : c.ids.values()) total += s.n;
            double[] all = new double[total];
            int k = 0;
            for (TcuMap.Series s : c.ids.values()) { System.arraycopy(s.t, 0, all, k, s.n); k += s.n; }
            Arrays.sort(all);
            List<Double> ends = new ArrayList<Double>();
            for (int i = 1; i < all.length; i++) if (all[i] - all[i - 1] > 1.0) ends.add(all[i - 1]);
            // a bus that stopped before the capture was stopped
            String last = c.info.isEmpty() ? "" : c.info.get(c.info.size() - 1);
            ends.add(all[all.length - 1]);
            System.out.println("=== " + c.name + "  (" + ends.size() + " stop(s); the last one may just be the capture being stopped)");
            for (double end : ends) {
                TreeMap<Double, String> order = new TreeMap<Double, String>();
                for (TcuMap.Series s : c.ids.values()) {
                    int i = s.at(end + 0.0005);
                    if (i < 0 || s.t[i] < end - 3.0) continue;   // not alive in the last 3 s
                    double d = s.t[i] - end;
                    while (order.containsKey(d)) d -= 1e-9;
                    order.put(d, String.format("0x%03X", s.id));
                }
                StringBuilder sb = new StringBuilder("   bus stop at " + TcuMap.hms(end) + ":  ");
                for (Map.Entry<Double, String> e : order.entrySet()) sb.append(e.getValue()).append(String.format(" %+.0f ms  ", e.getKey() * 1000));
                System.out.println(sb);
            }
        }
    }
}
