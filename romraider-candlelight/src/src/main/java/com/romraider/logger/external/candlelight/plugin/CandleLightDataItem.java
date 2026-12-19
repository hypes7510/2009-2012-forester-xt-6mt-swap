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

import static com.romraider.logger.external.core.ExternalDataConvertorLoader.loadConvertors;

import com.romraider.logger.ecu.definition.EcuDataConvertor;
import com.romraider.logger.external.core.ExternalDataItem;
import com.romraider.logger.external.core.ExternalSensorConversions;

/** A RomRaider external data item. Value is either pushed (setData) or pulled from a ValueSource. */
public final class CandleLightDataItem implements ExternalDataItem {
    public interface ValueSource {
        double value();
    }

    private final String name;
    private final String description;
    private final ValueSource source;
    private final EcuDataConvertor[] convertors;
    private volatile double data;

    public CandleLightDataItem(String name, String description, ValueSource source,
                               ExternalSensorConversions... conversions) {
        this.name = "CAN " + name;
        this.description = description;
        this.source = source;
        this.convertors = loadConvertors(this, new EcuDataConvertor[conversions.length], conversions);
    }

    public String getName() {
        return name;
    }

    public String getDescription() {
        return description;
    }

    public double getData() {
        return source != null ? source.value() : data;
    }

    public void setData(double data) {
        this.data = data;
    }

    public EcuDataConvertor[] getConvertors() {
        return convertors;
    }
}
