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
import static com.romraider.logger.external.candlelight.io.WinNative.*;

import java.io.File;
import java.io.IOException;
import java.util.ArrayList;
import java.util.List;

import org.apache.log4j.Logger;

import com.sun.jna.Memory;
import com.sun.jna.Pointer;
import com.sun.jna.ptr.IntByReference;

/**
 * One passive capture session: opens the adapter, configures it strictly
 * listen-only, reads bulk IN frames on a background thread and writes them to
 * a candump log file. Never transmits.
 */
public final class CanCaptureSession {
    private static final Logger LOGGER = Logger.getLogger(CanCaptureSession.class);
    private static final int CHANNEL = 0;
    private static final int WAIT_SLICE_MS = 100;
    private static final int MAX_CONSECUTIVE_ERRORS = 10;
    /** Overlapped buffers that could not be confirmed idle at shutdown are parked here, never freed. */
    private static final List<Object> LEAKED = new ArrayList<Object>();

    public interface FrameListener {
        void onFrame(CanFrame frame);
    }

    private final CaptureConfig cfg;
    private final FrameListener listener;
    private final Object cleanupLock = new Object();

    private CandleLightDevice dev;
    private CandumpWriter writer;
    private CaptureInfoWriter info;
    private Thread thread;
    private volatile boolean running;
    private volatile boolean failed;
    private volatile String lastError;

    private GsUsb.DeviceConfig deviceConfig;
    private GsUsb.BtConst btConst;
    private GsUsb.BitTiming bitTiming;
    private int modeFlags;

    // statistics (single writer: reader thread)
    private volatile long totalFrames;
    private volatile long errorFrames;
    private volatile long overflows;
    private volatile long usbErrors;
    private volatile long ignoredEchoes;
    private volatile long ignoredOtherChannel;
    private volatile long shortTransfers;
    private volatile double framesPerSecond;

    // timing
    private long anchorEpochUs;
    private long anchorNanos;
    private boolean hwBaseSet;
    private long hwLast;
    private long hwAccumUs;
    private long hwBaseEpochUs;

    private long lastStatsNanos;
    private long lastStatsFrames;
    private long lastFlushNanos;

    public CanCaptureSession(CaptureConfig cfg, FrameListener listener) {
        this.cfg = cfg;
        this.listener = listener;
    }

