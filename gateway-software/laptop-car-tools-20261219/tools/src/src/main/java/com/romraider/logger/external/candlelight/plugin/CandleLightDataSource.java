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

import java.io.File;
import java.util.ArrayList;
import java.util.Collections;
import java.util.HashMap;
import java.util.List;
import java.util.Map;
import java.util.Properties;
import java.util.TreeMap;

import javax.swing.Action;

import org.apache.log4j.Logger;

import com.romraider.logger.ecu.EcuLogger;
import com.romraider.logger.ecu.ui.handler.dash.GaugeMinMax;
import com.romraider.logger.external.candlelight.io.CanCaptureSession;
import com.romraider.logger.external.candlelight.io.CanFrame;
import com.romraider.logger.external.candlelight.io.CandleLightException;
import com.romraider.logger.external.candlelight.io.CaptureConfig;
import com.romraider.logger.external.core.ExternalDataItem;
import com.romraider.logger.external.core.ExternalDataSource;
import com.romraider.util.SettingsManager;

/**
 * RomRaider external data source: passive (listen-only) CAN capture from a
 * candleLight / gs_usb adapter to a candump-format log file.
 *
 * Lifecycle (driven by RomRaider core, see GenericDataSourceManager):
 * ticking any "CAN ..." parameter in the logger's External list calls
 * connect() (on a background connector thread, retried every second while it
 * throws); unticking the last one, or closing the logger, calls disconnect().
 * No serial port is used: getPort() returns a fixed label and setPort() is ignored.
 */
public final class CandleLightDataSource implements ExternalDataSource {
    private static final Logger LOGGER = Logger.getLogger(CandleLightDataSource.class);
    public static final String NAME = "candleLight CAN Capture";
    private static final String PORT_LABEL = "candleLight USB";

    public static final int STATE_REFUSED = -2;
    public static final int STATE_ERROR = -1;
    public static final int STATE_STOPPED = 0;
    public static final int STATE_CAPTURING = 1;

    private final List<CandleLightDataItem> dataItems = new ArrayList<CandleLightDataItem>();
    private final Map<Integer, CanSignal[]> signalsById = new HashMap<Integer, CanSignal[]>();
    private Properties properties = new Properties();

    private volatile CanCaptureSession session;
    private volatile CanCaptureSession lastSession;
    private volatile int state = STATE_STOPPED;
    private volatile String lastError;
    private boolean shutdownHookInstalled;

    public CandleLightDataSource() {
        dataItems.add(new CandleLightDataItem("Frames Per Second",
                "candleLight: CAN frames received per second (passive capture)",
                new CandleLightDataItem.ValueSource() {
                    public double value() {
                        CanCaptureSession s = session;
                        return s == null ? 0.0 : s.getFramesPerSecond();
                    }
                }, CandleLightConversion.FRAMES_PER_SECOND));
        dataItems.add(new CandleLightDataItem("Total Frames",
                "candleLight: CAN frames captured in this session (all written to the candump log)",
                new CandleLightDataItem.ValueSource() {
                    public double value() {
                        CanCaptureSession s = latest();
                        return s == null ? 0.0 : s.getTotalFrames();
                    }
                }, CandleLightConversion.FRAME_COUNT));
        dataItems.add(new CandleLightDataItem("Error Frames",
                "candleLight: CAN error frames reported by the adapter in this session",
                new CandleLightDataItem.ValueSource() {
                    public double value() {
                        CanCaptureSession s = latest();
                        return s == null ? 0.0 : s.getErrorFrames();
                    }
                }, CandleLightConversion.ERROR_COUNT));
        dataItems.add(new CandleLightDataItem("RX Overflows",
                "candleLight: adapter receive-overflow events (frames lost) in this session",
                new CandleLightDataItem.ValueSource() {
                    public double value() {
                        CanCaptureSession s = latest();
                        return s == null ? 0.0 : s.getOverflows();
                    }
                }, CandleLightConversion.OVERFLOW_COUNT));
        dataItems.add(new CandleLightDataItem("Capture State",
                "candleLight: 1 capturing, 0 stopped, -1 error/retrying, -2 refused (no listen-only support)",
                new CandleLightDataItem.ValueSource() {
                    public double value() {
                        return getState();
                    }
                }, CandleLightConversion.STATE));
    }

    private CanCaptureSession latest() {
        CanCaptureSession s = session;
        return s != null ? s : lastSession;
    }

    public String getId() {
        return getClass().getName();
    }

    public String getName() {
        return NAME;
    }

    public String getVersion() {
        return "0.1";
    }

    public List<? extends ExternalDataItem> getDataItems() {
        return Collections.unmodifiableList(dataItems);
    }

