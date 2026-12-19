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

import com.sun.jna.Native;
import com.sun.jna.Pointer;
import com.sun.jna.WString;
import com.sun.jna.ptr.IntByReference;
import com.sun.jna.ptr.PointerByReference;
import com.sun.jna.win32.StdCallLibrary;

/**
 * Minimal JNA 3.4 bindings for the Win32 APIs used to talk to a candleLight
 * (gs_usb) adapter through the Microsoft WinUSB driver.
 *
 * All structures are handled as raw {@link com.sun.jna.Memory} blocks with
 * explicit offsets so that nothing depends on JNA Structure field ordering
 * (which changed between JNA 3.x and 4.x). Offsets are computed for both
 * 32-bit and 64-bit JVMs.
 *
 * SAFETY: WinUsb_WritePipe is intentionally NOT bound. This plugin can never
 * write to the bulk OUT endpoint and therefore can never transmit a CAN frame.
 */
public final class WinNative {
    private WinNative() {
    }

    public static final int PTR = Native.POINTER_SIZE;

    // kernel32
    public static final int GENERIC_READ = 0x80000000;
    public static final int GENERIC_WRITE = 0x40000000;
    public static final int FILE_SHARE_READ = 0x00000001;
    public static final int FILE_SHARE_WRITE = 0x00000002;
    public static final int OPEN_EXISTING = 3;
    public static final int FILE_ATTRIBUTE_NORMAL = 0x00000080;
    public static final int FILE_FLAG_OVERLAPPED = 0x40000000;
    public static final int WAIT_OBJECT_0 = 0x00000000;
    public static final int WAIT_TIMEOUT = 0x00000102;

    // Win32 error codes of interest
    public static final int ERROR_FILE_NOT_FOUND = 2;
    public static final int ERROR_ACCESS_DENIED = 5;
    public static final int ERROR_BAD_COMMAND = 22;
    public static final int ERROR_GEN_FAILURE = 31;
    public static final int ERROR_SEM_TIMEOUT = 121;
    public static final int ERROR_INSUFFICIENT_BUFFER = 122;
    public static final int ERROR_NO_MORE_ITEMS = 259;
    public static final int ERROR_OPERATION_ABORTED = 995;
    public static final int ERROR_IO_INCOMPLETE = 996;
    public static final int ERROR_IO_PENDING = 997;
    public static final int ERROR_DEVICE_NOT_CONNECTED = 1167;

    // setupapi
    public static final int DIGCF_PRESENT = 0x00000002;
    public static final int DIGCF_ALLCLASSES = 0x00000004;
    public static final int DIGCF_DEVICEINTERFACE = 0x00000010;
    public static final int DICS_FLAG_GLOBAL = 0x00000001;
    public static final int DIREG_DEV = 0x00000001;
    public static final int KEY_READ = 0x00020019;
    public static final int REG_SZ = 1;
    public static final int REG_MULTI_SZ = 7;

    /** SP_DEVINFO_DATA / SP_DEVICE_INTERFACE_DATA: DWORD cbSize; GUID; DWORD; ULONG_PTR. */
    public static final int SP_DATA_SIZE = (PTR == 8) ? 32 : 28;
    /** Offset of SP_DEVINFO_DATA.DevInst. */
    public static final int SP_DEVINFO_DEVINST_OFFSET = 20;
    /** SP_DEVICE_INTERFACE_DETAIL_DATA_W.cbSize must be sizeof the fixed part (packed). */
    public static final int SP_DETAIL_CBSIZE = (PTR == 8) ? 8 : 6;

    /** OVERLAPPED: ULONG_PTR Internal, InternalHigh; DWORD Offset, OffsetHigh; HANDLE hEvent. */
    public static final int OVERLAPPED_EVENT_OFFSET = 2 * PTR + 8;
    public static final int OVERLAPPED_SIZE = OVERLAPPED_EVENT_OFFSET + PTR;

    // winusb
    public static final int PIPE_TRANSFER_TIMEOUT = 0x03;
    public static final int USB_PIPE_TYPE_BULK = 2;
    /** WINUSB_PIPE_INFORMATION: int PipeType; UCHAR PipeId; USHORT MaximumPacketSize; UCHAR Interval. */
    public static final int PIPE_INFO_SIZE = 12;
    public static final int USB_INTERFACE_DESCRIPTOR_SIZE = 9;

    public interface Kernel32 extends StdCallLibrary {
        Kernel32 INSTANCE = (Kernel32) Native.loadLibrary("kernel32", Kernel32.class);

        Pointer CreateFileW(WString fileName, int desiredAccess, int shareMode, Pointer securityAttributes,
                            int creationDisposition, int flagsAndAttributes, Pointer templateFile);

        boolean CloseHandle(Pointer handle);

        Pointer CreateEventW(Pointer securityAttributes, boolean manualReset, boolean initialState, WString name);

        boolean ResetEvent(Pointer event);

        int WaitForSingleObject(Pointer handle, int milliseconds);

        int FormatMessageW(int flags, Pointer source, int messageId, int languageId,
                           char[] buffer, int size, Pointer arguments);
    }

    public interface SetupApi extends StdCallLibrary {
        SetupApi INSTANCE = (SetupApi) Native.loadLibrary("setupapi", SetupApi.class);

        Pointer SetupDiGetClassDevsW(Pointer classGuid, WString enumerator, Pointer hwndParent, int flags);

        boolean SetupDiEnumDeviceInfo(Pointer deviceInfoSet, int memberIndex, Pointer deviceInfoData);

        boolean SetupDiGetDeviceInstanceIdW(Pointer deviceInfoSet, Pointer deviceInfoData, char[] buffer,
                                            int bufferSize, IntByReference requiredSize);

