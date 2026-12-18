"""Optional finite-grid proposal search. The continuum certificates read weights.txt."""

from pathlib import Path
import warnings
from scipy.optimize import OptimizeWarning

import numpy as np
from scipy.optimize import linprog
from scipy.sparse import csr_matrix, hstack, vstack, eye, diags


def optimize(T, d=60, N=600, poles=None):
    a = np.linspace(0.48 * T, 1.88 * T, d) if poles is None else np.array(poles)
    u = np.linspace(0, 4 * T, 2 * N + 1)

    def K(z):
        return -np.log(np.maximum(1e-15, np.tanh(abs(z) * 0.5)))

    f = np.column_stack(
        (np.cosh(u), K(a[None, :] - u[:, None]) + K(a[None, :] + u[:, None]))
    )
    r = len(a) + 1
    n = 2 * N + 1
    # weights >=0, min tail variables y and S
    f0 = f[0]
    F = csr_matrix(f / f0)
    B = vstack(
        [
            hstack([-F, eye(n), csr_matrix((n, 1))]),
            hstack(
                [
                    csr_matrix((n - 1, r)),
                    diags([1, -1], [0, 1], shape=(n - 1, n), dtype=float),
                    csr_matrix((n - 1, 1)),
                ]
            ),
            hstack(
                [
                    -F,
                    -eye(n, format="csr")[np.maximum(N - np.arange(n), 0)],
                    np.ones((n, 1)),
                ]
            ),
        ]
    )
    sol = linprog(
        np.r_[np.zeros(r + n), -1.0],
        A_ub=B,
        b_ub=np.zeros(B.shape[0]),
        A_eq=np.r_[np.ones(r), np.zeros(n + 1)][None, :],
        b_eq=[1.0],
        method="highs",
        options={"threads": 1},
    )
    assert sol.success
    w = sol.x[:r] / f0
    S = -sol.fun
    rate = np.pi**2 / (2 * T) * (1 - 2 / S)
    return rate, S, w, a


# The HiGHS-specific threads parameter is forwarded through SciPy.
with warnings.catch_warnings():
    warnings.filterwarnings(
        "ignore", category=OptimizeWarning, message="Unrecognized options.*threads.*"
    )
    rate, minimum, w, _ = optimize(
        1.0, N=451, poles=np.r_[np.arange(1.0, 2.8, 0.04), 3.05]
    )
proposal = np.rint(w * 1338200).astype(int)
saved = np.loadtxt(Path("weights.txt"), delimiter=",", dtype=int)
print(f"discrete objective {minimum:.9f}, heuristic rate {rate:.9f}")
print("integer weights match:", np.array_equal(proposal, saved))
if not np.array_equal(proposal, saved):
    print("LP solutions can vary; verify the archived certificate independently.")
