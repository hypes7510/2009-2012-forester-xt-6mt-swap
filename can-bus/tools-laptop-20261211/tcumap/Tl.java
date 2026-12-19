import java.io.*;
import java.util.*;

/** Timeline of chosen bytes: java Tl <capture.log> <maxLines> <id:byte[:mask]> ...   (reads files only) */
public class Tl {
    public static void main(String[] a) throws Exception {
        TcuMap.Cap c = TcuMap.load(new File(a[0]));
        int max = Integer.parseInt(a[1]);
        for (int q = 2; q < a.length; q++) {
            String[] p = a[q].split(":");
            int id = Integer.parseInt(p[0], 16), k = Integer.parseInt(p[1]);
            int mask = p.length > 2 ? Integer.parseInt(p[2], 16) : 0xFF;
            TcuMap.Series s = c.ids.get(id);
            if (s == null) { System.out.println("no id " + p[0]); continue; }
            System.out.printf("%s 0x%03X byte %d mask %02X starts %02X at %s%n", c.name, id, k, mask, s.b(0, k) & mask, TcuMap.hms(s.t[0]));
            int lines = 0, last = 0;
            for (int i = 1; i < s.n; i++) {
                if ((s.b(i, k) & mask) != (s.b(i - 1, k) & mask)) {
                    if (++lines > max) { System.out.println("   ... more"); break; }
                    if (c.ids.get(0x420) == null) {   // capture without the TCM on the bus
                        System.out.printf("   %s  (+%7.2f s from start)  %02X -> %02X after %8.2f s   payload %016X%n", TcuMap.hms(s.t[i]), s.t[i] - c.t0,
                                s.b(i - 1, k) & mask, s.b(i, k) & mask, s.t[i] - s.t[last], s.d[i]);
                        last = i;
                        continue;
                    }
                    System.out.printf("   %s  %02X -> %02X after %8.2f s   %s   420=%016X 421.b5=%02X%n", TcuMap.hms(s.t[i]), s.b(i - 1, k) & mask, s.b(i, k) & mask,
                            s.t[i] - s.t[last], TcuMap.ctx(c, s.t[i]), c.ids.get(0x420).d[Math.max(0, c.ids.get(0x420).at(s.t[i]))], TcuMap.by(c, 0x421, s.t[i], 5));
                    last = i;
                }
            }
        }
    }
}
