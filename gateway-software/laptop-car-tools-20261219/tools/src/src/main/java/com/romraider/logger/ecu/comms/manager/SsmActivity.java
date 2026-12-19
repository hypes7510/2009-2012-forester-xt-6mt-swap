/*
 * RomRaider Open-Source Tuning, Logging and Reflashing
 * Copyright (C) 2006-2025 RomRaider.com
 *
 * This program is free software; you can redistribute it and/or modify
 * it under the terms of the GNU General Public License as published by
 * the Free Software Foundation; either version 2 of the License, or
 * (at your option) any later version.
 *
 * Local modification: lets the candleLight CAN capture plugin record when
 * RomRaider was actively sending diagnostic (SSM/OBD) requests.
 */

package com.romraider.logger.ecu.comms.manager;

public final class SsmActivity {
    private static volatile long lastRequestMillis;
    private static volatile String lastModules = "";

    private SsmActivity() {
    }

    /** Called each time a set of diagnostic requests is sent. */
    public static void mark(String modules) {
        lastRequestMillis = System.currentTimeMillis();
        if (modules != null) lastModules = modules;
    }

    /** True if diagnostic requests were sent within the last windowMillis. */
    public static boolean isActive(long windowMillis) {
        final long last = lastRequestMillis;
        return last != 0 && System.currentTimeMillis() - last <= windowMillis;
    }

    public static long getLastRequestMillis() {
        return lastRequestMillis;
    }

    /** Module(s) addressed by the most recent request set, e.g. "ECU" or "ECU+TCU". */
    public static String getLastModules() {
        return lastModules;
    }
}
