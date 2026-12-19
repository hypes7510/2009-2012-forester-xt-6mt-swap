import java.io.*;
import java.util.*;

/**
 * Offline file reader only. For every TCM torque-down event (0x421 byte 1 != 0) prints the ECM's
 * 0x411 / 0x412 bytes before, during and after, to see whether the ECM answers the request.
 *   java -cp classes TqDown <capture.log> [maxEvents]
 */
public class TqDown {
    public static void main(String[] a) throws Exception {
        TcuMap.Cap c = TcuMap.load(new File(a[0]));
        int max = a.length > 1 ? Integer.parseInt(a[1]) : 25;
        TcuMap.Series s421 = c.ids.get(0x421), s411 = c.ids.get(0x411), s412 = c.ids.get(0x412), s420 = c.ids.get(0x420);
        System.out.println(c.name + "  (0x411 and 0x412 payloads; '>' = inside the torque-down event)");
        int ev = 0, i = 1;
        // per-byte change counters: inside events vs a matched window just before
        int[][] chg = new int[2][16];
        int evTotal = 0;
        while (i < s421.n) {
            if (s421.b(i, 1) != 0 && s421.b(i - 1, 1) == 0) {
                int j = i; while (j < s421.n && s421.b(j, 1) != 0) j++;
                double ts = s421.t[i], te = s421.t[j - 1];
                evTotal++;
                // compare each byte of 0x411/0x412 at 100 ms before vs the middle of the event
                double mid = (ts + te) / 2;
                for (int k = 0; k < 8; k++) {
                    if (TcuMap.by(c, 0x411, ts - 0.1, k) != TcuMap.by(c, 0x411, mid, k)) chg[0][k]++;
                    if (TcuMap.by(c, 0x412, ts - 0.1, k) != TcuMap.by(c, 0x412, mid, k)) chg[0][8 + k]++;
                    if (TcuMap.by(c, 0x411, ts - 0.6, k) != TcuMap.by(c, 0x411, ts - 0.5 + (te - ts) / 2, k)) chg[1][k]++;
                    if (TcuMap.by(c, 0x412, ts - 0.6, k) != TcuMap.by(c, 0x412, ts - 0.5 + (te - ts) / 2, k)) chg[1][8 + k]++;
                }
                if (ev++ < max) {
                    System.out.printf("%n event %s  %.2f s  0x421 b1=%02X  0x420=%016X%n", TcuMap.hms(ts), te - ts, s421.b(i, 1),
                            s420.d[Math.max(0, s420.at(ts))]);
                    for (double t = ts - 0.1; t <= te + 0.15; t += 0.05) {
                        System.out.printf("   %s %s 411=%016X 412=%016X  421b0b1=%02X %02X%n", TcuMap.hms(t), (t >= ts && t <= te) ? ">" : " ",
                                s411.d[Math.max(0, s411.at(t))], s412.d[Math.max(0, s412.at(t))],
                                TcuMap.by(c, 0x421, t, 0), TcuMap.by(c, 0x421, t, 1));
                    }
                }
                i = j;
            } else i++;
        }
        System.out.println();
        System.out.println("events: " + evTotal + ". How often each ECM byte differs between 100 ms before and the event middle,");
        System.out.println("vs. the same comparison shifted 0.5 s earlier (no event) as a baseline:");
        for (int k = 0; k < 8; k++) System.out.printf("   0x411 byte %d: event %3d   baseline %3d%n", k, chg[0][k], chg[1][k]);
        for (int k = 0; k < 8; k++) System.out.printf("   0x412 byte %d: event %3d   baseline %3d%n", k, chg[0][8 + k], chg[1][8 + k]);
    }
}
