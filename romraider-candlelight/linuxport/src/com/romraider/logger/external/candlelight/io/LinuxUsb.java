/*
 * Linux support for the candleLight CAN capture (added 2026-12-13).
 * Talks to the adapter through libusb-1.0 with the same gs_usb protocol the Windows
 * (WinUSB) path uses. RECEIVE ONLY: there is no bulk OUT / transmit call in here.
 * GPL v2, same as RomRaider.
 */
package com.romraider.logger.external.candlelight.io;

import com.sun.jna.Library;
import com.sun.jna.Native;
import com.sun.jna.Pointer;
import com.sun.jna.ptr.IntByReference;
import com.sun.jna.ptr.PointerByReference;
import java.io.BufferedReader;
import java.io.File;
import java.io.FileReader;
import java.util.ArrayList;
import java.util.List;
import java.util.Locale;

public final class LinuxUsb {
    public static final boolean LINUX =
            System.getProperty("os.name", "").toLowerCase(Locale.ROOT).contains("linux");

    public static final int ERROR_TIMEOUT = -7;
    public static final int ERROR_NO_DEVICE = -4;
    public static final int ERROR_ACCESS = -3;
    public static final int ERROR_BUSY = -6;

    public static final String SETUP_HINT = "run once:  sudo bash ~/car/tools/setup-cables-linux.sh  then replug the adapter";

    private LinuxUsb() {
    }

    public interface Lib extends Library {
        int libusb_init(PointerByReference ctx);
        long libusb_get_device_list(Pointer ctx, PointerByReference list);
        void libusb_free_device_list(Pointer list, int unrefDevices);
        int libusb_get_device_descriptor(Pointer dev, byte[] desc);
        int libusb_get_bus_number(Pointer dev);
        int libusb_get_device_address(Pointer dev);
        int libusb_get_max_packet_size(Pointer dev, byte endpoint);
        int libusb_open(Pointer dev, PointerByReference handle);
        void libusb_close(Pointer handle);
        int libusb_set_auto_detach_kernel_driver(Pointer handle, int enable);
        int libusb_claim_interface(Pointer handle, int iface);
        int libusb_release_interface(Pointer handle, int iface);
        int libusb_control_transfer(Pointer handle, byte requestType, byte request, short value, short index,
                                    byte[] data, short length, int timeoutMs);
        int libusb_bulk_transfer(Pointer handle, byte endpoint, byte[] data, int length,
                                 IntByReference transferred, int timeoutMs);
        String libusb_error_name(int code);
    }

    private static Lib lib;
    private static Pointer ctx;

    public static synchronized Lib lib() throws CandleLightException {
        if (lib == null) {
            try {
                Lib l = (Lib) Native.loadLibrary("usb-1.0", Lib.class);
                PointerByReference p = new PointerByReference();
                int rc = l.libusb_init(p);
                if (rc != 0) {
                    throw new CandleLightException("libusb_init failed: " + rc);
                }
                ctx = p.getValue();
                lib = l;
            } catch (UnsatisfiedLinkError e) {
                throw new CandleLightException("libusb-1.0 not found on this Linux system (" + e.getMessage() + ")");
            }
        }
        return lib;
    }

    public static String err(int rc) {
        try {
            return lib().libusb_error_name(rc) + " (" + rc + ")";
        } catch (Throwable t) {
            return "libusb error " + rc;
        }
    }

    /** A USB device as seen in /sys/bus/usb/devices. */
    public static final class SysDev {
        public final String sysName;
        public final int vid, pid, bus, addr;
        public final String serial;

        SysDev(String sysName, int vid, int pid, int bus, int addr, String serial) {
            this.sysName = sysName;
            this.vid = vid;
            this.pid = pid;
            this.bus = bus;
            this.addr = addr;
            this.serial = serial;
        }

        public String devNode() {
            return String.format("/dev/bus/usb/%03d/%03d", bus, addr);
        }

        /** true when this user can open the device (udev rule from setup-cables-linux.sh). */
        public boolean accessible() {
            File f = new File(devNode());
            return f.canRead() && f.canWrite();
        }
    }

