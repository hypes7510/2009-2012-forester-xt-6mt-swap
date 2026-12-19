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

import java.io.File;

/** Settings for one capture session (populated from candlelight.plugin properties). */
public final class CaptureConfig {
    /** Nominal CAN bitrate in bit/s. */
    public int bitrate = 500000;
    /** Target sample point (0..1). */
    public double samplePoint = 0.875;
    /** Optional USB serial number to select one adapter; null/empty = first found. */
    public String serial;
    /** Optional interface GUID override; null = read DeviceInterfaceGUIDs from the registry. */
    public String interfaceGuid;
    /** Interface name written in the candump log. */
    public String ifName = "can0";
    /** Directory that receives candump-YYYYMMDD-HHMMSS.log. */
    public File logDir;
    /** Request GS_CAN_MODE_HW_TIMESTAMP when the adapter supports it. */
    public boolean hwTimestamp = true;
    /**
     * false: timestamp = host clock at USB reception (anchored wall clock + nanoTime).
     * true: anchored wall clock + adapter hardware timestamp deltas (needs hwTimestamp).
     */
    public boolean deviceTimestamps = false;
    /** true: several queued overlapped bulk reads (default); false: one synchronous read at a time. */
    public boolean overlapped = true;
    /** Number of overlapped bulk IN reads kept queued. */
    public int urbCount = 16;
    /** Read timeout for synchronous mode (WinUsb PIPE_TRANSFER_TIMEOUT). */
    public int readTimeoutMs = 200;
    /** Log file flush interval. */
    public int flushIntervalMs = 1000;

    public String toString() {
        return "bitrate=" + bitrate + " samplePoint=" + samplePoint + " serial=" + serial + " ifName=" + ifName
                + " logDir=" + logDir + " hwTimestamp=" + hwTimestamp + " deviceTimestamps=" + deviceTimestamps
                + " overlapped=" + overlapped + " urbCount=" + urbCount;
    }
}
