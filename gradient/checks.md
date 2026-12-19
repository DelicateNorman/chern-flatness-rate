# 11. Independent checks

**Local coefficient.** One can compute (6) on each pair from the quadratic for the singular squares. For $M(\zeta)=\operatorname{diag}(s,t)+\zeta E$, the equation is
$$
        \lambda^2-\operatorname{tr}(M^*M)\lambda
                          +|\det M|^2=0.
$$
Differentiate implicitly at $\lambda=s^2$, first and twice in each real coordinate of $\zeta$. This gives exactly the summand of (6). In fact the difference between that summand and the sum of squared line derivatives weighted by $(s-t)/(s+t)$ is
$$
             \frac{2st\,|a-\bar b|^2}{(s^2-t^2)(s+t)^2}.
$$
Thus dropping the weight can fail even in this local calculation: take $0<t<s$ and $a=\bar b\ne0$. This does not prove sharpness for the integrated problem.

**A second check on (8).** Take any two real directions forming an oriented basis of determinant one. In that basis the imaginary Gram entry stays $\pi c$. Hence the sum of the two squared derivative norms integrated over the torus is at least $2\pi |c|$ per line by Cauchy–Schwarz. With (7), the Hessian trace in this basis is at least $16\pi|c|\sqrt{1-u}$. Minimize over the bases by balancing the eigenvalues to recover (8).

**Smaller support of minors.** In (5) we may replace $k S$ by the convex hull $V$ of zero and the actual frequencies of all entries of $M$. Indeed $V$ is centrally symmetric by real-slice Hermiticity. Only the growth estimate changes. Equations (8)–(9) then give
$$
                   4\pi R\le 1+
                   \frac{2\pi}{|c|}\sqrt{\frac{|V|}{|S^\circ|}}.
$$
If $V$ has area zero, (9) with that replacement rules out positive $R$ altogether. Use the normalized matrix after any exchange of clusters. No assumption on the number of independent minors is needed.
