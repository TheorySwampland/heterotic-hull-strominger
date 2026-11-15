# Intrinsic triangular gap

The unipotent Gram class has an intrinsic curvature gap with no logarithmic oscillation or metric-eigenvalue loss. In the unitary-component curvature norm specified below, every nonflat full torus solution satisfies

\[
\alpha'\|R_\omega\|_\infty\ge\frac1{2\sqrt2}.
\]

The proof uses the new flag-energy identity in [positive potential](positive-potential.md), together with the exact physical Cholesky factor of the unipotent metric. It does not give an all-coupling exclusion of the remaining positive-carrier branch \(0<M<N-m\). The obstruction to extracting a signed carrier identity from the individual flags is identified below.

## Physical Cholesky factor

Let

\[
L=\begin{pmatrix}1&f&g\\0&1&h\\0&0&1\end{pmatrix},
\qquad H=LL^*,\qquad G=H^{-1}.
\]

The physical tangent metric is

\[
h_{\rm phys}=G^T=U^*U,\qquad U=(\bar L)^{-1}.
\tag{1}
\]

Thus the unitriangular Cholesky factor is \(U\), and its diagonal factor is the identity. Every Cholesky logarithm and both determinant-section logarithms vanish exactly.

Put

\[
A=L^{-1}\partial L
=\begin{pmatrix}
0&a_1&b_1\\0&0&c_1\\0&0&0
\end{pmatrix},
\quad
a_1=\partial f,\quad
b_1=\partial g-f\partial h,\quad
c_1=\partial h.
\]

The strictly lower Cholesky connection term is

\[
\phi=(U^*)^{-1}\partial U^*=-A^T.
\]

Consequently the positive potential in the general formula is precisely

\[
\Pi=2\kappa,\qquad
\kappa=i(a_1\wedge\bar a_1+b_1\wedge\bar b_1+c_1\wedge\bar c_1),
\qquad
\mathcal D\Pi=\operatorname{Tr}R_\omega^2.
\tag{2}
\]

This identification uses the physical transpose in (1); it is not a choice of an unrelated bundle connection.

## An explicit flag-energy bound

Let

\[
E_T=\int|\partial\omega|_\omega^2\,dV_\omega,
\qquad
E_\Pi=\int\Lambda_\omega\Pi\,dV_\omega.
\]

The determinant is constant, so the conformal-volume weight is constant and can be canceled from the weighted identities. Use the tensor torsion convention

\[
|\mathsf T|^2=2|\partial\omega|^2.
\]

For the first two holomorphic flags, let \(P_r\) be the orthogonal projections and \(\beta_r\) their second fundamental forms. The induced determinant metrics are constant. If \(\mathcal S\) denotes the second Chern-Ricci endomorphism, the flat-flag Bochner identities give

\[
|\beta_r|^2=\operatorname{Tr}(P_r\mathcal S).
\]

Constant determinant and balance give

\[
\mathcal S_{k\bar\ell}
=-g^{i\bar j}\nabla_{\bar j}\mathsf T_{ik\bar\ell}.
\]

Exact Chern integration by parts is available because the torsion trace vanishes. With
\(B_r=\int|\beta_r|^2dV_\omega\), holomorphicity of the flag gives
\(|\nabla''P_r|=|\beta_r|\), hence

\[
B_r
\le\int|\beta_r|\,|\mathsf T|\,dV_\omega
\le\sqrt{2B_rE_T}.
\]

Thus

\[
B_r\le2E_T.
\tag{3}
\]

The two flag blocks contain, respectively, \((a_1,b_1)\) and \((b_1,c_1)\). Every strictly triangular entry occurs in at least one block. Therefore

\[
\boxed{
E_\Pi
=2\int\Lambda\kappa
\le2(B_1+B_2)
\le8E_T.
}
\tag{4}
\]

No curvature assumption, eigenvalue bound, or oscillation estimate enters (4).

## Curvature absorption

Use a unitary base frame and the curvature norm

\[
|R|^2=\sum_{a,b}\|R_{a\bar b}\|_{\rm HS}^2.
\tag{5}
\]

