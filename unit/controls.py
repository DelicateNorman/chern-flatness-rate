"""Controls for both stages of the strict-improvement checker."""

from verify import verify, inspect, Failure
from copy import deepcopy
import json
from math import isqrt


def negative(data, word):
    try:
        verify(data)
    except Failure as exc:
        assert word in str(exc), exc
        print("rejected:", exc)
    else:
        raise AssertionError("accepted mutation")


d = json.load(open("boundary.json"))
negative(d, "unresolved")
leaves, c = inspect(d, 2399, 2501, 100)
assert c == 1
print("RELAXED diagnostic only:", leaves, "boxes, degree", c)
e = deepcopy(d)
e["coefficients"][0] = [-t for t in e["coefficients"][0]]
assert inspect(e, 2399, 2501, 100) == (leaves, -1)
print("RELAXED reflected diagnostic only: degree -1")
# All spectral inequalities can hold with trivial topology.
constant = dict(d, coefficients=[[99] + [0] * 8, [0] * 9, [0] * 9], denominator=20)
negative(constant, "Chern number: 0")
negative(dict(constant, ray=[1, 0, 0]), "ray parallel")
negative(dict(d, denominator=2), "spectral condition")
negative(dict(d, denominator=False), "denominator")
negative(dict(d, mesh=2), "mesh too coarse")
negative(dict(d, coefficients=[d["coefficients"][0]]), "coefficients")
negative(dict(d, depth=-1), "mesh or depth")
negative(dict(d, ray=[0, 0, 0]), "ray")
negative(dict(d, lo=0), "fields")
# Quarter-period grid trap: every contact-grid point has length in the shell,
# but the first component has a maximum above 5 at x=pi/4.
trap = dict(
    d,
    denominator=1000,
    coefficients=[[4950, 0, 0, 40, 0, 0, 40, 0, 0], [0] * 9, [0] * 9],
)
assert 4910 > isqrt(24 * 1000**2) and 4990 < 5000 and 2 * 40**2 > 50**2
negative(trap, "spectral condition")
