"""Independent numerical quadratures for the two strip arguments (not used as proof)."""

from mpmath import mp as M

M.dps = 50
pi = M.pi
G = M.catalan
a0 = M.asinh(1)
gamma = pi**3 / (16 * G)
moment = M.quad(lambda p: p / M.cosh(pi * p / 2), [0, 1, 5, 30, 100])
assert abs(moment * 8 * gamma - 4 * pi) < M.mpf("1e-37")
print(
    "strip moment, gamma, eight gamma:",
    *(M.nstr(x, 15) for x in (moment, gamma, 8 * gamma)),
)

for a in (pi / 7, pi / 4, pi / 3):

    def K(v):
        return M.sin(2 * a) / (pi * (M.cosh(2 * v) + M.cos(2 * a)))

    mass = 2 * M.quad(K, [0, 1, 10, 60])
    mean = (
        2
        * M.quad(lambda v: K(v) * M.acosh(M.cosh(v) / M.sin(a)), [0, 1, 10, 60])
        / mass
    )
    J = M.quad(lambda t: M.log(M.cot(t)), [0, a])
    assert abs(mass - 2 * a / pi) < M.mpf("1e-35")
    assert abs(mean - J / a) < M.mpf("1e-35")
print("slit masses and means agree at pi/7, pi/4 and pi/3")


def potential(u):
    def integrand(a):
        if a == u:
            return M.zero
        K = -M.log(M.tanh(abs(u - a) / 2) * M.tanh((u + a) / 2))
        return K * M.acosh(max(1, M.sinh(a)))

    edges = sorted({a0, max(a0, u), M.mpf(3), M.mpf(9), M.mpf(36), M.mpf(110)})
    return 2 * M.quad(integrand, edges) / pi**2


for u in [M.zero, a0 / 2, a0, M.mpf(1), M.mpf(2)]:
    val = potential(u)
    if u == 0:
        assert abs(val - 2 * G / pi) < M.mpf("1e-32")
    if u >= a0:
        assert abs(val - u) < M.mpf("1e-32")
    else:
        assert val > u
    print("argument and potential:", M.nstr(u, 14), M.nstr(val, 14))