    /** Open, configure listen-only and start reading. Throws on any failure (device left reset/closed). */
    public void start() throws IOException {
        if (cfg.logDir == null) throw new IOException("No CAN log directory configured");
        dev = CandleLightDevice.open(cfg.serial, cfg.interfaceGuid);
        LOGGER.info("candleLight: opened " + dev.getInfo());
        boolean ok = false;
        try {
            try {
                dev.controlOut(BREQ_HOST_FORMAT, 1, encodeHostConfig());
            } catch (CandleLightException e) {
                // Linux no longer sends HOST_FORMAT; firmware only supports little-endian anyway.
                LOGGER.warn("candleLight: HOST_FORMAT not accepted (continuing): " + e.getMessage());
            }
            deviceConfig = new GsUsb.DeviceConfig(dev.controlIn(BREQ_DEVICE_CONFIG, 1, GsUsb.DeviceConfig.SIZE));
            LOGGER.info("candleLight: DEVICE_CONFIG " + deviceConfig);
            btConst = new GsUsb.BtConst(dev.controlIn(BREQ_BT_CONST, CHANNEL, GsUsb.BtConst.SIZE));
            LOGGER.info("candleLight: BT_CONST " + btConst);

            // SAFETY: refuse to go on the bus unless the adapter can be silent.
            if (!btConst.has(FEATURE_LISTEN_ONLY)) {
                throw new CandleLightException.ListenOnlyUnsupported("candleLight adapter does not advertise "
                        + "GS_CAN_FEATURE_LISTEN_ONLY (feature=0x" + Integer.toHexString(btConst.feature)
                        + "); refusing to start the CAN channel");
            }
            bitTiming = GsUsb.calcBitTiming(btConst, cfg.bitrate, cfg.samplePoint);
            LOGGER.info("candleLight: bit timing " + bitTiming);

            dev.controlOut(BREQ_MODE, CHANNEL, encodeMode(CAN_MODE_RESET, 0));
            dev.controlOut(BREQ_BITTIMING, CHANNEL, bitTiming.encode());
            dev.setPipeTimeout(dev.getBulkInPipe(), cfg.overlapped ? 0 : cfg.readTimeoutMs, !cfg.overlapped);

            writer = CandumpWriter.create(cfg.logDir, cfg.ifName);

            modeFlags = FEATURE_LISTEN_ONLY;
            if (cfg.hwTimestamp && btConst.has(FEATURE_HW_TIMESTAMP)) modeFlags |= FEATURE_HW_TIMESTAMP;
            anchorClock();
            info = CaptureInfoWriter.create(writer.getFile(), dev.getInfo().serial, (int) Math.round(bitTiming.bitrate),
                    bitTiming.samplePoint, modeFlags,
                    (modeFlags & FEATURE_LISTEN_ONLY) != 0, hostMicros());
            dev.controlOut(BREQ_MODE, CHANNEL, encodeMode(CAN_MODE_START, modeFlags));
            LOGGER.info("candleLight: channel " + CHANNEL + " started, mode flags 0x" + Integer.toHexString(modeFlags)
                    + " (" + featureNames(modeFlags) + "), logging to " + writer.getFile().getAbsolutePath());

            running = true;
            lastStatsNanos = lastFlushNanos = System.nanoTime();
            thread = new Thread(new Runnable() {
                public void run() {
                    readerLoop();
                }
            }, "candleLight CAN reader");
            thread.setDaemon(true);
            thread.start();
            ok = true;
        } finally {
            if (!ok) {
                running = false;
                cleanup(true);
                if (writer != null && writer.getLines() == 0 && !writer.getFile().delete()) {
                    LOGGER.debug("candleLight: could not delete empty " + writer.getFile());
                }
            }
        }
    }

    /** Anchor wall-clock time at a millisecond tick edge, then extend it with System.nanoTime(). */
    private void anchorClock() {
        long t0 = System.currentTimeMillis();
        long t;
        long spinUntil = System.nanoTime() + 50000000L;
        while ((t = System.currentTimeMillis()) == t0 && System.nanoTime() < spinUntil) {
            // spin (bounded) to land on a clock tick edge
        }
        anchorNanos = System.nanoTime();
        anchorEpochUs = t * 1000L;
        hwBaseSet = false;
    }

    private long hostMicros() {
        return anchorEpochUs + (System.nanoTime() - anchorNanos) / 1000L;
    }

    /** Stop reading, reset the CAN channel, release USB handles and close the log file. Idempotent. */
    public void stop() {
        running = false;
        Thread t = thread;
        if (t != null && t != Thread.currentThread()) {
            joinQuietly(t, 3000);
            if (t.isAlive()) {
                LOGGER.warn("candleLight: reader thread slow to stop, aborting bulk IN pipe");
                try {
                    dev.abortBulkIn();
                } catch (Throwable ignored) {
                    // best effort
                }
                joinQuietly(t, 3000);
            }
        }
        cleanup(t == null || !t.isAlive());
    }

    private static void joinQuietly(Thread t, long ms) {
        try {
            t.join(ms);
        } catch (InterruptedException e) {
            Thread.currentThread().interrupt();
        }
    }

