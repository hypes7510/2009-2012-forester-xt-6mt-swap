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
import com.romraider.logger.external.core.ExternalSensorConversions;

/**
 * Conversion descriptor. A class rather than an enum because user-defined
 * signals from candlelight.plugin need conversions created at runtime.
 */
public final class CandleLightConversion implements ExternalSensorConversions {
    public static final CandleLightConversion FRAMES_PER_SECOND =
            new CandleLightConversion("frames/s", "x", "0", new GaugeMinMax(0, 5000, 500));
    public static final CandleLightConversion FRAME_COUNT =
            new CandleLightConversion("frames", "x", "0", new GaugeMinMax(0, 1000000, 100000));
    public static final CandleLightConversion ERROR_COUNT =
            new CandleLightConversion("frames", "x", "0", new GaugeMinMax(0, 100, 10));
    public static final CandleLightConversion OVERFLOW_COUNT =
            new CandleLightConversion("count", "x", "0", new GaugeMinMax(0, 100, 10));
    public static final CandleLightConversion STATE =
            new CandleLightConversion("state", "x", "0", new GaugeMinMax(-2, 1, 1));

    private final String units;
    private final String expression;
    private final String format;
    private final GaugeMinMax gaugeMinMax;

    public CandleLightConversion(String units, String expression, String format, GaugeMinMax gaugeMinMax) {
        this.units = units;
        this.expression = expression;
        this.format = format;
        this.gaugeMinMax = gaugeMinMax;
    }

    public String units() {
        return units;
    }

    public String expression() {
        return expression;
    }

    public String format() {
        return format;
    }

    public GaugeMinMax gaugeMinMax() {
        return gaugeMinMax;
    }
}