    public Action getMenuAction(EcuLogger logger) {
        // Own action: the generic one would offer serial ports and its setPort() disconnects us.
        return new CandleLightMenuAction(logger, this);
    }

    public void setPort(String port) {
        // no serial port: USB device is located through SetupAPI
    }

    public String getPort() {
        return PORT_LABEL;
    }

    public void setProperties(Properties properties) {
        this.properties = properties == null ? new Properties() : properties;
        loadSignals();
    }

    private void loadSignals() {
        TreeMap<Integer, String> specs = new TreeMap<Integer, String>();
        for (String key : properties.stringPropertyNames()) {
            if (!key.startsWith("signal.")) continue;
            try {
                specs.put(Integer.parseInt(key.substring(7).trim()), properties.getProperty(key));
            } catch (NumberFormatException e) {
                LOGGER.warn("candleLight: ignoring property " + key + " (expected signal.<number>)");
            }
        }
        Map<Integer, List<CanSignal>> byId = new HashMap<Integer, List<CanSignal>>();
        for (Map.Entry<Integer, String> e : specs.entrySet()) {
            String spec = e.getValue() == null ? "" : e.getValue().trim();
            if (spec.length() == 0) continue;
            try {
                CanSignal sig = CanSignal.parse(spec);
                sig.item = new CandleLightDataItem(sig.name,
                        String.format("candleLight decoded signal: ID 0x%X bytes %d..%d %s-endian x%s %+f",
                                sig.id, sig.byteStart, sig.byteStart + sig.byteLength - 1,
                                sig.bigEndian ? "big" : "little", sig.scale, sig.offset),
                        null,
                        new CandleLightConversion(sig.units, "x", sig.formatPattern(),
                                new GaugeMinMax(sig.gauge.min, sig.gauge.max, sig.gauge.step)));
                dataItems.add(sig.item);
                List<CanSignal> l = byId.get(sig.key());
                if (l == null) {
                    l = new ArrayList<CanSignal>();
                    byId.put(sig.key(), l);
                }
                l.add(sig);
                LOGGER.info("candleLight: signal." + e.getKey() + " -> " + sig.item.getName());
            } catch (Exception ex) {
                LOGGER.error("candleLight: invalid signal." + e.getKey() + "=" + spec + " : " + ex.getMessage());
            }
        }
        for (Map.Entry<Integer, List<CanSignal>> e : byId.entrySet()) {
            signalsById.put(e.getKey(), e.getValue().toArray(new CanSignal[e.getValue().size()]));
        }
    }

    // ------------------------------------------------------------------ connect / disconnect

    public synchronized void connect() {
        CanCaptureSession s = session;
        if (s != null && s.isRunning()) return;
        if (s != null) stopSession(); // previous session died (e.g. adapter unplugged)
        installShutdownHook();
        CaptureConfig cfg;
        try {
            cfg = buildConfig();
        } catch (RuntimeException e) {
            state = STATE_ERROR;
            lastError = "Invalid candlelight.plugin setting: " + e.getMessage();
            LOGGER.error("candleLight: " + lastError);
            return; // not retryable
        }
        CanCaptureSession ns = new CanCaptureSession(cfg, new CanCaptureSession.FrameListener() {
            public void onFrame(CanFrame frame) {
                decodeSignals(frame);
            }
        });
        try {
            ns.start();
            session = ns;
            lastSession = ns;
            state = STATE_CAPTURING;
            lastError = null;
            LOGGER.info("candleLight: capturing (listen-only) to " + ns.getLogFile().getAbsolutePath());
        } catch (CandleLightException.ListenOnlyUnsupported e) {
            // SAFETY: do not throw -> GenericDataSourceConnector will not retry.
            state = STATE_REFUSED;
            lastError = e.getMessage();
            LOGGER.error("candleLight: " + e.getMessage());
        } catch (LinkageError e) {
            state = STATE_ERROR;
            lastError = "Native library unavailable: " + e;
            LOGGER.error("candleLight: " + lastError);
        } catch (Exception e) {
            state = STATE_ERROR;
            lastError = e.getMessage();
            // GenericDataSourceConnector logs this and retries every second.
            throw new IllegalStateException("candleLight capture could not start: " + e.getMessage(), e);
        }
    }

    public synchronized void disconnect() {
        stopSession();
        if (state != STATE_REFUSED) state = STATE_STOPPED;
    }

    private void stopSession() {
        CanCaptureSession s = session;
        session = null;
        if (s != null) {
            s.stop();
            LOGGER.info("candleLight: capture stopped; frames=" + s.getTotalFrames() + " errorFrames="
                    + s.getErrorFrames() + " overflows=" + s.getOverflows() + " file="
                    + (s.getLogFile() == null ? "-" : s.getLogFile().getAbsolutePath()));
        }
    }

