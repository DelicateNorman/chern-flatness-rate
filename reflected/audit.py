"""Cross-check both continuum certificates by convolving the reflected profile."""

from flint import arb, arb_series, ctx
from math import comb
import sympy as s

ctx.prec = 240
ctx.cap = 4
pi = arb.pi()
X = s.symbols("X")


def trials(deg):
    if deg == 8:
        p = 1 + (-170 * X**2 - 120 * X**4 + 67 * X**6 - 220 * X**8) / 1000
    else:
        a, b = s.symbols("a b")
        tail = [
            -36516190,
            -19049354,
            -11586794,
            -7330691,
            -4513783,
            -2571870,
            -1274825,
            -494571,
            -111179,
        ]
        p = (
            a
            + b * s.chebyshevu(2, X)
            + sum(
                s.Rational(c, 10**9) * s.chebyshevu(4 + 2 * j, X)
                for j, c in enumerate(tail)
            )
        )
        p = p.subs(s.solve([p.subs(X, 0) - 1, p.subs(X, 1)], [a, b]))
    p = p.expand()
    assert p.subs(X, 0) == 1
    if deg == 20:
        assert p.subs(X, 1) == 0
    # Real part of the polynomial contribution of the semicircle Cauchy transform.
    # Full transform: (z-sqrt(z^2-1))p(z) minus its nonnegative powers at infinity.
    m = [s.catalan(j // 2) / 2 ** (j + 1) if j % 2 == 0 else 0 for j in range(deg + 1)]
    S = X * p - sum(
        p.coeff(X, j) * sum(m[i] * X ** (j - 1 - i) for i in range(j))
        for j in range(1, deg + 1)
    )
    P = s.diff(S, X).expand()

    def ball(r):
        return arb(int(s.numer(r))) / int(s.denom(r))

    return [ball(p.coeff(X, j)) for j in range(deg + 1)], [
        ball(P.coeff(X, j)) for j in range(deg + 1)
    ]


def primitive(u, n):
    r = (1 - u * u).sqrt()
    a = [(u * r + u.asin()) / 2, -(r**3) / 3]
    for k in range(2, n + 4):
        a.append(((k - 1) * a[-2] - u ** (k - 1) * r**3) / (k + 2))
    return a


def quadrature(p):
    # Moments of 1+S(z) on 16 cells in [-2,2] centered at i/8.
    n = len(p) - 1
    out = {}
    pieces = [primitive(arb(k) / 4, n) for k in range(5)]
    for j in range(4):
        left, right = pieces[j : j + 2]
        w = [
            sum(c * (right[idx + k] - left[idx + k]) for idx, c in enumerate(p))
            for k in range(4)
        ]
        center = 2 * j + 1
        for h in range(4):
            a = sum(
                w[k] * comb(h, k) * (-arb(center) / 8) ** (h - k) for k in range(h + 1)
            )
            mass = 2 * arb(1) / 8 ** (h + 1) / (h + 1) if h % 2 == 0 else arb(0)
            for i in (-1, 1):
                out[i * center, h] = (mass + i**h * a) / pi
                out[i * (16 - center), h] = (mass - (-i) ** h * a) / pi
    assert abs(sum(out[i, 0] for i in range(-15, 16, 2)) - 4 / pi) < arb("1e-40")
    return out


def poles(p, x, mu, sign):
    # Integral and half of minus its derivative on the positive half interval.
    z = 2 + x * sign
    R0 = 1 + z * pi / 2
    if z == 1:
        # Here p(1)=0 exactly. Divide p by 1-y and integrate the result/(1-y).
        v = arb(0)
        for j in range(len(p) - 1):
            v += sum(p[: j + 1]) * R0
            R0 -= mu[j]
        return v, arb(0)
    S = (z * z - 1).sqrt()
    h = pi / 2 + (1 / z).asin()
    A = R0 - S * h
    B = z * h / S - 1 / z - pi / 2
    C = (h / S**3 + 1 / (z * S) ** 2) / 2
    v = w = arb(0)
    for j, c in enumerate(p):
        v += c * B
        w += c * C
        A, B, C = z * A - mu[j], z * B - A, z * C - B
    return v, w


def bern(P, a, h):
    N = len(P) - 1
    q = [
        sum(P[j] * comb(j, idx) * a ** (j - idx) for j in range(idx, N + 1)) * h**idx
        for idx in range(N + 1)
    ]
    return [
        sum(q[j] * comb(i, j) / comb(N, j) for j in range(i + 1)) for i in range(N + 1)
    ]


def curve(t, s):
    if t == 0:
        return [arb(0)] * 4
    if s == 0:
        return [t * t / 3, arb(0), -(t**4) / 15, arb(0)]
    z = arb_series([s, arb(-1)])
    a = t * z
    j = 1 / (z * z) - (2 * t / (a.exp() - (-a).exp())) ** 2
    return [j[idx] for idx in range(4)]


def test(deg):
    p, P = trials(deg)
    nodes = quadrature(p)
    mu = [u - v for u, v in zip(primitive(arb(1), deg), primitive(arb(0), deg))]
    assert mu[0].contains(pi / 4) or abs(mu[0] - pi / 4) < arb("1e-40")
    assert sum(a * b for a, b in zip(mu, p)) < pi / 4
    # Use a fixed width 1/128 for both trials. The cusp at one uses the exact limit.
    n = 128
    cuts = list(range(n + 1))

    def base(x):
        v = d = arb(0)
        for sign in (-1, 1):
            z = 2 + sign * x
            b, c = poles(p, x, mu, sign)
            v += (b + 1 / z) / pi
            d -= sign * (2 * c + 1 / z**2) / pi
        return v, d

    data = []
    for i in cuts[:-1]:
        a = arb(i) / n
        b = arb(i + 1) / n
        m = (a + b) / 2
        if deg == 8:
            u, d = base(m)
            v, w = u + d * (a - m), u + d * (b - m)
        else:
            v, w = base(a)[0], base(b)[0]
        data.append(
            [z + v + (w - v) * k / deg for k, z in enumerate(bern(P, a, b - a))]
        )

    for t in [arb(j) / 25 for j in range(55)] if deg == 8 else [arb(7) / 8]:
        table = {}

        def value(j):
            if j not in table:
                table[j] = curve(t, arb(j) / n)
            return table[j]

        g = [
            -2 * t / pi
            + sum(
                sum(value(j - i * (n // 8))[idx] * nodes[i, idx] for idx in range(4))
                for i in range(-15, 16, 2)
            )
            for j in cuts
        ]
        weight = (4 + pi) / pi
        err = weight * (16 * t**6 / 63 / 24 / 8**4 + 2 * t**4 / 15 / (8 * n * n))
        if deg == 8:
            err += arb(2) / (8 * 25**2)
        for i, v in enumerate(data):
            for j, z in enumerate(v):
                result = z + g[i] + (g[i + 1] - g[i]) * j / deg
                if deg == 8:
                    assert result - err > 10 * pi / 23, (deg, t, i, j, result, err)
                else:
                    assert result + err < 25 * pi / 57, (deg, t, i, j, result, err)
    print("independent degree", deg, "check passed on", len(data), "x intervals")


test(8)
test(20)


# Counterexamples to dropping the shape correction or changing the trial scale.
def at_zero(p, P, t):
    n = len(p) - 1
    mu = [u - v for u, v in zip(primitive(arb(1), n), primitive(arb(0), n))]
    nodes = quadrature(p)
    tx = 2 * (poles(p, arb(0), mu, 1)[0] + arb(1) / 2) / pi
    shift = -2 * t / pi
    for j in range(-15, 16, 2):
        values = curve(t, -arb(j) / 8)
        shift += sum(values[i] * nodes[j, i] for i in range(4))
    err = (4 + pi) / pi * 16 * t**6 / 63 / 24 / 8**4
    return P[0] + tx + shift, err


a, b = at_zero([arb(1)], [arb(1)], arb(7) / 8)
assert a + b < 10 * pi / 23
c, d = at_zero(*trials(20), arb(1) / 4)
assert c - d > 25 * pi / 57
print("unshaped test and incorrect scale rejected at x=0")
