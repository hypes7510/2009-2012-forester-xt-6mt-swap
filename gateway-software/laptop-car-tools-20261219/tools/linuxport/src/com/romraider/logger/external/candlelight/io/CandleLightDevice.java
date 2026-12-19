/*
 * Decompiled with CFR 0.152.
 * 
 * Could not load the following classes:
 *  com.sun.jna.Memory
 *  com.sun.jna.Native
 *  com.sun.jna.Pointer
 *  com.sun.jna.WString
 *  com.sun.jna.ptr.IntByReference
 *  com.sun.jna.ptr.PointerByReference
 *  org.apache.log4j.Logger
 */
package com.romraider.logger.external.candlelight.io;

import com.romraider.logger.external.candlelight.io.CandleLightException;
import com.romraider.logger.external.candlelight.io.WinNative;
import com.sun.jna.Memory;
import com.sun.jna.Native;
import com.sun.jna.Pointer;
import com.sun.jna.WString;
import com.sun.jna.ptr.IntByReference;
import com.sun.jna.ptr.PointerByReference;
import java.util.ArrayList;
import java.util.List;
import java.util.Locale;
import org.apache.log4j.Logger;

public final class CandleLightDevice {
    private static final Logger LOGGER = Logger.getLogger(CandleLightDevice.class);
    public static final String HW_PREFIX = "USB\\VID_1D50&PID_606F&MI_00\\";
    private static final int CTRL_TIMEOUT_MS = 1000;
    private final Info info;
    private Pointer fileHandle;
    private Pointer usbHandle;
    private int interfaceNumber;
    private byte bulkInPipe;
    private int bulkInMaxPacket;
    private Pointer lxHandle;
    private LinuxUsb.SysDev lxDev;
    private int lxTimeoutMs = 200;

    private CandleLightDevice(Info info) {
        this.info = info;
    }

    public Info getInfo() {
        return this.info;
    }

    public byte getBulkInPipe() {
        return this.bulkInPipe;
    }

    public int getBulkInMaxPacket() {
        return this.bulkInMaxPacket;
    }

    public int getInterfaceNumber() {
        return this.interfaceNumber;
    }

    Pointer usbHandle() {
        return this.usbHandle;
    }

    /*
     * WARNING - Removed try catching itself - possible behaviour change.
     */
    public static List<Info> enumerate(String string) throws CandleLightException {
        if (LinuxUsb.LINUX) {
            ArrayList<Info> out = new ArrayList<Info>();
            for (LinuxUsb.SysDev d : LinuxUsb.find(0x1D50, "606f")) {
                out.add(new Info("usb:" + d.sysName, "USB\\VID_1D50&PID_606F\\" + d.serial, "", d.devNode()));
            }
            return out;
        }
        WinNative.SetupApi setupApi = WinNative.SetupApi.INSTANCE;
        ArrayList<Info> arrayList = new ArrayList<Info>();
        Pointer pointer = setupApi.SetupDiGetClassDevsW(null, new WString("USB"), null, 6);
        if (WinNative.isInvalidHandle(pointer)) {
            throw new CandleLightException("SetupDiGetClassDevs(USB) failed", WinNative.lastError());
        }
        try {
            Memory memory = new Memory((long)WinNative.SP_DATA_SIZE);
            int n = 0;
            while (true) {
                String string2;
                memory.clear();
                memory.setInt(0L, WinNative.SP_DATA_SIZE);
                if (!setupApi.SetupDiEnumDeviceInfo(pointer, n, (Pointer)memory)) {
                    int n2 = WinNative.lastError();
                    if (n2 != 259) {
                        LOGGER.warn((Object)("SetupDiEnumDeviceInfo: " + WinNative.describeError(n2)));
                    }
                    break;
                }
                char[] cArray = new char[512];
                if (setupApi.SetupDiGetDeviceInstanceIdW(pointer, (Pointer)memory, cArray, cArray.length, null) && (string2 = Native.toString((char[])cArray)).toUpperCase(Locale.ROOT).startsWith(HW_PREFIX)) {
                    int n3 = memory.getInt(20L);
                    String string3 = CandleLightDevice.parentInstanceId(n3);
                    ArrayList<String> arrayList2 = new ArrayList<String>();
                    if (string != null && string.trim().length() > 0) {
                        arrayList2.add(string.trim());
                    } else {
                        arrayList2.addAll(CandleLightDevice.readInterfaceGuids(pointer, (Pointer)memory));
                    }
                    if (arrayList2.isEmpty()) {
                        LOGGER.warn((Object)("candleLight " + string2 + ": no DeviceInterfaceGUIDs in Device Parameters"));
                    } else {
                        for (String string4 : arrayList2) {
                            String string5 = CandleLightDevice.findInterfacePath(string4, n3);
                            if (string5 == null || string5.toLowerCase(Locale.ROOT).contains("&mi_01")) continue;
                            arrayList.add(new Info(string2, string3, string4, string5));
                            break;
                        }
                    }
                }
                ++n;
            }
        }
        finally {
            setupApi.SetupDiDestroyDeviceInfoList(pointer);
        }
        return arrayList;
    }

