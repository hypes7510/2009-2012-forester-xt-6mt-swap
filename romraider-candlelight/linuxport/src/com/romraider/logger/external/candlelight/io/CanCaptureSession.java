/*
 * Decompiled with CFR 0.152.
 * 
 * Could not load the following classes:
 *  com.sun.jna.Memory
 *  com.sun.jna.Pointer
 *  com.sun.jna.ptr.IntByReference
 *  org.apache.log4j.Logger
 */
package com.romraider.logger.external.candlelight.io;

import com.romraider.logger.external.candlelight.io.CanFrame;
import com.romraider.logger.external.candlelight.io.CandleLightDevice;
import com.romraider.logger.external.candlelight.io.CandleLightException;
import com.romraider.logger.external.candlelight.io.CandumpWriter;
import com.romraider.logger.external.candlelight.io.CaptureConfig;
import com.romraider.logger.external.candlelight.io.CaptureInfoWriter;
import com.romraider.logger.external.candlelight.io.GsUsb;
import com.romraider.logger.external.candlelight.io.WinNative;
import com.sun.jna.Memory;
import com.sun.jna.Pointer;
import com.sun.jna.ptr.IntByReference;
import java.io.File;
import java.io.IOException;
import java.util.ArrayList;
import java.util.List;
import org.apache.log4j.Logger;

public final class CanCaptureSession {
    private static final Logger LOGGER = Logger.getLogger(CanCaptureSession.class);
    private static final int CHANNEL = 0;
    private static final int WAIT_SLICE_MS = 100;
    private static final int MAX_CONSECUTIVE_ERRORS = 10;
    private static final List<Object> LEAKED = new ArrayList<Object>();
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
    private volatile long totalFrames;
    private volatile long errorFrames;
    private volatile long overflows;
    private volatile long usbErrors;
    private volatile long ignoredEchoes;
    private volatile long ignoredOtherChannel;
    private volatile long shortTransfers;
    private volatile double framesPerSecond;
    private long anchorEpochUs;
    private long anchorNanos;
    private boolean hwBaseSet;
    private long hwLast;
    private long hwAccumUs;
    private long hwBaseEpochUs;
    private long lastStatsNanos;
    private long lastStatsFrames;
    private long lastFlushNanos;
    private static final int ES_CONTINUOUS = Integer.MIN_VALUE;
    private static final int ES_SYSTEM_REQUIRED = 1;

    public CanCaptureSession(CaptureConfig captureConfig, FrameListener frameListener) {
        this.cfg = captureConfig;
        this.listener = frameListener;
    }

    public void start() throws IOException {
        if (this.cfg.logDir == null) {
            throw new IOException("No CAN log directory configured");
        }
        this.dev = CandleLightDevice.open(this.cfg.serial, this.cfg.interfaceGuid);
        LOGGER.info((Object)("candleLight: opened " + this.dev.getInfo()));
        boolean bl = false;
        try {
            try {
                this.dev.controlOut(0, 1, GsUsb.encodeHostConfig());
            }
            catch (CandleLightException candleLightException) {
                LOGGER.warn((Object)("candleLight: HOST_FORMAT not accepted (continuing): " + candleLightException.getMessage()));
            }
            this.deviceConfig = new GsUsb.DeviceConfig(this.dev.controlIn(5, 1, 12));
            LOGGER.info((Object)("candleLight: DEVICE_CONFIG " + this.deviceConfig));
            this.btConst = new GsUsb.BtConst(this.dev.controlIn(4, 0, 40));
            LOGGER.info((Object)("candleLight: BT_CONST " + this.btConst));
            if (!this.btConst.has(1)) {
                throw new CandleLightException.ListenOnlyUnsupported("candleLight adapter does not advertise GS_CAN_FEATURE_LISTEN_ONLY (feature=0x" + Integer.toHexString(this.btConst.feature) + "); refusing to start the CAN channel");
            }
            this.bitTiming = GsUsb.calcBitTiming(this.btConst, this.cfg.bitrate, this.cfg.samplePoint);
            LOGGER.info((Object)("candleLight: bit timing " + this.bitTiming));
            this.dev.controlOut(2, 0, GsUsb.encodeMode(0, 0));
            this.dev.controlOut(1, 0, this.bitTiming.encode());
            this.dev.setPipeTimeout(this.dev.getBulkInPipe(), this.cfg.overlapped ? 0 : this.cfg.readTimeoutMs, !this.cfg.overlapped);
            this.writer = CandumpWriter.create(this.cfg.logDir, this.cfg.ifName, this.cfg.sessionName);
            this.modeFlags = 1;
            if (this.cfg.hwTimestamp && this.btConst.has(16)) {
                this.modeFlags |= 0x10;
            }
            this.anchorClock();
            this.info = CaptureInfoWriter.create(this.writer.getFile(), this.dev.getInfo().serial, (int)Math.round(this.bitTiming.bitrate), this.bitTiming.samplePoint, this.modeFlags, (this.modeFlags & 1) != 0, this.hostMicros(), this.cfg.sessionName);
            this.dev.controlOut(2, 0, GsUsb.encodeMode(1, this.modeFlags));
            LOGGER.info((Object)("candleLight: channel 0 started, mode flags 0x" + Integer.toHexString(this.modeFlags) + " (" + GsUsb.featureNames(this.modeFlags) + "), logging to " + this.writer.getFile().getAbsolutePath()));
            this.running = true;
            this.lastStatsNanos = this.lastFlushNanos = System.nanoTime();
            this.thread = new Thread(new Runnable(){

                @Override
                public void run() {
                    CanCaptureSession.this.readerLoop();
                }
            }, "candleLight CAN reader");
            this.thread.setDaemon(true);
            this.thread.setPriority(10);
            this.thread.start();
            bl = true;
        }
        finally {
            if (!bl) {
                this.running = false;
                this.cleanup(true);
                if (this.writer != null && this.writer.getLines() == 0L && !this.writer.getFile().delete()) {
                    LOGGER.debug((Object)("candleLight: could not delete empty " + this.writer.getFile()));
                }
            }
        }
    }

