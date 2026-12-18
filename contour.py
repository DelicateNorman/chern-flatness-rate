"""Exact identities, coefficient enclosures and two-contour integration."""

from flint import acb, arb, ctx
import sympy as sp

ctx.prec = 176
pi = arb.pi()
i = acb(0, 1)
u, m = sp.symbols("u m", real=True, nonzero=True)
w = u - sp.I * m / 2
assert (
    sp.expand(
        sp.re(-(w**2) - 2 * w**4 / (3 * m**2)) - 5 * m**2 / 24 + 2 * u**4 / (3 * m**2)
    )
    == 0
)
assert 4 ** (pi / arb(2).sqrt()) * 12 < 512
assert arb(14).exp() > 440 * 512
assert (16 * arb(2).sqrt() + 14).exp() > 10**10
assert 576 * pi < 43**2 and 43 < 16 * pi
assert 6 * (12 * pi + 4 * pi) * 44 + 43 < 14000
assert 12 * pi + 6 * (12 * pi + 4 * pi) * 220 * arb("1e-10") < 40
assert 2 * pi + 14000 * arb("1e-10") < 7
assert (92 * 2 * 40 * 7 + 2 * 2 * 14000 * 7) < 10**10
print("quartic identity and photon constants: passed")


def integral(m, p, q, shift):
    h = -i * m / 2 if shift else acb(0)

    def f(x, analytic):
        z = x + h
        a, b = z - q / 2, z + q / 2
        return (
            -pi * (a * a + b * b + 2 * (a**4 + b**4) / (3 * m * m) + 2 * i * p * z)
        ).exp()

    # For m<=4 and shifted p>=m the tail is bounded by exp(-pi*x^4/12).
    # At |x|>=6 both real and shifted contours have both tails below 1e-90.
    y = acb.integral(f, -6, 6)
    return y + acb(arb(0, "1e-90"), arb(0, "1e-90"))


assert 2 * (-pi * 6**4 / 12).exp() < arb("1e-90")
for m in (2, 3, 4):
    Z = integral(m, arb(0), arb(0), False).real
    assert arb(".4") < Z < 1
    samples = []
    for p, q in [
        (arb(m), arb(0)),
        (m + arb(1) / m, arb(1) / m),
        (m + arb(1) / 3, arb(m)),
    ]:
        real = integral(m, p, q, False) / Z
        moved = integral(m, p, q, True) / Z
        assert real.overlaps(moved) and real.imag.contains(0)
        assert abs(real - moved) < arb("1e-34")
        bound = (
            -7 * pi * m * m / 12 - pi * m * (p - m) - pi * q**4 / (12 * m * m)
        ).exp()
        assert abs(moved) < 10 * arb(m).sqrt() * bound
        samples.append(abs(moved).str(10))
    print(f"m={m}, two contours agree:", *samples)
