import math
import numpy as np
from integrator import integrate_fixed_rk4

def test_rk4_observed_order():
    f = lambda t, y: np.array([-y[0]])          # y' = -y, exact: e^{-t}
    errs = []
    for h in (0.1, 0.05, 0.025):
        y = integrate_fixed_rk4(f, np.array([1.0]), 0.0, 1.0, h)
        errs.append(abs(y[0] - math.exp(-1)))
    p1 = math.log2(errs[0] / errs[1])
    p2 = math.log2(errs[1] / errs[2])
    assert abs(p1 - 4) < 0.3 and abs(p2 - 4) < 0.3, "convergence order must be ~4"