    private static String parentInstanceId(int n) {
        try {
            IntByReference intByReference = new IntByReference();
            if (WinNative.CfgMgr32.INSTANCE.CM_Get_Parent(intByReference, n, 0) != 0) {
                return null;
            }
            char[] cArray = new char[512];
            if (WinNative.CfgMgr32.INSTANCE.CM_Get_Device_IDW(intByReference.getValue(), cArray, cArray.length, 0) != 0) {
                return null;
            }
            return Native.toString((char[])cArray);
        }
        catch (Throwable throwable) {
            LOGGER.debug((Object)"CM_Get_Parent failed", throwable);
            return null;
        }
    }

    /*
     * WARNING - Removed try catching itself - possible behaviour change.
     */
    private static List<String> readInterfaceGuids(Pointer pointer, Pointer pointer2) {
        ArrayList<String> arrayList = new ArrayList<String>();
        Pointer pointer3 = WinNative.SetupApi.INSTANCE.SetupDiOpenDevRegKey(pointer, pointer2, 1, 0, 1, 131097);
        if (WinNative.isInvalidHandle(pointer3)) {
            LOGGER.warn((Object)("SetupDiOpenDevRegKey failed: " + WinNative.describeError(WinNative.lastError())));
            return arrayList;
        }
        try {
            for (String string : new String[]{"DeviceInterfaceGUIDs", "DeviceInterfaceGUID"}) {
                String string2;
                IntByReference intByReference = new IntByReference();
                IntByReference intByReference2 = new IntByReference(0);
                int n = WinNative.Advapi32.INSTANCE.RegQueryValueExW(pointer3, new WString(string), null, intByReference, null, intByReference2);
                if (n != 0 || intByReference2.getValue() <= 0) continue;
                Memory memory = new Memory((long)(intByReference2.getValue() + 4));
                memory.clear();
                intByReference2.setValue(intByReference2.getValue());
                n = WinNative.Advapi32.INSTANCE.RegQueryValueExW(pointer3, new WString(string), null, intByReference, (Pointer)memory, intByReference2);
                if (n != 0) continue;
                if (intByReference.getValue() == 7) {
                    String string3;
                    long l = 0L;
                    while (l + 2L <= (long)intByReference2.getValue() && (string3 = memory.getString(l, true)).length() != 0) {
                        arrayList.add(string3);
                        l += (long)(string3.length() + 1) * 2L;
                    }
                } else if (intByReference.getValue() == 1 && (string2 = memory.getString(0L, true)).length() > 0) {
                    arrayList.add(string2);
                }
                if (arrayList.isEmpty()) continue;
                break;
            }
        }
        finally {
            WinNative.Advapi32.INSTANCE.RegCloseKey(pointer3);
        }
        return arrayList;
    }

