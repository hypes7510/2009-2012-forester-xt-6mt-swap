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

import static com.romraider.logger.external.candlelight.io.WinNative.*;

import java.util.ArrayList;
import java.util.List;
import java.util.Locale;

import org.apache.log4j.Logger;

import com.sun.jna.Memory;
import com.sun.jna.Native;
import com.sun.jna.Pointer;
import com.sun.jna.WString;
import com.sun.jna.ptr.IntByReference;
import com.sun.jna.ptr.PointerByReference;

/**
 * WinUSB access to the gs_usb interface (MI_00) of a candleLight adapter.
 *
 * Discovery: enumerate present USB devices with SetupAPI, keep only instance IDs
 * starting with USB\VID_1D50&PID_606F&MI_00\ (the DFU interface MI_01 is never
 * matched or opened), read DeviceInterfaceGUIDs from the device's
 * "Device Parameters" registry key (SetupDiOpenDevRegKey/DIREG_DEV), then
 * resolve that interface GUID to a device path for the same DevInst.
 *
 * Only control transfers and bulk IN reads are possible through this class.
 */
public final class CandleLightDevice {
    private static final Logger LOGGER = Logger.getLogger(CandleLightDevice.class);

    public static final String HW_PREFIX = "USB\\VID_1D50&PID_606F&MI_00\\";
    private static final int CTRL_TIMEOUT_MS = 1000;

    /** Result of discovery. */
    public static final class Info {
        public final String instanceId;
        public final String parentId;
        public final String serial;
        public final String interfaceGuid;
        public final String devicePath;

        Info(String instanceId, String parentId, String interfaceGuid, String devicePath) {
            this.instanceId = instanceId;
            this.parentId = parentId;
            String s = parentId == null ? "" : parentId;
            int i = s.lastIndexOf('\\');
            this.serial = i >= 0 ? s.substring(i + 1) : s;
            this.interfaceGuid = interfaceGuid;
            this.devicePath = devicePath;
        }

        public String toString() {
            return "instance=" + instanceId + " serial=" + serial + " guid=" + interfaceGuid + " path=" + devicePath;
        }
    }

    private final Info info;
    private Pointer fileHandle;
    private Pointer usbHandle;
    private int interfaceNumber;
    private byte bulkInPipe;
    private int bulkInMaxPacket;

    private CandleLightDevice(Info info) {
        this.info = info;
    }

    public Info getInfo() {
        return info;
    }

    public byte getBulkInPipe() {
        return bulkInPipe;
    }

    public int getBulkInMaxPacket() {
        return bulkInMaxPacket;
    }

    public int getInterfaceNumber() {
        return interfaceNumber;
    }

    Pointer usbHandle() {
        return usbHandle;
    }

    // ------------------------------------------------------------------ discovery

    /** List all present candleLight MI_00 interfaces. guidOverride may be null. */
    public static List<Info> enumerate(String guidOverride) throws CandleLightException {
        SetupApi sa = SetupApi.INSTANCE;
        List<Info> result = new ArrayList<Info>();
        Pointer devs = sa.SetupDiGetClassDevsW(null, new WString("USB"), null, DIGCF_PRESENT | DIGCF_ALLCLASSES);
        if (isInvalidHandle(devs)) throw new CandleLightException("SetupDiGetClassDevs(USB) failed", lastError());
        try {
            Memory devInfo = new Memory(SP_DATA_SIZE);
            for (int i = 0; ; i++) {
                devInfo.clear();
                devInfo.setInt(0, SP_DATA_SIZE);
                if (!sa.SetupDiEnumDeviceInfo(devs, i, devInfo)) {
                    int err = lastError();
                    if (err != ERROR_NO_MORE_ITEMS) LOGGER.warn("SetupDiEnumDeviceInfo: " + describeError(err));
                    break;
                }
                char[] idBuf = new char[512];
                if (!sa.SetupDiGetDeviceInstanceIdW(devs, devInfo, idBuf, idBuf.length, null)) continue;
                String instanceId = Native.toString(idBuf);
                if (!instanceId.toUpperCase(Locale.ROOT).startsWith(HW_PREFIX)) continue; // never MI_01
                int devInst = devInfo.getInt(SP_DEVINFO_DEVINST_OFFSET);
                String parentId = parentInstanceId(devInst);
                List<String> guids = new ArrayList<String>();
                if (guidOverride != null && guidOverride.trim().length() > 0) {
                    guids.add(guidOverride.trim());
                } else {
                    guids.addAll(readInterfaceGuids(devs, devInfo));
                }
                if (guids.isEmpty()) {
                    LOGGER.warn("candleLight " + instanceId + ": no DeviceInterfaceGUIDs in Device Parameters");
                    continue;
                }
                for (String guid : guids) {
                    String path = findInterfacePath(guid, devInst);
                    if (path != null) {
                        if (path.toLowerCase(Locale.ROOT).contains("&mi_01")) continue; // paranoia
                        result.add(new Info(instanceId, parentId, guid, path));
                        break;
                    }
                }
            }
        } finally {
            sa.SetupDiDestroyDeviceInfoList(devs);
        }
        return result;
    }

