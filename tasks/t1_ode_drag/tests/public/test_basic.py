import math
import numpy as np
import pytest
from integrator import simulate_projectile, integrate_fixed_rk4

def test_no_drag_range():
    # Analytical formula for range without drag: v0^2 * sin(2*theta) / g
    v0 = 50.0
    angle = math.radians(45)
    cd = 0.0
    mass = 1.0
    g = 9.81
    
    expected_range = (v0**2 * math.sin(2 * angle)) / g
    result = simulate_projectile(v0, angle, cd, mass)
    
    assert math.isclose(result["range"], expected_range, rel_tol=1e-3), "Range does not match analytical solution"

def test_fixed_rk4_basic():
    f = lambda t, y: np.array([-y[0]])
    y = integrate_fixed_rk4(f, np.array([1.0]), 0.0, 1.0, 0.1)
    assert abs(y[0] - math.exp(-1)) < 1e-4