    /*
     * WARNING - Removed try catching itself - possible behaviour change.
     */
    private static String findInterfacePath(String string, int n) throws CandleLightException {
        WinNative.SetupApi setupApi = WinNative.SetupApi.INSTANCE;
        Memory memory = new Memory(16L);
        memory.write(0L, WinNative.guidToBytes(string), 0, 16);
        Pointer pointer = setupApi.SetupDiGetClassDevsW((Pointer)memory, null, null, 18);
        if (WinNative.isInvalidHandle(pointer)) {
            throw new CandleLightException("SetupDiGetClassDevs(" + string + ") failed", WinNative.lastError());
        }
        try {
            Memory memory2 = new Memory((long)WinNative.SP_DATA_SIZE);
            Memory memory3 = new Memory((long)WinNative.SP_DATA_SIZE);
            int n2 = 0;
            while (true) {
                memory2.clear();
                memory2.setInt(0L, WinNative.SP_DATA_SIZE);
                if (!setupApi.SetupDiEnumDeviceInterfaces(pointer, null, (Pointer)memory, n2, (Pointer)memory2)) {
                    break;
                }
                IntByReference intByReference = new IntByReference(0);
                setupApi.SetupDiGetDeviceInterfaceDetailW(pointer, (Pointer)memory2, null, 0, intByReference, null);
                int n3 = intByReference.getValue();
                if (n3 > 0) {
                    Memory memory4 = new Memory((long)(n3 + 2));
                    memory4.clear();
                    memory4.setInt(0L, WinNative.SP_DETAIL_CBSIZE);
                    memory3.clear();
                    memory3.setInt(0L, WinNative.SP_DATA_SIZE);
                    if (!setupApi.SetupDiGetDeviceInterfaceDetailW(pointer, (Pointer)memory2, (Pointer)memory4, n3, null, (Pointer)memory3)) {
                        LOGGER.warn((Object)("SetupDiGetDeviceInterfaceDetail: " + WinNative.describeError(WinNative.lastError())));
                    } else if (memory3.getInt(20L) == n) {
                        String string2 = memory4.getString(4L, true);
                        return string2;
                    }
                }
                ++n2;
            }
        }
        finally {
            setupApi.SetupDiDestroyDeviceInfoList(pointer);
        }
        return null;
    }

    public static CandleLightDevice open(String string, String string2) throws CandleLightException {
        List<Info> list = CandleLightDevice.enumerate(string2);
        Info info = null;
        for (Info info2 : list) {
            if (string != null && string.trim().length() != 0 && !string.trim().equalsIgnoreCase(info2.serial)) continue;
            info = info2;
            break;
        }
        if (info == null) {
            throw new CandleLightException("candleLight adapter (USB 1D50:606F" + (string == null || string.trim().length() == 0 ? "" : ", serial " + string) + ") not found; present: " + list);
        }
        CandleLightDevice candleLightDevice = new CandleLightDevice(info);
        try {
            candleLightDevice.doOpen();
        }
        catch (CandleLightException candleLightException) {
            candleLightDevice.close();
            throw candleLightException;
        }
        return candleLightDevice;
    }

    private void doOpen() throws CandleLightException {
        if (LinuxUsb.LINUX) {
            this.doOpenLinux();
            return;
        }
        this.fileHandle = WinNative.Kernel32.INSTANCE.CreateFileW(new WString(this.info.devicePath), -1073741824, 3, null, 3, 0x40000080, null);
        if (WinNative.isInvalidHandle(this.fileHandle)) {
            int n = WinNative.lastError();
            this.fileHandle = null;
            throw new CandleLightException("CreateFile(" + this.info.devicePath + ") failed" + (n == 5 ? " (adapter in use by another program?)" : ""), n);
        }
        PointerByReference pointerByReference = new PointerByReference();
        if (!WinNative.WinUsb.INSTANCE.WinUsb_Initialize(this.fileHandle, pointerByReference)) {
            throw new CandleLightException("WinUsb_Initialize failed", WinNative.lastError());
        }
        this.usbHandle = pointerByReference.getValue();
        Memory memory = new Memory(9L);
        memory.clear();
        if (!WinNative.WinUsb.INSTANCE.WinUsb_QueryInterfaceSettings(this.usbHandle, (byte)0, (Pointer)memory)) {
            throw new CandleLightException("WinUsb_QueryInterfaceSettings failed", WinNative.lastError());
        }
        this.interfaceNumber = memory.getByte(2L) & 0xFF;
        int n = memory.getByte(4L) & 0xFF;
        Memory memory2 = new Memory(12L);
        this.bulkInPipe = 0;
        StringBuilder stringBuilder = new StringBuilder();
        for (int i = 0; i < n; ++i) {
            memory2.clear();
            if (!WinNative.WinUsb.INSTANCE.WinUsb_QueryPipe(this.usbHandle, (byte)0, (byte)i, (Pointer)memory2)) {
                throw new CandleLightException("WinUsb_QueryPipe(" + i + ") failed", WinNative.lastError());
            }
            int n2 = memory2.getInt(0L);
            int n3 = memory2.getByte(4L) & 0xFF;
            int n4 = memory2.getShort(6L) & 0xFFFF;
            stringBuilder.append(String.format(" ep 0x%02X type %d mps %d;", n3, n2, n4));
            if (n2 != 2 || (n3 & 0x80) == 0 || this.bulkInPipe != 0) continue;
            this.bulkInPipe = (byte)n3;
            this.bulkInMaxPacket = n4;
        }
        LOGGER.info((Object)("candleLight interface " + this.interfaceNumber + ":" + stringBuilder));
        if (this.bulkInPipe == 0) {
            throw new CandleLightException("No bulk IN endpoint on candleLight interface");
        }
        this.setPipeTimeout((byte)0, 1000, false);
    }

