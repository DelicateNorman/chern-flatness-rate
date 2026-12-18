"""Independent monotone cells; no minimizer search, derivatives or reflection case split."""

from pathlib import Path
from flint import arb, ctx
import numpy as np

ctx.prec = 96
coeff = np.array(
    list(map(int, Path("weights.txt").read_text().strip().split(","))), dtype=np.int64
)
assert len(coeff) == 47 and np.all(coeff > 0) and sum(map(int, coeff)) < 10**7
q = 10000
s = 10**8
centers = [q + 400 * j for j in range(45)] + [30500]


def down(x):
    n = int(x.lower().floor().unique_fmpz())
    assert n <= x and 0 <= n < 10**10
    return n


def up(x):
    n = int(x.upper().ceil().unique_fmpz())
    assert n >= x and 0 <= n < 10**10
    return n


# L(r)=log coth(r/2); use its first positive grid argument, never zero.
def value(j):
    return -(arb(j) / (2 * q)).tanh().log() * s


table = np.array([-1] + [down(value(j)) for j in range(1, 80501)], dtype=np.int64)

scale = s * 10**6
upper = int(coeff[0]) * s + 2 * sum(
    int(w) * up(value(c)) for c, w in zip(centers, coeff[1:])
)
assert upper * 1000 < 1339 * scale
assert int(coeff[0]) * arb(5).cosh() > 5 * 10**6
j = np.arange(5 * q, dtype=np.int64)
low = coeff[0] * np.array(
    [down((arb(int(a)) / q).cosh() * s) for a in j], dtype=np.int64
)
for a, w in zip(centers, coeff[1:]):
    far = np.maximum(abs(a - j), abs(a - j - 1))
    assert np.min(far) > 0
    low += w * (table[far] + table[a + j + 1])
# Every admissible ordered pair of cells (j,l) has j+l+2 >= 2q.
suffix = np.minimum.accumulate(low[::-1])[::-1]
pairs = low + suffix[np.maximum(0, 2 * q - j - 2)]
minimum = int(np.min(pairs))
assert minimum * 100 > 493 * scale
print(
    "cells",
    len(low),
    "ordered cell pairs covered",
    int(sum(5 * q - np.maximum(0, 2 * q - j - 2))),
)
print("integer lower over", scale, ":", minimum)
print("center upper over", scale, ":", upper)
