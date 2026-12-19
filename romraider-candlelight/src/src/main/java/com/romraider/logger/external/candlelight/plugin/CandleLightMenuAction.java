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

import java.awt.event.ActionEvent;

import javax.swing.JOptionPane;

import com.romraider.logger.ecu.EcuLogger;
import com.romraider.swing.menubar.action.AbstractAction;

/** Plugins menu entry: shows capture status (there is no port to choose). */
public final class CandleLightMenuAction extends AbstractAction {
    private final CandleLightDataSource dataSource;

    public CandleLightMenuAction(EcuLogger logger, CandleLightDataSource dataSource) {
        super(logger);
        this.dataSource = dataSource;
    }

    public void actionPerformed(ActionEvent e) {
        JOptionPane.showMessageDialog(logger, dataSource.getStatusText(),
                CandleLightDataSource.NAME + " v" + dataSource.getVersion(), JOptionPane.INFORMATION_MESSAGE);
    }
}