    private void anchorClock() {
        long l;
        long l2 = System.currentTimeMillis();
        long l3 = System.nanoTime() + 50000000L;
        while ((l = System.currentTimeMillis()) == l2 && System.nanoTime() < l3) {
        }
        this.anchorNanos = System.nanoTime();
        this.anchorEpochUs = l * 1000L;
        this.hwBaseSet = false;
    }

    public long nowEpochUs() {
        return this.hostMicros();
    }

    private long hostMicros() {
        return this.anchorEpochUs + (System.nanoTime() - this.anchorNanos) / 1000L;
    }

    public void stop() {
        this.running = false;
        Thread thread = this.thread;
        if (thread != null && thread != Thread.currentThread()) {
            CanCaptureSession.joinQuietly(thread, 3000L);
            if (thread.isAlive()) {
                LOGGER.warn((Object)"candleLight: reader thread slow to stop, aborting bulk IN pipe");
                try {
                    this.dev.abortBulkIn();
                }
                catch (Throwable throwable) {
                    // empty catch block
                }
                CanCaptureSession.joinQuietly(thread, 3000L);
            }
        }
        this.cleanup(thread == null || !thread.isAlive());
    }

    private static void joinQuietly(Thread thread, long l) {
        try {
            thread.join(l);
        }
        catch (InterruptedException interruptedException) {
            Thread.currentThread().interrupt();
        }
    }

    /*
     * WARNING - Removed try catching itself - possible behaviour change.
     */
    private void cleanup(boolean bl) {
        synchronized (this.cleanupLock) {
            if (this.dev != null && this.dev.isOpen()) {
                try {
                    this.dev.controlOut(2, 0, GsUsb.encodeMode(0, 0));
                }
                catch (Throwable throwable) {
                    LOGGER.warn((Object)("candleLight: MODE reset on shutdown failed: " + throwable.getMessage()));
                }
                if (bl) {
                    this.dev.close();
                } else {
                    LOGGER.error((Object)"candleLight: reader thread did not stop; leaving USB handle open to avoid freeing memory with I/O in flight");
                }
            }
            if (this.writer != null) {
                try {
                    this.writer.close();
                }
                catch (IOException iOException) {
                    LOGGER.warn((Object)("candleLight: closing log failed: " + iOException.getMessage()));
                }
            }
            if (this.info != null) {
                this.info.close(this.hostMicros(), this.totalFrames, this.errorFrames, this.overflows);
                this.info = null;
            }
        }
    }

    private static void keepAwake(boolean bl) {
        if (LinuxUsb.LINUX) {
            LinuxUsb.keepAwake(bl);
            return;
        }
        try {
            WinNative.Kernel32.INSTANCE.SetThreadExecutionState(bl ? -2147483647 : Integer.MIN_VALUE);
        }
        catch (Throwable throwable) {
            LOGGER.debug((Object)("candleLight: SetThreadExecutionState unavailable: " + throwable));
        }
    }

