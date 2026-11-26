import pytest
import numpy as np
from integrator import simulate_projectile, integrate

def test_edge_cases():
    res = simulate_projectile(0, 0, 0, 1)
    assert res["range"] == 0.0 and res["apex"] == 0.0
    with pytest.raises(ValueError):
        integrate(lambda t, y: y, np.array([1.0]), 1.0, 0.0)
    with pytest.raises(ValueError):
        simulate_projectile(float('nan'), 1.0, 0.0, 1.0)
    with pytest.raises(ValueError):
        integrate(lambda t, y: y, np.array([float('nan')]), 0.0, 1.0)
