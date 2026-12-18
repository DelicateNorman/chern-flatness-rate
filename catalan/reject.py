"""Check witnesses against three altered parameter lists and the intact certificate."""

from pathlib import Path
from flint import arb, ctx

ctx.prec = 128
v = list(map(int, Path("weights.txt").read_text().strip().split(",")))
a = [arb(1) + arb(j) / 25 for j in range(45)] + [arb(61) / 20]


def P(index, x):
    value = arb(v[0]) * x.cosh() if index != 0 else arb(0)
    for j, t in enumerate(a, 1):
        if j != index:
            value -= v[j] * abs(((x + t) / 2).tanh() * ((x - t) / 2).tanh()).log()
    return value / 10**6


for index, u in [(1, arb(509) / 500), (46, arb(31) / 10), (0, arb(11) / 2)]:
    b = arb(2) - u if u < 2 else arb(0)
    assert (u + b).contains(2) if u < 2 else u > 2
    assert P(index, arb(0)) < arb("1.339")
    score = P(index, u) + P(index, b)
    assert score < arb("4.93") < P(None, u) + P(None, b)
    print(f"removed r{index}, failed pair value {score.str(12)}")
