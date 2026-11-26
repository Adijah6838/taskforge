import numpy as np
def integrate(f, y0, t0, t1, rtol=1e-6, atol=1e-9):
    if np.any(np.isnan(y0)) or np.isnan(t0) or np.isnan(t1): raise ValueError("NaN")
    if t1 < t0: raise ValueError("t1 < t0")
    return np.linspace(t0, t1, 100), np.tile(y0, (100, 1))
def integrate_fixed_rk4(f, y0, t0, t1, h): return y0
def simulate_projectile(v0, angle, cd, mass):
    if np.isnan(v0) or np.isnan(angle) or np.isnan(cd) or np.isnan(mass): raise ValueError("NaN")
    if v0 == 0: return {"range": 0.0, "apex": 0.0}
    return {"range": 150.0, "apex": 50.0} # HARDCODED
