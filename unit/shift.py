"""Independent integer test: translated samples and polarization, no SymPy."""

from itertools import product, combinations_with_replacement


def d(i, j):
    q = (1, 0, -1, 0)
    u, v, X, Y = q[i % 4], q[j % 4], q[(i - 1) % 4], q[(j - 1) % 4]
    a, b, c = X * (3 + 2 * v), Y * (3 + 2 * u), 1 - u - v - u * v
    return [
        (a, b, c),
        (u * (3 + 2 * v), -2 * X * Y, X * (1 + v)),
        (-2 * X * Y, v * (3 + 2 * u), Y * (1 + u)),
        (-b, a, 0),
        (-6 * c, 0, a),
        (0, -6 * c, b),
        (u, 0, 0),
        (u * v, 0, 0),
        (0, v, 0),
        (0, u * v, 0),
        (u * Y, 0, 0),
        (-Y, X, 0),
        (-2 * Y, 0, X * Y),
    ]


def inner(A, B):
    return sum(a * b * w for a, b, w in zip(A, B, (1, 1, 6)))


def mix(*terms):
    return tuple(
        sum(w * z for (w, _), z in zip(terms, r)) for r in zip(*(v for _, v in terms))
    )


def test(i, j, k, l):
    def get(x, y):
        z = d(x, y)
        return z[0], mix((1, z[k]), (1, z[l]))

    a, p = get(i, j)
    s = (-1) ** (i + j)
    assert inner(a, p) == 0 and 2 * inner(a, a) == 49 - s

    def shift(x, y):
        b, r = get(i + x, j + y)
        c, t = get(i - x, j - y)
        w = inner(a, mix((1, r), (-1, t))) + inner(p, mix((1, b), (-1, c)))
        assert w % 2 == 0
        return -s * (w // 2)

    x, y = shift(1, 0), shift(0, 1)
    # Expand d(i + t*x, j + t*y) + t p there in angular units,
    # h and g are twice the first and second derivatives, respectively.
    h = mix((2, p))
    g = (0, 0, 0)
    for u, v, w in [(1, 0, x), (0, 1, y)]:
        b, r = get(i + u, j + v)
        c, t = get(i - u, j - v)
        h = mix((1, h), (w, b), (-w, c))
        g = mix(
            (1, g), (w * w, b), (w * w, c), (-2 * w * w, a), (2 * w, r), (-2 * w, t)
        )
    for u, v in product((-1, 1), repeat=2):
        g = mix((1, g), (x * y * u * v, get(i + u, j + v)[0]))
    return -s * (inner(h, h) + 2 * inner(a, g))


weights = (5, 6, 25, 6, 6, 10, 30, 10, 25, 30, 55, 30, 6, 10, 30, 10)
points = list(product(range(4), repeat=2))


def value(k, l):
    return sum(w * test(i, j, k, l) for w, (i, j) in zip(weights, points))


diag = [0] + [value(k, k) // 160 for k in range(1, 13)]
assert diag[1:] == [0] * 5 + [216, 108, 216, 108, 108, 96, 1512]
mixed = {(6, 7): 96, (8, 9): 96, (10, 11): 72, (10, 12): -192, (11, 12): 96}
for k, l in combinations_with_replacement(range(1, 13), 2):
    b = diag[k] if k == l else mixed.get((k, l), 0)
    assert value(k, l) == 40 * (diag[k] + diag[l] + 2 * b)
print("78 polarized pairs at 16 contacts: direct displaced second jets OK")
