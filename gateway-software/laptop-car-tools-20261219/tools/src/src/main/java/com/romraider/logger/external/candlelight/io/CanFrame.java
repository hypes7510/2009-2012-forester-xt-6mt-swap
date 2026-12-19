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

/** One received classic CAN frame (Linux can_frame semantics for can_id). */
public final class CanFrame {
    /** Raw can_id including CAN_EFF_FLAG / CAN_RTR_FLAG / CAN_ERR_FLAG. */
    public final int rawId;
    public final int dlc;
    public final byte[] data;
    /** Host wall-clock time of reception, microseconds since the epoch. */
    public final long epochMicros;

    public CanFrame(int rawId, int dlc, byte[] data, long epochMicros) {
        this.rawId = rawId;
        this.dlc = Math.min(8, Math.max(0, dlc));
        this.data = data;
        this.epochMicros = epochMicros;
    }

    public boolean isExtended() {
        return (rawId & CAN_EFF_FLAG) != 0;
    }

    public boolean isRtr() {
        return (rawId & CAN_RTR_FLAG) != 0;
    }

    public boolean isError() {
        return (rawId & CAN_ERR_FLAG) != 0;
    }

    /** Identifier without flag bits (11 or 29 bit). */
    public int id() {
        return isExtended() ? rawId & CAN_EFF_MASK : rawId & CAN_SFF_MASK;
    }
}