    private void installShutdownHook() {
        if (shutdownHookInstalled) return;
        shutdownHookInstalled = true;
        try {
            Runtime.getRuntime().addShutdownHook(new Thread(new Runnable() {
                public void run() {
                    // RomRaider's stopPlugins() only decrements the connect count; make sure the
                    // channel is reset and the log closed even if items are still ticked at exit.
                    CanCaptureSession s = session;
                    if (s != null) s.stop();
                }
            }, "candleLight shutdown"));
        } catch (Exception e) {
            LOGGER.debug("candleLight: could not install shutdown hook", e);
        }
    }

    private void decodeSignals(CanFrame frame) {
        if (signalsById.isEmpty()) return;
        CanSignal[] sigs = signalsById.get(CanSignal.key(frame));
        if (sigs == null) return;
        for (CanSignal sig : sigs) {
            double v = sig.decode(frame);
            if (!Double.isNaN(v)) sig.item.setData(v);
        }
    }

    CaptureConfig buildConfig() {
        CaptureConfig c = new CaptureConfig();
        c.bitrate = Integer.parseInt(prop("bitrate", "500000"));
        c.samplePoint = Double.parseDouble(prop("sample.point", "0.875"));
        if (c.samplePoint > 1.0) c.samplePoint /= 100.0; // accept 87.5
        c.serial = prop("device.serial", "");
        c.interfaceGuid = prop("device.guid", "");
        c.ifName = prop("interface.name", "can0");
        c.hwTimestamp = Boolean.parseBoolean(prop("hw.timestamp", "true"));
        c.deviceTimestamps = prop("timestamp.source", "host").equalsIgnoreCase("device");
        c.overlapped = !prop("rx.mode", "overlapped").equalsIgnoreCase("sync");
        c.flushIntervalMs = Math.max(100, Integer.parseInt(prop("flush.interval.ms", "1000")));
        c.logDir = resolveLogDir();
        return c;
    }

    private String prop(String key, String def) {
        String v = properties.getProperty(key);
        return v == null || v.trim().length() == 0 ? def : v.trim();
    }

    /** log.dir property, else "<RomRaider logger output directory>/can", else "<user.home>/can". */
    File resolveLogDir() {
        String dir = prop("log.dir", "");
        if (dir.length() > 0) return new File(dir);
        String base = null;
        try {
            base = SettingsManager.getSettings().getLoggerOutputDirPath();
        } catch (Throwable t) {
            LOGGER.warn("candleLight: could not read logger output directory from settings: " + t);
        }
        if (base == null || base.trim().length() == 0) base = System.getProperty("user.home");
        return new File(base, "can");
    }

    // ------------------------------------------------------------------ status

    public int getState() {
        CanCaptureSession s = session;
        if (s != null) {
            if (s.isRunning()) return STATE_CAPTURING;
            if (s.isFailed()) return STATE_ERROR;
        }
        return state;
    }

    public CanCaptureSession getSession() {
        return latest();
    }

    public String getLastError() {
        CanCaptureSession s = session;
        if (s != null && s.isFailed()) return s.getLastError();
        return lastError;
    }

    public String getStatusText() {
        StringBuilder sb = new StringBuilder();
        int st = getState();
        sb.append("State: ").append(st == STATE_CAPTURING ? "capturing (listen-only)"
                : st == STATE_REFUSED ? "REFUSED - adapter lacks listen-only support"
                : st == STATE_ERROR ? "error" : "stopped").append('\n');
        String err = getLastError();
        if (err != null) sb.append("Last error: ").append(err).append('\n');
        CanCaptureSession s = latest();
        if (s != null) {
            if (s.getDeviceInfo() != null) sb.append("Adapter serial: ").append(s.getDeviceInfo().serial).append('\n');
            if (s.getBitTiming() != null) sb.append("Bit timing: ").append(s.getBitTiming()).append('\n');
            sb.append("Frames: ").append(s.getTotalFrames()).append("   error frames: ").append(s.getErrorFrames())
                    .append("   overflows: ").append(s.getOverflows()).append("   USB errors: ")
                    .append(s.getUsbErrors()).append('\n');
            if (s.getLogFile() != null) sb.append("Log file: ").append(s.getLogFile().getAbsolutePath()).append('\n');
        } else {
            sb.append("Log directory: ").append(resolveLogDir().getAbsolutePath()).append('\n');
        }
        sb.append('\n').append("Capture runs while any \"CAN ...\" parameter is ticked in the logger's\n")
                .append("External parameter list (Data, Graph or Dashboard tab).");
        return sb.toString();
    }
}