    private void readerLoop() {
        CanCaptureSession.keepAwake(true);
        try {
            if (LinuxUsb.LINUX) {
                this.readLinux();
            } else if (this.cfg.overlapped) {
                this.readOverlapped();
            } else {
                this.readSync();
            }
        }
        catch (Throwable throwable) {
            if (this.running) {
                this.failed = true;
                this.lastError = throwable.getMessage() == null ? throwable.toString() : throwable.getMessage();
                LOGGER.error((Object)("candleLight: capture stopped by error: " + this.lastError), throwable);
            }
        }
        finally {
            this.running = false;
            CanCaptureSession.keepAwake(false);
            try {
                if (this.writer != null) {
                    this.writer.flush();
                }
            }
            catch (IOException iOException) {
                // empty
            }
            if (this.failed) {
                this.cleanup(true);
            }
            LOGGER.info((Object)("candleLight: reader stopped; frames=" + this.totalFrames + " errorFrames=" + this.errorFrames + " overflows=" + this.overflows + " usbErrors=" + this.usbErrors + (this.writer == null ? "" : " file=" + this.writer.getFile().getAbsolutePath())));
        }
    }

    private int bufferLength() {
        int n = Math.max(64, this.dev.getBulkInMaxPacket());
        return n * 8;
    }

    /** Linux: synchronous libusb bulk IN reads (receive only). */
    private void readLinux() throws IOException {
        int n = this.bufferLength();
        byte[] byArray = new byte[n];
        IntByReference intByReference = new IntByReference();
        int n2 = 0;
        while (this.running) {
            intByReference.setValue(0);
            int rc = this.dev.bulkReadLinux(byArray, intByReference);
            long l = this.hostMicros();
            int n3 = Math.min(n, intByReference.getValue());
            if (n3 > 0) {
                this.handleTransfer(byArray, n3, l);
            }
            if (rc == 0 || rc == LinuxUsb.ERROR_TIMEOUT) {
                n2 = 0;
            } else {
                if (!this.running) break;
                ++this.usbErrors;
                ++n2;
                this.lastError = "Bulk IN read: " + LinuxUsb.err(rc);
                LOGGER.warn((Object)("candleLight: " + this.lastError));
                if (rc == LinuxUsb.ERROR_NO_DEVICE || n2 >= 10) {
                    throw new CandleLightException("Bulk IN read failed (adapter unplugged?): " + LinuxUsb.err(rc));
                }
            }
            this.housekeeping();
        }
    }

    private void readOverlapped() throws IOException {
        WinNative.WinUsb winUsb = WinNative.WinUsb.INSTANCE;
        WinNative.Kernel32 kernel32 = WinNative.Kernel32.INSTANCE;
        Pointer pointer = this.dev.usbHandle();
        byte by = this.dev.getBulkInPipe();
        int n3 = Math.max(2, this.cfg.urbCount);
        int n4 = this.bufferLength();
        Memory[] memoryArray = new Memory[n3];
        Memory[] memoryArray2 = new Memory[n3];
        Pointer[] pointerArray = new Pointer[n3];
        boolean[] blArray2 = new boolean[n3];
        byte[] byArray = new byte[n4];
        IntByReference intByReference = new IntByReference();
        try {
            int n2;
            for (n2 = 0; n2 < n3; ++n2) {
                memoryArray[n2] = new Memory((long)n4);
                memoryArray2[n2] = new Memory((long)WinNative.OVERLAPPED_SIZE);
                pointerArray[n2] = kernel32.CreateEventW(null, true, false, null);
                if (!WinNative.isInvalidHandle(pointerArray[n2])) continue;
                pointerArray[n2] = null;
                throw new CandleLightException("CreateEvent failed", WinNative.lastError());
            }
            for (n2 = 0; n2 < n3; ++n2) {
                CanCaptureSession.submit(winUsb, kernel32, pointer, by, memoryArray[n2], memoryArray2[n2], pointerArray[n2], n4, blArray2, n2);
            }
            n2 = 0;
            int n5 = 0;
            while (this.running) {
                int n = kernel32.WaitForSingleObject(pointerArray[n2], 100);
                if (n == 258) {
                    this.housekeeping();
                    continue;
                }
                if (n != 0) {
                    throw new CandleLightException("WaitForSingleObject failed", WinNative.lastError());
                }
                long l = this.hostMicros();
                blArray2[n2] = false;
                if (winUsb.WinUsb_GetOverlappedResult(pointer, (Pointer)memoryArray2[n2], intByReference, false)) {
                    int n6 = intByReference.getValue();
                    if (n6 > 0) {
                        memoryArray[n2].read(0L, byArray, 0, Math.min(n6, n4));
                        this.handleTransfer(byArray, Math.min(n6, n4), l);
                    }
                    n5 = 0;
                } else {
                    int n6 = WinNative.lastError();
                    if (!this.running) break;
                    this.readError(n6, ++n5);
                }
                if (this.running) {
                    CanCaptureSession.submit(winUsb, kernel32, pointer, by, memoryArray[n2], memoryArray2[n2], pointerArray[n2], n4, blArray2, n2);
                }
                n2 = (n2 + 1) % n3;
                this.housekeeping();
            }
        }
        finally {
            boolean pending = false;
            for (boolean b2 : blArray2) {
                pending |= b2;
            }
            if (pending) {
                this.dev.abortBulkIn();
                for (int i = 0; i < n3; ++i) {
                    if (!blArray2[i] || kernel32.WaitForSingleObject(pointerArray[i], 2000) != 0) continue;
                    winUsb.WinUsb_GetOverlappedResult(pointer, (Pointer)memoryArray2[i], intByReference, false);
                    blArray2[i] = false;
                }
            }
            boolean leaked = false;
            for (int i = 0; i < n3; ++i) {
                if (blArray2[i]) {
                    leaked = true;
                    continue;
                }
                if (pointerArray[i] == null) continue;
                kernel32.CloseHandle(pointerArray[i]);
            }
            if (leaked) {
                synchronized (LEAKED) {
                    LEAKED.add(new Object[]{memoryArray, memoryArray2, pointerArray});
                }
                LOGGER.error((Object)"candleLight: some bulk reads did not complete after abort; buffers parked");
            }
        }
    }

