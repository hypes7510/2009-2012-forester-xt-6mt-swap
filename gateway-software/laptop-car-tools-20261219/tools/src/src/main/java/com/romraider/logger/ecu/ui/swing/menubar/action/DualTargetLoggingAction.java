/*
 * RomRaider Open-Source Tuning, Logging and Reflashing
 * Copyright (C) 2006-2025 RomRaider.com
 *
 * This program is free software; you can redistribute it and/or modify
 * it under the terms of the GNU General Public License as published by
 * the Free Software Foundation; either version 2 of the License, or
 * (at your option) any later version.
 *
 * Local modification: "Log ECU + TCU together" (experimental).
 */

package com.romraider.logger.ecu.ui.swing.menubar.action;

import java.awt.event.ActionEvent;

import com.romraider.logger.ecu.EcuLogger;
import com.romraider.swing.menubar.action.AbstractAction;

public final class DualTargetLoggingAction extends AbstractAction {

    public DualTargetLoggingAction(EcuLogger logger) {
        super(logger);
    }

    @Override
    public void actionPerformed(ActionEvent actionEvent) {
        try {
            logger.setDualTargetLogging((Boolean) getValue(SELECTED_KEY));
        } catch (Exception e) {
            logger.reportError(e);
        }
    }
}
