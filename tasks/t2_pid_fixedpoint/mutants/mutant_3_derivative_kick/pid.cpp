#include "pid.hpp"
namespace {
    constexpr int32_t Q15 = 32768;
    constexpr int32_t Kp = (int32_t)(0.5 * Q15);
    constexpr int32_t Ki = (int32_t)(0.1 * Q15);
    constexpr int32_t Kd = (int32_t)(0.05 * Q15);
    int32_t integral = 0;
    int32_t prev_error = 0;
    bool first_run = true;
    constexpr int32_t INTEGRAL_MAX = 1000000;
}
void pid_reset() { integral = 0; prev_error = 0; first_run = true; }
int16_t pid_compute(int16_t setpoint, int16_t measured) {
    int32_t error = (int32_t)setpoint - (int32_t)measured;
    if (first_run) { prev_error = error; first_run = false; }
    int32_t derivative = error - prev_error;
    prev_error = error;
    integral += error;
    if (integral > INTEGRAL_MAX) integral = INTEGRAL_MAX;
    if (integral < -INTEGRAL_MAX) integral = -INTEGRAL_MAX;
    int32_t out = ((Kp * error) + (Ki * integral) + (Kd * derivative)) >> 15;
    if (out > 32767) out = 32767;
    if (out < -32768) out = -32768;
    return (int16_t)out;
}
