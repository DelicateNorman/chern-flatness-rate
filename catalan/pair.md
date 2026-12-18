# Beating the linear certificate

In bounding the ambiguity integral at large shifts we only need a lower bound for a **sum** of two real costs. No common supporting line is required. We exploit this to prove the left side of (1):
$$
          \liminf_k\frac{\log(1/\varepsilon_k)}k\ge\frac94
                         >\gamma .                             \tag{15}
$$
This step uses a finite interval certificate given below.

Take $L=10^6$, $T=1$. Let $r_0,r_1,\dots,r_{46}$ be the positive integers in **weights.txt** in that order, $\rho=r_0/L$, $w_j=r_j/L$. Put
$$
 \begin{aligned}
 a_j&=1+(j-1)/25\quad(1\le j\le45),\qquad a_{46}=61/20,\\
 t_j&=\cosh a_j,\qquad
 P(u)=\rho\cosh u+\sum_{j=1}^{46}w_j K(\cosh u,t_j),\\
 B&=P(0),\qquad
 f(z)=e^{L(B-\rho\cosh z)}
    \prod_{j=1}^{46}\left(\frac{t_j-\cosh z}{t_j+\cosh z}\right)^{r_j}.
 \end{aligned}
$$
This real, even window satisfies $f(0)=1$ and $|f(z)|\le e^{LB}$ on the same strip. For real $u$, $L^{-1}\log |f(u)|=B-P(u)$. The two bounds we certify are
$$
 B<1.339,\qquad
 P(u)+P(v)\ge4.93\quad(u,v\ge0,\ u+v\ge2).                    \tag{16}
$$
Infinity at a zero of $f$ is allowed. The two real arguments in (10) at $|q|\ge m$ have absolute values summing to at least two, so (16) suffices even when their individual costs would not fit a linear bound at the desired rate.
