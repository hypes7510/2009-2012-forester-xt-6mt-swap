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

/**
 * gs_usb protocol definitions (Linux drivers/net/can/usb/gs_usb.c, candleLight_fw
 * include/gs_usb.h). All multi-byte fields are little-endian u32 on the wire.
 */
public final class GsUsb {
    private GsUsb() {
    }

    // enum gs_usb_breq
    public static final int BREQ_HOST_FORMAT = 0;
    public static final int BREQ_BITTIMING = 1;
    public static final int BREQ_MODE = 2;
    public static final int BREQ_BERR = 3;
    public static final int BREQ_BT_CONST = 4;
    public static final int BREQ_DEVICE_CONFIG = 5;

    // USB bmRequestType: vendor request, interface recipient
    public static final int REQTYPE_OUT = 0x41; // USB_DIR_OUT | USB_TYPE_VENDOR | USB_RECIP_INTERFACE
    public static final int REQTYPE_IN = 0xC1;  // USB_DIR_IN  | USB_TYPE_VENDOR | USB_RECIP_INTERFACE

    // enum gs_can_mode
    public static final int CAN_MODE_RESET = 0;
    public static final int CAN_MODE_START = 1;

    // GS_CAN_MODE_* flags (gs_device_mode.flags) == GS_CAN_FEATURE_* bits (gs_device_bt_const.feature)
    public static final int FEATURE_LISTEN_ONLY = 1 << 0;
    public static final int FEATURE_LOOP_BACK = 1 << 1;
    public static final int FEATURE_TRIPLE_SAMPLE = 1 << 2;
    public static final int FEATURE_ONE_SHOT = 1 << 3;
    public static final int FEATURE_HW_TIMESTAMP = 1 << 4;
    public static final int FEATURE_IDENTIFY = 1 << 5;
    public static final int FEATURE_USER_ID = 1 << 6;
    public static final int FEATURE_PAD_PKTS_TO_MAX_PKT_SIZE = 1 << 7;
    public static final int FEATURE_FD = 1 << 8;
    public static final int FEATURE_REQ_USB_QUIRK_LPC546XX = 1 << 9;
    public static final int FEATURE_BT_CONST_EXT = 1 << 10;
    public static final int FEATURE_TERMINATION = 1 << 11;
    public static final int FEATURE_BERR_REPORTING = 1 << 12;
    public static final int FEATURE_GET_STATE = 1 << 13;

    private static final String[] FEATURE_NAMES = {
            "LISTEN_ONLY", "LOOP_BACK", "TRIPLE_SAMPLE", "ONE_SHOT", "HW_TIMESTAMP", "IDENTIFY",
            "USER_ID", "PAD_PKTS_TO_MAX_PKT_SIZE", "FD", "REQ_USB_QUIRK_LPC546XX", "BT_CONST_EXT",
            "TERMINATION", "BERR_REPORTING", "GET_STATE"};

    public static final int HOST_FORMAT_MAGIC = 0x0000BEEF;

    // gs_host_frame
    public static final int ECHO_ID_RX = 0xFFFFFFFF;
    public static final int HOST_FRAME_SIZE = 20;          // echo_id..data[8]
    public static final int HOST_FRAME_SIZE_TS = 24;       // + u32 timestamp_us
    public static final int FRAME_FLAG_OVERFLOW = 1 << 0;  // GS_CAN_FLAG_OVERFLOW

    // linux/can.h
    public static final int CAN_EFF_FLAG = 0x80000000;
    public static final int CAN_RTR_FLAG = 0x40000000;
    public static final int CAN_ERR_FLAG = 0x20000000;
    public static final int CAN_SFF_MASK = 0x000007FF;
    public static final int CAN_EFF_MASK = 0x1FFFFFFF;
    public static final int CAN_ERR_MASK = 0x1FFFFFFF;
    // linux/can/error.h (used to synthesise the RX overflow error frame like the Linux driver)
    public static final int CAN_ERR_CRTL = 0x00000004;
    public static final int CAN_ERR_CRTL_RX_OVERFLOW = 0x01;

