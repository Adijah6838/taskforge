# Task: Adaptive ODE Integrator with Drag

Implement an adaptive ODE integrator using the Dormand-Prince 5(4) method.

## Requirements:
1. Implement `integrate(f, y0, t0, t1, rtol, atol)` in `integrator.py`.
2. Implement `simulate_projectile(v0, angle, cd, mass)` using the integrator.
   - Returns a dictionary with `range` and `apex`.
   - `angle` is in radians.
   - Drag force is quadratic: `F_drag = -0.5 * rho * cd * A * |v| * v`.
   - Assume `rho = 1.225`, `A = 0.01`, `g = 9.81`.

## Constraints:
- Do not use `scipy.integrate`. Implement the method from scratch.
- Must handle edge cases (zero velocity, NaN inputs, `t1 < t0`).
- Ensure numerical stability and accuracy.