For every positive semidefinite real \((1,1)\)-form \(\Pi\),

\[
|\Pi\wedge\operatorname{Tr}R^2|
\le(\Lambda\Pi)|R|^2\,dV_\omega.
\tag{6}
\]

Indeed, diagonalize \(\Pi=\sum_i\lambda_i\,i\theta^i\wedge\bar\theta^i\), with \(\lambda_i\ge0\). On the complementary \(j,k\) plane, the curvature-square coefficient is

\[
2\operatorname{Tr}
\left(R_{j\bar k}R_{k\bar j}
-R_{j\bar j}R_{k\bar k}\right).
\]

Its absolute value is at most

\[
\|R_{j\bar k}\|^2+\|R_{k\bar j}\|^2
+\|R_{j\bar j}\|^2+\|R_{k\bar k}\|^2
\le |R|^2,
\]

which proves (6).

For a full torus solution, the allowed gauge curvature is zero. Balance, Stokes, and the anomaly equation give

\[
\begin{aligned}
E_T
&=\int\mathcal D\omega\wedge\omega\\
&=\alpha'\int\operatorname{Tr}R_\omega^2\wedge\omega\\
&=\alpha'\int\Pi\wedge\mathcal D\omega\\
&=(\alpha')^2\int\Pi\wedge\operatorname{Tr}R_\omega^2.
\end{aligned}
\tag{7}
\]

The last form of the identity is especially useful here: the constant determinant removes derivatives of the conformal-volume weight.

Set \(M_R=\|R_\omega\|_\infty\). From (4), (6), and (7),

\[
E_T\le(\alpha'M_R)^2E_\Pi
\le8(\alpha'M_R)^2E_T.
\]

Consequently

\[
\boxed{
\alpha'M_R<\frac1{2\sqrt2}
\quad\Longrightarrow\quad
E_T=0.
}
\tag{8}
\]

Zero torsion makes the metric Kähler. Constant determinant makes it Ricci-flat, so it is constant on the complex torus; the fixed corrected class then selects the reference metric.

The numerical threshold in (8) uses precisely (5) and the stated torsion convention. Changing norm normalization changes only the dimensional constant. The same proof applies when the physical Cholesky diagonal is any constant positive diagonal matrix: the determinant-section logarithms remain constant, and no anisotropy factor is introduced.

## Pointwise partial-mean information

The individual flags also give

\[
\mathcal S_{11}=|a_1|^2+|b_1|^2,\qquad
\mathcal S_{11}+\mathcal S_{22}=|b_1|^2+|c_1|^2.
\]

Since \(\operatorname{Tr}\mathcal S=0\),

\[
\boxed{
\Lambda\kappa
\le\mathcal S_{11}-\mathcal S_{33}
\le\sqrt2\,|\mathcal S|
\le\sqrt6\,|R|.
}
\tag{9}
\]

These are genuine pointwise restrictions on the mean curvature, but they do not set it to zero or imply tangent Hermitian–Yang–Mills.

A nonconstant carrier test does not retain the sign of the integrated flag identity. Testing against \(\psi\) and integrating the torsion divergence produces both

\[
\psi\,\langle\nabla''P_r,\mathsf T\rangle
\quad\text{and}\quad
\langle\bar\partial\psi\otimes P_r,\mathsf T\rangle.
\tag{10}
\]

The second term contracts a partial torsion trace. Balance kills the full trace obtained from the identity projection, not the trace associated with either proper flag. No sign for (10) has been derived. Thus (9) does not presently turn the unequal reciprocal carrier weights in the forced-moment equations into a positive Fourier pairing.

## Remaining positive branch

The gap (8) applies to every unipotent Gram solution, including the remaining strictly positive-carrier case \(0<M<N-m\). It does not bound \(\alpha'\|R\|_\infty\) from above. In particular it is compatible with the fixed-datum covering mechanism, which preserves the intrinsic curvature scale while reducing the numerical coupling.

The positive branch therefore still requires control of its forced moment cancellations or lower anomaly coefficients. Neither the new energy estimate nor the pointwise partial means currently prove all-coupling rigidity, and no new balanced survivor was constructed. No optimization or commit was performed.
