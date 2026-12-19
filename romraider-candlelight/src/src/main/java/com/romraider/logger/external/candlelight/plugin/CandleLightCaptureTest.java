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

import java.io.BufferedReader;
import java.io.File;
import java.io.FileInputStream;
import java.io.FileReader;
import java.util.List;
import java.util.Properties;

import org.apache.log4j.BasicConfigurator;

import com.romraider.logger.external.candlelight.io.CanCaptureSession;
import com.romraider.logger.external.candlelight.io.CanFrame;
import com.romraider.logger.external.candlelight.io.CandleLightDevice;
import com.romraider.logger.external.candlelight.io.CandumpWriter;
import com.romraider.logger.external.core.ExternalDataItem;

/**
 * Standalone check of the candleLight plugin, outside RomRaider:
 * <pre>
 * java -cp classes;RomRaider.jar;lib\common\* com.romraider.logger.external.candlelight.plugin.CandleLightCaptureTest
 *      [seconds=5] [logDir=./candlelight-test-logs] [pluginFile]
 * </pre>
 * Opens the adapter, configures 500 kbit/s listen-only, captures, prints counts and the log path.
 * Never transmits anything.
 */
public final class CandleLightCaptureTest {
    private CandleLightCaptureTest() {
    }

    public static void main(String[] args) throws Exception {
        BasicConfigurator.configure();
        int seconds = args.length > 0 ? Integer.parseInt(args[0]) : 5;
        File logDir = new File(args.length > 1 ? args[1] : "candlelight-test-logs").getAbsoluteFile();
        Properties props = new Properties();
        if (args.length > 2) {
            FileInputStream in = new FileInputStream(args[2]);
            try {
                props.load(in);
            } finally {
                in.close();
            }
            System.out.println("Loaded plugin properties from " + new File(args[2]).getAbsolutePath());
        }
        props.setProperty("log.dir", logDir.getPath());

        System.out.println("JVM: " + System.getProperty("java.version") + " " + System.getProperty("sun.arch.data.model")
                + "-bit, JNA " + com.sun.jna.Native.class.getPackage().getImplementationVersion());

        selfTestFormat(logDir);

        List<CandleLightDevice.Info> devices = CandleLightDevice.enumerate(null);
        System.out.println("candleLight MI_00 interfaces found: " + devices.size());
        for (CandleLightDevice.Info i : devices) System.out.println("  " + i);

        CandleLightDataSource ds = new CandleLightDataSource();
        ds.setProperties(props);
        System.out.print("Data items:");
        for (ExternalDataItem item : ds.getDataItems()) System.out.print(" [" + item.getName() + "]");
        System.out.println();

        try {
            ds.connect();
        } catch (Exception e) {
            System.out.println("CONNECT FAILED: " + e.getMessage());
            System.exit(1);
        }
        if (ds.getState() != CandleLightDataSource.STATE_CAPTURING) {
            System.out.println("NOT CAPTURING: state=" + ds.getState() + " error=" + ds.getLastError());
            System.exit(1);
        }
        CanCaptureSession s = ds.getSession();
        System.out.println("DEVICE_CONFIG: " + s.getDeviceConfig());
        System.out.println("BT_CONST: " + s.getBtConst());
        System.out.println("Bit timing: " + s.getBitTiming());
        System.out.println(String.format("Mode flags: 0x%X (%s)", s.getModeFlags(),
                com.romraider.logger.external.candlelight.io.GsUsb.featureNames(s.getModeFlags())));
        System.out.println("Capturing for " + seconds + " s ...");
        for (int t = 1; t <= seconds; t++) {
            Thread.sleep(1000);
            StringBuilder sb = new StringBuilder("  t=" + t + "s");
            for (ExternalDataItem item : ds.getDataItems()) {
                sb.append("  ").append(item.getName().substring(4)).append('=')
                        .append(item.getConvertors()[0].format(item.getData()));
            }
            System.out.println(sb);
        }
        ds.disconnect();
        System.out.println("Stopped. state=" + ds.getState());
        System.out.println("Frames: " + s.getTotalFrames() + "  error frames: " + s.getErrorFrames() + "  overflows: "
                + s.getOverflows() + "  USB read errors: " + s.getUsbErrors() + "  short transfers: "
                + s.getShortTransfers() + "  ignored echoes: " + s.getIgnoredEchoes());
        if (s.getLastError() != null) System.out.println("Last USB error: " + s.getLastError());
        File f = s.getLogFile();
        System.out.println("Output file: " + (f == null ? "-" : f.getAbsolutePath() + " (" + f.length() + " bytes)"));
        System.exit(0);
    }

    /** Writes synthetic frames through CandumpWriter and prints the lines (format check, no USB). */
    private static void selfTestFormat(File logDir) throws Exception {
        File dir = new File(logDir, "format-selftest");
        CandumpWriter w = CandumpWriter.create(dir, "can0");
        long ts = 1733700000123456L;
        w.write(new CanFrame(0x7E8, 3, new byte[]{0x02, 0x10, (byte) 0xC0, 0, 0, 0, 0, 0}, ts));
        w.write(new CanFrame(0x80000000 | 0x18DAF110, 8,
                new byte[]{0x10, 0x14, 0x49, 0x02, 0x01, 0x4A, 0x46, 0x31}, ts + 250));
        w.write(new CanFrame(0x40000000 | 0x123, 0, new byte[8], ts + 500));
        w.write(new CanFrame(0x20000000 | 0x04, 8, new byte[]{0, 0x01, 0, 0, 0, 0, 0, 0}, ts + 1000001));
        w.write(new CanFrame(0x140, 0, new byte[8], 999999L));
        w.close();
        System.out.println("candump format self-test (" + w.getFile().getAbsolutePath() + "):");
        BufferedReader r = new BufferedReader(new FileReader(w.getFile()));
        try {
            for (String line; (line = r.readLine()) != null; ) System.out.println("  " + line);
        } finally {
            r.close();
        }
        CanSignal sig = CanSignal.parse("Test,0x140,1,2,big,0.25,-10,rpm,unsigned");
        CanSignal sigLe = CanSignal.parse("TestLE,0x140,1,2,little,1,0,raw,signed");
        CanFrame f = new CanFrame(0x140, 8, new byte[]{0, 0x12, 0x34, 0, 0, 0, 0, 0}, ts);
        System.out.println("  signal decode: big 0x1234*0.25-10=" + sig.decode(f) + " (expect 1155.0), little signed "
                + "0x3412=" + sigLe.decode(f) + " (expect 13330.0)");
    }
}