    private static String read(File f) {
        try (BufferedReader r = new BufferedReader(new FileReader(f))) {
            String s = r.readLine();
            return s == null ? "" : s.trim();
        } catch (Exception e) {
            return "";
        }
    }

    private static int hex(String s) {
        try {
            return Integer.parseInt(s, 16);
        } catch (Exception e) {
            return -1;
        }
    }

    private static int dec(String s) {
        try {
            return Integer.parseInt(s);
        } catch (Exception e) {
            return -1;
        }
    }

    /** USB devices with this vendor id and a product id starting with pidPrefix (hex, e.g. "606f" or "cc4"). */
    public static List<SysDev> find(int vid, String pidPrefix) {
        List<SysDev> out = new ArrayList<SysDev>();
        File[] dirs = new File("/sys/bus/usb/devices").listFiles();
        if (dirs == null) {
            return out;
        }
        for (File d : dirs) {
            String v = read(new File(d, "idVendor"));
            String p = read(new File(d, "idProduct"));
            if (v.length() == 0 || hex(v) != vid || !p.toLowerCase(Locale.ROOT).startsWith(pidPrefix)) {
                continue;
            }
            out.add(new SysDev(d.getName(), vid, hex(p), dec(read(new File(d, "busnum"))),
                    dec(read(new File(d, "devnum"))), read(new File(d, "serial"))));
        }
        return out;
    }

    /** Open the libusb device at bus/address. Returns the handle; throws with a clear message. */
    public static Pointer open(int bus, int addr) throws CandleLightException {
        Lib l = lib();
        PointerByReference list = new PointerByReference();
        long n = l.libusb_get_device_list(ctx, list);
        if (n < 0) {
            throw new CandleLightException("libusb_get_device_list failed: " + err((int) n));
        }
        try {
            Pointer[] devs = list.getValue().getPointerArray(0, (int) n);
            for (Pointer dev : devs) {
                if (l.libusb_get_bus_number(dev) != bus || l.libusb_get_device_address(dev) != addr) {
                    continue;
                }
                PointerByReference h = new PointerByReference();
                int rc = l.libusb_open(dev, h);
                if (rc == ERROR_ACCESS) {
                    throw new CandleLightException("No permission to open the USB adapter - " + SETUP_HINT);
                }
                if (rc != 0) {
                    throw new CandleLightException("libusb_open failed: " + err(rc));
                }
                return h.getValue();
            }
        } finally {
            l.libusb_free_device_list(list.getValue(), 1);
        }
        throw new CandleLightException("USB device " + bus + "/" + addr + " disappeared (unplugged?)");
    }

    public static int maxPacket(int bus, int addr, byte ep) {
        try {
            Lib l = lib();
            PointerByReference list = new PointerByReference();
            long n = l.libusb_get_device_list(ctx, list);
            if (n < 0) {
                return -1;
            }
            try {
                for (Pointer dev : list.getValue().getPointerArray(0, (int) n)) {
                    if (l.libusb_get_bus_number(dev) == bus && l.libusb_get_device_address(dev) == addr) {
                        return l.libusb_get_max_packet_size(dev, ep);
                    }
                }
            } finally {
                l.libusb_free_device_list(list.getValue(), 1);
            }
        } catch (Throwable t) {
            // fall through
        }
        return -1;
    }

    // ---- keep the laptop awake while capturing (Windows: SetThreadExecutionState) ----
    private static Process inhibitor;

    public static synchronized void keepAwake(boolean on) {
        if (on && inhibitor == null) {
            try {
                inhibitor = new ProcessBuilder("systemd-inhibit", "--what=sleep:idle", "--who=RomRaider",
                        "--why=CAN capture running", "--mode=block", "sleep", "infinity").start();
            } catch (Throwable t) {
                inhibitor = null;
            }
        } else if (!on && inhibitor != null) {
            inhibitor.destroy();
            inhibitor = null;
        }
    }
}
