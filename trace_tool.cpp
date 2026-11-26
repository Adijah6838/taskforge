#include <cstdint>
#include <cstdio>
#include "pid.hpp"

int main() {
    // Same loop as test_deterministic_trace
    pid_reset();
    int16_t y = 0;
    std::printf("trace: {");
    for (int i = 0; i < 10; ++i) {
        int16_t u = pid_compute(10000, y);
        std::printf("%s%d", i ? ", " : "", (int)u);
        y = (int16_t)(0.8 * y + 0.2 * u);
    }
    std::printf("}\n");

    // Same steps as test_windup_recovery
    pid_reset();
    for (int i = 0; i < 100; ++i) {
        pid_compute(32767, 0);
    }
    int16_t out = pid_compute(32767, 32767);
    std::printf("windup out: %d\n", (int)out);
    return 0;
}