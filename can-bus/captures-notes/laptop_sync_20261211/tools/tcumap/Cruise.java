import java.io.*;
import java.util.*;

/** Every change of any cruise column in RomRaider / data-log CSVs (header lines may repeat). Reads files only. */
public class Cruise {
    public static void main(String[] a) throws Exception {
        for (String fn : a) {
            BufferedReader r = new BufferedReader(new FileReader(fn));
            String[] h = null;
            Map<String, String> prev = new HashMap<String, String>();
            Map<String, Integer> changes = new TreeMap<String, Integer>();
            int rows = 0, printed = 0;
            String line;
            System.out.println("== " + new File(fn).getName());
            while ((line = r.readLine()) != null) {
                String[] f = line.split(",", -1);
                if (f.length > 0 && f[0].startsWith("Time")) { h = f; continue; }
                if (h == null) continue;
                rows++;
                int tc = 0, sc = -1, pc = -1, bc = -1;
                for (int i = 0; i < h.length; i++) {
                    if (sc < 0 && h[i].contains("Vehicle Speed")) sc = i;
                    if (pc < 0 && h[i].startsWith("Accelerator Pedal")) pc = i;
                    if (bc < 0 && h[i].contains("Stop Light")) bc = i;
                }
                for (int i = 0; i < h.length && i < f.length; i++) {
                    if (!h[i].toLowerCase().contains("cruise")) continue;
                    String v = f[i].trim();
                    if (v.isEmpty()) continue;
                    String p = prev.get(h[i]);
                    if (!v.equals(p)) {
                        Integer n = changes.get(h[i]);
                        changes.put(h[i], n == null ? 1 : n + 1);
                        if (p != null && printed < 60) {
                            printed++;
                            System.out.println("   t=" + f[tc] + "  " + h[i] + ": " + p + " -> " + v
                                    + (sc >= 0 && sc < f.length ? "   speed " + f[sc] : "")
                                    + (pc >= 0 && pc < f.length ? "   pedal " + f[pc] : "")
                                    + (bc >= 0 && bc < f.length ? "   brake " + f[bc] : ""));
                        }
                        prev.put(h[i], v);
                    }
                }
            }
            r.close();
            System.out.println("   rows " + rows + "; changes per column (first value counts as 1): " + changes);
        }
    }
}
