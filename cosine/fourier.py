"""Compare ball integration of the raw product with an independent sinc sum."""

from math import prod
from flint import ctx, arb, acb

ctx.prec = 184
one = arb(1)
half = one / 2
pi = arb.pi()
A = 8 * arb.const_catalan() / pi
assert A > arb("2.33248") and A < arb("2.33249")


def C(x):
    return (x / 2).cos_pi()


def integral(func, lo, hi):
    # All integrands are entire on each piece, including at the endpoints.
    return acb.integral(
        lambda z, analytic: func(z), lo, hi, rel_tol=1e-31, abs_tol=1e-34
    )


def same(x, y):
    assert acb(x).overlaps(acb(y)) and abs(x - y) < arb("1e-24"), (x, y)


def audit(n):
    h = half / n
    a = h / 2
    offsets = [(j + half) * h for j in range(-n, n)]
    norm = prod(C(t) for t in offsets)

    def P(z):
        return prod(C(z + t) for t in offsets) / norm

    b = P(one)
    # Convolve Laurent coefficients using cos(pi*x)+cos(pi*t), from paired factors.
    coeff = [one]
    for t in offsets[n:]:
        c = t.cos_pi()
        new = [arb(0) for _ in range(len(coeff) + 2)]
        for j, v in enumerate(coeff):
            for k, u in enumerate((half, c, half)):
                new[j + k] += v * u / (1 + c)
        coeff = new
    same(sum((-1) ** abs(j - n) * c for j, c in enumerate(coeff)), b)
    coeff[n] -= b

    def F(x):
        return 2 * sum(c * (j - n - 2 * n * x).sinc_pi() for j, c in enumerate(coeff))

    for x in (one / 7, half, half + h / 9, one - a, one, one + a, 2 + h / 3):
        direct = 2 * integral(lambda z: (P(z) - b) * (2 * n * x * z).cos_pi(), 0, 1)
        same(direct, F(x))
        z = acb(x, -one / 11)
        same(P(z) * P(1 - z), b * (2 * n * z).cos_pi())
        same(C(z - half) * P(z + a), C(z + half) * P(z - a))
    # Corner: integrate the two original factors, without the product identity.
    corner = integral(
        lambda z: (P(z) - b) * (P(1 - z) - b) * (acb(0, -2) * pi * n * z).exp(), 0, 1
    )
    same(corner, b / 2)
    assert abs(corner - b) > abs(b) / 3
    mass = 2 * sum(c * c for c in coeff)
    same(2 * integral(lambda z: (P(z) - b) ** 2, 0, 1), mass)
    # Integrate the actual residual (odd) using the positive half of its support.
    for u in (h / 3, half, one - h):

        def wave(z):
            return (2 * n * (u + a) * z).sin_pi()

        inside = integral(lambda z: b * (C(z + half) - C(z - half)) * wave(z), 0, 1 - a)
        edge = integral(lambda z: -C(z + half) * (P(z - a) - b) * wave(z), 1 - a, 1 + a)
        lhs = C(u + h - half) * F(u + h) - C(u + half) * F(u)
        same(lhs, -2 * (inside + edge))
        if u < half:
            wrong = C(u + h - half) * F(u + h) + C(u + half) * F(u)
            assert abs(wrong - lhs) > one / 100
    # Endpoint subtraction is needed: without it the zero extension has a jump.
    assert abs(b) > 0 and abs(P(one) - b) < arb("1e-40")
    print(
        f"N={n:2}: 7 Fourier values, 14 product tests, 3 residuals; "
        f"-log|b|/N={float(-abs(b).log() / n):.9f}, "
        f"corner/mass={float(abs(corner) / mass):.8g}"
    )


for n in (1, 2, 4, 9, 16):
    audit(n)
print("corner, norm, phase-sign and doubled-corner controls passed")
