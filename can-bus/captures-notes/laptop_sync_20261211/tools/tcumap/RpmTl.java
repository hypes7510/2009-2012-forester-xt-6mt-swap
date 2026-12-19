import java.io.*;

/** Offline file reader only. rpm (0x410 b5-6 LE), 0x422 b0 and SSM engine speed every N seconds.  java -cp classes RpmTl <capture.log> [stepSec] */
public class RpmTl {
    public static void main(String[] a) throws Exception {
        TcuMap.Cap c = TcuMap.load(new File(a[0]));
        double step = a.length > 1 ? Double.parseDouble(a[1]) : 5;
        TcuMap.Ssm es = c.ssm.get("Engine Speed");
        for (double t = c.t0; t <= c.t1; t += step) {
            int lo = TcuMap.by(c, 0x410, t, 5), hi = TcuMap.by(c, 0x410, t, 6);
            int i = es == null ? -1 : es.at(t);
            System.out.printf("%s +%6.1f s  0x410 rpm %5d   SSM engine speed %s   0x422 b0 %02X   0x410 %s%n", TcuMap.hms(t), t - c.t0,
                    lo < 0 ? -1 : (hi << 8) | lo, i < 0 ? "-" : String.format("%.0f", es.v[i]), TcuMap.by(c, 0x422, t, 0),
                    c.ids.get(0x410).at(t) < 0 ? "-" : String.format("%016X", c.ids.get(0x410).d[c.ids.get(0x410).at(t)]));
        }
    }
}
