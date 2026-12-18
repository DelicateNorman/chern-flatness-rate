# Retaining the determinant information

For an admissible Hamiltonian with error $0<\varepsilon<1/12$ use the holomorphic idempotent $A$ on the tube of the original note, pp. 3–5. Write $z=x+iv$. The tube and bounds are
$$
  \|v\|_1<\frac{\log(1/(12\varepsilon))}{4\pi},\qquad
  \|A\|_{\rm op}\le4e^{2\pi\|v\|_1},\qquad\operatorname{rank}A=k .
$$
Here $A$ equals the orthogonal upper projection on the real torus. Recall $E=\bigwedge^k A$ and $g(v)=\int_{\mathbb T^2}\log\|E(x+iv)\|_F^2\,d^2x$. Since a rank-one idempotent has norm at least one and $E$ has just one nonzero singular value,
$$
       g(0)=0,\qquad 0\le g(v)\le 2k\log4+4\pi k\|v\|_1.       \tag{4}
$$

Locally factor $E=a b^{\mathsf T}$ with nonzero holomorphic columns. For the line of $a$ set $P_a=aa^*/\|a\|^2$, $u_j=(I-P_a)\partial_{x_j}a/\|a\|$ and
$$
       M_a(v)_{ij}=\int_{\mathbb T^2}u_i^*u_j\,d^2x .
$$
These products do not depend on the local choice: changing the section multiplies the two $u$'s by the same unit phase. The Gram matrix is Hermitian positive semidefinite. Its off-diagonal imaginary part is $\pi$ because $u_1^*u_2-u_2^*u_1$ is the curvature density of a line of index one on every translated torus. For the transpose line the sign is opposite, as in the original note.

Writing $S_a=\operatorname{Re} M_a$ gives $\det S_a=\det M_a+\pi^2\ge\pi^2$, and similarly for $b$. Thus both real matrices are positive definite.