        Pointer SetupDiOpenDevRegKey(Pointer deviceInfoSet, Pointer deviceInfoData, int scope, int hwProfile,
                                     int keyType, int samDesired);

        boolean SetupDiEnumDeviceInterfaces(Pointer deviceInfoSet, Pointer deviceInfoData, Pointer interfaceClassGuid,
                                            int memberIndex, Pointer deviceInterfaceData);

        boolean SetupDiGetDeviceInterfaceDetailW(Pointer deviceInfoSet, Pointer deviceInterfaceData,
                                                 Pointer detailData, int detailDataSize,
                                                 IntByReference requiredSize, Pointer deviceInfoData);

        boolean SetupDiDestroyDeviceInfoList(Pointer deviceInfoSet);
    }

    public interface CfgMgr32 extends StdCallLibrary {
        CfgMgr32 INSTANCE = (CfgMgr32) Native.loadLibrary("cfgmgr32", CfgMgr32.class);

        int CM_Get_Parent(IntByReference parentDevInst, int devInst, int flags);

        int CM_Get_Device_IDW(int devInst, char[] buffer, int bufferLen, int flags);
    }

    public interface Advapi32 extends StdCallLibrary {
        Advapi32 INSTANCE = (Advapi32) Native.loadLibrary("advapi32", Advapi32.class);

        int RegQueryValueExW(Pointer key, WString valueName, Pointer reserved, IntByReference type,
                             Pointer data, IntByReference dataSize);

        int RegCloseKey(Pointer key);
    }

    /**
     * WinUSB. The WINUSB_SETUP_PACKET (8 bytes, packed) is passed by value; it is
     * marshalled here as a 64-bit integer, which has the identical little-endian
     * memory/stack/register representation on both x86 (stdcall) and x64.
     */
    public interface WinUsb extends StdCallLibrary {
        WinUsb INSTANCE = (WinUsb) Native.loadLibrary("winusb", WinUsb.class);

        boolean WinUsb_Initialize(Pointer deviceHandle, PointerByReference interfaceHandle);

        boolean WinUsb_Free(Pointer interfaceHandle);

        boolean WinUsb_QueryInterfaceSettings(Pointer interfaceHandle, byte alternateInterfaceNumber,
                                              Pointer usbAltInterfaceDescriptor);

        boolean WinUsb_QueryPipe(Pointer interfaceHandle, byte alternateInterfaceNumber, byte pipeIndex,
                                 Pointer pipeInformation);

        boolean WinUsb_SetPipePolicy(Pointer interfaceHandle, byte pipeId, int policyType, int valueLength,
                                     Pointer value);

        boolean WinUsb_ControlTransfer(Pointer interfaceHandle, long setupPacket, Pointer buffer,
                                       int bufferLength, IntByReference lengthTransferred, Pointer overlapped);

        boolean WinUsb_ReadPipe(Pointer interfaceHandle, byte pipeId, Pointer buffer, int bufferLength,
                                IntByReference lengthTransferred, Pointer overlapped);

        boolean WinUsb_GetOverlappedResult(Pointer interfaceHandle, Pointer overlapped,
                                           IntByReference numberOfBytesTransferred, boolean wait);

        boolean WinUsb_AbortPipe(Pointer interfaceHandle, byte pipeId);

        // WinUsb_WritePipe deliberately not declared: listen-only plugin.
    }

    public static boolean isInvalidHandle(Pointer p) {
        if (p == null) return true;
        long v = Pointer.nativeValue(p);
        return v == 0L || v == -1L || v == 0xFFFFFFFFL;
    }

    public static int lastError() {
        return Native.getLastError();
    }

    /** "Win32 error N (0xNNN): <system message>" */
    public static String describeError(int code) {
        String msg = null;
        try {
            char[] buf = new char[512];
            int n = Kernel32.INSTANCE.FormatMessageW(0x00001000 | 0x00000200, null, code, 0, buf, buf.length, null);
            if (n > 0) msg = new String(buf, 0, n).trim();
        } catch (Throwable ignored) {
            // fall through
        }
        return "Win32 error " + code + " (0x" + Integer.toHexString(code).toUpperCase() + ")"
                + (msg == null || msg.length() == 0 ? "" : ": " + msg);
    }

    /** Parse "{xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx}" into the 16 byte Windows GUID layout. */
    public static byte[] guidToBytes(String guid) {
        String g = guid.trim();
        if (g.startsWith("{")) g = g.substring(1);
        if (g.endsWith("}")) g = g.substring(0, g.length() - 1);
        String[] p = g.split("-");
        if (p.length != 5 || p[0].length() != 8 || p[1].length() != 4 || p[2].length() != 4
                || p[3].length() != 4 || p[4].length() != 12) {
            throw new IllegalArgumentException("Invalid GUID: " + guid);
        }
        byte[] b = new byte[16];
        long d1 = Long.parseLong(p[0], 16);
        int d2 = Integer.parseInt(p[1], 16);
        int d3 = Integer.parseInt(p[2], 16);
        b[0] = (byte) d1;
        b[1] = (byte) (d1 >>> 8);
        b[2] = (byte) (d1 >>> 16);
        b[3] = (byte) (d1 >>> 24);
        b[4] = (byte) d2;
        b[5] = (byte) (d2 >>> 8);
        b[6] = (byte) d3;
        b[7] = (byte) (d3 >>> 8);
        String d4 = p[3] + p[4];
        for (int i = 0; i < 8; i++) {
            b[8 + i] = (byte) Integer.parseInt(d4.substring(i * 2, i * 2 + 2), 16);
        }
        return b;
    }
}