    private void cleanup(boolean readerIdle) {
        synchronized (cleanupLock) {
            if (dev != null && dev.isOpen()) {
                try {
                    dev.controlOut(BREQ_MODE, CHANNEL, encodeMode(CAN_MODE_RESET, 0));
                } catch (Throwable e) {
                    LOGGER.warn("candleLight: MODE reset on shutdown failed: " + e.getMessage());
                }
                if (readerIdle) {
                    dev.close();
                } else {
                    LOGGER.error("candleLight: reader thread did not stop; leaving USB handle open to avoid "
                            + "freeing memory with I/O in flight");
                }
            }
            if (writer != null) {
                try {
                    writer.close();
                } catch (IOException e) {
                    LOGGER.warn("candleLight: closing log failed: " + e.getMessage());
                }
            }
            if (info != null) {
                info.close(hostMicros(), totalFrames, errorFrames, overflows);
                info = null;
            }
        }
    }

    // ------------------------------------------------------------------ reader

    private void readerLoop() {
        try {
            if (cfg.overlapped) readOverlapped();
            else readSync();
        } catch (Throwable t) {
            if (running) {
                failed = true;
                lastError = t.getMessage() == null ? t.toString() : t.getMessage();
                LOGGER.error("candleLight: capture stopped by error: " + lastError, t);
            }
        } finally {
            running = false;
            try {
                if (writer != null) writer.flush();
            } catch (IOException ignored) {
                // reported on close
            }
            if (failed) cleanup(true);
            LOGGER.info("candleLight: reader stopped; frames=" + totalFrames + " errorFrames=" + errorFrames
                    + " overflows=" + overflows + " usbErrors=" + usbErrors
                    + (writer == null ? "" : " file=" + writer.getFile().getAbsolutePath()));
        }
    }

    private int bufferLength() {
        int mps = Math.max(64, dev.getBulkInMaxPacket());
        return mps * 8; // multiple of wMaxPacketSize; a gs_usb frame is a single short packet
    }

    private void readOverlapped() throws IOException {
        final WinUsb w = WinUsb.INSTANCE;
        final Kernel32 k = Kernel32.INSTANCE;
        final Pointer ih = dev.usbHandle();
        final byte pipe = dev.getBulkInPipe();
        final int n = Math.max(2, cfg.urbCount);
        final int len = bufferLength();
        final Memory[] bufs = new Memory[n];
        final Memory[] ovs = new Memory[n];
        final Pointer[] events = new Pointer[n];
        final boolean[] pending = new boolean[n];
        final byte[] tmp = new byte[len];
        final IntByReference xfer = new IntByReference();
        try {
            for (int i = 0; i < n; i++) {
                bufs[i] = new Memory(len);
                ovs[i] = new Memory(OVERLAPPED_SIZE);
                events[i] = k.CreateEventW(null, true, false, null);
                if (isInvalidHandle(events[i])) {
                    events[i] = null;
                    throw new CandleLightException("CreateEvent failed", lastError());
                }
            }
            for (int i = 0; i < n; i++) submit(w, k, ih, pipe, bufs[i], ovs[i], events[i], len, pending, i);

            int idx = 0;
            int consecutiveErrors = 0;
            while (running) {
                int r = k.WaitForSingleObject(events[idx], WAIT_SLICE_MS);
                if (r == WAIT_TIMEOUT) {
                    housekeeping();
                    continue;
                }
                if (r != WAIT_OBJECT_0) throw new CandleLightException("WaitForSingleObject failed", lastError());
                long hostUs = hostMicros();
                pending[idx] = false;
                if (w.WinUsb_GetOverlappedResult(ih, ovs[idx], xfer, false)) {
                    int got = xfer.getValue();
                    if (got > 0) {
                        bufs[idx].read(0, tmp, 0, Math.min(got, len));
                        handleTransfer(tmp, Math.min(got, len), hostUs);
                    }
                    consecutiveErrors = 0;
                } else {
                    int err = lastError();
                    if (!running) break;
                    readError(err, ++consecutiveErrors);
                }
                if (running) submit(w, k, ih, pipe, bufs[idx], ovs[idx], events[idx], len, pending, idx);
                idx = (idx + 1) % n;
                housekeeping();
            }
        } finally {
            boolean anyPending = false;
            for (boolean p : pending) anyPending |= p;
            if (anyPending) {
                dev.abortBulkIn();
                for (int i = 0; i < n; i++) {
                    if (!pending[i]) continue;
                    if (k.WaitForSingleObject(events[i], 2000) == WAIT_OBJECT_0) {
                        w.WinUsb_GetOverlappedResult(ih, ovs[i], xfer, false);
                        pending[i] = false;
                    }
                }
            }
            boolean leaked = false;
            for (int i = 0; i < n; i++) {
                if (pending[i]) {
                    leaked = true;
                } else if (events[i] != null) {
                    k.CloseHandle(events[i]);
                }
            }
            if (leaked) {
                synchronized (LEAKED) {
                    LEAKED.add(new Object[]{bufs, ovs, events});
                }
                LOGGER.error("candleLight: some bulk reads did not complete after abort; buffers parked");
            }
        }
    }

