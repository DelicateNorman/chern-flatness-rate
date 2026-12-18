# The reflected formula

Let $D$ have angular Fourier multiplier $|\xi|\coth(\pi|\xi|/2)$, with value $2/\pi$ at zero. Write $I=(-T,T)$. For $0<e<T/2$ take any smooth, nonnegative, even $g$ of integral one supported on $[-e,e]$. Use the solution $W\in H^{1/2}(\mathbb R)$, vanishing off $I$, of
$$
         DW(x)-DW(2T\operatorname{sgn}x-x)=g(x),\quad x\in I . \tag{3}
$$
Values at isolated points are immaterial. The exterior value in (3) is an ordinary integral. The solution is even, nonnegative and nonzero. Set
$$
 M=\int W,\quad h(y)=-DW(y)\ (y>T),\quad H_j=\int_{jT}^{\infty}h
 \quad(j=1,2),\qquad
 b=\frac{2H_1}{1+2H_2}.
$$
These quantities depend on the chosen source. Our formula is
$$
  \mathcal R(T)=\lim_{e\downarrow0}\frac{\pi M}{T(1+2H_2)}
           =\frac{\pi^2}{2T}\lim_{e\downarrow0}(1-2b).        \tag{4}
$$
In particular we do not insert a point mass into an energy space that does not admit it. We prove (4) by inequalities with errors tending to zero; the argument implies existence and independence of these scalar limits.

First we justify the strip kernels and (3). Next we prove upper and lower comparisons for (2). Finally we derive certified bounds on (4) without having to solve a singular integral equation numerically.