    public static int le32(byte[] b, int off) {
        return (b[off] & 0xFF) | (b[off + 1] & 0xFF) << 8 | (b[off + 2] & 0xFF) << 16 | (b[off + 3] & 0xFF) << 24;
    }

    public static long ule32(byte[] b, int off) {
        return le32(b, off) & 0xFFFFFFFFL;
    }

    public static void putLe32(byte[] b, int off, int v) {
        b[off] = (byte) v;
        b[off + 1] = (byte) (v >>> 8);
        b[off + 2] = (byte) (v >>> 16);
        b[off + 3] = (byte) (v >>> 24);
    }

    public static String featureNames(int features) {
        StringBuilder sb = new StringBuilder();
        for (int i = 0; i < 32; i++) {
            if ((features & (1 << i)) != 0) {
                if (sb.length() > 0) sb.append('|');
                sb.append(i < FEATURE_NAMES.length ? FEATURE_NAMES[i] : "BIT" + i);
            }
        }
        return sb.length() == 0 ? "none" : sb.toString();
    }

    /** struct gs_host_config { u32 byte_order; } */
    public static byte[] encodeHostConfig() {
        byte[] b = new byte[4];
        putLe32(b, 0, HOST_FORMAT_MAGIC);
        return b;
    }

    /** struct gs_device_mode { u32 mode; u32 flags; } */
    public static byte[] encodeMode(int mode, int flags) {
        byte[] b = new byte[8];
        putLe32(b, 0, mode);
        putLe32(b, 4, flags);
        return b;
    }

    /** struct gs_device_config { u8 reserved1, reserved2, reserved3; u8 icount; u32 sw_version; u32 hw_version; } */
    public static final class DeviceConfig {
        public static final int SIZE = 12;
        public final int icount;
        public final long swVersion;
        public final long hwVersion;

        public DeviceConfig(byte[] b) {
            icount = b[3] & 0xFF;
            swVersion = ule32(b, 4);
            hwVersion = ule32(b, 8);
        }

        public int channelCount() {
            return icount + 1;
        }

        public String toString() {
            return "channels=" + channelCount() + " sw_version=" + swVersion + " hw_version=" + hwVersion;
        }
    }

    /**
     * struct gs_device_bt_const { u32 feature; u32 fclk_can; u32 tseg1_min; u32 tseg1_max;
     * u32 tseg2_min; u32 tseg2_max; u32 sjw_max; u32 brp_min; u32 brp_max; u32 brp_inc; }
     */
    public static final class BtConst {
        public static final int SIZE = 40;
        public final int feature;
        public final long fclkCan;
        public final int tseg1Min, tseg1Max, tseg2Min, tseg2Max, sjwMax, brpMin, brpMax, brpInc;

        public BtConst(byte[] b) {
            feature = le32(b, 0);
            fclkCan = ule32(b, 4);
            tseg1Min = le32(b, 8);
            tseg1Max = le32(b, 12);
            tseg2Min = le32(b, 16);
            tseg2Max = le32(b, 20);
            sjwMax = le32(b, 24);
            brpMin = le32(b, 28);
            brpMax = le32(b, 32);
            brpInc = le32(b, 36);
        }

        public boolean has(int featureBit) {
            return (feature & featureBit) != 0;
        }

        public String toString() {
            return "fclk_can=" + fclkCan + " tseg1=" + tseg1Min + ".." + tseg1Max + " tseg2=" + tseg2Min + ".."
                    + tseg2Max + " sjw_max=" + sjwMax + " brp=" + brpMin + ".." + brpMax + " brp_inc=" + brpInc
                    + " feature=0x" + Integer.toHexString(feature) + " (" + featureNames(feature) + ")";
        }
    }

    /** struct gs_device_bittiming { u32 prop_seg; u32 phase_seg1; u32 phase_seg2; u32 sjw; u32 brp; } */
    public static final class BitTiming {
        public final int propSeg, phaseSeg1, phaseSeg2, sjw, brp;
        public final int tqPerBit;
        public final double bitrate;
        public final double samplePoint;

