# Pole obstruction for a positive ridge family

A rank-one meromorphic pole of the balanced matrix can force an incompatible pole order in the Chern anomaly equation. This excludes a class of Jacobi elliptic ridge profiles, even though their Fourier series are infinite and the finite-profile theorem does not apply. The argument concerns a specified ansatz and its complex continuation, not arbitrary smooth torus metrics. It awaits separate review.

## Local pole criterion

Consider a real-coordinate-dependent torus metric with balanced matrix \(H\), form matrix \(G=\operatorname{adj}H\), and physical tangent metric \(h=G^T\). Suppose its coefficients continue meromorphically in the complexified real coordinates \(x\). Near a smooth pole divisor, suppose

\[
H=q(t)vv^*+B(x),
\qquad t=k\cdot x-t_0,
\qquad k^Tv=0,
\]

where \(k\) is a nonzero real vector, \(v\) is a constant unit complex vector, \(B\) is regular, and \(q\) has a pole of positive integer order \(p\). The symbol \(v^*\) is a fixed conjugate transpose of the constant vector; it does not conjugate the complexified variables.

Assume at a point of the divisor that the restriction of \(B\) to \(v^\perp\) is invertible, and that \(k^TBk\ne0\). Then the anomaly equation with a flat gauge bundle cannot hold meromorphically near that point, for any fixed finite coupling.

### Connection singularity

Choose a constant unitary frame with \(v=e_1\), and write

\[
H=\begin{pmatrix}q+a&b\\c&D\end{pmatrix},
\qquad \det D\ne0.
\]

The regular blocks \(b,c\) are not conjugate to one another at complexified points; only their values on the real slice obey Hermitian symmetry. The block factorization is

\[
H=
\begin{pmatrix}1&bD^{-1}\\0&I\end{pmatrix}
\begin{pmatrix}\sigma&0\\0&D\end{pmatrix}
\begin{pmatrix}1&0\\D^{-1}c&I\end{pmatrix},
\qquad \sigma=q+a-bD^{-1}c.
\]

For \(A_H=H^{-1}\partial H\), the only singular term comes from \(\partial\log\sigma\). With \(\beta=\partial t\), it has the form

\[
A_H=-\frac p t\,\beta P+A_{\rm reg},
\qquad
P=\begin{pmatrix}1&0\\-D^{-1}c&0\end{pmatrix},
\]

where \(P\) and \(A_{\rm reg}\) are regular. Terms involving the upper triangular factor are multiplied by \(\sigma^{-1}=O(t^p)\), so no extra pole is hidden in this expression.

Consequently every singular term of \(R_H=\bar\partial A_H\) contains the same holomorphic one-form factor \(\beta\). Its pole order is at most two. The product of any two singular terms vanishes as a differential form because it repeats \(\beta\).

For \(h=(\det H)H^{-T}\), the physical tangent curvature satisfies

\[
R_h=\operatorname{Tr}(R_H)I-R_H^T.
\]

It has the same common factor in its singular terms. Therefore

\[
\operatorname{Tr}R_h^2=O(t^{-2}).
\tag{1}
\]

This is a coefficient pole-order statement, not a norm bound in a positive metric away from the real slice.

### Metric singularity

The adjugate is affine in the rank-one update:

\[
G=qC+G_{\rm reg},
\qquad
C=\begin{pmatrix}0&0\\0&\operatorname{adj}D\end{pmatrix}.
\]

Its leading anomaly term is proportional to

\[
t^{-p-2}\,i\beta\wedge\bar\partial t\wedge\omega_C,
\]

with a nonzero scalar coefficient from the second derivative of \(q\). Since \(k^Tv=0\), a further unitary choice puts \(k\) in the second coordinate direction. The displayed wedge is nonzero exactly when the complementary diagonal entry of \(C\), equivalently \(k^TBk\), is nonzero. Hence \(i\partial\bar\partial\omega\) has a pole of order \(p+2>2\), contradicting (1).