    private static void submit(WinNative.WinUsb winUsb, WinNative.Kernel32 kernel32, Pointer pointer, byte by, Memory memory, Memory memory2, Pointer pointer2, int n, boolean[] blArray, int n2) throws CandleLightException {
        int n3;
        memory2.clear();
        memory2.setPointer((long)WinNative.OVERLAPPED_EVENT_OFFSET, pointer2);
        kernel32.ResetEvent(pointer2);
        if (!winUsb.WinUsb_ReadPipe(pointer, by, (Pointer)memory, n, null, (Pointer)memory2) && (n3 = WinNative.lastError()) != 997) {
            throw new CandleLightException("WinUsb_ReadPipe failed", n3);
        }
        blArray[n2] = true;
    }

    private void readSync() throws IOException {
        WinNative.WinUsb winUsb = WinNative.WinUsb.INSTANCE;
        Pointer pointer = this.dev.usbHandle();
        byte by = this.dev.getBulkInPipe();
        int n = this.bufferLength();
        Memory memory = new Memory((long)n);
        byte[] byArray = new byte[n];
        IntByReference intByReference = new IntByReference();
        int n2 = 0;
        while (this.running) {
            intByReference.setValue(0);
            if (winUsb.WinUsb_ReadPipe(pointer, by, (Pointer)memory, n, intByReference, null)) {
                long l = this.hostMicros();
                int n3 = Math.min(n, intByReference.getValue());
                if (n3 > 0) {
                    memory.read(0L, byArray, 0, n3);
                    this.handleTransfer(byArray, n3, l);
                }
                n2 = 0;
            } else {
                int n4 = WinNative.lastError();
                if (!this.running) break;
                if (n4 != 121) {
                    this.readError(n4, ++n2);
                }
            }
            this.housekeeping();
        }
    }

    private void readError(int n, int n2) throws CandleLightException {
        ++this.usbErrors;
        this.lastError = "Bulk IN read: " + WinNative.describeError(n);
        LOGGER.warn((Object)("candleLight: " + this.lastError));
        if (n == 1167 || n == 22 || n == 31 || n == 2 || n == 995 || n2 >= 10) {
            throw new CandleLightException("Bulk IN read failed (adapter unplugged?)", n);
        }
    }

    private void housekeeping() {
        long l = System.nanoTime();
        long l2 = l - this.lastStatsNanos;
        if (l2 >= 1000000000L) {
            long l3 = this.totalFrames;
            this.framesPerSecond = (double)(l3 - this.lastStatsFrames) * 1.0E9 / (double)l2;
            this.lastStatsFrames = l3;
            this.lastStatsNanos = l;
            CaptureInfoWriter captureInfoWriter = this.info;
            if (captureInfoWriter != null) {
                captureInfoWriter.poll(this.hostMicros());
            }
        }
        if (l - this.lastFlushNanos >= (long)this.cfg.flushIntervalMs * 1000000L) {
            this.lastFlushNanos = l;
            try {
                this.writer.flush();
            }
            catch (IOException iOException) {
                LOGGER.warn((Object)("candleLight: log flush failed: " + iOException.getMessage()));
            }
        }
    }

