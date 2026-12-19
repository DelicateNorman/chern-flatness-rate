"""Global orientation, singular-gap and Hessian diagnostics."""

import numpy as np

pi = np.pi


def data(n, mass, degree, offset):
    X, Y = np.meshgrid(np.arange(n) / n, np.arange(n) / n, indexing="ij")
    X = 2 * pi * (X + 1j * offset[0]) * degree
    Y = 2 * pi * (Y + 1j * offset[1])
    x = -np.sin(X)
    y = np.sin(Y)
    z = mass - np.cos(X) - np.cos(Y)
    a = np.stack([z, x - 1j * y, x + 1j * y, -z], axis=-1).reshape(n, n, 2, 2)
    return (np.eye(2) + a / np.sqrt(5 if mass == 1 else 13)) / 2


def value(n, mass, degree, v):
    a = data(n, mass, degree, v)
    # Evaluate the larger squared singular value from the quadratic, no SVD.
    tr = np.sum(abs(a) ** 2, axis=(2, 3))
    d = a[:, :, 0, 0] * a[:, :, 1, 1] - a[:, :, 0, 1] * a[:, :, 1, 0]
    return np.mean(np.log((tr + np.sqrt(tr * tr - 4 * abs(d) ** 2)) / 2))


def degree_of(line):
    def link(i):
        p = np.sum(line.conj() * np.roll(line, -1, axis=i), axis=-1)
        assert np.min(abs(p)) > 0.8
        return p / abs(p)

    h, k = link(0), link(1)
    loop = h * np.roll(k, -1, axis=0) / np.roll(h, -1, axis=1) / k
    assert np.max(abs(np.angle(loop))) < 1
    return np.sum(np.angle(loop)) / (2 * pi)


def check(n, mass, d, v, c):
    R = np.log(5 / 4 if mass == 1 else 13 / 12) / (4 * pi)

    def norm(h):
        return abs(d * h[0]) + abs(h[1])

    assert norm(v) < R
    U, S, Vh = np.linalg.svd(data(n, mass, d, v))
    gap = np.min((S[:, :, 0] - S[:, :, 1]) / (S[:, :, 0] + S[:, :, 1]))
    floor = np.sqrt(1 - np.exp(4 * pi * (norm(v) - R)))
    assert gap > floor - 1.0e-12
    left = degree_of(U[:, :, :, 0])
    right = degree_of(Vh[:, :, 0, :].conj())
    assert max(abs(left - c), abs(right - c)) < 1.0e-10

    def differences(h):
        def f(i, j):
            return value(n, mass, d, v + h * np.array([i, j]))

        a = f(0, 0)
        b = f(1, 0)
        g = f(-1, 0)
        u = f(0, 1)
        w = f(0, -1)
        j = (f(1, 1) - f(1, -1) - f(-1, 1) + f(-1, -1)) / 4
        return (
            np.array([[b + g - 2 * a, j], [j, u + w - 2 * a]]) / h**2,
            np.array([b - g, u - w]) / (2 * h),
        )

    a, b = differences(0.0001)
    h, t = differences(0.00005)
    assert np.max(abs(h - a)) < 0.01
    H = (4 * h - a) / 3
    grad = (4 * t - b) / 3
    assert np.max(np.abs(grad) / [abs(d), 1]) < 4 * pi
    assert np.linalg.det(H) >= 64 * pi * pi * c * c * floor**2 - 1.0e-4
    print(
        n,
        mass,
        d,
        "Chern",
        round(left),
        round(right),
        "gap, bound",
        round(gap, 6),
        round(floor, 6),
        "sqrt det, lower",
        round(np.sqrt(np.linalg.det(H)), 5),
        round(8 * pi * abs(c) * floor, 5),
    )


if __name__ == "__main__":
    for n in [48, 80]:
        for mass, d, c in [(1, 1, 1), (1, -1, -1), (1, 2, 2), (3, 1, 0)]:
            for v in [[0.0, 0.0], [0.004, -0.006]]:
                check(n, mass, d, np.array(v) / (1 if mass == 1 else 2), c)
