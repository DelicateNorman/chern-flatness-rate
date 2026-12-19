# A finite certificate

Order the coefficients by component, then lexicographically in $(1,u,X)\otimes(1,v,Y)$, and flatten $(i,j)$ by $4i+j$. With zero-based indices the following array gives a positive left null vector of $L$:
$$
 W=\frac1{10}
 \begin{pmatrix}
 5&6&25&6\\ 6&10&30&10\\25&30&55&30\\6&10&30&10
 \end{pmatrix}.
$$
The first 15 rows on columns
$$
 0,1,2,6,7,8,9,11,12,14,17,18,19,21,22
$$
have determinant $187861869527040000$. Thus the kernel has dimension twelve. A basis starts with the five orbit directions
$$
 \partial_x d_0,\quad\partial_y d_0,\quad(-b,a,0),\quad
 (-6c,0,a),\quad(0,-6c,b),
$$
and ends with
$$
\begin{gathered}
 (u,0,0),\quad(uv,0,0),\quad(0,v,0),\quad(0,uv,0),\\
 (uY,0,0),\qquad(-Y,X,0),\qquad(-2Y,0,XY).
\end{gathered}
$$

### Reproducing the calculation

For the three-row evaluation matrix $A$ at a contact and coefficient column $d$ of $d_0$, the linear row is $2\eta d^TA^TGA$. For $B=\partial_x A$ the row for $F_x$ is $d^T(B^TGA+A^TGB)$, and similarly in $y$. All entries here are integers. These formulas give the displayed rank and basis by ordinary elimination; **contacts.py** checks the minor, null products and independence exactly.
