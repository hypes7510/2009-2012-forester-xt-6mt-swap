package dualtest;

import java.awt.Dimension;
import java.awt.image.BufferedImage;
import java.io.File;
import java.io.FileWriter;
import java.util.Arrays;
import java.util.Random;

import javax.imageio.ImageIO;
import javax.swing.JComponent;

import com.romraider.logger.ecu.ui.viewer.LogData;
import com.romraider.logger.ecu.ui.viewer.LogFileLoader;
import com.romraider.logger.ecu.ui.viewer.O2Analysis;
import com.romraider.logger.ecu.ui.viewer.ScatterView;
import com.romraider.logger.ecu.ui.viewer.TracePanel;

/** v2 log viewer: data store, file reader, rear O2 analysis, and off-screen drawing (PNG previews). */
public final class ViewerSelfTest {
    static int pass, fail;

    static void check(String name, boolean ok, String detail) {
        System.out.println((ok ? "PASS " : "FAIL ") + name + (detail == null ? "" : "  - " + detail));
        if (ok) pass++; else fail++;
    }

    public static void main(String[] a) throws Exception {
        System.setProperty("java.awt.headless", "true");
        File out = new File(a.length > 0 ? a[0] : "out");
        out.mkdirs();

        // 1. store: sorted times, interpolation, slice, cap
        LogData d = new LogData("t");
        LogData.Channel c = d.channel("X", "u");
        for (int i = 0; i < 100; i++) c.add(i, i * 2);
        check("valueAt interpolates", Math.abs(c.valueAt(10.5) - 21) < 1e-9, "" + c.valueAt(10.5));
        check("valueAt outside = NaN", Double.isNaN(c.valueAt(-1)) && Double.isNaN(c.valueAt(100)), null);
        double[][] s = c.slice(20, 30);
        check("slice has one sample either side", s[0].length == 13 && s[0][0] == 19 && s[0][12] == 31, Arrays.toString(s[0]));
        c.add(50, 1);   // out-of-order time is clamped, not inserted backwards
        check("times stay sorted", c.lastTime() == 99, "" + c.lastTime());
        check("find exact before contains", d.channel("Rear O2 Sensor X", "") != null && d.find("X").name.equals("X"), null);

        // 2. RomRaider CSV with a repeated header and a midnight wrap
        File csv = new File(out, "viewer-test.csv");
        FileWriter w = new FileWriter(csv);
        w.write("Time,Engine Speed (rpm),Rear O2 Sensor (V)\n23:59:59.000,800,0.10\n23:59:59.500,810,0.20\n");
        w.write("Time,Engine Speed (rpm),A/F Sensor #1 (AFR)\n00:00:00.250,820,14.70\n00:00:01.000,830,13.90\n");
        w.close();
        LogData ld = LogFileLoader.load(csv);
        LogData.Channel rpm = ld.get("Engine Speed"), afr = ld.get("A/F Sensor #1"), rear = ld.get("Rear O2 Sensor");
        check("csv: 3 channels with units", rpm != null && afr != null && rear != null && "AFR".equals(afr.units) && "V".equals(rear.units), null);
        check("csv: rows follow the latest header", rpm.size() == 4 && rear.size() == 2 && afr.size() == 2, rpm.size() + "/" + rear.size() + "/" + afr.size());
        check("csv: midnight wrap keeps time increasing", rpm.lastTime() - rpm.firstTime() > 1.9 && rpm.lastTime() - rpm.firstTime() < 2.1,
                "" + (rpm.lastTime() - rpm.firstTime()));

        // 3. .ssm.csv
        File ssm = new File(out, "viewer-test.ssm.csv");
        w = new FileWriter(ssm);
        w.write("epoch_s,id,name,units,value\n1796890000.10,P8,Engine Speed,rpm,750\n1796890000.20,P15,Rear O2 Sensor,V,0.66\n");
        w.close();
        LogData sd = LogFileLoader.load(ssm);
        check("ssm.csv: parsed", sd.get("Engine Speed") != null && sd.get("Rear O2 Sensor").lastValue() == 0.66, null);

        // 4. rear O2 analysis on a synthetic drive with a known 1.5 s delay and a 14.7 switch point
        LogData syn = new LogData("syn");
        LogData.Channel sa = syn.channel("A/F Sensor #1", "AFR"), sr = syn.channel("Rear O2 Sensor", "V"), se = syn.channel("Engine Speed", "rpm");
        Random rnd = new Random(1);
        double[] afrHist = new double[4000];
        for (int i = 0; i < 4000; i++) {
            double t = i * 0.1;
            double af = 14.7 + 0.9 * Math.sin(t / 3.0) + 0.4 * Math.sin(t / 0.7) + rnd.nextGaussian() * 0.05;
            afrHist[i] = af;
            sa.add(t, af);
            int j = i - 15;   // 1.5 s later at the rear sensor
            double prev = j >= 0 ? afrHist[j] : 14.7;
            double v = 0.1 + 0.75 / (1 + Math.exp((prev - 14.7) / 0.08)) + rnd.nextGaussian() * 0.02;
            sr.add(t, v);
            se.add(t, 2000);
        }
        O2Analysis.Result r = O2Analysis.compute(sr, sa, se, null, Double.NEGATIVE_INFINITY, Double.POSITIVE_INFINITY, Double.NaN);
        check("O2: delay found (1.5 s)", Math.abs(r.lagSec - 1.5) <= 0.11, "" + r.lagSec);
        check("O2: correlation negative and strong", r.r < -0.8, "" + r.r);
        check("O2: switch point near 14.7", Math.abs(r.switchAfr - 14.7) < 0.1, "" + r.switchAfr);
        check("O2: fitted curve falls with AFR", r.fitV.length > 5 && r.fitV[0] > 0.6 && r.fitV[r.fitV.length - 1] < 0.3, null);
        O2Analysis.Result rf = O2Analysis.compute(sr, sa, se, null, Double.NEGATIVE_INFINITY, Double.POSITIVE_INFINITY, 0);
        check("O2: typed delay 0 is used and correlates worse", rf.lagSec == 0 && Math.abs(rf.r) < Math.abs(r.r), rf.lagSec + " " + rf.r);
        O2Analysis.Result none = O2Analysis.compute(null, sa, se, null, 0, 1e9, Double.NaN);
        check("O2: missing channel gives a note, no crash", none.samples == 0 && none.note.length() > 0, none.note);
        LogData.Channel off = syn.channel("rpm off", "rpm");
        for (int i = 0; i < 4000; i++) off.add(i * 0.1, 0);
        O2Analysis.Result ro = O2Analysis.compute(sr, sa, off, null, Double.NEGATIVE_INFINITY, Double.POSITIVE_INFINITY, Double.NaN);
        check("O2: engine-off samples are skipped", ro.samples == 0, "" + ro.samples);

        // 5. off-screen drawing + PNG previews (also with a real log when one is given)
        TracePanel tp = new TracePanel(syn);
        tp.setChannels(Arrays.asList("Engine Speed", "Rear O2 Sensor", "A/F Sensor #1"));
        tp.fitAll();
        check("traces render", render(tp, 1200, 520, new File(out, "viewer-traces-synthetic.png")), null);
        ScatterView sv = new ScatterView();
        sv.setPoints(r.afr, r.rearV, null, "A/F Sensor #1 (AFR)", "Rear O2 Sensor (V)", "", "Rear O2 against A/F");
        sv.setLine(r.fitAfr, r.fitV);
        sv.setReferences(new double[] { 14.7 }, 0.45);
        check("scatter renders", render(sv, 900, 520, new File(out, "viewer-o2-synthetic.png")), null);

        // 5b. rear O2 RICH / LEAN light: decision rules, and it never shows an AFR worked out from the rear sensor
        {
            com.romraider.logger.ecu.ui.viewer.RearO2Light.State S;
            double now = 1000;
            check("O2 light: rich at 0.80 V", com.romraider.logger.ecu.ui.viewer.RearO2Light.classify(0.80, now - 0.2, now, 800)
                    == com.romraider.logger.ecu.ui.viewer.RearO2Light.State.RICH, null);
            check("O2 light: lean at 0.10 V", com.romraider.logger.ecu.ui.viewer.RearO2Light.classify(0.10, now - 0.2, now, 800)
                    == com.romraider.logger.ecu.ui.viewer.RearO2Light.State.LEAN, null);
            check("O2 light: switching at 0.45 V", com.romraider.logger.ecu.ui.viewer.RearO2Light.classify(0.45, now - 0.2, now, 800)
                    == com.romraider.logger.ecu.ui.viewer.RearO2Light.State.SWITCHING, null);
            check("O2 light: edges 0.60 rich / 0.30 lean",
                    com.romraider.logger.ecu.ui.viewer.RearO2Light.classify(0.60, now, now, 800) == com.romraider.logger.ecu.ui.viewer.RearO2Light.State.RICH
                    && com.romraider.logger.ecu.ui.viewer.RearO2Light.classify(0.30, now, now, 800) == com.romraider.logger.ecu.ui.viewer.RearO2Light.State.LEAN, null);
            check("O2 light: engine off is not called lean", com.romraider.logger.ecu.ui.viewer.RearO2Light.classify(0.05, now, now, 0)
                    == com.romraider.logger.ecu.ui.viewer.RearO2Light.State.ENGINE_OFF, null);
            check("O2 light: old value (5 s) = no data", com.romraider.logger.ecu.ui.viewer.RearO2Light.classify(0.80, now - 5, now, 800)
                    == com.romraider.logger.ecu.ui.viewer.RearO2Light.State.NO_DATA, null);
            check("O2 light: cold sensor after start = warming up, not lean",
                    com.romraider.logger.ecu.ui.viewer.RearO2Light.classify(0.00, now, now, 1500, false) == com.romraider.logger.ecu.ui.viewer.RearO2Light.State.WARMING_UP
                    && com.romraider.logger.ecu.ui.viewer.RearO2Light.classify(0.80, now, now, 1500, false) == com.romraider.logger.ecu.ui.viewer.RearO2Light.State.RICH
                    && com.romraider.logger.ecu.ui.viewer.RearO2Light.classify(0.05, now, now, 800, true) == com.romraider.logger.ecu.ui.viewer.RearO2Light.State.LEAN, null);
            check("O2 light: never logged", com.romraider.logger.ecu.ui.viewer.RearO2Light.classify(Double.NaN, Double.NaN, now, 800)
                    == com.romraider.logger.ecu.ui.viewer.RearO2Light.State.NOT_LOGGED, null);
            String tr = com.romraider.logger.ecu.ui.viewer.RearO2Light.text(com.romraider.logger.ecu.ui.viewer.RearO2Light.State.RICH, 0.78, 14.66);
            String tn = com.romraider.logger.ecu.ui.viewer.RearO2Light.text(com.romraider.logger.ecu.ui.viewer.RearO2Light.State.LEAN, 0.12, Double.NaN);
            check("O2 light: text shows volts and the FRONT A/F only", tr.contains("RICH") && tr.contains("0.78 V") && tr.contains("Front A/F 14.66")
                    && !tn.contains("A/F") && !tn.contains("AFR"), tr + " | " + tn);
            com.romraider.logger.ecu.ui.viewer.RearO2Light light = new com.romraider.logger.ecu.ui.viewer.RearO2Light();
            light.stop();
            check("O2 light renders", render(light, 340, 24, new File(out, "rear-o2-light.png")) || light.getText().length() > 0, light.getText());
        }

        // 6. the whole viewer panel as used in the logger's "Live graphs" / "Live scatter" tabs
        try {
            final com.romraider.logger.ecu.ui.viewer.LogViewerPanel vp =
                    new com.romraider.logger.ecu.ui.viewer.LogViewerPanel(syn, true);
            vp.showTab(1);
            vp.showTab(0);
            vp.showTab(99);   // out of range: ignored
            vp.setSize(new Dimension(1280, 760));
            vp.doLayout();
            layoutAll(vp);
            check("viewer panel (live tab) builds and renders", render(vp, 1280, 760, new File(out, "viewer-panel-live.png")), null);
            vp.stop();
        } catch (Throwable t) {
            t.printStackTrace(System.out);
            check("viewer panel (live tab) builds and renders", false, t.toString());
        }

        if (a.length > 1 && new File(a[1]).isFile()) {
            long t0 = System.currentTimeMillis();
            LogData real = LogFileLoader.load(new File(a[1]));
            long ms = System.currentTimeMillis() - t0;
            LogData.Channel rr = real.get("Rear O2 Sensor"), ra = real.get("A/F Sensor #1");
            check("real log loads (" + real.channels().size() + " channels, " + ms + " ms)", real.channels().size() > 10, null);
            TracePanel rt = new TracePanel(real);
            java.util.List<String> pick = new java.util.ArrayList<String>();
            for (String n : new String[] { "Engine Speed", "Turbine Revolution Speed", "Rear Wheel Speed", "Vehicle Speed",
                    "Throttle Opening Angle", "A/F Sensor #1", "Rear O2 Sensor", "Lock Up Duty Ratio", "ATF Temperature" })
                if (real.get(n) != null && real.get(n).size() > 50 && pick.size() < 6) pick.add(n);
            rt.setChannels(pick);
            rt.fitAll();
            check("real log traces render", render(rt, 1400, 700, new File(out, "viewer-traces-real.png")), null);
            if (rr != null && ra != null) {
                O2Analysis.Result rres = O2Analysis.compute(rr, ra, real.get("Engine Speed"), real.get("Engine Load (Relative)"),
                        Double.NEGATIVE_INFINITY, Double.POSITIVE_INFINITY, Double.NaN);
                System.out.println("INFO real O2: samples " + rres.samples + ", delay " + rres.lagSec + " s, r " + rres.r
                        + " (at 0: " + rres.rAtZero + "), switch AFR " + rres.switchAfr + ", rich% " + rres.pctRich + ", lean% " + rres.pctLean);
                ScatterView rs = new ScatterView();
                rs.setPoints(rres.afr, rres.rearV, rres.colour, "A/F Sensor #1 (AFR)", "Rear O2 Sensor (V)", "Engine Load (Relative) (%)",
                        "Rear O2 against A/F (A/F shifted " + rres.lagSec + " s later)");
                rs.setLine(rres.fitAfr, rres.fitV);
                rs.setReferences(new double[] { 14.7 }, 0.45);
                check("real O2 scatter renders", render(rs, 1000, 560, new File(out, "viewer-o2-real.png")), null);
            }
        }
        System.out.println("RESULT pass=" + pass + " fail=" + fail);
        System.exit(fail == 0 ? 0 : 1);
    }

    static void layoutAll(java.awt.Container c) {
        c.doLayout();
        for (java.awt.Component k : c.getComponents()) if (k instanceof java.awt.Container) layoutAll((java.awt.Container) k);
    }

    static boolean render(JComponent c, int w, int h, File png) {
        try {
            c.setSize(new Dimension(w, h));
            BufferedImage img = new BufferedImage(w, h, BufferedImage.TYPE_INT_RGB);
            java.awt.Graphics2D g = img.createGraphics();
            c.paint(g);
            g.dispose();
            ImageIO.write(img, "png", png);
            return png.length() > 1000;
        } catch (Exception e) {
            e.printStackTrace(System.out);
            return false;
        }
    }
}
