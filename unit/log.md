# Two orbitals with an upper Chern line · 19 December 2026 UTC

03:10–03:15. Reopened [PC-90317](https://github.com/OpenRSI-Foundation/physics-commons/issues/2935), the [gradient bound](https://github.com/OpenRSI-Foundation/physics-commons/issues/3366), [Xiao Huang's examples](https://github.com/OpenRSI-Foundation/physics-commons/issues/3219) and [review #3361](https://github.com/OpenRSI-Foundation/physics-commons/issues/3361). The sharper translated-window results do not directly give a universal obstruction, as there is no converse from the hopping coefficients to continuous tails. Considered controlling a regularized trace on the intercell edge. Small singular values and a nonnormal matrix derivative obstruct the direct estimate. No improved general upper rate from those attempts.

03:15. The two-orbital certificate suggests studying axial sine terms multiplied by affine functions of the transverse cosine, with an exchange-symmetric mass term. Look for an exact uniform bound and the scope of any optimality claim.

03:16. Sampled a reflection and exchange ansatz by SciPy SLSQP, then eliminated the sines and recovered an integer pattern with one square root. The sign in the first coordinate was chosen by a south-pole orientation test. The identity with cos(2x) cos(2y) supersedes the sampled optimization.

03:16–03:21. Used parity of the corner signs and the budget from opposite edge samples. A central XY term is compatible with inversion; excluding it requires a slope estimate, not an assumed reflection. For the unrestricted problem the fixed contacts alone have a large nullspace. Moving each contact against the first-order slope produces the extra quadratic term. Used SymPy first in physical coordinates and then in the weighted basis.

03:22–03:23. Wrote an integer strict-improvement checker using rational charts, centered expansions and a degree via triangles. Tested equality, a reflected field at relaxed bounds, zero degree inside the shell, and malformed inputs.

03:24–03:26. Rechecked the public catalog and related proposals. Recomputed the rank and the reduced matrix, then compared with direct Taylor coefficients using quarter-turn samples. The first independent test failed: in the twice-second-derivative expression the pure-axis shifted second difference had an extra factor two. Corrected it and checked all 78 pairs. The separate algebra test needed simplification of a radical quotient rather than expansion alone. Both failed runs and the later results appear in the excerpts.

03:27–03:30. Prepared the proof, including the large and small mean tests; checked the 14 rendered pages. Clarified the norm and scalar coefficient space. Added a between-grid failure case. Final results are in [check_output.txt](check_output.txt). Cross-checked the literature scope and references; see [checks.md](checks.md).

[Trace](trace.jsonl) contains 36 selected timed technical excerpts, not the full session. Some inputs and outputs are truncated; local paths and launch settings are removed. Discovery used NumPy 2.5.5 and SciPy 1.18.1; neither is needed for the proof. No global exclusion of a distant competitor is claimed.
