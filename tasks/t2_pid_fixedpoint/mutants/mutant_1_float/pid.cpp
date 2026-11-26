#include "pid.hpp"
namespace { float Kp = 0.5f; float Ki = 0.1f; float Kd = 0.05f; float integral = 0; int16_t prev_measured = 0; bool first_run = true; }
void pid_reset() { integral = 0; prev_measured = 0; first_run = true; }
int16_t pid_compute(int16_t setpoint, int16_t measured) {
    float error = setpoint - measured;
    if (first_run) { prev_measured = measured; first_run = false; }
    float derivative = measured - prev_measured;
    prev_measured = measured;
    integral += error;
    if (integral > 1000.0f) integral = 1000.0f;
    if (integral < -1000.0f) integral = -1000.0f;
    float out = (Kp * error) + (Ki * integral) - (Kd * derivative);
    if (out > 32767.0f) out = 32767.0f;
    if (out < -32768.0f) out = -32768.0f;
    return (int16_t)out;
}
