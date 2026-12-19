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

package com.romraider.logger.external.candlelight.plugin;

import com.romraider.logger.ecu.ui.handler.dash.GaugeMinMax;
import com.romraider.logger.external.candlelight.io.CanFrame;

/**
 * A user-defined, byte-aligned signal decoded from received frames.
 * <pre>
 * signal.N=Name,ID,byteStart,byteLength,big|little,scale,offset,units[,signed|unsigned[,gaugeMin,gaugeMax]]
 * </pre>
 * ID is hex with a 0x prefix or decimal; IDs above 0x7FF are matched as 29-bit extended IDs.
 * byteStart is 0-based; byteLength is 1..8. "big" = first byte is most significant (Motorola),
 * "little" = first byte is least significant (Intel). value = raw * scale + offset.
 */
public final class CanSignal {
    final String name;
    final int id;
    final boolean extended;
    final int byteStart;
    final int byteLength;
    final boolean bigEndian;
    final double scale;
    final double offset;
    final String units;
    final boolean signed;
    final GaugeMinMax gauge;
    CandleLightDataItem item;

    private CanSignal(String name, int id, int byteStart, int byteLength, boolean bigEndian, double scale,
                      double offset, String units, boolean signed, GaugeMinMax gauge) {
        this.name = name;
        this.id = id;
        this.extended = id > 0x7FF;
        this.byteStart = byteStart;
        this.byteLength = byteLength;
        this.bigEndian = bigEndian;
        this.scale = scale;
        this.offset = offset;
        this.units = units;
        this.signed = signed;
        this.gauge = gauge;
    }

    /** Lookup key: 11-bit ID, or 29-bit ID with bit 31 set. */
    int key() {
        return extended ? (id | 0x80000000) : id;
    }

    static int key(CanFrame f) {
        return f.isExtended() ? (f.id() | 0x80000000) : f.id();
    }

    static CanSignal parse(String spec) {
        String[] p = spec.split(",", -1);
        if (p.length < 8) {
            throw new IllegalArgumentException("expected Name,ID,byteStart,byteLength,big|little,scale,offset,units");
        }
        String name = p[0].trim();
        if (name.length() == 0) throw new IllegalArgumentException("empty name");
        int id = (int) parseNumber(p[1].trim());
        if (id < 0 || id > 0x1FFFFFFF) throw new IllegalArgumentException("ID out of range: " + p[1]);
        int start = (int) parseNumber(p[2].trim());
        int len = (int) parseNumber(p[3].trim());
        if (start < 0 || len < 1 || len > 8 || start + len > 8) {
            throw new IllegalArgumentException("byteStart/byteLength must fit in 8 data bytes");
        }
        String order = p[4].trim().toLowerCase();
        boolean big;
        if (order.equals("big") || order.equals("motorola") || order.equals("be")) big = true;
        else if (order.equals("little") || order.equals("intel") || order.equals("le")) big = false;
        else throw new IllegalArgumentException("byte order must be big or little: " + p[4]);
        double scale = Double.parseDouble(p[5].trim());
        double offset = Double.parseDouble(p[6].trim());
        String units = p[7].trim();
        boolean signed = p.length > 8 && p[8].trim().equalsIgnoreCase("signed");
        GaugeMinMax gauge;
        if (p.length > 10) {
            double min = Double.parseDouble(p[9].trim());
            double max = Double.parseDouble(p[10].trim());
            gauge = new GaugeMinMax(min, max, Math.abs(max - min) / 10.0);
        } else {
            double rawMax = len >= 8 ? Math.pow(2, 64) - 1 : Math.pow(2, 8 * len) - 1;
            double a = offset + (signed ? -(rawMax + 1) / 2 : 0) * scale;
            double b = offset + (signed ? (rawMax - 1) / 2 : rawMax) * scale;
            gauge = new GaugeMinMax(Math.min(a, b), Math.max(a, b), Math.abs(b - a) / 10.0);
        }
        return new CanSignal(name, id, start, len, big, scale, offset, units, signed, gauge);
    }

    private static long parseNumber(String s) {
        if (s.startsWith("0x") || s.startsWith("0X")) return Long.parseLong(s.substring(2), 16);
        return Long.parseLong(s);
    }

    /** Decode from a matching data frame; returns NaN if the frame is too short. */
    double decode(CanFrame f) {
        if (f.isRtr() || f.dlc < byteStart + byteLength) return Double.NaN;
        long raw = 0;
        for (int i = 0; i < byteLength; i++) {
            int idx = bigEndian ? byteStart + i : byteStart + byteLength - 1 - i;
            raw = (raw << 8) | (f.data[idx] & 0xFF);
        }
        double v;
        if (signed) {
            int bits = byteLength * 8;
            if (bits < 64 && (raw & (1L << (bits - 1))) != 0) raw -= 1L << bits;
            v = raw;
        } else if (byteLength == 8 && raw < 0) {
            v = (double) (raw >>> 1) * 2.0 + (raw & 1L);
        } else {
            v = raw;
        }
        return v * scale + offset;
    }

    String formatPattern() {
        if (scale == Math.rint(scale) && offset == Math.rint(offset)) return "0";
        return "0.###";
    }
}
