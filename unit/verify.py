"""One-sided certificate checker for the two-orbital strict improvement problem."""

from math import comb
import json
import sys


class Failure(Exception):
    pass


def need(test, reason):
    if not test:
        raise Failure(reason)


# Polynomials in two variables, stored by monomial index.
def add(*terms):
    d = {}
    for a, p in terms:
        for key, c in p.items():
            d[key] = d.get(key, 0) + a * c
    return {k: v for k, v in d.items() if v}


def mul(f, g):
    d = {}
    for (i, j), a in f.items():
        for (k, l), b in g.items():
            key = i + k, j + l
            d[key] = d.get(key, 0) + a * b
    return {k: v for k, v in d.items() if v}


def axis(j, k):
    e = (1, 0) if j == 0 else (0, 1)
    o = (0, 0)
    h = tuple(2 * x for x in e)
    d = {o: 1, h: 1}
    a, b = {o: 1, h: -1}, {e: 2}
    for _ in range(k):
        a, b = add((-1, b)), a
    return d, a, b


def chart(i, j, C, D):
    basis = [mul(a, b) for a in axis(0, i) for b in axis(1, j)]
    vectors = [add(*zip(row, basis)) for row in C]
    R = add((D * D, mul(basis[0], basis[0])))
    M = add(*[(a, mul(v, v)) for a, v in zip([1, 1, 6], vectors)])
    return vectors, M, R


# Cumulative bounds at dyadic centers using the full translated polynomial.
def positive(f, depth):
    def visit(a, b, h, level):
        # Cell center (a/h,b/h); both half-widths 1/h.
        # Multiply f((a+X)/h,(b+Y)/h) by h^8.
        p = [[0] * 5 for _ in range(5)]
        for (i, j), v in f.items():
            w = v * h ** (8 - i - j)
            for r in range(i + 1):
                u = w * comb(i, r) * a ** (i - r)
                for s in range(j + 1):
                    p[r][s] += u * comb(j, s) * b ** (j - s)
        c = p[0][0]
        need(c > 0, "strict spectral condition fails at a center")
        if 2 * c > sum(abs(n) for row in p for n in row):
            return 1
        need(level < depth, "spectral boxes unresolved at this depth")
        return sum(
            visit(2 * a + i, 2 * b + j, 2 * h, level + 1)
            for i in (-1, 1)
            for j in (-1, 1)
        )

    return visit(1, 1, 2, 0)


def cross(a, b):
    return (
        a[1] * b[2] - a[2] * b[1],
        a[2] * b[0] - a[0] * b[2],
        a[0] * b[1] - a[1] * b[0],
    )


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def face(A, B, C, ray):
    values = []
    for x, y in [(B, C), (C, A), (A, B)]:
        n = cross(x, y)
        if not any(n):
            need(any(cross(ray, x)), "ray parallel to repeated direction")
        else:
            need(dot(n, ray) != 0, "ray in edge plane")
        values.append(dot(n, ray))
    det = dot(A, cross(B, C))
    if all(t * det > 0 for t in values):
        return 1 if det > 0 else -1
    return 0


def degree(vectors, m, ray):
    def evaluate(i, j):
        return tuple(
            sum(c * i**a * j**b * m ** (4 - a - b) for (a, b), c in p.items())
            for p in vectors
        )

    row = [evaluate(0, j) for j in range(m + 1)]
    count = 0
    for i in range(1, m + 1):
        new = [evaluate(i, j) for j in range(m + 1)]
        for j in range(m):
            count += face(row[j], new[j], new[j + 1], ray)
            count += face(row[j], new[j + 1], row[j + 1], ray)
        row = new
    return count


def validate(data):
    need(
        type(data) is dict
        and set(data) == {"denominator", "coefficients", "mesh", "depth", "ray"},
        "fields",
    )
    D, C, m, d, r = [
        data[key] for key in ("denominator", "coefficients", "mesh", "depth", "ray")
    ]

    def ints(v, n):
        return type(v) is list and len(v) == n and all(type(a) is int for a in v)

    need(type(D) is int and D > 0, "denominator")
    need(type(C) is list and len(C) == 3 and all(ints(v, 9) for v in C), "coefficients")
    need(type(m) is int and m >= 1 and type(d) is int and d >= 0, "mesh or depth")
    need(ints(r, 3) and any(r), "ray")
    return D, C, m, d, r


def inspect(data, lo, hi, den):
    D, C, m, d, r = validate(data)
    W = sum(
        w
        * sum(
            abs(c) * int(i // 3 != 0) + abs(c) * int(i % 3 != 0)
            for i, c in enumerate(row)
        )
        for w, row in zip((1, 1, 3), C)
    )
    need((2 * W) ** 2 * den < lo * (D * m) ** 2, "mesh too coarse for homotopy")
    count = 0
    total = 0
    for i in range(4):
        for j in range(4):
            V, M, R = chart(i, j, C, D)
            count += positive(add((den, M), (-lo, R)), d)
            count += positive(add((hi, R), (-den, M)), d)
            total += degree(V, m, r)
    return count, total


def verify(data):
    count, total = inspect(data, 24, 25, 1)
    need(total == 1, "wrong Chern number: " + str(total))
    return {"certified": True, "positive_boxes": count, "chern": total}


if __name__ == "__main__":
    try:
        with open(sys.argv[1]) as f:
            result = verify(json.load(f))
    except (Failure, OSError, ValueError, IndexError, RecursionError) as e:
        result = {"certified": False, "reason": str(e)}
    print(json.dumps(result))
    sys.exit(0 if result["certified"] else 1)
