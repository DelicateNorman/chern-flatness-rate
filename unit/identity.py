"""Algebra, sign and scaling checks, separate from the matrix proof."""

import sympy as S

u, v, X, Y = S.symbols("u v X Y", real=True)
s = S.sqrt(24)
a, b, e, r, t = S.symbols("a b e r t", real=True)
A, B = S.symbols("A B", real=True)


def eq(p, q):
    assert S.simplify(p - q) == 0


D = S.Matrix((-(3 + 2 * v) * X, (3 + 2 * u) * Y, S.sqrt(6) * (1 - u - v - u * v)))
square = S.expand(D.dot(D)).subs({X**2: 1 - u**2, Y**2: 1 - v**2})
eq(square, (49 - (2 * u**2 - 1) * (2 * v**2 - 1)) / 2)
eq(
    9 - ((A + B) / 2) ** 2,
    3 * (1 - A**2) / S.Integer(2)
    + 3 * (25 - B**2) / S.Integer(10)
    + 9 * (A - (A + B) / 6) ** 2 / 5,
)
eq(((a + b) / 2) ** 2 - 24, s * (a + b - 2 * s) + (a + b - 2 * s) ** 2 / 4)
eq((5 - s) / (2 * (5 + s)) * (5 + s), (49 - 20 * S.sqrt(6)) / 2 * (5 + s))
eps = (5 - s) / (2 * (5 + s))
assert S.simplify((5 + s) * (S.Rational(1, 2) - eps) - s) == 0
assert S.simplify((5 + s) * (S.Rational(1, 2) + eps) - 5) == 0
assert S.Rational(15, 2) + S.Rational(1, 36) < 9 and s - 1 > 3 and 6 < 2 * s
print("square:", square.expand(), "error:", S.N(eps, 30))
# Test the derivative at the saturated edge using generic coefficients.
x = S.symbols("x", real=True)
g = 0
for i in (1, 2):
    A, B, C = S.symbols("a%d b%d c%d" % (i, i, i), real=True)
    g += (A * S.sin(x) + B + C * S.cos(x)) ** 2
g += (r + t * S.cos(x) + e * S.sin(x)) ** 2
eq(
    g.diff(x).subs(x, S.pi),
    -2
    * (
        sum(
            S.Symbol("a%d" % i, real=True)
            * (S.Symbol("b%d" % i, real=True) - S.Symbol("c%d" % i, real=True))
            for i in (1, 2)
        )
        + e * (r - t)
    ),
)
print("endpoint identity, contact derivative, scale and strict constants OK")
