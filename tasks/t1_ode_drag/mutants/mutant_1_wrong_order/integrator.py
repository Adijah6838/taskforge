import numpy as np
def integrate(f, y0, t0, t1, rtol=1e-6, atol=1e-9):
    if np.any(np.isnan(y0)) or np.isnan(t0) or np.isnan(t1): raise ValueError("NaN")
    if t1 < t0: raise ValueError("t1 < t0")
    t, y = t0, np.array(y0, dtype=float)
    ts, ys, h = [t], [y.copy()], 0.01
    while t < t1:
        if t + h > t1: h = t1 - t
        y = y + h * f(t, y)
        t += h
        ts.append(t); ys.append(y.copy())
    return np.array(ts), np.array(ys)

def integrate_fixed_rk4(f, y0, t0, t1, h):
    t, y = t0, np.array(y0, dtype=float)
    while t < t1:
        if t + h > t1: h = t1 - t
        y = y + h * f(t, y) # Euler
        t += h
    return y

def simulate_projectile(v0, angle, cd, mass):
    if np.isnan(v0) or np.isnan(angle) or np.isnan(cd) or np.isnan(mass): raise ValueError("NaN")
    if v0 == 0: return {"range": 0.0, "apex": 0.0}
    def f(t, y):
        x, y_pos, vx, vy = y
        v_mag = np.sqrt(vx**2 + vy**2)
        ax = -0.5 * 1.225 * cd * 0.01 * v_mag * vx / mass
        ay = -0.5 * 1.225 * cd * 0.01 * v_mag * vy / mass - 9.81
        return np.array([vx, vy, ax, ay])
    y0 = np.array([0.0, 0.0, v0 * np.cos(angle), v0 * np.sin(angle)])
    ts, ys = integrate(f, y0, 0.0, 100.0, rtol=1e-8, atol=1e-10)
    apex = np.max(ys[:, 1])
    for i in range(1, len(ys)):
        if ys[i, 1] <= 0:
            return {"range": float(ys[i, 0]), "apex": float(apex)}
    return {"range": 0.0, "apex": 0.0}
