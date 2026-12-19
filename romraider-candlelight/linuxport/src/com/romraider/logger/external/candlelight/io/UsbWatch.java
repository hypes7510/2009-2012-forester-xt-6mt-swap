/*
 * Decompiled with CFR 0.152.
 * 
 * Could not load the following classes:
 *  com.sun.jna.Memory
 *  com.sun.jna.Native
 *  com.sun.jna.Pointer
 *  com.sun.jna.WString
 *  com.sun.jna.ptr.IntByReference
 *  org.apache.log4j.Logger
 */
package com.romraider.logger.external.candlelight.io;

import com.romraider.logger.external.candlelight.io.WinNative;
import com.sun.jna.Memory;
import com.sun.jna.Native;
import com.sun.jna.Pointer;
import com.sun.jna.WString;
import com.sun.jna.ptr.IntByReference;
import java.util.List;
import java.util.Locale;
import java.util.concurrent.CopyOnWriteArrayList;
import org.apache.log4j.Logger;

public final class UsbWatch {
    private static final Logger LOGGER = Logger.getLogger(UsbWatch.class);
    public static final String CAN = "CAN adapter";
    public static final String TACTRIX = "Tactrix";
    static final String CAN_PARENT = "USB\\VID_1D50&PID_606F\\";
    static final String CAN_IFACE = "USB\\VID_1D50&PID_606F&MI_00\\";
    static final String TACTRIX_PREFIX = "USB\\VID_0403&PID_CC4";
    private static final int DN_STARTED = 8;
    private static final long POLL_MS = 1000L;
    private static final List<Listener> LISTENERS = new CopyOnWriteArrayList<Listener>();
    private static volatile Dev can = new Dev("CAN adapter", false, false, false, 0, null, 0L);
    private static volatile Dev tactrix = new Dev("Tactrix", false, false, false, 0, null, 0L);
    private static Thread thread;
    private static volatile boolean started;
    private static boolean broken;

    private UsbWatch() {
    }

    static String problemText(int n) {
        switch (n) {
            case -1: {
                return "no permission - " + LinuxUsb.SETUP_HINT;
            }
            case 1: {
                return "not configured";
            }
            case 10: {
                return "cannot start";
            }
            case 18: {
                return "driver must be reinstalled";
            }
            case 22: {
                return "disabled in Device Manager";
            }
            case 28: {
                return "driver not installed";
            }
            case 31: {
                return "not working properly";
            }
            case 43: {
                return "the device reported a failure - try another USB port or cable";
            }
            case 45: {
                return "not connected";
            }
        }
        return "see Device Manager";
    }

    public static void addListener(Listener listener) {
        LISTENERS.add(listener);
        UsbWatch.start();
    }

    public static Dev canAdapter() {
        UsbWatch.start();
        return can;
    }

    public static Dev tactrix() {
        UsbWatch.start();
        return tactrix;
    }

    /*
     * WARNING - Removed try catching itself - possible behaviour change.
     */
    public static void start() {
        synchronized (UsbWatch.class) {
            if (started) {
                return;
            }
            started = true;
        }
        UsbWatch.scanNow();
        thread = new Thread(new Runnable(){

            @Override
            public void run() {
                while (true) {
                    try {
                        Thread.sleep(1000L);
                        UsbWatch.scanNow();
                    }
                    catch (InterruptedException interruptedException) {
                        return;
                    }
                    catch (Throwable throwable) {
                        LOGGER.debug((Object)("USB watch: " + throwable));
                    }
                }
            }
        }, "USB watch");
        thread.setDaemon(true);
        thread.start();
    }

    public static void scanNow() {
        Dev[] devArray = new Dev[4];
        synchronized (UsbWatch.class) {
            Dev[] devArray2;
            try {
                devArray2 = UsbWatch.scan();
            }
            catch (Throwable throwable) {
                if (!broken) {
                    LOGGER.warn((Object)("USB watch: cannot read the USB device list: " + throwable));
                }
                broken = true;
                long l = System.currentTimeMillis();
                devArray2 = new Dev[]{new Dev(CAN, false, false, false, 0, null, l), new Dev(TACTRIX, false, false, false, 0, null, l)};
            }
            if (!devArray2[0].same(can)) {
                devArray[0] = can;
                devArray[1] = devArray2[0];
                can = devArray2[0];
            }
            if (!devArray2[1].same(tactrix)) {
                devArray[2] = tactrix;
                devArray[3] = devArray2[1];
                tactrix = devArray2[1];
            }
        }
        if (devArray[1] != null) {
            UsbWatch.changed(devArray[0], devArray[1]);
        }
        if (devArray[3] != null) {
            UsbWatch.changed(devArray[2], devArray[3]);
        }
    }

    /** Linux: read /sys/bus/usb/devices. "ready" = this user may open it (udev rule installed). */
    static Dev[] scanLinux() {
        long l = System.currentTimeMillis();
        Dev c = new Dev(CAN, true, false, false, 0, null, l);
        for (LinuxUsb.SysDev d : LinuxUsb.find(0x1D50, "606f")) {
            boolean ok = d.accessible();
            c = new Dev(CAN, true, true, ok, ok ? 0 : -1, "usb:" + d.sysName + " " + d.devNode(), l);
            if (ok) break;
        }
        Dev t = new Dev(TACTRIX, true, false, false, 0, null, l);
        for (LinuxUsb.SysDev d : LinuxUsb.find(0x0403, "cc4")) {
            boolean ok = d.accessible();
            t = new Dev(TACTRIX, true, true, ok, ok ? 0 : -1, "usb:" + d.sysName + " " + d.devNode(), l);
            if (ok) break;
        }
        return new Dev[]{c, t};
    }

