"""Independent complex perturbations of the singular lines and the log norm."""

from mpmath import mp

mp.dps = 84


def check(n, tail, scale, trial):
    H = mp.diag([scale] + [scale * mp.mpf(t) for t in tail])

    def entry(i, j):
        return ((1 + 3 * i + 5 * j + trial) % 9 - 4) + mp.j * (
            (5 + 2 * i - j + trial) % 7 - 3
        )

    E = scale * mp.matrix([[entry(i, j) for j in range(n)] for i in range(n)])
    F = mp.j * E.H

    def sample(z):
        M = H + E * z + F * z * z
        B = M.H * M
        # Hermitian eigensolvers, separately for left and right lines.
        r, V = mp.eighe(B)
        _, U = mp.eighe(M * M.H)

        def proj(W):
            w = W[:, n - 1]
            return w * w.H

        return mp.log(r[n - 1]), proj(U), proj(V)

    h = mp.mpf("1e-19")
    f, L0, R0 = sample(0)
    fp, Lp, Rp = sample(h)
    fm, Lm, Rm = sample(-h)
    dd = (fp + fm + sample(h * mp.j)[0] + sample(-h * mp.j)[0] - 4 * f) / (4 * h * h)
    numL = (Lp - Lm)[:, 0] / (2 * h)
    numR = (Rp - Rm)[:, 0] / (2 * h)

    rhs = 0
    s = H[0, 0]
    L, R = mp.matrix(n, 1), mp.matrix(n, 1)
    for j in range(1, n):
        t = H[j, j]
        a, b = E[j, 0], E[0, j]
        g = s * s - t * t
        rhs += (abs(a) ** 2 + abs(b) ** 2) / g
        L[j] = (s * a + t * mp.conj(b)) / g
        R[j] = (t * a + s * mp.conj(b)) / g
    err = max(
        abs(rhs - dd) / (1 + abs(rhs)),
        mp.norm(L - numL) / (1 + mp.norm(L)),
        mp.norm(R - numR) / (1 + mp.norm(R)),
    )
    r = max(H[i, i] for i in range(1, n)) / s
    energy = mp.norm(numL) ** 2 + mp.norm(numR) ** 2
    assert err < mp.mpf("1e-23")
    assert dd + mp.mpf("1e-16") >= (1 - r) / (1 + r) * energy
    return err, dd < energy - mp.mpf("1e-10")


if __name__ == "__main__":
    for tail in [
        ["0"],
        [".7", ".7", "0"],
        [".99999", ".4", "0"],
        [".2", ".1", ".1", "0"],
    ]:
        rows = [
            check(len(tail) + 1, tail, mp.mpf(s), t)
            for s in ["1", "1e12"]
            for t in range(5)
        ]
        print(
            tail,
            len(rows),
            "max relative residual",
            mp.nstr(max(x for x, y in rows), 5),
            "failures without the gap factor",
            sum(int(y) for x, y in rows),
        )
