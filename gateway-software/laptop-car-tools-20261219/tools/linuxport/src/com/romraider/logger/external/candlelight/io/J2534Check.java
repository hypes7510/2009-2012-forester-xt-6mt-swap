/*
 * Decompiled with CFR 0.152.
 * 
 * Could not load the following classes:
 *  com.sun.jna.Memory
 *  com.sun.jna.Pointer
 *  com.sun.jna.WString
 *  com.sun.jna.ptr.IntByReference
 *  com.sun.jna.ptr.PointerByReference
 */
package com.romraider.logger.external.candlelight.io;

import com.romraider.logger.external.candlelight.io.WinNative;
import com.sun.jna.Memory;
import com.sun.jna.Pointer;
import com.sun.jna.WString;
import com.sun.jna.ptr.IntByReference;
import com.sun.jna.ptr.PointerByReference;
import java.io.File;
import java.util.Locale;

public final class J2534Check {
    private static final Pointer HKLM = Pointer.createConstant((long)0x80000002L);
    private static final String ROOT = "SOFTWARE\\PassThruSupport.04.04";

    private J2534Check() {
    }

    public static Result tactrix() {
        if (LinuxUsb.LINUX) {
            return J2534Check.checkLinux();
        }
        try {
            return J2534Check.check();
        }
        catch (Throwable throwable) {
            return new Result(false, false, "J2534 driver: could not be checked (" + throwable + ")");
        }
    }

    /*
     * WARNING - Removed try catching itself - possible behaviour change.
     */
    private static Result check() {
        WinNative.Advapi32 advapi32 = WinNative.Advapi32.INSTANCE;
        PointerByReference pointerByReference = new PointerByReference();
        if (advapi32.RegOpenKeyExW(HKLM, new WString(ROOT), 0, 131097, pointerByReference) != 0) {
            return new Result(true, false, "J2534 driver NOT installed (no PassThru entry in the registry) - install the Tactrix / EcuFlash driver");
        }
        String string = null;
        int n = 0;
        try {
            for (int i = 0; i < 64; ++i) {
                char[] cArray = new char[256];
                IntByReference intByReference = new IntByReference(cArray.length);
                if (advapi32.RegEnumKeyExW(pointerByReference.getValue(), i, cArray, intByReference, null, null, null, null) != 0) {
                    break;
                }
                String string2 = new String(cArray, 0, intByReference.getValue());
                PointerByReference pointerByReference2 = new PointerByReference();
                if (advapi32.RegOpenKeyExW(pointerByReference.getValue(), new WString(string2), 0, 131097, pointerByReference2) != 0) continue;
                try {
                    String string3 = J2534Check.value(pointerByReference2.getValue(), "FunctionLibrary");
                    String string4 = (string2 + " " + J2534Check.value(pointerByReference2.getValue(), "Name") + " " + J2534Check.value(pointerByReference2.getValue(), "Vendor") + " " + string3).toLowerCase(Locale.ROOT);
                    if (string4.indexOf("tactrix") < 0 && string4.indexOf("openport") < 0 && string4.indexOf("op20pt") < 0) {
                        ++n;
                        continue;
                    }
                    if (string3.length() > 0 && new File(string3).isFile()) {
                        Result result = new Result(true, true, "J2534 driver installed (" + new File(string3).getName() + ")");
                        return result;
                    }
                    string = string3;
                    continue;
                }
                finally {
                    advapi32.RegCloseKey(pointerByReference2.getValue());
                }
            }
        }
        finally {
            advapi32.RegCloseKey(pointerByReference.getValue());
        }
        if (string != null) {
            return new Result(true, false, "J2534 driver BROKEN: the registry names " + string + " but that file is missing - reinstall the Tactrix / EcuFlash driver");
        }
        return new Result(true, false, "Tactrix J2534 driver NOT installed" + (n > 0 ? " (" + n + " other J2534 driver(s) found)" : "") + " - install the Tactrix / EcuFlash driver");
    }

    private static Result checkLinux() {
        String[] candidates = {"/usr/local/lib/j2534.so", "/usr/lib/j2534.so"};
        for (String c : candidates) {
            if (new java.io.File(c).isFile()) {
                return new Result(true, true, "J2534 driver installed (" + c + ")");
            }
        }
        String lp = System.getProperty("java.library.path", "");
        for (String d : lp.split(java.io.File.pathSeparator)) {
            if (d.length() > 0 && new java.io.File(d, "j2534.so").isFile()) {
                return new Result(true, true, "J2534 driver installed (" + d + "/j2534.so)");
            }
        }
        return new Result(true, false, "Tactrix J2534 driver NOT installed (no /usr/local/lib/j2534.so) - " + LinuxUsb.SETUP_HINT);
    }

    private static String value(Pointer pointer, String string) {
        WinNative.Advapi32 advapi32 = WinNative.Advapi32.INSTANCE;
        IntByReference intByReference = new IntByReference();
        IntByReference intByReference2 = new IntByReference(2048);
        Memory memory = new Memory(2050L);
        memory.clear();
        if (advapi32.RegQueryValueExW(pointer, new WString(string), null, intByReference, (Pointer)memory, intByReference2) != 0) {
            return "";
        }
        if (intByReference.getValue() != 1) {
            return "";
        }
        return memory.getString(0L, true).trim();
    }

    public static final class Result {
        public final boolean ok;
        public final boolean known;
        public final String text;

        Result(boolean bl, boolean bl2, String string) {
            this.known = bl;
            this.ok = bl2;
            this.text = string;
        }
    }
}