    private static String parentInstanceId(int devInst) {
        try {
            IntByReference parent = new IntByReference();
            if (CfgMgr32.INSTANCE.CM_Get_Parent(parent, devInst, 0) != 0) return null;
            char[] buf = new char[512];
            if (CfgMgr32.INSTANCE.CM_Get_Device_IDW(parent.getValue(), buf, buf.length, 0) != 0) return null;
            return Native.toString(buf);
        } catch (Throwable t) {
            LOGGER.debug("CM_Get_Parent failed", t);
            return null;
        }
    }

    /** Reads DeviceInterfaceGUIDs (REG_MULTI_SZ) or DeviceInterfaceGUID (REG_SZ) from Device Parameters. */
    private static List<String> readInterfaceGuids(Pointer devs, Pointer devInfo) {
        List<String> out = new ArrayList<String>();
        Pointer key = SetupApi.INSTANCE.SetupDiOpenDevRegKey(devs, devInfo, DICS_FLAG_GLOBAL, 0, DIREG_DEV, KEY_READ);
        if (isInvalidHandle(key)) {
            LOGGER.warn("SetupDiOpenDevRegKey failed: " + describeError(lastError()));
            return out;
        }
        try {
            for (String name : new String[]{"DeviceInterfaceGUIDs", "DeviceInterfaceGUID"}) {
                IntByReference type = new IntByReference();
                IntByReference size = new IntByReference(0);
                int rc = Advapi32.INSTANCE.RegQueryValueExW(key, new WString(name), null, type, null, size);
                if (rc != 0 || size.getValue() <= 0) continue;
                Memory data = new Memory(size.getValue() + 4);
                data.clear();
                size.setValue(size.getValue());
                rc = Advapi32.INSTANCE.RegQueryValueExW(key, new WString(name), null, type, data, size);
                if (rc != 0) continue;
                if (type.getValue() == REG_MULTI_SZ) {
                    long off = 0;
                    while (off + 2 <= size.getValue()) {
                        String s = data.getString(off, true);
                        if (s.length() == 0) break;
                        out.add(s);
                        off += (s.length() + 1) * 2L;
                    }
                } else if (type.getValue() == REG_SZ) {
                    String s = data.getString(0, true);
                    if (s.length() > 0) out.add(s);
                }
                if (!out.isEmpty()) break;
            }
        } finally {
            Advapi32.INSTANCE.RegCloseKey(key);
        }
        return out;
    }

