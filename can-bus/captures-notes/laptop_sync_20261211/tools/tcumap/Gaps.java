import java.io.*;

/** Bus silences (key-off / key-on inside a capture) and the 123 s flag state after each key-on. Reads files only. */
public class Gaps {
    public static void main(String[] a) throws Exception {
        for (String fn : a) {
            TcuMap.Cap c = TcuMap.load(new File(fn));
            TcuMap.Series s = c.ids.get(0x410);
            System.out.println("=== " + c.name + "  first frame " + TcuMap.hms(c.t0) + "  last " + TcuMap.hms(c.t1));
            if (s == null) { System.out.println("   no 0x410"); continue; }
            java.util.List<double[]> on = new java.util.ArrayList<double[]>();
            on.add(new double[] { s.t[0], -1 });
            for (int i = 1; i < s.n; i++) {
                double gap = s.t[i] - s.t[i - 1];
                if (gap > 1.0) {
                    System.out.printf("   bus silent %.1f s: %s -> %s%n", gap, TcuMap.hms(s.t[i - 1]), TcuMap.hms(s.t[i]));
                    on.add(new double[] { s.t[i], gap });
                }
            }
            for (double[] k : on) {
                int i = s.at(k[0]);
                int flag = (s.b(i, 7) >> 5) & 1;
                // when does the flag clear?
                double clr = -1;
                for (int j = i; j < s.n && s.t[j] < k[0] + 200; j++) if (((s.b(j, 7) >> 5) & 1) == 0) { clr = s.t[j] - k[0]; break; }
                TcuMap.Series t420 = c.ids.get(0x420), t421 = c.ids.get(0x421);
                int i420 = t420 == null ? -1 : t420.at(k[0] + 0.2), i421 = t421 == null ? -1 : t421.at(k[0] + 0.2);
                System.out.printf("   bus up at %s%s: ECM 123 s flag at first frame = %d, clears after %s;  TCM 0.2 s in: 0x420 b2=%s 0x421 b5=%s%n",
                        TcuMap.hms(k[0]), k[1] < 0 ? " (start of capture)" : String.format(" after %.1f s off", k[1]), flag,
                        clr < 0 ? "never (200 s)" : String.format("%.2f s", clr),
                        i420 < 0 ? "--" : TcuMap.hx(t420.b(i420, 2)), i421 < 0 ? "--" : TcuMap.hx(t421.b(i421, 5)));
            }
        }
    }
}
