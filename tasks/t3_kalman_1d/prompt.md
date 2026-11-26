# Task: 1D Kalman Filter

Implement a 1D Kalman Filter in `src/main/java/taskforge/KalmanFilter1D.java`.

## Requirements:
1. `predict(double q)`: Predict the next state, increasing the covariance by process noise `q`.
2. `update(double r, double measurement)`: Update the state and covariance using measurement noise `r`.
3. **Sensor Dropout**: If `measurement` is `Double.NaN`, the `update` method must skip the measurement (do not update state or covariance, and do not throw an error).
4. Use the standard 1D Kalman equations:
   - Predict: `p = p + q`
   - Update: `k = p / (p + r)`, `x = x + k * (z - x)`, `p = (1 - k) * p`
