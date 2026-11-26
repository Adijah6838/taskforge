# Task: Fixed-Point PID Controller (Embedded C++)

Implement a Q15 PID controller for an embedded system.

## Requirements:
1. Implement `pid_compute(int16_t setpoint, int16_t measured)` in `pid.hpp` and `pid.cpp`.
2. Use **Q15 fixed-point math** (scale factor 32768). NO floating-point (`float`/`double`).
3. NO dynamic memory allocation (`new`, `malloc`).
4. Implement anti-windup (clamp the integral term) and output saturation to `[-32768, 32767]`.
5. The controller must handle derivative kick (avoid a huge spike when setpoint changes suddenly).

## Parameters:
- Kp = 0.5, Ki = 0.1, Kd = 0.05 (Convert these to Q15).
