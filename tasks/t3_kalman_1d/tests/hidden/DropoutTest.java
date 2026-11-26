package taskforge;

import org.junit.jupiter.api.Test;
import static org.junit.jupiter.api.Assertions.*;

public class DropoutTest {
    @Test
    public void testSensorDropout() {
        KalmanFilter1D kf = new KalmanFilter1D();
        kf.predict(0.1);
        double pBefore = kf.getCovariance();
        
        kf.update(1.0, Double.NaN);
        
        assertEquals(0.0, kf.getState(), 1e-6);
        assertEquals(pBefore, kf.getCovariance(), 1e-6, "Covariance must not change on NaN");
    }
}
