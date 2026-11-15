# Square-root anisotropy gap

Date: 2026-11-15. Retaining the positive torsion term in the flat-reference Bochner identity improves the curvature criterion from a full anisotropy factor to its square root. The improvement applies to arbitrary matrix metrics and flat unitary tangent holonomy. A local example shows that this square-root loss cannot be removed from the same pointwise transgression estimate. Neither statement settles unrestricted uniqueness. This exploration derivation awaits separate review.

## Statement

The subsequent [positive-potential gap](positive-potential.md) gives a different full-torus criterion with logarithmic global flag oscillation. Neither criterion is asserted to dominate the other for every spatially varying metric scale.

Use the datum and notation of [flat reference gap](global-compactness.md). In particular, \(\omega_0\) is flat and

\[
\mathfrak k_\omega
=\frac{\lambda_{\max}(\omega_0^{-1}\omega)}
       {\lambda_{\min}(\omega_0^{-1}\omega)}.
\]

Every smooth normalized solution satisfying

\[
\boxed{\quad
6\sqrt3\,\alpha'\sup_X
\left(\sqrt{\mathfrak k_\omega}\,|R_\omega|_\omega\right)<1
\quad}
\tag{1}
\]

equals \((\omega_0,h_0)\). The numerical constant is sufficient and nonsharp. As in the earlier result, no derivative bound, closeness, or separate overall scale bound is imposed.

The improvement does not remove curvature or anisotropy from the hypothesis. It implies that any additional branch with flat reference must satisfy

\[
\alpha'\sup_X
\left(\sqrt{\mathfrak k_\omega}\,|R_\omega|_\omega\right)
\geq\frac1{6\sqrt3}.
\]

The separate [diagonal intrinsic gap](intrinsic-gap.md) is stronger on its diagonal subclass because it has no anisotropy factor.

## Positive Bochner energy

The bundle-elimination and Bochner arguments in [flat reference gap](global-compactness.md) apply unchanged. Put

\[
f=\|\Omega\|_\omega,\qquad \eta=\omega_0,\qquad
u=\Lambda_\omega\eta,\qquad
\Phi=f(u\omega-\eta),\qquad
A=\nabla_\omega^{1,0}-\nabla_0^{1,0}.
\]

At a chosen point use a constant change of the local parallel holomorphic frame so that \(\omega\) is unitary and \(\eta\) is diagonal with positive entries \(\mu_1,\mu_2,\mu_3\). Write

\[
A_i{}^k{}_j,\qquad
T^k{}_{ij}=A_i{}^k{}_j-A_j{}^k{}_i,
\qquad u=\mu_1+\mu_2+\mu_3.
\]

The pointwise positive energy retained here is

\[
\begin{aligned}
\mathcal E&=\sum_{i,j,k}\mu_k|A_i{}^k{}_j|^2,\\
\mathcal Q&=\sum_{i,j,k}\mu_j|T^k{}_{ij}|^2
 =\sum_{i<j,k}(\mu_i+\mu_j)|T^k{}_{ij}|^2,\\
\mathcal S&=\mathcal E+\mathcal Q.
\end{aligned}
\tag{2}
\]

Here \(\mathcal Q=\langle\mathcal T,\eta\rangle_\omega\) is exactly the torsion-square term in the earlier Bochner formula. Both energies are invariantly defined despite the diagonal notation. The equations give

\[
\int_X f\mathcal S\,dV_\omega
=\alpha'\int_X\operatorname{Tr}(A\wedge R_\omega)
                  \wedge\bar\partial\Phi.
\tag{3}
\]

The earlier proof discarded \(\mathcal Q\) before estimating the right side. Keeping it controls the derivative-index weights that are absent from \(\mathcal E\) alone.

## Weighted derivative estimate

Let

\[
t_i=\operatorname{Tr}A_i,\qquad
h_i=\operatorname{Tr}(\eta A_i)
    =\sum_k\mu_k A_i{}^k{}_k.
\]

Conformal balance gives

\[
\sum_k A_k{}^k{}_i=\tfrac12t_i,\qquad
\sum_k T^k{}_{ik}=\tfrac12t_i.
\tag{4}
\]

Also \(\partial_i\log f=-t_i/2\), \(\partial_i u=-h_i\), and \(\partial\eta=0\). Write

\[
\partial\Phi
=if\sum_{i<j,k}C_{ij\bar k}\,
dz_i\wedge dz_j\wedge d\bar z_k.
\]

Direct differentiation gives

\[
C_{ij\bar k}
=uT^k{}_{ij}
-\delta_{jk}\left(h_i+\tfrac12(u-\mu_j)t_i\right)
+\delta_{ik}\left(h_j+\tfrac12(u-\mu_i)t_j\right).
\tag{5}
\]

When \(i,j,k\) are distinct, (5) is just \(uT^k{}_{ij}\). Since

\[
\mu_k|T^k{}_{ij}|^2
\leq2\mu_k\left(|A_i{}^k{}_j|^2+|A_j{}^k{}_i|^2\right),
\]

equation (2) yields

\[
|C_{ij\bar k}|^2\leq 2u\mathcal S.
\tag{6}
\]

For \(k=j\), let \(\ell\) be the remaining index. Use
\(t_i/2=T^j{}_{ij}+T^\ell{}_{i\ell}\) in (5). The potentially expensive terms cancel, leaving

\[
C_{ij\bar j}
=-\mu_j A_j{}^j{}_i
-\mu_i A_i{}^i{}_i
-\mu_\ell A_i{}^\ell{}_\ell
-(\mu_i+\mu_\ell)T^\ell{}_{i\ell}.
\tag{7}
\]

