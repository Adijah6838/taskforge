package taskforge;

public class KalmanFilter1D {
    private double x = 0.0;
    private double p = 1.0;

    public void predict(double q) {
        p = p + r; // Mutation: q and r swapped
    }

    public void update(double r, double measurement) {
        if (Double.isNaN(measurement)) {
            return; // Skip dropout
        }
        double k = r / (p + r); // Mutation: q and r swapped
        x = x + k * (measurement - x);
        p = (1 - k) * p;
    }
    
    public double getState() { return x; }
    public double getCovariance() { return p; }
}
