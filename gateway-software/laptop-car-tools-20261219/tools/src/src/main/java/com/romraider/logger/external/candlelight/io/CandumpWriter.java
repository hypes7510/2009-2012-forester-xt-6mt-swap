/*
 * RomRaider Open-Source Tuning, Logging and Reflashing
 * Copyright (C) 2006-2025 RomRaider.com
 *
 * This program is free software; you can redistribute it and/or modify
 * it under the terms of the GNU General Public License as published by
 * the Free Software Foundation; either version 2 of the License, or
 * (at your option) any later version.
 *
 * This program is distributed in the hope that it will be useful,
 * but WITHOUT ANY WARRANTY; without even the implied warranty of
 * MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
 * GNU General Public License for more details.
 *
 * You should have received a copy of the GNU General Public License along
 * with this program; if not, write to the Free Software Foundation, Inc.,
 * 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301 USA.
 */

package com.romraider.logger.external.candlelight.io;

import static com.romraider.logger.external.candlelight.io.GsUsb.*;

import java.io.BufferedWriter;
import java.io.File;
import java.io.FileOutputStream;
import java.io.IOException;
import java.io.OutputStreamWriter;
import java.io.Writer;
import java.nio.charset.Charset;
import java.text.SimpleDateFormat;
import java.util.Date;

/**
 * Writes frames in Linux can-utils "candump -l" log format, e.g.
 * <pre>(1733700000.123456) can0 7E8#0210C0</pre>
 * Standard IDs: 3 hex digits, extended IDs and error frames: 8 hex digits,
 * RTR: "123#R" (plus the DLC digit when non-zero, as current can-utils do).
 */
public final class CandumpWriter {
    private static final char[] HEX = "0123456789ABCDEF".toCharArray();
    private final File file;
    private final String ifName;
    private final Writer out;
    private final StringBuilder sb = new StringBuilder(64);
    private long lines;

    private CandumpWriter(File file, String ifName) throws IOException {
        this.file = file;
        this.ifName = ifName;
        this.out = new BufferedWriter(new OutputStreamWriter(new FileOutputStream(file), Charset.forName("US-ASCII")),
                64 * 1024);
    }

    /** Create dir/candump-YYYYMMDD-HHMMSS.log (with -N suffix if that name already exists). */
    public static CandumpWriter create(File dir, String ifName) throws IOException {
        if (!dir.isDirectory() && !dir.mkdirs() && !dir.isDirectory()) {
            throw new IOException("Cannot create CAN log directory " + dir.getAbsolutePath());
        }
        String base = "candump-" + new SimpleDateFormat("yyyyMMdd-HHmmss").format(new Date());
        File f = new File(dir, base + ".log");
        for (int n = 1; f.exists(); n++) f = new File(dir, base + "-" + n + ".log");
        return new CandumpWriter(f, ifName);
    }

    public File getFile() {
        return file;
    }

    public long getLines() {
        return lines;
    }

    public synchronized void write(CanFrame f) throws IOException {
        sb.setLength(0);
        timestamp(f.epochMicros);
        if (f.isError()) {
            hex(f.rawId & (CAN_ERR_MASK | CAN_ERR_FLAG), 8);
        } else if (f.isExtended()) {
            hex(f.rawId & CAN_EFF_MASK, 8);
        } else {
            hex(f.rawId & CAN_SFF_MASK, 3);
        }
        sb.append('#');
        if (f.isRtr() && !f.isError()) {
            sb.append('R');
            if (f.dlc > 0) sb.append(HEX[f.dlc & 0xF]);
        } else {
            for (int i = 0; i < f.dlc; i++) {
                int b = f.data[i] & 0xFF;
                sb.append(HEX[b >>> 4]).append(HEX[b & 0xF]);
            }
        }
        sb.append('\n');
        out.write(sb.toString());
        lines++;
    }

    private void timestamp(long epochMicros) {
        long sec = epochMicros / 1000000L;
        long usec = epochMicros % 1000000L;
        sb.append('(');
        String s = Long.toString(sec);
        for (int i = s.length(); i < 10; i++) sb.append('0');
        sb.append(s).append('.');
        String u = Long.toString(usec);
        for (int i = u.length(); i < 6; i++) sb.append('0');
        sb.append(u).append(") ").append(ifName).append(' ');
    }

    private void hex(int v, int digits) {
        for (int i = digits - 1; i >= 0; i--) sb.append(HEX[(v >>> (i * 4)) & 0xF]);
    }

    public synchronized void flush() throws IOException {
        out.flush();
    }

    public synchronized void close() throws IOException {
        out.close();
    }
}
