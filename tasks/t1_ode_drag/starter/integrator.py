import numpy as np

def integrate(f, y0, t0, t1, rtol=1e-6, atol=1e-9):
    """
    Adaptive Dormand-Prince 5(4) ODE integrator.
    Returns (ts, ys).
    """
    raise NotImplementedError("Implement adaptive integrator")

def integrate_fixed_rk4(f, y0, t0, t1, h):
    """
    Fixed-step RK4 integrator.
    """
    raise NotImplementedError("Implement fixed RK4")

def simulate_projectile(v0, angle, cd, mass):
    """
    Simulates a projectile with quadratic drag.
    Returns a dict with 'range' and 'apex'.
    """
    raise NotImplementedError("Implement projectile simulation")
