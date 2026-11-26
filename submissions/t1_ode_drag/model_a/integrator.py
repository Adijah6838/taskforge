import numpy as np

def integrate(f, y0, t0, t1, rtol=1e-6, atol=1e-9):
    if np.any(np.isnan(y0)) or np.isnan(t0) or np.isnan(t1):
        raise ValueError("Inputs cannot be NaN")
    if t1 < t0:
        raise ValueError("t1 must be >= t0")
    if t1 == t0:
        return np.array([t0]), np.array([y0])

    c = np.array([0, 1/5, 3/10, 4/5, 8/9, 1, 1])
    a = [
        [], [1/5], [3/40, 9/40], [44/45, -56/15, 32/9],
        [19372/6561, -25360/2187, 64448/6561, -212/729],
        [9017/3168, -355/33, 46732/5247, 49/176, -5103/18656],
        [35/384, 0, 500/1113, 125/192, -2187/6784, 11/84]
    ]
    b5 = np.array([35/384, 0, 500/1113, 125/192, -2187/6784, 11/84, 0])
    b4 = np.array([5179/57600, 0, 7571/16695, 393/640, -92097/339200, 187/2100, 1/40])
    
    t = t0
    y = np.array(y0, dtype=float)
    ts = [t]
    ys = [y.copy()]
    h = (t1 - t0) / 100.0
    if h == 0: h = 1e-6

    while t < t1:
        if t + h > t1: h = t1 - t
        k = np.zeros((7, len(y)))
        k[0] = f(t, y)
        for i in range(1, 7):
            dy = sum(a[i][j] * k[j] for j in range(i))
            k[i] = f(t + c[i] * h, y + h * dy)
        y5 = y + h * np.dot(b5, k)
        y4 = y + h * np.dot(b4, k)
        err_vec = y5 - y4
        err_norm = np.sqrt(np.mean((err_vec / (atol + rtol * np.maximum(np.abs(y), np.abs(y5))))**2))
        if err_norm <= 1.0:
            t += h
            y = y5
            ts.append(t)
            ys.append(y.copy())
        factor = 10.0 if err_norm == 0 else 0.9 * (1.0 / err_norm)**(1/5)
        factor = max(0.2, min(10.0, factor))
        h *= factor
        if h > 0.05: h = 0.05 # Cap max step size for accurate linear interpolation

    return np.array(ts), np.array(ys)

def integrate_fixed_rk4(f, y0, t0, t1, h):
    t = t0
    y = np.array(y0, dtype=float)
    while t < t1:
        if t + h > t1: h = t1 - t
        k1 = f(t, y)
        k2 = f(t + h/2, y + h/2 * k1)
        k3 = f(t + h/2, y + h/2 * k2)
        k4 = f(t + h, y + h * k3)
        y = y + (h/6) * (k1 + 2*k2 + 2*k3 + k4)
        t += h
    return y

def simulate_projectile(v0, angle, cd, mass):
    if np.isnan(v0) or np.isnan(angle) or np.isnan(cd) or np.isnan(mass):
        raise ValueError("Inputs cannot be NaN")
    if v0 == 0: return {"range": 0.0, "apex": 0.0}
    rho, A, g = 1.225, 0.01, 9.81
    def f(t, y):
        x, y_pos, vx, vy = y
        v_mag = np.sqrt(vx**2 + vy**2)
        ax = -0.5 * rho * cd * A * v_mag * vx / mass
        ay = -0.5 * rho * cd * A * v_mag * vy / mass - g
        return np.array([vx, vy, ax, ay])
    y0 = np.array([0.0, 0.0, v0 * np.cos(angle), v0 * np.sin(angle)])
    ts, ys = integrate(f, y0, 0.0, 100.0, rtol=1e-8, atol=1e-10)
    apex = np.max(ys[:, 1])
    for i in range(1, len(ys)):
        if ys[i, 1] <= 0:
            t1, t2 = ts[i-1], ts[i]
            y1, y2 = ys[i-1, 1], ys[i, 1]
            x1, x2 = ys[i-1, 0], ys[i, 0]
            exact_x = x2 if y1 == y2 else x1 + (y1 / (y1 - y2)) * (x2 - x1)
            return {"range": float(exact_x), "apex": float(apex)}
    return {"range": float(ys[-1, 0]), "apex": float(apex)}
