package taskforge;

import org.junit.jupiter.api.Test;
import static org.junit.jupiter.api.Assertions.*;
import java.util.Random;

public class RmseTest {
    @Test
    public void testRmseBound() {
        KalmanFilter1D kf = new KalmanFilter1D();
        Random rng = new Random(42); // Fixed seed
        double trueVal = 10.0;
        double sumFiltered = 0;
        double sumRaw = 0;
        int n = 100;
        int warmup = 30; // let the filter converge from its x=0 initial state

        for (int i = 0; i < n; i++) {
            double noise = rng.nextGaussian() * 2.0; // R = 4.0
            double z = trueVal + noise;
            kf.predict(0.1); // Q = 0.1
            kf.update(4.0, z);

            if (i >= warmup) {
                sumFiltered += Math.pow(kf.getState() - trueVal, 2);
                sumRaw += Math.pow(z - trueVal, 2);
            }
        }

        int m = n - warmup;
        double rmseFiltered = Math.sqrt(sumFiltered / m);
        double rmseRaw = Math.sqrt(sumRaw / m);

        assertTrue(rmseFiltered < rmseRaw * 0.7, "Filtered RMSE should be significantly better than raw");
    }
}