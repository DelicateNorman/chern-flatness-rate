"""Prove an upper residual for one T by Chebyshev weights and Bernstein subdivision."""

from flint import arb, ctx
from fractions import Fraction as F
from math import comb

ctx.prec = 240
pi = arb.pi()
T = arb(7) / 8
target = pi * 25 / 57
q = 16

# Rounded trial, with two coefficients fixed exactly by p(0)=1 and p(1)=0.
cs = [F(0), F(0)] + [
    F(j, 10**9)
    for j in (
        -36516190,
        -19049354,
        -11586794,
        -7330691,
        -4513783,
        -2571870,
        -1274825,
        -494571,
        -111179,
    )
]
cs[1] = -(1 + sum((2 * j + 1 - (-1) ** j) * c for j, c in enumerate(cs))) / 4
cs[0] = 1 - sum((-1) ** j * cs[j] for j in range(1, len(cs)))
assert all(c < 0 for c in cs[1:])
n = 2 * (len(cs) - 1)


def poly(weight):
    out = [F(0)] * (n + 1)
    for j, c in enumerate(cs):
        for h in range(j + 1):
            out[2 * j - 2 * h] += (
                c * weight(j) * (-1) ** h * comb(2 * j - h, h) * 2 ** (2 * j - 2 * h)
            )
    return out


def ball(f):
    return arb(f.numerator) / f.denominator


p = poly(lambda j: 1)
P = poly(lambda j: 2 * j + 1)
assert p[0] == 1 and sum(p) == 0
p = list(map(ball, p))


def moments(x):
    s = (1 - x * x).sqrt()
    a = [(x * s + x.asin()) / 2, -(s**3) / 3]
    for j in range(2, n + 2):
        a.append(((j - 1) * a[-2] - x ** (j - 1) * s**3) / (j + 2))
    return a


def evalpoly(A, x):
    f = arb(0)
    for a in reversed(A):
        f = f * x + a
    return f


def derivative(A, x):
    return evalpoly([j * A[j] for j in range(1, len(A))], x)


left = moments(arb(0))
nodes = []
for i in range(q):
    right = moments(arb(i + 1) / q)
    a, b = [
        sum(p[j] * (right[j + h] - left[j + h]) for j in range(n + 1)) for h in (0, 1)
    ]
    assert a > 0 and arb(i) / q < b / a < arb(i + 1) / q
    nodes.append((a / pi, b / a))
    left = right
assert sum(w for w, y in nodes) < arb(1) / 4
mu = [v - u for v, u in zip(moments(arb(1)), moments(arb(0)))]
sub = [sum(p[j] * mu[j - 1 - i] for j in range(i + 1, n + 1)) for i in range(n)]


def pole(z):
    if z == 1:
        prod = derivative(p, z) * (1 + pi / 2)
    else:
        assert z > 1
        s = (z * z - 1).sqrt()
        h = pi / 2 + (1 / z).asin()
        R = 1 + pi * z / 2 - s * h
        Rprime = pi / 2 - z * h / s + 1 / z
        prod = derivative(p, z) * R + evalpoly(p, z) * Rprime
    return (derivative(sub, z) - prod) / pi


def smooth(x):
    assert abs(x) > 0
    return 1 / x**2 - (T / (T * x).sinh()) ** 2


def upper(x):
    v = arb(0)
    for h in [-1, 1]:
        d = 2 + h * x
        v += pole(d) + T * (1 / (T * d).tanh() - 1) / pi
        for w, y in nodes:
            v += w * (smooth(x + h * y) - smooth(d - y))
    return v + T**4 / (60 * q * q)


def visit(a, b, A, B, co, level):
    assert level <= 18
    err = T**4 * (b - a) ** 2 / 120
    if all(c + ((n - i) * A + i * B) / n + err < target for i, c in enumerate(co)):
        return 1, level
    m = (a + b) / 2
    M = upper(m)
    left, right = [co[0]], [co[-1]]
    for j in range(n):
        co = [(u + v) / 2 for u, v in zip(co, co[1:])]
        left.append(co[0])
        right.append(co[-1])
    lsize, ld = visit(a, m, A, M, left, level + 1)
    rsize, rd = visit(m, b, M, B, right[::-1], level + 1)
    return lsize + rsize, max(ld, rd)


bern = [
    ball(sum(P[j] * F(comb(i, j), comb(n, j)) for j in range(i + 1)))
    for i in range(n + 1)
]
print(
    "leaves and deepest subdivision",
    visit(arb(0), arb(1), upper(arb(0)), upper(arb(1)), bern, 0),
)
print("upper residual below 25 pi/57 throughout [0,1]")
