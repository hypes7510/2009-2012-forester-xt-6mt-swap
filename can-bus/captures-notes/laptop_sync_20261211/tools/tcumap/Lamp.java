import java.io.*;

/**
 * Offline file reader only. Every change of 0x422 byte 0 (lamp byte), with engine rpm (0x410 b5-6 LE),
 * lever (0x422 b2), ATF (0x422 b5 - 50) and time since the first frame. Also rpm at start and end.
 *   java -cp classes Lamp <capture.log> [more.log ...]
 */
public class Lamp {
    static int rpm(TcuMap.Cap c, double t) {
        int lo = TcuMap.by(c, 0x410, t, 5), hi = TcuMap.by(c, 0x410, t, 6);
        return lo < 0 ? -1 : (hi << 8) | lo;
    }
    public static void main(String[] a) throws Exception {
        for (String f : a) {
            TcuMap.Cap c = TcuMap.load(new File(f));
            TcuMap.Series s = c.ids.get(0x422);
            System.out.printf("%n%s  (%.0f s)%n", c.name, c.t1 - c.t0);
            if (s == null) { System.out.println("   no 0x422"); continue; }
            int maxRpm = 0; for (double t = c.t0; t < c.t1; t += 0.5) maxRpm = Math.max(maxRpm, rpm(c, t));
            System.out.printf("   max rpm %d%n", maxRpm);
            System.out.printf("   %s +%7.2f s  b0=%02X  rpm %5d  lever %02X  ATF %d C%n", TcuMap.hms(s.t[0]), s.t[0] - c.t0, s.b(0, 0), rpm(c, s.t[0]), s.b(0, 2), s.b(0, 5) - 50);
            for (int i = 1; i < s.n; i++) if (s.b(i, 0) != s.b(i - 1, 0))
                System.out.printf("   %s +%7.2f s  b0=%02X  rpm %5d  lever %02X  ATF %d C%n", TcuMap.hms(s.t[i]), s.t[i] - c.t0, s.b(i, 0), rpm(c, s.t[i]), s.b(i, 2), s.b(i, 5) - 50);
        }
    }
}