Rank two of \(C\) alone would not justify the last step: the continued matrix need not be positive. The explicit condition \(k^TBk\ne0\) is essential to this criterion.

## Jacobi ridge corollary

Choose a modulus \(0<\ell<1\), let \(K=K(\ell)\) and \(E=E(\ell)\), and define a mean-one positive real profile

\[
f(\theta)=\frac KE\operatorname{dn}^2\left(\frac K\pi\theta,\ell\right).
\]

It has real period \(2\pi\), double poles off the real axis, and zero residues at those poles. The period and pole properties are given in [DLMF 22.4](https://dlmf.nist.gov/22.4); the mean and zero-residue property also follow from the meromorphic Jacobi epsilon function, whose derivative is \(\operatorname{dn}^2\), in [DLMF 22.16.17 and 22.16.29–30](https://dlmf.nist.gov/22.16).

Let

\[
H=\delta I+\sum_{a=1}^N c_a f(k_a\cdot x+\phi_a)v_av_a^*,
\qquad \delta,c_a>0,
\qquad k_a^Tv_a=0,
\]

with unit \(v_a\) and primitive nonzero integer \(k_a\). Suppose the directions are pairwise nonparallel and there is an index \(a\) such that

\[
\det(k_a,k_b,k_c)\ne0
\quad\text{for all distinct }b,c\ne a.
\tag{2}
\]

For one or two profiles, the corresponding condition on pairs is empty. Under these assumptions, this family contains no anomaly solution.

### Nondegeneracy on a pole divisor

Choose one pole divisor of the \(a\)-th profile. On it, write

\[
B=\delta I+\sum_{b\ne a}c_b f(k_b\cdot x+\phi_b)v_bv_b^*.
\]

Select a complex translate of the real two-dimensional torus \(k_a\cdot x=\text{constant}\) inside that divisor, avoiding the pole heights of all other profiles. This is possible because their directions are not parallel to \(k_a\).

A real-period integral of \(f\) is unchanged by a generic imaginary translation. Moving its contour crosses only poles with zero residue. Its average therefore remains one. Each restricted direction \(k_b\) gives a nontrivial character of the two torus, and condition (2) makes any pair of these characters independent. Haar averaging then gives

\[
\langle f_b\rangle=1,
\qquad \langle f_bf_c\rangle=1
\quad(b\ne c,\ b,c\ne a).
\]

In particular,

\[
\left\langle k_a^TBk_a\right\rangle
=\delta|k_a|^2+\sum_{b\ne a}c_b|k_a^Tv_b|^2>0.
\tag{3}
\]

Let \(P\) be the fixed Hermitian projection onto \(v_a^\perp\), and put \(r_b=Pv_b\). Expanding the determinant of the regular two-dimensional compression gives

\[
\det D=\delta^2+
\delta\sum_{b\ne a}c_bf_b|r_b|^2
+\sum_{\substack{b<c\\b,c\ne a}}c_bc_cf_bf_c
|r_b\wedge r_c|^2.
\]

Its average is strictly positive by the preceding identities, at least \(\delta^2\). Thus neither \(\det D\) nor \(k_a^TBk_a\) vanishes identically on the pole divisor. Their zero sets are proper analytic subsets. A point avoiding both and the other pole divisors satisfies the local criterion, which gives the contradiction.

If an anomaly solution existed on the real torus, its meromorphic coefficients would obey the same identity after complex continuation. The pole contradiction therefore excludes an exact real solution; it is not an argument based on a sampled complex point.

## Scope

The direction condition in (2) is part of the corollary. Coplanar triples can make the restricted profile products correlated, and the positive averaging argument then does not automatically apply. The local pole criterion still applies whenever its two nondegeneracy conditions can be established by another argument.

No Jacobi-family optimization was performed. Rotating projectors, non-meromorphic profiles, and more general balanced matrices are not excluded by this result. The obstruction identifies a specific failed escape from the finite-profile theorem rather than proving general torus rigidity.
