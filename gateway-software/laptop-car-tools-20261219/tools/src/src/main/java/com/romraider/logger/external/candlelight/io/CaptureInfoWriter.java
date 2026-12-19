/*
 * RomRaider Open-Source Tuning, Logging and Reflashing
 * Copyright (C) 2006-2025 RomRaider.com
 *
 * This program is free software; you can redistribute it and/or modify
 * it under the terms of the GNU General Public License as published by
 * the Free Software Foundation; either version 2 of the License, or
 * (at your option) any later version.
 */

package com.romraider.logger.external.candlelight.io;

import java.io.File;
import java.io.FileOutputStream;
import java.io.IOException;
import java.io.OutputStreamWriter;
import java.io.Writer;
import java.text.SimpleDateFormat;
import java.util.Date;

import com.romraider.logger.ecu.comms.manager.SsmActivity;

/**
 * Sidecar "<capture>.info.txt" next to each candump log. Keeps the candump
 * file itself pure (so python-can, cantools and SavvyCAN still load it) while
 * recording:
 *  - a one-line header: date, adapter serial, bitrate, listen-only, and
 *    whether RomRaider was sending diagnostic (SSM) requests at start;
 *  - a timestamped line whenever SSM polling turns ON or OFF during capture
 *    (same clock and format as the candump timestamps);
 *  - a closing summary line.
 */
public final class CaptureInfoWriter {
    /** Polling counts as active if a request set was sent within this window. */
    private static final long ACTIVE_WINDOW_MS = 1500L;

    private final File file;
    private final Writer out;
    private boolean ssmOn;
    private boolean ssmEverOn;
    private int ssmTransitions;

    private CaptureInfoWriter(File file, Writer out) {
        this.file = file;
        this.out = out;
    }

    public static CaptureInfoWriter create(File candumpFile, String serial, int bitrate,
            double samplePoint, int modeFlags, boolean listenOnly, long startEpochUs) throws IOException {
        String name = candumpFile.getName();
        if (name.endsWith(".log")) name = name.substring(0, name.length() - 4);
        final File f = new File(candumpFile.getParentFile(), name + ".info.txt");
        final Writer w = new OutputStreamWriter(new FileOutputStream(f), "UTF-8");
        final CaptureInfoWriter info = new CaptureInfoWriter(f, w);
        info.ssmOn = SsmActivity.isActive(ACTIVE_WINDOW_MS);
        info.ssmEverOn = info.ssmOn;
        final String date = new SimpleDateFormat("yyyy-MM-dd HH:mm:ss Z")
                .format(new Date(startEpochUs / 1000L));
        w.write("# CAN capture " + date
                + " | file " + candumpFile.getName()
                + " | adapter candleLight USB 1D50:606F serial " + (serial == null ? "?" : serial)
                + " | " + bitrate + " bit/s, sample point " + String.format("%.1f%%", samplePoint * 100.0)
                + " | " + (listenOnly ? "LISTEN-ONLY" : "NOT LISTEN-ONLY")
                + " (mode 0x" + Integer.toHexString(modeFlags) + ")"
                + " | SSM polling at start: " + describe(info.ssmOn)
                + "\r\n");
        w.write("# Lines below: (epoch_seconds) SSM polling ON/OFF - same clock as the candump timestamps."
                + " While ON, RomRaider's diagnostic requests/replies (0x7E0-0x7EF on CAN) are in the capture.\r\n");
        if (info.ssmOn) info.line(startEpochUs, "SSM polling ON at start (" + SsmActivity.getLastModules() + ")");
        w.flush();
        return info;
    }

    private static String describe(boolean on) {
        return on ? "ON (" + SsmActivity.getLastModules() + ")" : "OFF";
    }

    public File getFile() {
        return file;
    }

    /** Called about once a second from the capture thread. */
    public synchronized void poll(long nowEpochUs) {
        final boolean on = SsmActivity.isActive(ACTIVE_WINDOW_MS);
        if (on == ssmOn) return;
        ssmOn = on;
        ssmTransitions++;
        if (on) ssmEverOn = true;
        // OFF is detected after the window expires; date it at the last request.
        long t = nowEpochUs;
        if (!on && SsmActivity.getLastRequestMillis() > 0) {
            t = Math.min(nowEpochUs, SsmActivity.getLastRequestMillis() * 1000L);
        }
        line(t, on ? "SSM polling ON (" + SsmActivity.getLastModules() + ")" : "SSM polling OFF");
        try {
            out.flush();
        } catch (IOException ignored) {
            // best effort
        }
    }

    private void line(long epochUs, String text) {
        try {
            out.write(String.format("(%d.%06d) %s\r\n", epochUs / 1000000L, epochUs % 1000000L, text));
        } catch (IOException ignored) {
            // best effort
        }
    }

    public synchronized void close(long endEpochUs, long frames, long errorFrames, long overflows) {
        try {
            if (ssmOn) line(endEpochUs, "SSM polling still ON at end");
            out.write("# end " + new SimpleDateFormat("yyyy-MM-dd HH:mm:ss Z").format(new Date(endEpochUs / 1000L))
                    + " | frames " + frames + ", error frames " + errorFrames + ", overflows " + overflows
                    + " | SSM polling during capture: "
                    + (ssmEverOn ? "YES (" + ssmTransitions + " on/off changes)" : "NO - CAN-only capture")
                    + "\r\n");
            out.close();
        } catch (IOException ignored) {
            // best effort
        }
    }
}
