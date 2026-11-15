# Positive Bott–Chern potential and logarithmic gap

Date: 2026-11-15. Every globally defined Hermitian matrix has a positive first-derivative Bott–Chern potential for its curvature square. Weighted holomorphic-flag identities then give a new estimate for conformally balanced tangent metrics: the potential energy is bounded by torsion energy with a logarithmic oscillation loss. For actual flat-reference solutions this yields a conditional curvature gap for arbitrary matrix metrics. The oscillation-free estimate and unrestricted uniqueness remain open. The potential formula is an established result; the weighted estimates and their application below are exploration derivations awaiting separate review.

## Positive potential

Let \(h\) be a smooth positive Hermitian matrix in a global holomorphic frame. Use its unique Cholesky factorization

\[
h=b^*ab,\qquad
a=\operatorname{diag}(e^{\ell_1},\ldots,e^{\ell_n}),
\]

where \(b\) is upper triangular with diagonal entries one. Put

\[
\phi=a^{-1/2}(b^*)^{-1}\partial b^*a^{1/2},
\qquad
\Pi_h=i\sum_j\partial\ell_j\wedge\bar\partial\ell_j
+2i\operatorname{Tr}(\phi\wedge\phi^*).
\tag{1}
\]

The form \(\phi\) is strictly lower triangular and of type \((1,0)\); its adjoint includes conjugation of the form coefficients. Thus \(\Pi_h\geq0\). For \(R_h=\bar\partial(h^{-1}\partial h)\) and \(D=i\partial\bar\partial\),

\[
\boxed{\qquad D\Pi_h=\operatorname{Tr}R_h^2.\qquad}
\tag{2}
\]