    private void doOpenLinux() throws CandleLightException {
        for (LinuxUsb.SysDev d : LinuxUsb.find(0x1D50, "606f")) {
            if (d.devNode().equals(this.info.devicePath)) {
                this.lxDev = d;
            }
        }
        if (this.lxDev == null) {
            throw new CandleLightException("candleLight adapter " + this.info.devicePath + " disappeared (unplugged?)");
        }
        Pointer h = LinuxUsb.open(this.lxDev.bus, this.lxDev.addr);
        LinuxUsb.Lib l = LinuxUsb.lib();
        // The Linux gs_usb kernel driver owns the adapter as can0; libusb detaches it while
        // RomRaider captures and gives it back when the capture closes.
        l.libusb_set_auto_detach_kernel_driver(h, 1);
        int rc = l.libusb_claim_interface(h, 0);
        if (rc != 0) {
            l.libusb_close(h);
            throw new CandleLightException("Could not claim the candleLight USB interface: " + LinuxUsb.err(rc)
                    + (rc == LinuxUsb.ERROR_BUSY ? " (another program, e.g. candump, is using it - close it)" : "")
                    + (rc == LinuxUsb.ERROR_ACCESS ? " - " + LinuxUsb.SETUP_HINT : ""));
        }
        this.lxHandle = h;
        this.interfaceNumber = 0;
        // gs_usb fixed endpoints (same as the Linux kernel driver): bulk IN 0x81
        this.bulkInPipe = (byte)0x81;
        int mps = LinuxUsb.maxPacket(this.lxDev.bus, this.lxDev.addr, (byte)0x81);
        this.bulkInMaxPacket = mps > 0 ? mps : 64;
        LOGGER.info((Object)("candleLight (Linux/libusb) " + this.info.devicePath + " serial " + this.lxDev.serial
                + ": interface 0, bulk IN 0x81 mps " + this.bulkInMaxPacket));
    }

    /** Linux only: one bulk IN read. Returns the libusb result code (0 ok, -7 timeout). */
    public int bulkReadLinux(byte[] buf, IntByReference transferred) {
        Pointer h = this.lxHandle;
        if (h == null) {
            return LinuxUsb.ERROR_NO_DEVICE;
        }
        try {
            return LinuxUsb.lib().libusb_bulk_transfer(h, this.bulkInPipe, buf, buf.length, transferred, this.lxTimeoutMs);
        } catch (CandleLightException e) {
            return LinuxUsb.ERROR_NO_DEVICE;
        }
    }

    public void setPipeTimeout(byte by, int n, boolean bl) throws CandleLightException {
        if (LinuxUsb.LINUX) {
            if (n > 0 && (by & 0x80) != 0) {
                this.lxTimeoutMs = n;
            }
            return;
        }
        Memory memory = new Memory(4L);
        memory.setInt(0L, n);
        if (!WinNative.WinUsb.INSTANCE.WinUsb_SetPipePolicy(this.usbHandle, by, 3, 4, (Pointer)memory)) {
            int n2 = WinNative.lastError();
            String string = String.format("WinUsb_SetPipePolicy(pipe 0x%02X, PIPE_TRANSFER_TIMEOUT=%d)", by & 0xFF, n);
            if (bl) {
                throw new CandleLightException(string + " failed", n2);
            }
            LOGGER.warn((Object)(string + " failed: " + WinNative.describeError(n2)));
        }
    }

    private static long setupPacket(int n, int n2, int n3, int n4, int n5) {
        return (long)n & 0xFFL | ((long)n2 & 0xFFL) << 8 | ((long)n3 & 0xFFFFL) << 16 | ((long)n4 & 0xFFFFL) << 32 | ((long)n5 & 0xFFFFL) << 48;
    }

