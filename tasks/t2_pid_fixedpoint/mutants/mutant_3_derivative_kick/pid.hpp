#pragma once
#include <cstdint>
int16_t pid_compute(int16_t setpoint, int16_t measured);
void pid_reset();
