# 3. A relative singular gap

Use
$$
 R=\frac1{4\pi}\log\frac1{4\delta}>0,\qquad
 u=e^{4\pi(h(v)-R)},\qquad \beta=\frac{1-\sqrt{1-u}}2 .
$$
Inside $h(v)<R$, $4\|D\|\le u<1$. The binomial series
$$
 B=(I+4D)^{1/2}
$$
gives a holomorphic invertible matrix commuting with $T$. Taking absolute values of the nonconstant coefficients gives
$\|I-B\|\le1-\sqrt{1-u}=2\beta$.
Set
$$
           A=\tfrac12(I+(2T-I)B^{-1}).
$$
Then $A^2=A$ since $(2T-I)^2=B^2$. On the real slice $A=P$, so $\operatorname{rank} A=k$ throughout by continuity of its integer trace on this connected tube.

**No normality assumption.** From $T=BA+(I-B)/2$, we have
$$
 \|Tf\|\ge(1-\beta)\|f\| \quad(f\in\operatorname{ran} A),
 \qquad
 \|Tf\|\le\beta\|f\| \quad(f\in\ker A).
$$
These subspaces need not be orthogonal. Apply the two variational formulas for singular values separately. With singular values decreasing,
$$
             \sigma_k(T)\ge1-\beta,\qquad
             \sigma_{k+1}(T)\le\beta .
$$

Our polynomial matrix is $M=\bigwedge^k T$. Its top singular value $s$ is simple, the product of the largest $k$ singular values of $T$. For every other singular value $t$ of $M$,
$$
 s>2^{-k},\qquad
 \frac{t}{s}\le\frac{\beta}{1-\beta},\qquad
 \frac{s-t}{s+t}\ge\sqrt{1-u}.                              \tag{3}
$$
This follows by taking exterior powers of a singular value decomposition. Crossings within either cluster of $T$ do not affect simplicity of $s$.