    public byte[] controlIn(int n, int n2, int n3) throws CandleLightException {
        if (LinuxUsb.LINUX) {
            byte[] buf = new byte[Math.max(1, n3)];
            int rc = LinuxUsb.lib().libusb_control_transfer(this.lxHandle, (byte)193, (byte)n, (short)n2, (short)this.interfaceNumber, buf, (short)n3, 1000);
            if (rc < 0) {
                throw new CandleLightException("Control IN request " + n + " (wValue " + n2 + ") failed: " + LinuxUsb.err(rc));
            }
            if (rc < n3) {
                throw new CandleLightException("Control IN request " + n + " short read: " + rc + " of " + n3 + " bytes");
            }
            byte[] out = new byte[n3];
            System.arraycopy(buf, 0, out, 0, n3);
            return out;
        }
        Memory memory = new Memory((long)Math.max(1, n3));
        memory.clear();
        IntByReference intByReference = new IntByReference(0);
        if (!WinNative.WinUsb.INSTANCE.WinUsb_ControlTransfer(this.usbHandle, CandleLightDevice.setupPacket(193, n, n2, this.interfaceNumber, n3), (Pointer)memory, n3, intByReference, null)) {
            throw new CandleLightException("Control IN request " + n + " (wValue " + n2 + ") failed", WinNative.lastError());
        }
        byte[] byArray = new byte[n3];
        memory.read(0L, byArray, 0, Math.min(n3, intByReference.getValue()));
        if (intByReference.getValue() < n3) {
            throw new CandleLightException("Control IN request " + n + " short read: " + intByReference.getValue() + " of " + n3 + " bytes");
        }
        return byArray;
    }

    public void controlOut(int n, int n2, byte[] byArray) throws CandleLightException {
        if (LinuxUsb.LINUX) {
            // Control requests only configure the adapter (host format, bit timing, mode incl. LISTEN-ONLY).
            int rc = LinuxUsb.lib().libusb_control_transfer(this.lxHandle, (byte)65, (byte)n, (short)n2, (short)this.interfaceNumber, byArray.length == 0 ? new byte[1] : byArray, (short)byArray.length, 1000);
            if (rc < 0) {
                throw new CandleLightException("Control OUT request " + n + " (wValue " + n2 + ") failed: " + LinuxUsb.err(rc));
            }
            return;
        }
        Memory memory = new Memory((long)Math.max(1, byArray.length));
        memory.write(0L, byArray, 0, byArray.length);
        IntByReference intByReference = new IntByReference(0);
        if (!WinNative.WinUsb.INSTANCE.WinUsb_ControlTransfer(this.usbHandle, CandleLightDevice.setupPacket(65, n, n2, this.interfaceNumber, byArray.length), (Pointer)memory, byArray.length, intByReference, null)) {
            throw new CandleLightException("Control OUT request " + n + " (wValue " + n2 + ") failed", WinNative.lastError());
        }
    }

    public void abortBulkIn() {
        if (LinuxUsb.LINUX) {
            return; // reads time out every few hundred ms and the reader then sees running=false
        }
        if (this.usbHandle != null) {
            WinNative.WinUsb.INSTANCE.WinUsb_AbortPipe(this.usbHandle, this.bulkInPipe);
        }
    }

    public synchronized void close() {
        if (this.lxHandle != null) {
            try {
                LinuxUsb.Lib l = LinuxUsb.lib();
                l.libusb_release_interface(this.lxHandle, 0);
                l.libusb_close(this.lxHandle);
            } catch (Throwable t) {
                LOGGER.warn((Object)("candleLight: close failed: " + t));
            }
            this.lxHandle = null;
            return;
        }
        if (this.usbHandle != null) {
            WinNative.WinUsb.INSTANCE.WinUsb_Free(this.usbHandle);
            this.usbHandle = null;
        }
        if (this.fileHandle != null) {
            WinNative.Kernel32.INSTANCE.CloseHandle(this.fileHandle);
            this.fileHandle = null;
        }
    }

    public boolean isOpen() {
        return this.usbHandle != null || this.lxHandle != null;
    }

    public static final class Info {
        public final String instanceId;
        public final String parentId;
        public final String serial;
        public final String interfaceGuid;
        public final String devicePath;

        Info(String string, String string2, String string3, String string4) {
            this.instanceId = string;
            this.parentId = string2;
            String string5 = string2 == null ? "" : string2;
            int n = string5.lastIndexOf(92);
            this.serial = n >= 0 ? string5.substring(n + 1) : string5;
            this.interfaceGuid = string3;
            this.devicePath = string4;
        }

        public String toString() {
            return "instance=" + this.instanceId + " serial=" + this.serial + " guid=" + this.interfaceGuid + " path=" + this.devicePath;
        }
    }
}