    private static void submit(WinUsb w, Kernel32 k, Pointer ih, byte pipe, Memory buf, Memory ov, Pointer event,
                               int len, boolean[] pending, int i) throws CandleLightException {
        ov.clear();
        ov.setPointer(OVERLAPPED_EVENT_OFFSET, event);
        k.ResetEvent(event);
        if (!w.WinUsb_ReadPipe(ih, pipe, buf, len, null, ov)) {
            int err = lastError();
            if (err != ERROR_IO_PENDING) throw new CandleLightException("WinUsb_ReadPipe failed", err);
        }
        pending[i] = true;
    }

    private void readSync() throws IOException {
        final WinUsb w = WinUsb.INSTANCE;
        final Pointer ih = dev.usbHandle();
        final byte pipe = dev.getBulkInPipe();
        final int len = bufferLength();
        final Memory buf = new Memory(len);
        final byte[] tmp = new byte[len];
        final IntByReference xfer = new IntByReference();
        int consecutiveErrors = 0;
        while (running) {
            xfer.setValue(0);
            if (w.WinUsb_ReadPipe(ih, pipe, buf, len, xfer, null)) {
                long hostUs = hostMicros();
                int got = Math.min(len, xfer.getValue());
                if (got > 0) {
                    buf.read(0, tmp, 0, got);
                    handleTransfer(tmp, got, hostUs);
                }
                consecutiveErrors = 0;
            } else {
                int err = lastError();
                if (!running) break;
                if (err != ERROR_SEM_TIMEOUT) readError(err, ++consecutiveErrors);
            }
            housekeeping();
        }
    }

    private void readError(int err, int consecutive) throws CandleLightException {
        usbErrors++;
        lastError = "Bulk IN read: " + describeError(err);
        LOGGER.warn("candleLight: " + lastError);
        if (err == ERROR_DEVICE_NOT_CONNECTED || err == ERROR_BAD_COMMAND || err == ERROR_GEN_FAILURE
                || err == ERROR_FILE_NOT_FOUND || err == ERROR_OPERATION_ABORTED
                || consecutive >= MAX_CONSECUTIVE_ERRORS) {
            throw new CandleLightException("Bulk IN read failed (adapter unplugged?)", err);
        }
    }

    private void housekeeping() {
        long now = System.nanoTime();
        long dt = now - lastStatsNanos;
        if (dt >= 1000000000L) {
            long frames = totalFrames;
            framesPerSecond = (frames - lastStatsFrames) * 1e9 / dt;
            lastStatsFrames = frames;
            lastStatsNanos = now;
            final CaptureInfoWriter i = info;
            if (i != null) i.poll(hostMicros());
        }
        if (now - lastFlushNanos >= cfg.flushIntervalMs * 1000000L) {
            lastFlushNanos = now;
            try {
                writer.flush();
            } catch (IOException e) {
                LOGGER.warn("candleLight: log flush failed: " + e.getMessage());
            }
        }
    }

    // ------------------------------------------------------------------ frame decode

