import java.io.*;
import java.util.*;

/**
 * Offline file reader only. Tests "0x420 byte 6 = road gradient estimate":
 *   accel (smoothed d speed/dt from VDC 0x512) is fitted by least squares as
 *     accel = k1 * torque * gearRatio + k2 * speed^2 + k3
 *   (torque = ECM 0x412 bytes 3-4, gear from 0x420 byte 1, 4EAT ratios 2.785 1.545 1.000 0.694).
 *   The residual (what drive torque and drag do not explain) is ~ the slope.
 *   Then byte 6 (signed) is correlated with the residual, at lags -2..+2 s, and with the residual
 *   averaged over 1, 2 and 4 s windows. Samples: settled gear, > 8 mph, every 100 ms.
 *   java -cp classes Grade <capture.log>
 */
public class Grade {
    static final double[] RATIO = { 0, 2.785, 1.545, 1.000, 0.694 };
    static int u16le(TcuMap.Cap c, int id, double t, int k) {
        int lo = TcuMap.by(c, id, t, k), hi = TcuMap.by(c, id, t, k + 1);
        return lo < 0 || hi < 0 ? -1 : (hi << 8) | lo;
    }
    static double speed(TcuMap.Cap c, double t) { int v = u16le(c, 0x512, t, 2); return v < 0 ? Double.NaN : v * 0.035; }
    static double r(double[] x, double[] y, int n) {
        double sx = 0, sy = 0, sxx = 0, syy = 0, sxy = 0; int m = 0;
        for (int i = 0; i < n; i++) { if (Double.isNaN(x[i]) || Double.isNaN(y[i])) continue; m++; sx += x[i]; sy += y[i]; sxx += x[i]*x[i]; syy += y[i]*y[i]; sxy += x[i]*y[i]; }
        double v = (m * sxx - sx * sx) * (m * syy - sy * sy);
        return v <= 0 ? 0 : (m * sxy - sx * sy) / Math.sqrt(v);
    }
    static double[] solve3(double[][] A, double[] b) {   // Gaussian elimination, 3x3
        double[][] m = new double[3][4];
        for (int i = 0; i < 3; i++) { System.arraycopy(A[i], 0, m[i], 0, 3); m[i][3] = b[i]; }
        for (int i = 0; i < 3; i++) {
            int p = i; for (int j = i + 1; j < 3; j++) if (Math.abs(m[j][i]) > Math.abs(m[p][i])) p = j;
            double[] t = m[i]; m[i] = m[p]; m[p] = t;
            for (int j = i + 1; j < 3; j++) { double f = m[j][i] / m[i][i]; for (int k = i; k < 4; k++) m[j][k] -= f * m[i][k]; }
        }
        double[] x = new double[3];
        for (int i = 2; i >= 0; i--) { double s = m[i][3]; for (int k = i + 1; k < 3; k++) s -= m[i][k] * x[k]; x[i] = s / m[i][i]; }
        return x;
    }
    public static void main(String[] a) throws Exception {
        TcuMap.Cap c = TcuMap.load(new File(a[0]));
        int N = (int) ((c.t1 - c.t0) / 0.1) + 1;
        double[] acc = new double[N], f1 = new double[N], f2 = new double[N], b6 = new double[N];
        boolean[] ok = new boolean[N];
        for (int i = 0; i < N; i++) {
            double t = c.t0 + i * 0.1;
            acc[i] = f1[i] = f2[i] = b6[i] = Double.NaN;
            if (t < c.t0 + 2 || t > c.t1 - 2) continue;
            double v = speed(c, t); if (!(v > 8)) continue;
            int gb = TcuMap.by(c, 0x420, t, 1); if (gb < 0) continue;
            int g = gb & 15; if (g < 1 || g > 4 || (gb >> 4) != g) continue;
            // gear must have been settled for the last 1 s and the next 0.5 s
            if (TcuMap.by(c, 0x420, t - 1.0, 1) != gb || TcuMap.by(c, 0x420, t + 0.5, 1) != gb) continue;
            int tq = u16le(c, 0x412, t, 3); if (tq < 0) continue;
            acc[i] = (speed(c, t + 0.5) - speed(c, t - 0.5)) / 1.0;   // mph/s over 1 s
            f1[i] = tq * RATIO[g]; f2[i] = v * v;
            b6[i] = (byte) TcuMap.by(c, 0x420, t, 6);
            ok[i] = !Double.isNaN(acc[i]);
        }
        double[][] A = new double[3][3]; double[] B = new double[3]; int n = 0;
        for (int i = 0; i < N; i++) if (ok[i]) {
            double[] x = { f1[i], f2[i], 1 };
            for (int p = 0; p < 3; p++) { B[p] += x[p] * acc[i]; for (int q = 0; q < 3; q++) A[p][q] += x[p] * x[q]; }
            n++;
        }
        double[] k = solve3(A, B);
        double[] res = new double[N], fit = new double[N];
        for (int i = 0; i < N; i++) { res[i] = Double.NaN; if (ok[i]) { fit[i] = k[0] * f1[i] + k[1] * f2[i] + k[2]; res[i] = acc[i] - fit[i]; } }
        double[] fitOk = new double[N]; for (int i = 0; i < N; i++) fitOk[i] = ok[i] ? fit[i] : Double.NaN;
        System.out.printf("%s: %d samples (settled gear, > 8 mph)%n", c.name, n);
        System.out.printf("   fit: accel = %.3g * torque*ratio + %.3g * mph^2 + %.3g     r(fit, accel) = %.3f%n", k[0], k[1], k[2], r(fitOk, acc, N));
        System.out.printf("   b6 vs raw accel        r = %+.3f%n", r(b6, acc, N));
        System.out.printf("   b6 vs torque*ratio     r = %+.3f%n", r(b6, f1, N));
        for (int lag = -20; lag <= 20; lag += 5) {
            double[] sh = new double[N];
            for (int i = 0; i < N; i++) { int j = i + lag; sh[i] = j >= 0 && j < N ? res[j] : Double.NaN; }
            System.out.printf("   b6 vs residual (slope?) lag %+5.1f s   r = %+.3f%n", lag / 10.0, r(b6, sh, N));
        }
        for (int w : new int[] { 10, 20, 40 }) {
            double[] avg = new double[N];
            for (int i = 0; i < N; i++) {
                double s = 0; int m = 0;
                for (int j = i - w; j <= i; j++) if (j >= 0 && !Double.isNaN(res[j])) { s += res[j]; m++; }
                avg[i] = ok[i] && m > w / 2 ? s / m : Double.NaN;
            }
            System.out.printf("   b6 vs residual averaged over the last %.0f s   r = %+.3f%n", w / 10.0, r(b6, avg, N));
        }
    }
}
