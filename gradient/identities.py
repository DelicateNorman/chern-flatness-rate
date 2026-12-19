"""Symbolic checks on the top singular value, sharp local factor and global area."""

import sympy as q

s, t, x, y = q.symbols("s t x y", real=True)
a, b, c, d, p, r, h, k = q.symbols("a b c d p r h k", real=True)
z = x + q.I * y
M = q.diag(s, t) + z * q.Matrix(
    [[p + q.I * r, a + q.I * b], [c + q.I * d, h + q.I * k]]
)
# lambda^2 - U lambda + V=0 for the singular squares
U = q.expand(q.trace(M.H * M))
V = q.expand(M.det() * q.conjugate(M.det()))


def zero(w):
    return w.subs({x: 0, y: 0})


def term(u):
    g = s**2 - t**2
    p1 = zero(U.diff(u)) * s**2 - zero(V.diff(u))
    p2 = zero(U.diff(u, 2)) * s**2 - zero(V.diff(u, 2))
    L1 = p1 / g
    L2 = (p2 + 2 * zero(U.diff(u)) * L1 - 2 * L1**2) / g
    return L2 / s**2 - L1**2 / s**4


actual = q.cancel((term(x) + term(y)) / 4)
target = (a * a + b * b + c * c + d * d) / (s * s - t * t)
assert q.cancel(actual - target) == 0
assert q.cancel(actual - target / 2) != 0
gap = s * s - t * t
left = (s * (c + q.I * d) + t * (a - q.I * b)) / gap
right = (s * (a - q.I * b) + t * (c + q.I * d)) / gap
loss = (s - t) / (s + t) * (left * q.conjugate(left) + right * q.conjugate(right))
remainder = 2 * s * t * ((c - a) ** 2 + (d + b) ** 2) / (gap * (s + t) ** 2)
assert q.cancel(target - loss - remainder) == 0
print("two-by-two characteristic polynomial and gap identity verified")

# Integrate over the triangle 0<=x+y<=R in the first quadrant.
R = q.symbols("R", positive=True)
area = 4 * q.integrate(1 - q.exp(4 * q.pi * (x + y - R)), (x, 0, R - y), (y, 0, R))
expected = (R - 1 / (4 * q.pi)) ** 2 + (1 - 2 * q.exp(-4 * q.pi * R)) / (16 * q.pi**2)
assert q.simplify(area - 2 * expected) == 0
assert q.simplify(area - expected) != 0
print("diamond integral and missing-factor controls verified")
for value in [
    2 * q.sqrt(2) * q.pi,
    1 / (8 * q.sqrt(2) * q.pi),
    q.exp(-2 * q.sqrt(2) * q.pi - 17),
    440 * 4 * q.exp(-16),
]:
    print(value.evalf(20))