    private void handleTransfer(byte[] b, int len, long hostUs) throws IOException {
        final boolean ts = (modeFlags & FEATURE_HW_TIMESTAMP) != 0;
        final int frameSize = ts ? HOST_FRAME_SIZE_TS : HOST_FRAME_SIZE;
        if (len < HOST_FRAME_SIZE) {
            shortTransfers++;
            return;
        }
        for (int off = 0; off + HOST_FRAME_SIZE <= len; off += frameSize) {
            int echoId = le32(b, off);
            int canId = le32(b, off + 4);
            int dlc = b[off + 8] & 0xFF;
            int channel = b[off + 9] & 0xFF;
            int flags = b[off + 10] & 0xFF;
            long hwTs = (ts && off + HOST_FRAME_SIZE_TS <= len) ? ule32(b, off + 20) : -1L;
            if (echoId != ECHO_ID_RX) { // TX echo: cannot happen, we never transmit
                ignoredEchoes++;
                continue;
            }
            if (channel != CHANNEL) {
                ignoredOtherChannel++;
                continue;
            }
            byte[] data = new byte[8];
            System.arraycopy(b, off + 12, data, 0, 8);
            long when = frameTime(hostUs, hwTs);
            CanFrame f = new CanFrame(canId, dlc, data, when);
            totalFrames++;
            if (f.isError()) errorFrames++;
            writer.write(f);
            if (!f.isError() && listener != null) {
                try {
                    listener.onFrame(f);
                } catch (Throwable t) {
                    LOGGER.debug("candleLight: frame listener error", t);
                }
            }
            if ((flags & FRAME_FLAG_OVERFLOW) != 0) {
                overflows++;
                // Same synthetic error frame the Linux gs_usb driver emits for GS_CAN_FLAG_OVERFLOW.
                byte[] ed = new byte[8];
                ed[1] = (byte) CAN_ERR_CRTL_RX_OVERFLOW;
                writer.write(new CanFrame(CAN_ERR_FLAG | CAN_ERR_CRTL, 8, ed, when));
            }
        }
    }

    private long frameTime(long hostUs, long hwTs) {
        if (!cfg.deviceTimestamps || hwTs < 0) return hostUs;
        if (!hwBaseSet) {
            hwBaseSet = true;
            hwLast = hwTs;
            hwAccumUs = 0;
            hwBaseEpochUs = hostUs;
        } else {
            hwAccumUs += (hwTs - hwLast) & 0xFFFFFFFFL; // 32-bit microsecond counter wraps every ~71.6 min
            hwLast = hwTs;
        }
        return hwBaseEpochUs + hwAccumUs;
    }

    // ------------------------------------------------------------------ status

    public boolean isRunning() {
        return running;
    }

    public boolean isFailed() {
        return failed;
    }

    public String getLastError() {
        return lastError;
    }

    public long getTotalFrames() {
        return totalFrames;
    }

    public long getErrorFrames() {
        return errorFrames;
    }

    public long getOverflows() {
        return overflows;
    }

    public long getUsbErrors() {
        return usbErrors;
    }

    public long getIgnoredEchoes() {
        return ignoredEchoes;
    }

    public long getIgnoredOtherChannel() {
        return ignoredOtherChannel;
    }

    public long getShortTransfers() {
        return shortTransfers;
    }

    public double getFramesPerSecond() {
        return running ? framesPerSecond : 0.0;
    }

    public File getLogFile() {
        return writer == null ? null : writer.getFile();
    }

    public CandleLightDevice.Info getDeviceInfo() {
        return dev == null ? null : dev.getInfo();
    }

    public GsUsb.DeviceConfig getDeviceConfig() {
        return deviceConfig;
    }

    public GsUsb.BtConst getBtConst() {
        return btConst;
    }

    public GsUsb.BitTiming getBitTiming() {
        return bitTiming;
    }

    public int getModeFlags() {
        return modeFlags;
    }
}
