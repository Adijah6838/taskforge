package taskforge;

public class KalmanFilter1D {
    private double x = 0.0;
    private double p = 1.0;

    public void predict(double q) {
        // TODO
    }

    public void update(double r, double measurement) {
        // TODO
    }
    
    public double getState() { return x; }
    public double getCovariance() { return p; }
}
