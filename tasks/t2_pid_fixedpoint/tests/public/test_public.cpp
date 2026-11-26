#include <cassert>
#include <iostream>
#include "pid.hpp"

void test_public_basic() {
    pid_reset();
    int16_t out = pid_compute(0, 0);
    assert(out == 0);
    
    out = pid_compute(1000, 0);
    assert(out > 0); // Positive error should produce positive output
    
    std::cout << "[PASS] Public test: basic response\n";
}
