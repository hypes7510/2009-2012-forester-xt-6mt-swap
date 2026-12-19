import com.romraider.logger.ecu.ui.viewer.LogData;
import com.romraider.logger.ecu.ui.viewer.LogFileLoader;
import com.romraider.logger.ecu.ui.viewer.O2Analysis;
import java.io.File;
import java.util.*;

/**
 * For each rear-O2 voltage band: what AFR the front wideband read at the same moment (shifted by the
 * measured delay). Shows how well (or badly) the rear voltage predicts AFR. Reads files only.
 */
public class RearFit {
    public static void main(String[] a) throws Exception {
        List<double[]> all = new ArrayList<double[]>();
        for (String fn : a) {
            LogData d = LogFileLoader.load(new File(fn));
            LogData.Channel rear = d.find("Rear O2 Sensor"), af = d.find("A/F Sensor #1"), rpm = d.find("Engine Speed");
            O2Analysis.Result r = O2Analysis.compute(rear, af, rpm, null, Double.NEGATIVE_INFINITY, Double.POSITIVE_INFINITY, Double.NaN);
            System.out.printf("%s: %d samples, delay %.1f s, r %.2f, curve crosses 0.45 V at AFR %.2f%n",
                    new File(fn).getName(), r.samples, r.lagSec, r.r, r.switchAfr);
            for (int i = 0; i < r.samples; i++) all.add(new double[] { r.rearV[i], r.afr[i] });
        }
        System.out.println();
        System.out.println("All logs together: " + all.size() + " samples (0.1 s grid, engine running)");
        System.out.println(" rear volts     n    AFR 10%   25%  median   75%   90%");
        double[] edges = { 0.0, 0.10, 0.15, 0.20, 0.30, 0.40, 0.50, 0.60, 0.70, 0.75, 0.80, 0.85, 1.2 };
        for (int b = 0; b + 1 < edges.length; b++) {
            List<Double> v = new ArrayList<Double>();
            for (double[] p : all) if (p[0] >= edges[b] && p[0] < edges[b + 1]) v.add(p[1]);
            if (v.size() < 20) { System.out.printf(" %.2f-%.2f  %5d   (too few)%n", edges[b], edges[b + 1], v.size()); continue; }
            Collections.sort(v);
            System.out.printf(" %.2f-%.2f  %5d   %6.2f %6.2f %6.2f %6.2f %6.2f%n", edges[b], edges[b + 1], v.size(),
                    q(v, .10), q(v, .25), q(v, .5), q(v, .75), q(v, .90));
        }
    }
    static double q(List<Double> v, double p) { return v.get(Math.min(v.size() - 1, (int) (p * v.size()))); }
}
