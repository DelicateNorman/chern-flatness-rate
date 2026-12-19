# 6. Variation of the leading singular value

Work at one point of the tube and one real direction $e$. On the line $z+\zeta e$, use fixed unitary bases making $M(0)$ diagonal with singular values $s,t_2,\ldots$. Put $D_1=M'(0)$ in those bases. For $j>1$ abbreviate
$$
        t=t_j,\quad a_j=(D_1)_{j1},\quad b_j=(D_1)_{1j}.
$$
Then at that point
$$
 \tfrac14(\partial_{x,e}^2+\partial_{v,e}^2)L
          =\sum_{j>1}\frac{|a_j|^2+|b_j|^2}{s^2-t_j^2}.        \tag{6}
$$

**Derivation.** Write $C=M^*M$ and $\lambda$ for its simple top eigenvalue. Use $\partial=\partial_\zeta$, $\bar\partial=\partial_{\bar\zeta}$, so $4\bar\partial\partial$ is the real Laplacian. In the fixed bases,
$$
 \partial C=M^*D_1,\quad\bar\partial C=D_1^* M,\quad
 \bar\partial\partial C=D_1^*D_1 .
$$
The eigenvector equation with first entry normalized to one gives $\partial\lambda=(\partial C)_{11}=s(D_1)_{11}$. Each transverse derivative of the eigenvector is the corresponding entry of column one of $\partial C$ divided by $s^2-t_j^2$, and likewise with $\bar\partial$. Differentiating the first row again gives
$$
 \bar\partial\partial\lambda=
    \|D_1 e_1\|^2+
       \sum_{j>1}\frac{s^2 |b_j|^2+t_j^2 |a_j|^2}{s^2-t_j^2}.
$$
Here $e_1$ denotes the first basis vector. In $\bar\partial\partial\log\lambda$ the diagonal term cancels and one obtains (6). This uses smooth local eigenvectors; they are not assumed holomorphic. Repeated or zero subordinate values cause no difficulty.
