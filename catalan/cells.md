# Independent check by monotone cells

**cells.py** uses the same rational parameters, but neither numerical minimizers nor convexity. Cover $[0,5]$ by 50,000 closed intervals of width $1/q$, $q=10000$. In cell $i$ replace $\cosh u$ by its value at $i/q$. For each pole replace both arguments of $J_0$ by their **largest** possible values in that cell. The pole indices $A=q a_j$ are integers. Thus the new arguments, in grid units, are
$$
            \max(|A-i|,|A-i-1|),\qquad A+i+1.
$$
Both are positive even for a cell touching a pole. Since $J_0$ is decreasing, this yields a lower bound on every term everywhere in the cell. Tabulate lower integer approximations at scale $10^8$ by ball arithmetic. After multiplying by the integer weights, the common scale is $10^{14}$.

If cells $i,j$ contain a feasible pair then $j\ge\max(0,2q-i-2)$. Thus a suffix minimum of the cell lower bounds suffices for an exhaustive lower bound over all such pairs, including equality at grid endpoints. The integer minimum returned, divided by the common scale, is
$$
                         4.93393676755803 .
$$
For $B$ the separate **upper** integer table gives $1.33820063619776$. These comparisons also give (16). The checked table entries are below $10^{10}$ and the integer weights sum to less than $10^7$. Even four times the product of these bounds fits in signed 64-bit integers. The comparison after rescaling uses arbitrary-precision integers. The region above five is excluded by the same elementary bound as before.

**Scope.** The two tests are finite certificates for (16); they do not certify the optimal value for the whole pair method. They give an explicit counterexample to treating the optimum of (8)–(9) as an upper bound on the band rate.
