"""Certify both pair minima by interval tangents; floats propose test points only."""

from pathlib import Path
from math import cosh, sinh
from flint import ctx, arb

ctx.prec = 160
data = list(map(int, Path("weights.txt").read_text().strip().split(",")))
assert len(data) == 47 and min(data) > 0
values = [arb(z) / 10**6 for z in data]
rho = values[0]
weights = values[1:]
centers = [arb(1) + arb(j) / 25 for j in range(45)] + [arb(61) / 20]
poles = [a.cosh() for a in centers]
floatdata = [(float(t), float(w)) for t, w in zip(poles, weights)]


def derivative(u):
    c = cosh(u)
    return sinh(u) * (
        float(rho) + sum(2 * t * w / ((t - c) * (t + c)) for t, w in floatdata)
    )


def proposal(left, r, reflect):
    a, b = float(left), float(r)
    for _ in range(38):
        u = (a + b) / 2
        g = derivative(u) - derivative(max(0, 2 - u)) if reflect else 2 * derivative(u)
        if g > 0:
            b = u
        else:
            a = u
    return arb(u)


def fg(u):
    z = u.cosh()
    f, g = rho * z, rho
    for t, w in zip(poles, weights):
        assert abs(t - z) > 0
        f += w * ((t + z) / abs(t - z)).log()
        g += 2 * t * w / ((t - z) * (t + z))
    return f, g * u.sinh()


B = fg(arb(0))[0]
assert B < arb("1.339")
assert rho * arb(5).cosh() > 5
assert centers[0] == 1 and centers[25] == 2
for reflect in (False, True):
    bounds = []
    for left, r in zip(centers, centers[1:] + [arb(5)]):
        assert left < r
        x = proposal(left, r, reflect)
        assert left < x < r
        f, g = fg(x)
        if reflect:
            y = 2 - x if r <= 2 else arb(0)
            assert 0 <= y < 1
            v, w = fg(y)
            lower = f + v - (r - left) * abs(g - w)
        else:
            lower = 2 * (f - (r - left) * abs(g))
        assert lower > arb("4.93")
        bounds.append(lower)
    print(
        "reflection",
        reflect,
        "tangents",
        len(bounds),
        "minimum",
        min(bounds, key=float).str(13),
    )

h = arb(157) / 200
assert h < arb.pi() / 4
assert 2 * arb.pi() * h - 2 * arb("1.339") - 2 * h * h / 1000 > arb(9) / 4
assert arb("4.93") - 2 * arb("1.339") > arb(9) / 4
print("center", B.str(15), "both rates > 9/4")