This is the unnormalized form of [Takhtajan, Proposition 2 and Remark 5](https://www.math.stonybrook.edu/~leontak/Explicit%20computation%20of%20the%20Chern%20character%20forms-final.pdf), *Explicit computation of the Chern character forms*, Geometriae Dedicata 181 (2016), 223–237. Its diagonal term has coefficient one and its strictly triangular term coefficient two. In the repository convention \(\omega=iG_{a\bar b}dz_a\wedge d\bar z_b\), the physical tangent-bundle matrix is \(h=G^T\); (1) is applied to that matrix.

For a short direct derivation, set \(S=a^{1/2}b\), \(B=\bar\partial S\,S^{-1}\), and \(Q=B^*\). The frame obtained from the holomorphic frame by \(S^{-1}\) is unitary. Its Chern connection is

\[
\mathcal C=Q-B
=\frac12\operatorname{diag}(\partial\ell_j-\bar\partial\ell_j)
+\phi-\phi^*.
\tag{3}
\]

The identities \(\bar\partial B=B^2\) and \(\partial Q=-Q^2\) give, with \(U=\bar\partial Q\) and \(V=\partial B\),

\[
\operatorname{Tr}R_h^2
=\operatorname{Tr}(U^2+V^2)
-2\partial\bar\partial\operatorname{Tr}(QB).
\]

Triangularity reduces the first trace to its diagonal:

\[
\operatorname{Tr}(U^2+V^2)
=\frac12\sum_j(\partial\bar\partial\ell_j)^2.
\]

Since \(D(i\partial\ell\wedge\bar\partial\ell)=(\partial\bar\partial\ell)^2\), and the diagonal of \(Q\) is \(\tfrac12\partial\ell_j\), this gives exactly (1)–(2). The calculation generalizes the strictly triangular computation in [unipotent Laurent obstruction](nilpotent-laurent.md).

In particular, no large closed background form is added to obtain positivity. On a compact torus, \(\Pi_h\equiv0\) implies that every \(\ell_j\) is constant and \(\bar\partial b=0\); global holomorphic functions are constant, so \(h\) is constant. Locally, nonconstant holomorphic triangular \(b\) is allowed and gives a flat metric with \(\Pi_h=0\).

## Connection energy and frame dependence

The positive trace in any base metric satisfies

\[
\Lambda\Pi_h
=\sum_j|\partial\ell_j|^2+2|\phi|^2,
\qquad
|\mathcal C|^2
=\frac12\sum_j|\partial\ell_j|^2+2|\phi|^2.
\]

Consequently

\[
|\mathcal C|^2\leq\Lambda\Pi_h\leq2|\mathcal C|^2.
\tag{4}
\]

This is the connection matrix in the global Cholesky unitary frame. It is not the flat holomorphic-frame connection whose proposed torsion estimate failed in [complex connection](complex-connection.md). In particular, holomorphic upper-triangular gauge derivatives can contribute to that coordinate connection while disappearing from (1). The old counterexample therefore cannot be transferred to (4) without a new calculation.

The chosen ordered holomorphic frame determines a flag and hence this positive representative. Averaging (1) over constant reference-unitary frame changes gives another positive potential satisfying (2), now invariant under such frame changes. That averaging does not identify it with the fixed Green potential or supply a coercive estimate by itself.

## Exact weighted integration

From now on let \(h\) be the tangent metric of a conformally balanced complex threefold with a holomorphic volume form. Put

\[
f=\|\Omega\|_\omega,\qquad u=\log f,\qquad
E_T=\int_Xf|T|^2dV_\omega,
\qquad |T|^2=|\partial\omega|^2.
\]

The torsion trace is

\[
\tau_i=T^k{}_{ik}=-\partial_i u.
\tag{5}
\]

Therefore the weighted Chern divergence has no drift: for a global vector field of pure type, the usual divergence correction is \(-\tau-du=0\). Metric compatibility then gives exact covariant integration by parts for tensor contractions against \(f\,dV_\omega\). Equivalently, in holomorphic coordinates the conformal-balance equation says that the coefficients of \(f\omega^2\) are divergence free. In particular \(\int_Xf\Delta_\omega v\,dV_\omega=0\) for every smooth scalar \(v\).

Write \(S\) for the second Chern-Ricci endomorphism, and \(r\) for the first Chern-Ricci coefficient tensor. Twice using the Chern torsion-curvature identity yields

\[
S_{k\bar\ell}
=r_{k\bar\ell}+\nabla_k\bar\tau_\ell
-g^{i\bar j}\nabla_{\bar j}T_{ik\bar\ell}.
\]

Here the first identity interchanges the two holomorphic curvature indices, and its conjugate interchanges the two antiholomorphic indices. The holomorphic volume gives \(r_{k\bar\ell}=2u_{k\bar\ell}\). Thus (5) gives the particularly useful formula

\[
\boxed{\quad
S_{k\bar\ell}
=u_{k\bar\ell}
-g^{i\bar j}\nabla_{\bar j}T_{ik\bar\ell}.
\quad}
\tag{6}
\]

No anomaly equation is needed for (5)–(6). The scalar contraction of (6) is \(\operatorname{Tr}S=2\Delta u\). The conformal-balance decomposition also gives \(|\partial u|\leq\sqrt2|T|\).

## Flag energy

Assume there is a global holomorphic frame \(e_1,e_2,e_3\), as on the torus. For \(r=1,2\), let \(E_r\) be the holomorphic subbundle spanned by its first \(r\) vectors, \(P_r\) its orthogonal projection, and \(\beta_r\) its second fundamental form. Let

\[
v_r=\log\|e_1\wedge\cdots\wedge e_r\|_h^2
=\ell_1+\cdots+\ell_r,
\qquad
B_r=\int_Xf|\beta_r|^2dV_\omega.
\]

The scalar Bochner formula for the nowhere-zero holomorphic determinant section is

\[
\Delta v_r=|\beta_r|^2-\operatorname{Tr}(P_rS).
\tag{7}
\]

Integrating (7), substituting (6), and moving the antiholomorphic derivative onto \(P_r\) gives an integral consisting only of contractions of \(\nabla''P_r\) with \(\partial u\) and \(T\). Holomorphicity of \(E_r\) gives \(\nabla''P_r=\beta_r^*\), with the appropriate off-diagonal placement. Hence

\[
B_r\leq C\int_Xf|\beta_r|(|\partial u|+|T|)dV_\omega
\leq C\sqrt{B_rE_T}.
\]

The constants depend only on dimension. This proves

\[
\boxed{\qquad B_r\leq C E_T.\qquad}
\tag{8}
\]

In the Cholesky unitary frame, \(E_r\) is the first coordinate block and \(\beta_r\) consists of the entries \(\phi_{ji}\) with \(i\leq r<j\). Every strictly lower entry appears in at least one of these blocks. Thus

\[
\boxed{\quad\int_Xf|\phi|^2dV_\omega\leq C E_T.\quad}
\tag{9}
\]

This is a full weighted off-diagonal estimate for arbitrary conformally balanced metrics, without curvature, eigenvalue, or anomaly assumptions.

## Diagonal energy with oscillation loss

The later [flag truncation argument](flag-truncation.md) localizes the loss below to a torsion-weighted flag height and supplies upper-level estimates. The [calibration note](cholesky-calibration.md) shows that the earlier normalized coordinate-connection counterexample has bounded positive-potential energy ratio, so it does not resolve the remaining oscillation-free question.

Put

\[
V_r=\int_Xf|\partial v_r|^2dV_\omega,
\qquad O_r=\operatorname{osc}_Xv_r.
\]

Multiply (7) by \(v_r-c_r\), choosing a constant with \(|v_r-c_r|\leq O_r\), and integrate by parts. In the term involving \(S\), substitute (6) again. Derivatives of \((v_r-c_r)P_r\) are the sum of a \(dv_r\) term and a \((v_r-c_r)\nabla P_r\) term. Therefore

\[
V_r
\leq O_rB_r+C\sqrt{V_rE_T}
+CO_r\sqrt{B_rE_T}.
\]

Using (8) and Young's inequality gives

\[
\boxed{\quad
V_r\leq C(1+O_r)E_T.
\quad}
\tag{10}
\]

Finally \(\ell_j=v_j-v_{j-1}\), with \(v_0=0\), while \(v_3=-2u+\text{constant}\). The latter has Dirichlet energy at most \(8E_T\). Equations (1), (9), and (10) prove

\[
\boxed{\quad
E_\Pi:=\int_Xf\Lambda_\omega\Pi_h\,dV_\omega
\leq C\mathcal L_\omega E_T,
\qquad
\mathcal L_\omega=1+\operatorname{osc}v_1+\operatorname{osc}v_2.
\quad}
\tag{11}
\]

The remaining loss is explicitly in the diagonal logarithmic norms of the two determinant sections. The argument does not prove a dimension-only bound with \(\mathcal L_\omega\) removed.

## Curvature gap on the torus

Now impose the full anomaly equation on a flat-reference datum. Its allowed gauge metric is flat, by [flat reference gap](global-compactness.md). Write \(M=\|R_\omega\|_\infty\), \(\varepsilon=\alpha'M\), and

\[
\mathcal I=\int_X\operatorname{Tr}R_\omega^2\wedge f\omega.
\]

Anomaly and the weighted torsion identity give \(E_T=\alpha'\mathcal I\). Equations (1)–(2) and Stokes give

\[
\mathcal I=\int_X\Pi_h\wedge D(f\omega).
\tag{12}
\]

For a conformally balanced threefold,

\[
|D(f\omega)|\leq Cf\bigl(|R_\omega|+|T|^2\bigr).
\tag{13}
\]

Indeed \(Du\) is controlled by the trace curvature and \(\partial u\) by torsion. The product rule reduces (13) to the same estimate for \(D\omega\). The exact identity \(\Lambda D\omega=-S+B\), with the torsion input Gram matrix \(B\), supplies it because \(\Lambda:\Lambda^{2,2}\to\Lambda^{1,1}\) is an isomorphism in complex dimension three.

On actual solutions, [gauge curvature control](gauge-control.md) gives \(|T|^2\leq\tfrac32M+\alpha'M^2\). Since \(\Pi_h\geq0\), its norm is bounded by its trace, and (11)–(13) yield

\[
\mathcal I\leq CM(1+\varepsilon)E_\Pi
\leq CM(1+\varepsilon)\mathcal L_\omega E_T.
\]

Thus there is a dimensional constant \(c>0\) such that every normalized torus solution satisfying

\[
\boxed{\quad
\alpha'M(1+\alpha'M)\mathcal L_\omega<c
\quad}
\tag{14}
\]

is the reference solution. Absorption first gives \(E_T=0\); then the metric is Kähler and Ricci-flat, and its fixed harmonic normalization selects \(\omega_0\). The bundle metric is the normalized flat one.

This is a genuine criterion for arbitrary matrix metrics, but still a conditional gap. If \(c_0\omega_0\leq\omega\leq C_0\omega_0\) globally and the holomorphic frame is reference orthonormal, then

\[
\operatorname{osc}v_r\leq r\log(C_0/c_0),
\qquad
\mathcal L_\omega\leq1+3\log(C_0/c_0).
\tag{15}
\]

This logarithmic global-oscillation cost is different from the pointwise square-root condition-number cost in [Bochner weight](bochner-weight.md); neither criterion is asserted to dominate the other for every spatially varying metric scale. Constant whole-metric rescaling and constant diagonal rescaling of the chosen holomorphic frame leave the oscillations unchanged. A fixed finite torus cover gives the same criterion for a flat quotient when these flag functions are defined on that cover.

## Fixed normalization is not the positive representative

The positive potential is not the fixed Green potential in the research datum. With \(Q_0=B_0D\),

\[
B_0\operatorname{Tr}R_\omega^2=Q_0\Pi_h.
\]

The Green potential has zero harmonic projection. If it were semipositive, its zero pairing with \(\omega_0^2\) would force it to vanish identically. In contrast, a nonzero \(\Pi_h\geq0\) has nonzero semipositive harmonic mean.

On an actual solution the form \(\eta=\omega-\alpha'\Pi_h\) is pluriclosed, but its Aeppli class is

\[
\boxed{\quad
[\eta]_A=[\omega_0-\alpha'H_0\Pi_h]_A.
\quad}
\tag{16}
\]

It is not automatically the reference class. Nor does \(\Pi_h\geq0\) make \(\eta\) positive or conformally balanced. The proof of (14) uses the weighted estimate and direct pairing (12), not any of these unsupported conclusions.

The positive potential and the universal off-diagonal bound provide a different route from the disproved coordinate-connection estimate. The unresolved step is removal or control of the diagonal logarithmic oscillation in (11). The fixed harmonic normalization has not supplied such a bound, so (14) does not settle the unrestricted proposition.
