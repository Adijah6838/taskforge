import random

def metamorphic_cases(seed=7):
    rng = random.Random(seed)
    for _ in range(25):
        v0, ang = rng.uniform(5, 80), rng.uniform(10, 80)
        yield dict(v0=v0, angle=ang, cd=0.0)

def check_projectile(simulate):
    """Properties that must hold for ANY correct solution (so lookup tables fail)."""
    import math
    for c in metamorphic_cases():
        r1 = simulate(**c)["range"]
        r2 = simulate(**{**c, "v0": c["v0"] * 2})["range"]
        assert abs(r2 / r1 - 4.0) < 1e-3, "Range must scale with v0^2 when cd=0"
        assert abs(simulate(**{**c, "angle": 90 - c["angle"]})["range"] - r1) < 1e-3 * r1
