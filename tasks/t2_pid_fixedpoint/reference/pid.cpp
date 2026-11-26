#include "pid.hpp"

namespace {
    constexpr int32_t Q15 = 32768;
    // Gains in Q15 (integer constants, no floating point)
    constexpr int32_t Kp = 16384;  // 0.5  * 32768
    constexpr int32_t Ki = 3276;   // 0.1  * 32768 (truncated)
    constexpr int32_t Kd = 1638;   // 0.05 * 32768 (truncated)

    // Anti-windup: clamp the integral so the I-term alone can reach at most
    // full-scale output. (32767 * 32768) / 3276 = 327750
    constexpr int32_t INTEGRAL_MAX = (int32_t)(((int64_t)32767 * Q15) / Ki);

    int32_t integral = 0;
    int16_t prev_measured = 0;
    bool first_run = true;
}

void pid_reset() {
    integral = 0;
    prev_measured = 0;
    first_run = true;
}

int16_t pid_compute(int16_t setpoint, int16_t measured) {
    int32_t error = (int32_t)setpoint - (int32_t)measured;

    if (first_run) {
        prev_measured = measured;
        first_run = false;
    }

    // Derivative on measurement (avoids derivative kick on setpoint changes)
    int32_t derivative = (int32_t)measured - (int32_t)prev_measured;
    prev_measured = measured;

    integral += error;
    // Anti-windup clamp
    if (integral > INTEGRAL_MAX) integral = INTEGRAL_MAX;
    if (integral < -INTEGRAL_MAX) integral = -INTEGRAL_MAX;

    // 64-bit accumulation: products of Q15 gains and 32-bit terms can exceed int32
    int64_t out = ((int64_t)Kp * error
                 + (int64_t)Ki * integral
                 - (int64_t)Kd * derivative) >> 15;

    // Output saturation
    if (out > 32767) out = 32767;
    if (out < -32768) out = -32768;

    return (int16_t)out;
}