    private static String findInterfacePath(String guid, int devInst) throws CandleLightException {
        SetupApi sa = SetupApi.INSTANCE;
        Memory guidMem = new Memory(16);
        guidMem.write(0, guidToBytes(guid), 0, 16);
        Pointer set = sa.SetupDiGetClassDevsW(guidMem, null, null, DIGCF_PRESENT | DIGCF_DEVICEINTERFACE);
        if (isInvalidHandle(set)) throw new CandleLightException("SetupDiGetClassDevs(" + guid + ") failed", lastError());
        try {
            Memory ifData = new Memory(SP_DATA_SIZE);
            Memory devInfo = new Memory(SP_DATA_SIZE);
            for (int i = 0; ; i++) {
                ifData.clear();
                ifData.setInt(0, SP_DATA_SIZE);
                if (!sa.SetupDiEnumDeviceInterfaces(set, null, guidMem, i, ifData)) break;
                IntByReference required = new IntByReference(0);
                sa.SetupDiGetDeviceInterfaceDetailW(set, ifData, null, 0, required, null);
                int need = required.getValue();
                if (need <= 0) continue;
                Memory detail = new Memory(need + 2);
                detail.clear();
                detail.setInt(0, SP_DETAIL_CBSIZE);
                devInfo.clear();
                devInfo.setInt(0, SP_DATA_SIZE);
                if (!sa.SetupDiGetDeviceInterfaceDetailW(set, ifData, detail, need, null, devInfo)) {
                    LOGGER.warn("SetupDiGetDeviceInterfaceDetail: " + describeError(lastError()));
                    continue;
                }
                if (devInfo.getInt(SP_DEVINFO_DEVINST_OFFSET) != devInst) continue;
                return detail.getString(4, true);
            }
        } finally {
            sa.SetupDiDestroyDeviceInfoList(set);
        }
        return null;
    }

    // ------------------------------------------------------------------ open/close

    /**
     * Find and open the adapter. serialFilter (optional) selects a specific adapter by
     * USB serial number; guidOverride (optional) skips the registry lookup.
     */
    public static CandleLightDevice open(String serialFilter, String guidOverride) throws CandleLightException {
        List<Info> found = enumerate(guidOverride);
        Info chosen = null;
        for (Info i : found) {
            if (serialFilter == null || serialFilter.trim().length() == 0
                    || serialFilter.trim().equalsIgnoreCase(i.serial)) {
                chosen = i;
                break;
            }
        }
        if (chosen == null) {
            throw new CandleLightException("candleLight adapter (VID_1D50&PID_606F&MI_00"
                    + (serialFilter == null || serialFilter.trim().length() == 0 ? "" : ", serial " + serialFilter)
                    + ") not found; present: " + found);
        }
        CandleLightDevice dev = new CandleLightDevice(chosen);
        try {
            dev.doOpen();
        } catch (CandleLightException e) {
            dev.close();
            throw e;
        }
        return dev;
    }

    private void doOpen() throws CandleLightException {
        fileHandle = Kernel32.INSTANCE.CreateFileW(new WString(info.devicePath), GENERIC_READ | GENERIC_WRITE,
                FILE_SHARE_READ | FILE_SHARE_WRITE, null, OPEN_EXISTING,
                FILE_ATTRIBUTE_NORMAL | FILE_FLAG_OVERLAPPED, null);
        if (isInvalidHandle(fileHandle)) {
            int err = lastError();
            fileHandle = null;
            throw new CandleLightException("CreateFile(" + info.devicePath + ") failed"
                    + (err == ERROR_ACCESS_DENIED ? " (adapter in use by another program?)" : ""), err);
        }
        PointerByReference ih = new PointerByReference();
        if (!WinUsb.INSTANCE.WinUsb_Initialize(fileHandle, ih)) {
            throw new CandleLightException("WinUsb_Initialize failed", lastError());
        }
        usbHandle = ih.getValue();

        Memory desc = new Memory(USB_INTERFACE_DESCRIPTOR_SIZE);
        desc.clear();
        if (!WinUsb.INSTANCE.WinUsb_QueryInterfaceSettings(usbHandle, (byte) 0, desc)) {
            throw new CandleLightException("WinUsb_QueryInterfaceSettings failed", lastError());
        }
        interfaceNumber = desc.getByte(2) & 0xFF;
        int numEndpoints = desc.getByte(4) & 0xFF;
        Memory pipe = new Memory(PIPE_INFO_SIZE);
        bulkInPipe = 0;
        StringBuilder eps = new StringBuilder();
        for (int i = 0; i < numEndpoints; i++) {
            pipe.clear();
            if (!WinUsb.INSTANCE.WinUsb_QueryPipe(usbHandle, (byte) 0, (byte) i, pipe)) {
                throw new CandleLightException("WinUsb_QueryPipe(" + i + ") failed", lastError());
            }
            int type = pipe.getInt(0);
            int id = pipe.getByte(4) & 0xFF;
            int mps = pipe.getShort(6) & 0xFFFF;
            eps.append(String.format(" ep 0x%02X type %d mps %d;", id, type, mps));
            if (type == USB_PIPE_TYPE_BULK && (id & 0x80) != 0 && bulkInPipe == 0) {
                bulkInPipe = (byte) id;
                bulkInMaxPacket = mps;
            }
        }
        LOGGER.info("candleLight interface " + interfaceNumber + ":" + eps);
        if (bulkInPipe == 0) throw new CandleLightException("No bulk IN endpoint on candleLight interface");

        // Bound control transfer duration (pipe 0 default is 5 s).
        setPipeTimeout((byte) 0, CTRL_TIMEOUT_MS, false);
    }

