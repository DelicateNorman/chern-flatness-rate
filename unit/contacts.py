"""Exact finite matrices for the moving-contact argument. Run with assertions."""

import sympy as S
from itertools import product

G = S.diag(1, 1, 6)
W = S.Matrix([[5, 6, 25, 6], [6, 10, 30, 10], [25, 30, 55, 30], [6, 10, 30, 10]]) / 10
assert min(W) > 0


def vals(i):
    u, x = [(1, 0), (0, 1), (-1, 0), (0, -1)][i]
    return (1, u, x), (0, -x, u)


def basis(u, v):
    return S.diag(*([S.Matrix([[a * b for a in u for b in v]])] * 3))


I = S.eye(9)
one, v, Y, u, uv, uY, X, Xv, XY = [I.col(i) for i in range(9)]
zero = S.zeros(9, 1)
pack = S.Matrix.vstack
a, b, c = 3 * X + 2 * Xv, 3 * Y + 2 * uY, one - u - v - uv
d = pack(a, b, c)
T = S.Matrix.hstack(
    pack(3 * u + 2 * uv, -2 * XY, X + Xv),
    pack(-2 * XY, 3 * v + 2 * uv, Y + uY),
    pack(-b, a, zero),
    pack(-6 * c, zero, a),
    pack(zero, -6 * c, b),
)
E = S.Matrix.hstack(
    pack(u, zero, zero),
    pack(uv, zero, zero),
    pack(zero, v, zero),
    pack(zero, uv, zero),
    pack(uY, zero, zero),
    pack(-Y, X, zero),
    pack(-2 * Y, zero, XY),
)
K = T.row_join(E)
Q = S.zeros(27)
rows = []
for i, j in product(range(4), repeat=2):
    U, DU = vals(i)
    V, DV = vals(j)
    A = basis(U, V)
    M = A.T * G * A
    s = (-1) ** (i + j)
    rows.append(2 * s * d.T * M)
    q = -s * M
    for B in (basis(DU, V), basis(U, DV)):
        F = d.T * (A.T * G * B + B.T * G * A)
        q += F.T * F
    Q += W[i, j] * q

L = pack(*rows)
assert W.reshape(1, 16) * L == S.zeros(1, 27)
minor = L[:15, [0, 1, 2, 6, 7, 8, 9, 11, 12, 14, 17, 18, 19, 21, 22]].det()
print("L minor, ranks L and K:", minor, L.rank(), K.rank())
assert minor == 187861869527040000
assert K.rank() == 12 and L * K == S.zeros(16, 12)
A = S.Matrix([[216, 96], [96, 108]])
B = S.Matrix([[108, 72, -192], [72, 96, 96], [-192, 96, 1512]])
assert K.T * Q * K == S.diag(S.zeros(5), A, A, B)
for H in (A, B):
    deltas = [H[:i, :i].det() for i in range(1, H.rows + 1)]
    print(H, deltas)
    assert min(deltas) > 0
assert W.reshape(1, 16) * L.applyfunc(abs) != S.zeros(1, 27)
assert L * pack(one, zero, zero) != S.zeros(16, 1)
print("All mixed entries with generators vanish; kernels and controls OK.")
