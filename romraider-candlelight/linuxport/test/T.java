import com.romraider.logger.external.candlelight.io.*;
public class T { public static void main(String[] a) throws Exception {
  System.out.println("LINUX=" + LinuxUsb.LINUX);
  LinuxUsb.lib(); System.out.println("libusb loaded, err(-7)=" + LinuxUsb.err(-7));
  System.out.println("enumerate: " + CandleLightDevice.enumerate(null));
  System.out.println("CAN: " + UsbWatch.canAdapter() + " | " + UsbWatch.tactrix());
  System.out.println("J2534: " + J2534Check.tactrix().text);
  try { CandleLightDevice.open(null, null); } catch (Exception e) { System.out.println("open: " + e.getMessage()); }
  System.exit(0);
}}