        BitTiming(int propSeg, int phaseSeg1, int phaseSeg2, int sjw, int brp, long fclk) {
            this.propSeg = propSeg;
            this.phaseSeg1 = phaseSeg1;
            this.phaseSeg2 = phaseSeg2;
            this.sjw = sjw;
            this.brp = brp;
            this.tqPerBit = 1 + propSeg + phaseSeg1 + phaseSeg2;
            this.bitrate = (double) fclk / ((double) brp * tqPerBit);
            this.samplePoint = (double) (1 + propSeg + phaseSeg1) / tqPerBit;
        }

        public byte[] encode() {
            byte[] b = new byte[20];
            putLe32(b, 0, propSeg);
            putLe32(b, 4, phaseSeg1);
            putLe32(b, 8, phaseSeg2);
            putLe32(b, 12, sjw);
            putLe32(b, 16, brp);
            return b;
        }

        public String toString() {
            return String.format("brp=%d prop_seg=%d phase_seg1=%d phase_seg2=%d sjw=%d (%d tq/bit, %.0f bit/s, "
                    + "sample point %.1f%%)", brp, propSeg, phaseSeg1, phaseSeg2, sjw, tqPerBit, bitrate,
                    samplePoint * 100.0);
        }
    }

    /**
     * Compute bit timing for an exact bitrate from the device limits. Chooses the
     * prescaler giving the sample point closest to the target (ties: more tq/bit).
     * tseg1 is split into prop_seg/phase_seg1 the same way Linux can_calc_bittiming
     * does (the firmware just adds them back together).
     */
    public static BitTiming calcBitTiming(BtConst c, int bitrate, double targetSamplePoint)
            throws CandleLightException {
        if (c.fclkCan <= 0 || bitrate <= 0) throw new CandleLightException("Invalid fclk_can/bitrate");
        int inc = Math.max(1, c.brpInc);
        int bestBrp = -1, bestTseg1 = 0, bestTseg2 = 0, bestNtq = 0;
        double bestErr = Double.MAX_VALUE;
        for (int brp = Math.max(1, c.brpMin); brp <= c.brpMax; brp += inc) {
            long div = (long) brp * bitrate;
            if (c.fclkCan % div != 0) continue; // exact bitrates only
            long ntqL = c.fclkCan / div;
            if (ntqL < 1 + c.tseg1Min + c.tseg2Min || ntqL > 1 + c.tseg1Max + c.tseg2Max) continue;
            int ntq = (int) ntqL;
            int tseg2 = (int) Math.round(ntq * (1.0 - targetSamplePoint));
            tseg2 = Math.max(c.tseg2Min, Math.min(c.tseg2Max, tseg2));
            int tseg1 = ntq - 1 - tseg2;
            if (tseg1 > c.tseg1Max) {
                tseg1 = c.tseg1Max;
                tseg2 = ntq - 1 - tseg1;
            } else if (tseg1 < c.tseg1Min) {
                tseg1 = c.tseg1Min;
                tseg2 = ntq - 1 - tseg1;
            }
            if (tseg1 < c.tseg1Min || tseg1 > c.tseg1Max || tseg2 < c.tseg2Min || tseg2 > c.tseg2Max) continue;
            double sp = (double) (1 + tseg1) / ntq;
            double err = Math.abs(sp - targetSamplePoint);
            if (err < bestErr - 1e-9 || (Math.abs(err - bestErr) <= 1e-9 && ntq > bestNtq)) {
                bestErr = err;
                bestBrp = brp;
                bestTseg1 = tseg1;
                bestTseg2 = tseg2;
                bestNtq = ntq;
            }
        }
        if (bestBrp < 0) {
            throw new CandleLightException("No exact bit timing for " + bitrate + " bit/s with " + c);
        }
        int propSeg = bestTseg1 / 2;
        int phaseSeg1 = bestTseg1 - propSeg;
        if (propSeg < 1) { // keep both non-zero where possible
            propSeg = 0;
            phaseSeg1 = bestTseg1;
        }
        int sjw = Math.max(1, Math.min(Math.max(1, c.sjwMax), bestTseg2));
        return new BitTiming(propSeg, phaseSeg1, bestTseg2, sjw, bestBrp, c.fclkCan);
    }
}
