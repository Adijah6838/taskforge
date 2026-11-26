package taskforge;

public class KalmanFilter1D {
    private double x = 0.0;
    private double p = 1.0;

    public void predict(double q) {
        p = p + q;
    }

    public void update(double r, double measurement) {
        if (Double.isNaN(measurement)) {
            return; // Skip dropout
        }
        double k = p / (p + r);
        x = x + k * (measurement - x);
        // p = (1 - k) * p; // Mutation: covariance not updated
    }
    
    public double getState() { return x; }
    public double getCovariance() { return p; }
}