Weighted Cauchy–Schwarz, with the sum of these four weights at most \(2u\), gives

\[
\begin{aligned}
|C_{ij\bar j}|^2
\leq2u\bigl(&
\mu_j|A_j{}^j{}_i|^2+
\mu_i|A_i{}^i{}_i|^2+
\mu_\ell|A_i{}^\ell{}_\ell|^2\\
&+(\mu_i+\mu_\ell)|T^\ell{}_{i\ell}|^2
\bigr)
\leq2u\mathcal S.
\end{aligned}
\tag{8}
\]

The \(k=i\) case is the same with \(i,j\) exchanged. There are nine complex exterior coefficients in total. Therefore

\[
\boxed{\quad
|\bar\partial\Phi|_\omega
=|\partial\Phi|_\omega
\leq\sqrt{18}\,f\,\sqrt u\,\sqrt{\mathcal S}.
\quad}
\tag{9}
\]

This estimate uses the conformal-balance trace constraint and both positive energies. Replacing all weights by their extremes before using (4) loses this cancellation.

## Absorption

For the complex exterior norm used in [intrinsic gap](intrinsic-gap.md),

\[
|\operatorname{Tr}(A\wedge R_\omega)|
\leq\sqrt2\,|A|_\omega|R_\omega|_\omega,
\qquad
|A|_\omega^2\leq\frac{\mathcal E}{\mu_{\min}}.
\]

Combine these bounds with (9), \(u\leq3\mu_{\max}\), and
\(\sqrt{\mathcal E\mathcal S}\leq\mathcal S\). The absolute integrand in (3) is at most

\[
6\sqrt3\,f\,
\sqrt{\frac{\mu_{\max}}{\mu_{\min}}}\,
|R_\omega|_\omega\,\mathcal S\,dV_\omega.
\tag{10}
\]

The ratio \(\mu_{\max}/\mu_{\min}\) equals \(\mathfrak k_\omega\). Equations (3) and (10) prove (1) by absorption. Then \(\mathcal E=0\), so \(A=0\); the fixed harmonic normalization selects \(\omega_0\), and bundle normalization selects \(h_0\).

All steps are local tensor estimates integrated against the already global Bochner identity. Constant unitary transition functions therefore allow the same argument on a flat quotient.

## Pointwise lower obstruction

The square-root dependence is unavoidable for a bound of this specific pointwise form, even after retaining \(\mathcal Q\). This is not an obstruction to every global method.

At a point let \(\omega=I\), \(f=1\), \(\eta=\operatorname{diag}(M,1,1)\), \(M>1\), and choose real \(a,b\) with connection matrices

\[
A_1=\operatorname{diag}(a,-a,0),\qquad
A_2=-aE_{21},\qquad A_3=bE_{23}.
\tag{11}
\]

Here \(E_{ij}\) denotes a matrix unit, not a differential form. These coefficients are symmetric in the two lower indices, so \(T=0\). Every \(\operatorname{Tr}A_i\) vanishes, satisfying (4). Take curvature coefficients

\[
(R_\omega)_{1\bar3}=E_{32},\qquad
(R_\omega)_{3\bar1}=E_{23},
\tag{12}
\]

with all others zero. They obey the Hermitian curvature symmetry. Then

\[
\mathcal S=(M+2)a^2+b^2,\qquad |R_\omega|^2=2,\qquad
\bar\partial\Phi=-(M-1)a\,d\bar z_1\wedge\omega.
\]

Exterior multiplication gives

\[
\frac{\operatorname{Tr}(A\wedge R_\omega)\wedge\bar\partial\Phi}
     {dV_\omega}
=-(M-1)ab.
\tag{13}
\]

Choosing \(b=\sqrt{M+2}\,a\ne0\) makes the ratio

\[
\frac{|\operatorname{Tr}(A\wedge R_\omega)\wedge\bar\partial\Phi|}
     {f|R_\omega|\mathcal S\,dV_\omega}
=\frac{M-1}{2\sqrt{2(M+2)}}\longrightarrow\infty.
\tag{14}
\]

Its growth is of order \(\sqrt M\), matching the dependence in (10).

These are jets of exact positive local conformally balanced metrics, rather than unconstrained arrays. In local coordinates \(w\), start with

\[
\widetilde H=I+w_1\bar w_3E_{23}+w_3\bar w_1E_{32},
\qquad \widetilde G=\operatorname{adj}\widetilde H.
\]

The matrix is positive near the origin and satisfies
\(\sum_j\partial_j\widetilde H_{ij}=0\) identically. It gives \(A=0\) and precisely (12) at the origin. Pull its metric back by the local holomorphic map

\[
\begin{aligned}
w_1&=\frac{z_1}{1-a z_1/2},\\
w_2&=(1-a z_1/2)^2z_2
       +\frac b2(1-a z_1/2)z_3^2,\\
w_3&=z_3.
\end{aligned}
\]

Its Jacobian determinant is one and its first derivative at the origin is the identity. The pullback preserves the fixed holomorphic volume form and conformal balance, leaves (12) unchanged there, and produces (11).

This local metric does not solve anomaly: at the origin its \(D\omega\) vanishes while \(\operatorname{Tr}R_\omega^2=2(i\,dz_1\wedge d\bar z_1)(i\,dz_3\wedge d\bar z_3)\ne0\). It does not descend by this construction to a compact datum. Thus (14) rules out only a dimension-only bound on this pointwise transgression expression from conformal balance and \(\mathcal S\); it is not a counterexample to the equations or to a genuinely global intrinsic gap.
