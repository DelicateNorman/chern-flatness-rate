"""Adapted from ../spectrum.py: sample the Bloch vector, then truncate and fold."""

from itertools import product
import numpy as np

tau = 2 * np.pi


def sample(m, L, gauss=False):
    if gauss:
        nodes, weights = np.polynomial.legendre.leggauss(L)
        xx = ((np.arange(m)[:, None] + (1 + nodes) / 2) / m).ravel()
        weights = np.tile(weights / (2 * m), m)
    else:
        xx = np.arange(L) / L
    x = xx[:, None]
    y = np.arange(4 * m + 5)[None, :] / (4 * m + 5)
    n = m * m
    t = (np.arange(-n, n) + 0.5) / (2 * n)
    offsets = np.pi * t / 2
    scale = np.cos(offsets).prod()
    b = np.sin(offsets).prod() / scale

    def pulse(u):
        z = np.pi * u[..., None] / (2 * m)
        return np.where(
            np.abs(u) <= m, np.cos(z + offsets).prod(axis=-1) / scale - b, 0
        )

    # Exact periodic quadrature for the squared trigonometric polynomial in support.
    grid = np.arange(4 * n + 1) / (4 * n + 1) * 2 * m - m
    norm = np.sqrt(2 * m * np.mean(pulse(grid) ** 2))

    def component(j, ell):
        return sum(
            pulse(x - a - j / m) * np.exp(1j * tau * (a * (y - ell / m) + x * ell / m))
            for a in range(-m - 1, m + 2)
        ) / (norm * m)

    v = np.stack([component(j, ell) for j, ell in product(range(m), repeat=2)], axis=-1)
    h = v[..., :, None] * v[..., None, :].conj()
    if gauss:
        ycoef = np.fft.fft(h, axis=1) / y.size
        return {
            (p, q): np.einsum(
                "i,ijk->jk", weights * np.exp(-1j * tau * p * xx), ycoef[:, q]
            )
            for p, q in product(range(-m, m + 1), repeat=2)
        }, abs(b) * m / (2 * norm**2)
    c = np.fft.fft2(h, axes=(0, 1)) / (L * y.size)
    return {(p, q): c[p, q] for p, q in product(range(-m, m + 1), repeat=2)}


def fold(c, m):
    j = list(product(range(m), repeat=2))

    def find(a, b, p, q):
        key = (b[0] - a[0] + m * p, b[1] - a[1] + m * q)
        return c.get(key, np.zeros_like(c[0, 0]))

    return {
        (p, q): np.block([[find(a, b, p, q) for b in j] for a in j])
        for p, q in product(range(-1, 2), repeat=2)
    }


def at(c, x, y):
    return sum(B * np.exp(1j * tau * (p * x + q * y)) for (p, q), B in c.items())


def spectrum(c, k, L):
    grid = []
    error = 0
    for x in np.arange(L) / L:
        row = []
        for y in np.arange(L) / L:
            h = at(c, x, y)
            assert np.max(abs(h - h.conj().T)) < 1e-12
            v, F = np.linalg.eigh(h)
            error = max(error, np.max(abs(v[:-k])), np.max(abs(v[-k:] - 1)))
            row.append(F[:, -k:])
        grid.append(row)
    f = np.asarray(grid)

    def link(axis):
        z = np.linalg.det(f.conj().swapaxes(-1, -2) @ np.roll(f, -1, axis=axis))
        assert np.min(abs(z)) > 0.1
        return z / abs(z)

    a, b = link(0), link(1)
    phase = np.angle(a * np.roll(b, -1, axis=0) / (b * np.roll(a, -1, axis=1)))
    assert np.max(abs(phase)) < 1
    return error, phase.sum() / tau


for m in (2, 3):
    c, corner = sample(m, 24, gauss=True)
    d = sample(m, 401)
    diff = max(np.max(abs(c[p] - d[p])) for p in c)
    trace = abs(np.trace(c[m, m]))
    print(f"m={m} Gauss vs FFT {diff:.3g} corner {trace:.8g} expected {corner:.8g}")
    assert diff < 1e-9 and abs(trace - corner) < 1e-15
    B = fold(c, m)
    for X, Y in [(0, 0), (0.27, 0.59), (0.33, 0.41), (0.86, 0.12)]:
        direct = np.linalg.eigvalsh(at(B, X, Y))
        parts = np.concatenate(
            [
                np.linalg.eigvalsh(at(c, (X + a) / m, (Y + b) / m))
                for a, b in product(range(m), repeat=2)
            ]
        )
        assert np.max(abs(direct - np.sort(parts))) < 1e-12
    for L in (8, 13):
        e1, c1 = spectrum(c, 1, L)
        e2, c2 = spectrum(B, m * m, L)
        assert max(e1, e2) < 0.01 and max(abs(c1 - 1), abs(c2 - 1)) < 1e-10
        print(f"m={m} grid={L}: errors {e1:.5g} {e2:.5g}; indices {c1:.8f} {c2:.8f}")
    # Swapping axes retains the two clusters but reverses the orientation.
    bad = {(q, p): a for (p, q), a in B.items()}
    e3, c3 = spectrum(bad, m * m, 8)
    assert e3 < 0.01 and abs(c3 + 1) < 1e-10
    print("wrong orientation detected")
