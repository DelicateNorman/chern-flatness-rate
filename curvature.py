"""Numerical sign and factor controls in a two-band model at complex momentum."""

import numpy as np

tau = 2 * np.pi
n = 96
x, y = np.meshgrid(np.arange(n) / n, np.arange(n) / n, indexing="ij")


def sample(mass, u, v):
    a, b = tau * (x + 1j * u), tau * (y + 1j * v)
    s, t = np.sin(a), np.sin(b)
    c, d = np.cos(a), np.cos(b)
    z = mass + c + d
    w = s * s + t * t + z * z
    assert np.min(w.real) > 0.8
    root = np.sqrt(w)
    # Complex Pauli projector. Only the real slice is Hermitian.
    return (
        np.array(
            [[1 + z / root, (s - 1j * t) / root], [(s + 1j * t) / root, 1 - z / root]]
        )
        / 2
    )


def g(m, u, v):
    P = sample(m, u, v)
    return np.mean(np.log(np.sum(abs(P) ** 2, axis=(0, 1))))


def lap(m, u, v, h):
    return (
        g(m, u + h, v)
        + g(m, u - h, v)
        + g(m, u, v + h)
        + g(m, u, v - h)
        - 4 * g(m, u, v)
    ) / h**2


for m in (-1, -3):
    s, t = np.sin(tau * x), np.sin(tau * y)
    c, d = np.cos(tau * x), np.cos(tau * y)
    z = m + c + d
    w = s * s + t * t + z * z
    degree = np.pi * np.mean((s * s * d + t * t * c + z * c * d) / w**1.5)
    target = int(m == -1)
    assert abs(degree - target) < 1e-10
    energy = (
        tau**2 / 2 * np.mean(2 / w - ((s * (c - z)) ** 2 + (t * (d - z)) ** 2) / w**2)
    )
    h = 1e-4
    A = lap(m, 0, 0, h)
    B = lap(m, 0, 0, h / 2)
    C = lap(m, 0.01, -0.007, h / 2)
    assert abs((4 * B - A) / 3 - 4 * energy) < 1e-5
    assert (C > 16 * np.pi) == bool(target)
    print(
        f"mass {m}: degree={degree:.7f}, 4E={4 * energy:.6f}, Laplacian={B:.6f}, shifted={C:.6f}"
    )
