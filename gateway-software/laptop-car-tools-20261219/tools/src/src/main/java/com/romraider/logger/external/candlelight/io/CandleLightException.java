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

import java.io.IOException;

/** I/O failure talking to the candleLight adapter. Carries the Win32 error code when there is one. */
public class CandleLightException extends IOException {
    private static final long serialVersionUID = 1L;
    private final int win32Error;

    public CandleLightException(String message) {
        this(message, 0);
    }

    public CandleLightException(String message, int win32Error) {
        super(win32Error == 0 ? message : message + ": " + WinNative.describeError(win32Error));
        this.win32Error = win32Error;
    }

    public int getWin32Error() {
        return win32Error;
    }

    /**
     * Thrown when the adapter does not advertise GS_CAN_FEATURE_LISTEN_ONLY.
     * The plugin refuses to start the CAN channel in that case.
     */
    public static final class ListenOnlyUnsupported extends CandleLightException {
        private static final long serialVersionUID = 1L;

        public ListenOnlyUnsupported(String message) {
            super(message);
        }
    }
}
