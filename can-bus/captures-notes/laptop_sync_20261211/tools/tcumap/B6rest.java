import java.io.*;
import java.util.*;

/** 0x420 byte 6 at a standstill: against the brake bit (0x512 b4 bit4), engine running and lever. Reads files only. */
public class B6rest {
    public static void main(String[] a) throws Exception {
        for (String fn : a) {
            TcuMap.Cap c = TcuMap.load(new File(fn));
            TcuMap.Series s = c.ids.get(0x420);
            if (s == null) continue;
            TreeMap<String, int[]> h = new TreeMap<String, int[]>();   // key -> {n, sum, min, max}
            int onEv = 0, onDown = 0, offEv = 0, offUp = 0;
            int prevBrk = -1;
            for (int i = 0; i < s.n; i += 10) {
                double t = s.t[i];
                if (t - c.t0 < 8) continue;                       // key-on settling
                int sp = TcuMap.le16(c, 0x512, t, 2);
                if (sp != 0) { prevBrk = -1; continue; }
                int rpm = TcuMap.le16(c, 0x410, t, 5);
                int brk = (TcuMap.by(c, 0x512, t, 4) & 0x10) != 0 ? 1 : 0;
                int lv = TcuMap.by(c, 0x422, t, 2);
                int v = (byte) s.b(i, 6);
                String k = (rpm > 400 ? "run " : "off ") + TcuMap.rangeName(lv) + (brk == 1 ? " BRAKE" : " -    ");
                int[] q = h.get(k);
                if (q == null) { q = new int[] { 0, 0, 999, -999 }; h.put(k, q); }
                q[0]++; q[1] += v; q[2] = Math.min(q[2], v); q[3] = Math.max(q[3], v);
                if (prevBrk >= 0 && brk != prevBrk) {
                    // value 0.1 s before the brake change against 2.5 s after it (still at rest, brake unchanged)
                    int j = s.at(t + 2.5);
                    int spL = TcuMap.le16(c, 0x512, t + 2.5, 2);
                    int brL = (TcuMap.by(c, 0x512, t + 2.5, 4) & 0x10) != 0 ? 1 : 0;
                    int rp2 = TcuMap.le16(c, 0x410, t + 2.5, 5);
                    if (j > 0 && spL == 0 && brL == brk && (rp2 > 400) == (rpm > 400) && TcuMap.by(c, 0x422, t + 2.5, 2) == lv) {
                        int d = (byte) s.b(j, 6) - (byte) s.b(Math.max(0, i - 10), 6);
                        if (brk == 1) { onEv++; if (d < 0) onDown++; } else { offEv++; if (d > 0) offUp++; }
                    }
                }
                prevBrk = brk;
            }
            System.out.println("=== " + c.name);
            for (Map.Entry<String, int[]> e : h.entrySet()) {
                int[] q = e.getValue();
                System.out.printf("   %-16s %6.0f s   mean %+6.1f   min %+d max %+d%n", e.getKey(), q[0] * 0.1, q[1] / (double) q[0], q[2], q[3]);
            }
            System.out.printf("   brake pressed at rest: %d times, byte 6 lower 2.5 s later in %d.   brake released: %d times, higher in %d.%n", onEv, onDown, offEv, offUp);
        }
    }
}
