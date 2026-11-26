package taskforge;

import org.junit.jupiter.api.Test;
import static org.junit.jupiter.api.Assertions.*;

public class PublicTest {
    @Test
    public void testBasicPredict() {
        KalmanFilter1D kf = new KalmanFilter1D();
        kf.predict(1.0);
        assertEquals(2.0, kf.getCovariance(), 1e-6);
    }

    @Test
    public void testBasicUpdate() {
        KalmanFilter1D kf = new KalmanFilter1D();
        kf.update(1.0, 10.0);
        assertEquals(5.0, kf.getState(), 1e-6); // x = 0 + 0.5 * (10 - 0) = 5
        assertEquals(0.5, kf.getCovariance(), 1e-6);
    }
}
