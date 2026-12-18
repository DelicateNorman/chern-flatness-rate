"""A finite strip certificate via supporting tangents on every zero-free interval."""

from flint import arb, ctx
from math import cosh, sinh
import numpy as np

ctx.prec = 160
pi = arb.pi()
T = 4 * arb.const_catalan() / pi
slope = pi**2 / (4 * T**2)
scale = 10000
rho = arb(3) / 500
step = arb(3) / 100
points = [arb(1).asinh() + (2 * j + 1) * step / 2 for j in range(271)]
powers = []
for a in points:
    z = scale * 2 * slope * step / pi**2 * a.sinh().acosh()
    power = int(z.ceil().unique_fmpz())
    assert power - 1 < z < power
    powers.append(power)

poles = [a.cosh() for a in points]
weights = [arb(p) / scale for p in powers]
B = rho + sum(w * ((t + 1) / (t - 1)).log() for t, w in zip(poles, weights))
assert B < arb("1.065")
assert 0 < points[0] and points[-1] < 10
assert rho * arb(10).cosh() - 10 * slope > 1 and rho * arb(10).sinh() > slope

# Floating point only chooses a proposed point of tangency.
ts = np.array(list(map(float, poles)))
ws = np.array(list(map(float, weights)))


def propose(lo, hi):
    a, b = float(lo), float(hi)
    for _ in range(42):
        mid = (a + b) / 2
        z = cosh(mid)
        g = sinh(mid) * (float(rho) + np.dot(ws, 2 * ts / (ts**2 - z * z))) - float(
            slope
        )
        if g > 0:
            b = mid
        else:
            a = mid
    return arb(mid)


ends = [arb(0), *points, arb(10)]
lowers = []
for lo, hi in zip(ends, ends[1:]):
    x = propose(lo, hi)
    assert lo < x < hi
    z = x.cosh()
    F = rho * z - x * slope
    grad = rho
    for t, w in zip(poles, weights):
        assert abs(t - z) > 0
        F += w * ((t + z) / abs(t - z)).log()
        grad += 2 * t * w / ((t - z) * (t + z))
    grad = grad * x.sinh() - slope
    lower = F - (hi - lo) * abs(grad)
    assert lower > arb(".005")
    lowers.append(lower)
A = slope * T - B + arb(".005")
assert 2 * A > arb("2.10")
assert pi**2 / (2 * T) - 2 * B > arb("2.10")
print("zeros on positive axis:", len(points), "intervals:", len(lowers))
print("center B:", B.str(16))
print("all tangent bounds > 0.005; real rate >=", (2 * A).str(15))
print("frequency rate:", (pi**2 / (2 * T) - 2 * B).str(15))