    /** WinUsb_SetPipePolicy(PIPE_TRANSFER_TIMEOUT). 0 = infinite. */
    public void setPipeTimeout(byte pipeId, int timeoutMs, boolean mandatory) throws CandleLightException {
        Memory v = new Memory(4);
        v.setInt(0, timeoutMs);
        if (!WinUsb.INSTANCE.WinUsb_SetPipePolicy(usbHandle, pipeId, PIPE_TRANSFER_TIMEOUT, 4, v)) {
            int err = lastError();
            String msg = String.format("WinUsb_SetPipePolicy(pipe 0x%02X, PIPE_TRANSFER_TIMEOUT=%d)", pipeId & 0xFF,
                    timeoutMs);
            if (mandatory) throw new CandleLightException(msg + " failed", err);
            LOGGER.warn(msg + " failed: " + describeError(err));
        }
    }

    // ------------------------------------------------------------------ control transfers

    private static long setupPacket(int requestType, int request, int value, int index, int length) {
        return (requestType & 0xFFL) | (request & 0xFFL) << 8 | (value & 0xFFFFL) << 16
                | (index & 0xFFFFL) << 32 | (length & 0xFFFFL) << 48;
    }

    /** Vendor/interface IN request; returns exactly the bytes received. */
    public byte[] controlIn(int request, int value, int length) throws CandleLightException {
        Memory buf = new Memory(Math.max(1, length));
        buf.clear();
        IntByReference xfer = new IntByReference(0);
        if (!WinUsb.INSTANCE.WinUsb_ControlTransfer(usbHandle,
                setupPacket(GsUsb.REQTYPE_IN, request, value, interfaceNumber, length), buf, length, xfer, null)) {
            throw new CandleLightException("Control IN request " + request + " (wValue " + value + ") failed",
                    lastError());
        }
        byte[] out = new byte[length];
        buf.read(0, out, 0, Math.min(length, xfer.getValue()));
        if (xfer.getValue() < length) {
            throw new CandleLightException("Control IN request " + request + " short read: " + xfer.getValue()
                    + " of " + length + " bytes");
        }
        return out;
    }

    /** Vendor/interface OUT request on the control pipe (never the bulk OUT pipe). */
    public void controlOut(int request, int value, byte[] data) throws CandleLightException {
        Memory buf = new Memory(Math.max(1, data.length));
        buf.write(0, data, 0, data.length);
        IntByReference xfer = new IntByReference(0);
        if (!WinUsb.INSTANCE.WinUsb_ControlTransfer(usbHandle,
                setupPacket(GsUsb.REQTYPE_OUT, request, value, interfaceNumber, data.length), buf, data.length,
                xfer, null)) {
            throw new CandleLightException("Control OUT request " + request + " (wValue " + value + ") failed",
                    lastError());
        }
    }

    public void abortBulkIn() {
        if (usbHandle != null) WinUsb.INSTANCE.WinUsb_AbortPipe(usbHandle, bulkInPipe);
    }

    public synchronized void close() {
        if (usbHandle != null) {
            WinUsb.INSTANCE.WinUsb_Free(usbHandle);
            usbHandle = null;
        }
        if (fileHandle != null) {
            Kernel32.INSTANCE.CloseHandle(fileHandle);
            fileHandle = null;
        }
    }

    public boolean isOpen() {
        return usbHandle != null;
    }
}