    private static void changed(Dev dev, Dev dev2) {
        if (!dev.known) {
            LOGGER.info((Object)("USB: " + dev2));
            return;
        }
        if (dev2.known && !dev2.present) {
            LOGGER.warn((Object)("USB: " + dev2.name + " was UNPLUGGED"));
        } else {
            LOGGER.info((Object)("USB: " + dev2));
        }
        for (Listener listener : LISTENERS) {
            try {
                listener.usbChanged(dev, dev2);
            }
            catch (Throwable throwable) {
                LOGGER.debug((Object)("USB watch listener: " + throwable));
            }
        }
    }

    /*
     * WARNING - Removed try catching itself - possible behaviour change.
     */
    static Dev[] scan() {
        if (LinuxUsb.LINUX) {
            return UsbWatch.scanLinux();
        }
        Dev dev;
        Object object;
        WinNative.SetupApi setupApi = WinNative.SetupApi.INSTANCE;
        Pointer pointer = setupApi.SetupDiGetClassDevsW(null, new WString("USB"), null, 6);
        if (WinNative.isInvalidHandle(pointer)) {
            throw new IllegalStateException("SetupDiGetClassDevs(USB) failed");
        }
        boolean bl = false;
        Object object2 = null;
        int[] nArray = null;
        Object object3 = null;
        int[] nArray2 = null;
        try {
            Memory memory = new Memory((long)WinNative.SP_DATA_SIZE);
            char[] cArray = new char[512];
            for (int i = 0; i < 4096; ++i) {
                int[] nArray3;
                memory.clear();
                memory.setInt(0L, WinNative.SP_DATA_SIZE);
                if (!setupApi.SetupDiEnumDeviceInfo(pointer, i, (Pointer)memory)) {
                    break;
                }
                if (!setupApi.SetupDiGetDeviceInstanceIdW(pointer, (Pointer)memory, cArray, cArray.length, null)) continue;
                object = Native.toString((char[])cArray).toUpperCase(Locale.ROOT);
                if (((String)object).startsWith(CAN_IFACE)) {
                    nArray3 = UsbWatch.state(memory.getInt(20L));
                    if (nArray != null && (nArray3[0] != 1 || nArray[0] == 1)) continue;
                    object2 = object;
                    nArray = nArray3;
                    continue;
                }
                if (((String)object).startsWith(CAN_PARENT)) {
                    bl = true;
                    continue;
                }
                if (!((String)object).startsWith(TACTRIX_PREFIX)) continue;
                nArray3 = UsbWatch.state(memory.getInt(20L));
                if (nArray2 != null && (nArray3[0] != 1 || nArray2[0] == 1)) continue;
                object3 = object;
                nArray2 = nArray3;
            }
        }
        finally {
            setupApi.SetupDiDestroyDeviceInfoList(pointer);
        }
        long l = System.currentTimeMillis();
        Dev canDev = nArray != null ? new Dev(CAN, true, true, nArray[0] == 1, nArray[1], (String)object2, l) : new Dev(CAN, true, bl, false, 0, null, l);
        Dev tacDev = nArray2 != null ? new Dev(TACTRIX, true, true, nArray2[0] == 1, nArray2[1], (String)object3, l) : new Dev(TACTRIX, true, false, false, 0, null, l);
        return new Dev[]{canDev, tacDev};
    }

    private static int[] state(int n) {
        IntByReference intByReference = new IntByReference();
        IntByReference intByReference2 = new IntByReference();
        if (WinNative.CfgMgr32.INSTANCE.CM_Get_DevNode_Status(intByReference, intByReference2, n, 0) != 0) {
            return new int[]{1, 0};
        }
        boolean bl = (intByReference.getValue() & 8) != 0 && intByReference2.getValue() == 0;
        return new int[]{bl ? 1 : 0, intByReference2.getValue()};
    }

    public static interface Listener {
        public void usbChanged(Dev var1, Dev var2);
    }

    public static final class Dev {
        public final String name;
        public final boolean known;
        public final boolean present;
        public final boolean ready;
        public final int problem;
        public final String instanceId;
        public final long sinceMs;

        Dev(String string, boolean bl, boolean bl2, boolean bl3, int n, String string2, long l) {
            this.name = string;
            this.known = bl;
            this.present = bl2;
            this.ready = bl3;
            this.problem = n;
            this.instanceId = string2;
            this.sinceMs = l;
        }

        boolean same(Dev dev) {
            return this.known == dev.known && this.present == dev.present && this.ready == dev.ready && this.problem == dev.problem;
        }

        public String text() {
            if (!this.known) {
                return "unknown (could not read the USB device list)";
            }
            if (!this.present) {
                return "NOT plugged in";
            }
            if (this.ready) {
                return "plugged in, ready";
            }
            if (this.problem != 0) {
                return "plugged in, DRIVER PROBLEM (code " + this.problem + ": " + UsbWatch.problemText(this.problem) + ")";
            }
            return "plugged in, still starting";
        }

        public String shortText() {
            if (!this.known) {
                return "?";
            }
            if (!this.present) {
                return "UNPLUGGED";
            }
            if (this.ready) {
                return "ready";
            }
            return this.problem != 0 ? "DRIVER PROBLEM (code " + this.problem + ")" : "starting";
        }

        public String toString() {
            return this.name + ": " + this.text();
        }
    }
}

