package com.romraider.logger.ecu.ui.viewer;

import java.awt.Color;
import java.awt.Dimension;
import java.awt.Font;
import java.awt.event.ActionEvent;
import java.awt.event.ActionListener;
import javax.swing.BorderFactory;
import javax.swing.JLabel;
import javax.swing.SwingConstants;
import javax.swing.Timer;

/**
 * v2: a small RICH / LEAN light for the rear O2 sensor (narrowband, after the catalyst), with the
 * front wideband's real AFR shown beside it.
 *
 * Deliberately NO AFR number from the rear sensor: a narrowband's voltage only says richer or leaner
 * than about 14.7. In the owner's own logs (2026-12-10, 8,319 samples) the front AFR sat at 14.5-14.8
 * for every rear voltage from 0.2 to 0.85 V, so any AFR worked out from the rear volts would be made up.
 *
 * Reads the live values the logger already polls (LogViewerFeed). Never sends anything.
 */
public final class RearO2Light extends JLabel {
    public static final double RICH_V = 0.60, LEAN_V = 0.30, STALE_SEC = 3.0, ENGINE_RUNNING_RPM = 400;

    /** A cold narrowband gives no signal (about 0 V). It counts as working once it has reached this since the engine started. */
    public static final double ALIVE_V = 0.45;

    public enum State { NOT_LOGGED, NO_DATA, ENGINE_OFF, WARMING_UP, RICH, LEAN, SWITCHING }

    /** Pure decision, so it can be tested. now/lastTime in seconds; NaN = no value. */
    public static State classify(double volts, double lastTime, double now, double rpm) {
        return classify(volts, lastTime, now, rpm, true);
    }

    /** @param seenAlive the sensor has reached ALIVE_V since the engine started (false = may still be cold) */
    public static State classify(double volts, double lastTime, double now, double rpm, boolean seenAlive) {
        if (Double.isNaN(lastTime)) return State.NOT_LOGGED;
        if (Double.isNaN(volts) || now - lastTime > STALE_SEC) return State.NO_DATA;
        if (!Double.isNaN(rpm) && rpm < ENGINE_RUNNING_RPM) return State.ENGINE_OFF;
        if (!seenAlive && volts < ALIVE_V) return State.WARMING_UP;
        if (volts >= RICH_V) return State.RICH;
        if (volts <= LEAN_V) return State.LEAN;
        return State.SWITCHING;
    }

    public static String text(State s, double volts, double frontAfr) {
        String front = Double.isNaN(frontAfr) ? "" : String.format("   Front A/F %.2f", frontAfr);
        switch (s) {
            case NOT_LOGGED: return "Rear O2: not logged (press \"Rear O2 + A/F\")";
            case NO_DATA:    return "Rear O2: no data";
            case ENGINE_OFF: return String.format("Rear O2: engine off  %.2f V", volts);
            case WARMING_UP: return String.format("Rear O2: warming up  %.2f V", volts) + front;
            case RICH:       return String.format("Rear O2: RICH  %.2f V", volts) + front;
            case LEAN:       return String.format("Rear O2: LEAN  %.2f V", volts) + front;
            default:         return String.format("Rear O2: AT 14.7  %.2f V", volts) + front;
        }
    }

    public static Color colour(State s) {
        switch (s) {
            case RICH:      return new Color(0xE0, 0x6C, 0x2A);   // orange
            case LEAN:      return new Color(0x3A, 0x7B, 0xD5);   // blue
            case SWITCHING: return new Color(0x3C, 0xA0, 0x4A);   // green
            default:        return new Color(0x80, 0x80, 0x80);   // grey
        }
    }

    private final Timer timer;

    public RearO2Light() {
        super(text(State.NOT_LOGGED, Double.NaN, Double.NaN), SwingConstants.CENTER);
        setOpaque(true);
        setFont(getFont().deriveFont(Font.BOLD));
        setBorder(BorderFactory.createEmptyBorder(3, 8, 3, 8));
        setPreferredSize(new Dimension(330, getPreferredSize().height + 2));
        setToolTipText("<html><b>Rear O2 sensor (after the catalyst): richer or leaner than about 14.7.</b><br>"
                + "RICH = 0.60 V or more, LEAN = 0.30 V or less, AT 14.7 = in between (switching).<br>"
                + "It does <b>not</b> give an AFR number: this sensor's voltage jumps right at 14.7 and is<br>"
                + "almost flat either side, and it only works once it is hot.<br>"
                + "After each engine start it says <b>warming up</b> until the sensor first reaches 0.45 V.<br>"
                + "The AFR shown beside it is the <b>front</b> wideband sensor (A/F Sensor #1), the real reading.</html>");
        show(State.NOT_LOGGED, Double.NaN, Double.NaN);
        timer = new Timer(250, new ActionListener() {
            public void actionPerformed(ActionEvent e) { refresh(); }
        });
        timer.start();
    }

    void refresh() {
        LogData live = LogViewerFeed.getInstance().getLiveData();
        LogData.Channel rear = live.get("Rear O2 Sensor");
        LogData.Channel af = live.get("A/F Sensor #1");   // exact name: not "... Current" / "... Resistance"
        LogData.Channel rpm = live.get("Engine Speed");
        double now = System.currentTimeMillis() / 1000.0;
        double v = rear == null ? Double.NaN : rear.lastValue();
        double lt = rear == null ? Double.NaN : rear.lastTime();
        double r = rpm == null || now - rpm.lastTime() > STALE_SEC ? Double.NaN : rpm.lastValue();
        double f = af == null || now - af.lastTime() > STALE_SEC ? Double.NaN : af.lastValue();
        State s = classify(v, lt, now, r, seenAlive);
        if (s == State.RICH || s == State.SWITCHING) seenAlive = true;
        else if (s == State.ENGINE_OFF || s == State.NO_DATA || s == State.NOT_LOGGED) seenAlive = false;
        show(s, v, f);
    }

    private boolean seenAlive;

    private void show(State s, double v, double f) {
        Color bg = colour(s);
        setBackground(bg);
        setForeground(ViewerTheme.textOn(bg));
        setText(text(s, v, f));
    }

    public void stop() { timer.stop(); }
}
