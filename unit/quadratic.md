# The second variation

Weight the losses at the displaced contacts by $W$:
$$
 Q(p)=\sum_t W_t\big(|\nabla F(t)|^2-\eta_t |p(t)|_G^2\big).
$$
In the preceding kernel basis its Gram matrix is
$$
 0_{5\times5}\oplus R\oplus R\oplus S,\qquad
 R=\begin{pmatrix}216&96\\96&108\end{pmatrix},
$$
$$
 S=\begin{pmatrix}
    108&72&-192\\72&96&96\\-192&96&1512
   \end{pmatrix}.
$$
This includes zero mixed entries between orbit and remaining directions. The leading principal minors are $216,14112$ and $108,5184,649728$. Thus the restriction is positive except on the orbit tangent space.

### Independent computation

One can recover every entry using only a quarter-period shift table of vector values. For any of the nine modes and either variable, the first derivative is half the difference at shifts $\pm\pi/2$. The second derivative is the average there minus the initial value. Use both first derivative rules for the mixed derivative.

For a sum $p$ of two basis vectors, take $\xi=-\eta\nabla F(t)$ and expand $(d_0+\tau p)(t+\tau\xi)$ to second order in $\tau$. Squaring in metric $G$ before reading off the coefficient tests the displaced formula independently. **shift.py** compares all 78 unordered pairs including repetitions against the stated Gram matrix after summation. It uses only integer arithmetic. In particular the positivity here concerns the kernel, not a claim that $Q$ is positive on all 27 dimensions.
