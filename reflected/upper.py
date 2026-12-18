"""Ball proof for the weighted half-Laplacian comparison."""

from flint import ctx, arb

ctx.prec = 144
pi = arb.pi()
q = 16
target = 10 * pi / 23
assert 43 * 23 > 100 * pi * pi


def P(x):
    y = x * x
    return (
        ((-arb(99) / 50 * y + arb(1239) / 1000) * y - arb(63) / 100) * y
        - arb(2511) / 8000
    ) * y + arb(35341) / 32000


def moments(x):
    s = (1 - x * x).sqrt()
    a = [(x * s + x.asin()) / 2, -(s**3) / 3]
    for j in range(2, 10):
        a.append(((j - 1) * a[-2] - x ** (j - 1) * s**3) / (j + 2))
    return [
        (1000 * a[j] - 170 * a[j + 2] - 120 * a[j + 4] + 67 * a[j + 6] - 220 * a[j + 8])
        / 1000
        for j in (0, 1)
    ]


nodes = []
for i in range(q):
    lo, r = arb(i) / q, arb(i + 1) / q
    a, b = moments(lo)
    c, d = moments(r)
    w, y = (c - a) / pi, (d - b) / (c - a)
    assert w > 0 and lo < y < r
    nodes.append((w, y))
assert sum(w for w, y in nodes) < arb(1) / 4


def kernel(t, z):
    assert abs(z) > 0
    if t == 0:
        return 1 / z**2, -2 / z**3, 1 / z
    w = t * z
    b = t / w.tanh()
    k = (t / w.sinh()) ** 2
    return k, -2 * k * b, b - t


def lower(t, x):
    val = der = arb(0)
    for h in (-1, 1):
        k, _, J = kernel(t, 2 + h * x)
        val += J / pi
        der -= h * k / pi
        for weight, y in nodes:
            d = x + h * y
            a, b, _ = kernel(t, d)
            e, f, _ = kernel(t, 2 - y + h * x)
            val += weight * (1 / d**2 - a + e)
            der += weight * (-2 / d**3 - b + h * f)
    return val, der


def count(t, a, b, level):
    assert level <= 14
    x = (a + b) / 2
    z, d = lower(t, x)
    tests = [P(y) + z + d * (y - x) - arb(3) / 4 * (y - x) ** 2 for y in (a, b)]
    # Conservative constants: T interpolation costs at most 2/3200.
    # Jensen fallback for the smooth kernel: 3/(16 q^2).
    if all(test > target + arb(2) / 3200 + arb(3) / (16 * q * q) for test in tests):
        return 1, level
    A, B = count(t, a, x, level + 1)
    C, D = count(t, x, b, level + 1)
    return A + C, max(B, D)


assert 2 * (43 / arb(20)) ** 4 / 15 < 3
assert (2 * pi + 8) / (3 * pi) < 2
results = [count(arb(j) / 20, arb(0), arb(1), 0) for j in range(44)]
print(
    "slices",
    len(results),
    "leaves",
    sum(n for n, d in results),
    "max depth",
    max(d for n, d in results),
)
print("all lower bounds exceed 10 pi/23 after charging both errors")