    private void handleTransfer(byte[] byArray, int n, long l) throws IOException {
        int n2;
        boolean bl = (this.modeFlags & 0x10) != 0;
        int n3 = n2 = bl ? 24 : 20;
        if (n < 20) {
            ++this.shortTransfers;
            return;
        }
        int n4 = 0;
        while (n4 + 20 <= n) {
            long l2;
            int n5 = GsUsb.le32(byArray, n4);
            int n6 = GsUsb.le32(byArray, n4 + 4);
            int n7 = byArray[n4 + 8] & 0xFF;
            int n8 = byArray[n4 + 9] & 0xFF;
            int n9 = byArray[n4 + 10] & 0xFF;
            long l3 = l2 = bl && n4 + 24 <= n ? GsUsb.ule32(byArray, n4 + 20) : -1L;
            if (n5 != -1) {
                ++this.ignoredEchoes;
            } else if (n8 != 0) {
                ++this.ignoredOtherChannel;
            } else {
                byte[] byArray2 = new byte[8];
                System.arraycopy(byArray, n4 + 12, byArray2, 0, 8);
                long l4 = this.frameTime(l, l2);
                CanFrame canFrame = new CanFrame(n6, n7, byArray2, l4);
                ++this.totalFrames;
                if (canFrame.isError()) {
                    ++this.errorFrames;
                }
                this.writer.write(canFrame);
                if (!canFrame.isError() && this.listener != null) {
                    try {
                        this.listener.onFrame(canFrame);
                    }
                    catch (Throwable throwable) {
                        LOGGER.debug((Object)"candleLight: frame listener error", throwable);
                    }
                }
                if ((n9 & 1) != 0) {
                    ++this.overflows;
                    byte[] byArray3 = new byte[8];
                    byArray3[1] = 1;
                    this.writer.write(new CanFrame(0x20000004, 8, byArray3, l4));
                }
            }
            n4 += n2;
        }
    }

    private long frameTime(long l, long l2) {
        if (!this.cfg.deviceTimestamps || l2 < 0L) {
            return l;
        }
        if (!this.hwBaseSet) {
            this.hwBaseSet = true;
            this.hwLast = l2;
            this.hwAccumUs = 0L;
            this.hwBaseEpochUs = l;
        } else {
            this.hwAccumUs += l2 - this.hwLast & 0xFFFFFFFFL;
            this.hwLast = l2;
        }
        return this.hwBaseEpochUs + this.hwAccumUs;
    }

    public boolean mark(String string) {
        CaptureInfoWriter captureInfoWriter = this.info;
        if (!this.running || captureInfoWriter == null) {
            return false;
        }
        captureInfoWriter.mark(this.hostMicros(), string);
        return true;
    }

    public String getSessionName() {
        return this.cfg.sessionName;
    }

    public boolean isRunning() {
        return this.running;
    }

    public boolean isFailed() {
        return this.failed;
    }

    public String getLastError() {
        return this.lastError;
    }

    public long getTotalFrames() {
        return this.totalFrames;
    }

    public long getErrorFrames() {
        return this.errorFrames;
    }

    public long getOverflows() {
        return this.overflows;
    }

    public long getUsbErrors() {
        return this.usbErrors;
    }

    public long getIgnoredEchoes() {
        return this.ignoredEchoes;
    }

    public long getIgnoredOtherChannel() {
        return this.ignoredOtherChannel;
    }

    public long getShortTransfers() {
        return this.shortTransfers;
    }

    public double getFramesPerSecond() {
        return this.running ? this.framesPerSecond : 0.0;
    }

    public File getLogFile() {
        return this.writer == null ? null : this.writer.getFile();
    }

    public CandleLightDevice.Info getDeviceInfo() {
        return this.dev == null ? null : this.dev.getInfo();
    }

    public GsUsb.DeviceConfig getDeviceConfig() {
        return this.deviceConfig;
    }

    public GsUsb.BtConst getBtConst() {
        return this.btConst;
    }

    public GsUsb.BitTiming getBitTiming() {
        return this.bitTiming;
    }

    public int getModeFlags() {
        return this.modeFlags;
    }

    public static interface FrameListener {
        public void onFrame(CanFrame var1);
    }
}

