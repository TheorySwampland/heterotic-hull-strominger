# Signed curvature reduction

Date: 2026-11-15. The proposed signed-defect estimate remains unproved. Its determinant-trace contribution can be bounded directly, leaving a projective Chern–Weil integral. A weighted Hodge identity gives a stronger solution-specific result: when \(\varepsilon=\alpha'\|R_C\|_\infty\) is small, the torsion-derivative energy and the non-Kähler curvature symmetry defect are \(O(\varepsilon)\) relative to the total Chern curvature energy. The surviving leading curvature is algebraically Ricci-flat and Kähler, but its Pontryagin form need not pair positively with a different positive reference metric. No compact rigidity conclusion follows. These are exploration derivations awaiting independent review.

## Target and notation

The later [gauge control argument](gauge-control.md) extends the derivative and algebraic curvature estimates below to the full coupled system, using a favorable pointwise gauge term. The signed projective gap asked for here remains open even in the flat-reference case.

Work in the flat-reference, zero-gauge-curvature setting. Let

\[
f=\|\Omega\|_\omega,\qquad
D=i\partial\bar\partial,\qquad
P_C=\operatorname{Tr}R_C^2,\qquad
M=\|R_C\|_{L^\infty(\omega)}.
\]

Use the natural exterior norm on the Chern torsion
\(T\in\Lambda^2(T^{1,0})^*\otimes T^{1,0}\), so
\(|T|^2=|\partial\omega|^2\). Define

\[
\begin{aligned}
E_T&=\int_Xf|T|^2\,dV_\omega,\\
E_C&=\int_Xf|R_C|^2\,dV_\omega,\qquad
E_S=\int_Xf|S|^2\,dV_\omega,\\
S&=g^{i\bar j}(R_C)_{i\bar j},\qquad
J=\int_Xf|T|^4\,dV_\omega.
\end{aligned}
\]

The signed curvature defect is

\[
\mathcal I=E_C-E_S=\int_XP_C\wedge f\omega.
\]

The target is a global estimate

\[
\mathcal I\leq C\,M E_T,
\tag{1}
\]

possibly restricted to actual solutions. On those solutions,
\(E_T=\alpha'\mathcal I\), so (1) would give an intrinsic curvature gap. Neither the disproved connection-to-torsion estimate nor the disproved mean-curvature ratio estimate is equivalent to (1).

## Trace contribution

Put \(u=\log f\), \(a=\partial u\), and \(r=\operatorname{Tr}R_C\). The fixed holomorphic volume trivialization gives

\[
r=-2\bar\partial a,\qquad
r^2=-2\bar\partial(a\wedge r).
\tag{2}
\]

Conformal balance gives the orthogonal decomposition

\[
\partial\omega=\psi-\tfrac12a\wedge\omega,
\qquad \psi\wedge\omega=0,
\]

so
\(|a|\leq\sqrt2\,|T|\). The reflection identity also gives
\(|\bar\partial(f\omega)|=f|T|\). Since \(|r|\leq\sqrt3\,|R_C|\), Stokes' theorem in (2) yields

\[
\begin{aligned}
\left|\int_Xr^2\wedge f\omega\right|
&=2\left|\int_Xa\wedge r\wedge\bar\partial(f\omega)\right|\\
&\leq2\sqrt6\,M E_T.
\end{aligned}
\tag{3}
\]

The scalar wedge map by a one-form has norm its length, and the complementary three-form pairing has norm one, so no extra dimension factor is hidden in (3).

Let

\[
R_0=R_C-\tfrac13rI_3,\qquad
\mathcal I_0=\int_X\operatorname{Tr}(R_0^2)\wedge f\omega.
\]

Then

\[
\boxed{\quad
\mathcal I=\mathcal I_0+\tfrac13\int_Xr^2\wedge f\omega,
\qquad
|\mathcal I-\mathcal I_0|
\leq\frac{2\sqrt6}{3}\,M E_T.
\quad}
\tag{4}
\]

Thus (1) is equivalent, up to a dimensional change in its constant, to the same upper bound for \(\mathcal I_0\). The determinant-trace sector cannot be the missing obstruction.

There is also an energy consequence. The scalar curvature wedge identity is

\[
\int_Xr^2\wedge f\omega
=\int_Xf\left(|r|^2-|\Lambda r|^2\right)dV_\omega.
\]

Since \(\Lambda r=\operatorname{Tr}S\), equation (3) gives

\[
\boxed{\quad
\int_Xf|r|^2\,dV_\omega
\leq3E_S+2\sqrt6\,M E_T.
\quad}
\tag{5}
\]

These estimates need compact conformal balance and a holomorphic volume form, but not anomaly or a flat reference. The torus topology enters only in the still-uncontrolled projective term.

## Exact weighted coclosedness

Set

\[
H=i(\partial-\bar\partial)\omega.
\]

Use the orientation \(dV_\omega=\omega^3/6\). For the primitive \((2,1)\)-form above,
\(*\psi=i\psi\), while
\(*(a\wedge\omega)=-i\,a\wedge\omega\).
Applying these identities and their conjugates gives

\[
*H=-\left(d\omega+du\wedge\omega\right).
\]

Therefore

\[
\boxed{\quad f*H=-d(f\omega).\quad}
\tag{6}
\]

Let \(\delta_f=f^{-1}\delta(f\,\cdot)\) be the adjoint of \(d\) for the measure \(f\,dV_\omega\). Equation (6) gives

\[
\delta_fH=0,\qquad
|H|^2=2|T|^2.
\tag{7}
\]

This is exact. It is the differential fact that removes the unconstrained holomorphic torsion derivative from the earlier pointwise discussion.

## Weighted Hodge estimate

The weighted codifferential and Laplacian satisfy

\[
\delta_f=\delta-\iota_{\nabla u},\qquad
\Delta_f=d\delta_f+\delta_fd
=\Delta-\mathcal L_{\nabla u}.
\]

Let \(q(R^g)\) be the usual curvature action in the real Hodge–Weitzenböck formula on three-forms. Since
\(\mathcal L_{\nabla u}=\nabla_{\nabla u}+(\nabla^2u)^{[3]}\), the weighted formula is

\[
\Delta_f
=\nabla_f^*\nabla+q(R^g)-(\nabla^2u)^{[3]}.
\]

The final Hessian action inserts \(\nabla^2u\) in each of the three covariant slots. Pairing with \(H\) and using (7) gives exactly

\[
\boxed{\quad
\int_Xf|dH|^2
=\int_Xf\left(
|\nabla^gH|^2+
\langle q(R^g)H,H\rangle
-\langle(\nabla^2u)^{[3]}H,H\rangle
\right)dV_\omega.
\quad}
\tag{8}
\]

No extra \(|du|^2\) drift term occurs; it would arise in a differently conjugated operator, not in this weighted formulation.

The Chern-to-Levi–Civita difference is algebraic in torsion. Since \(du\) is likewise an algebraic trace of torsion and \(\nabla^gJ=O(H)\),

\[
|R^g|\leq C\left(|R_C|+|\nabla^gH|+|H|^2\right),
\qquad
|\nabla^2u|\leq C\left(|\nabla^gH|+|H|^2\right).
\tag{9}
\]

For example, differentiating the trace relation for \(du\) gives the second estimate; differentiating the connection-difference tensor gives the first. These are tensor estimates, not assumptions on derivatives.

Substitute (9) in (8). The term
\(|\nabla^gH|\,|H|^2\) is absorbed by Young's inequality. Conversion from \(\nabla^gH\) to \(\nabla^CT\) introduces only another quartic torsion term. Hence

\[
\boxed{\quad
\int_Xf|\nabla^CT|^2\,dV_\omega
\leq C\left(
\int_Xf|dH|^2\,dV_\omega+M E_T+J
\right).
\quad}
\tag{10}
\]

This global estimate holds before imposing anomaly. It uses the full exterior derivative \(dH\), rather than only a scalar contraction.

## Stronger estimate on actual solutions

For the Chern anomaly equation,

\[
dH=-2D\omega=-2\alpha'P_C,
\]

so
\(\int f|dH|^2\leq C(\alpha')^2\int f|R_C|^4\).
The pointwise trace estimate in [integrated Hull energy](hull-energy.md) gives

\[
|T|^2\leq C\left(|R_C|+\alpha'|R_C|^2\right),
\qquad
J\leq CM(1+\varepsilon)E_T,
\qquad
\varepsilon=\alpha'M.
\]

Use \(E_T\leq\alpha'E_C\) in (10). One obtains the improved bound

\[
\boxed{\quad
\int_Xf|\nabla^CT|^2\,dV_\omega
\leq C\varepsilon(1+\varepsilon)E_C.
\quad}
\tag{11}
\]

This improves the earlier estimate with an \(O(1)\) coefficient in front of \(E_C\). It requires no anisotropy, diameter, injectivity-radius, or adapted-curvature bound.

The same reasoning controls the differences of curvature tensors. Indeed, for each of Levi–Civita, Bismut, and Hull, the connection difference from Chern is algebraic in torsion; its curvature difference is bounded by
\(C(|\nabla^CT|+|T|^2)\). Thus

\[
\boxed{\quad
\int_Xf\left(
|R^g-R_C|^2+|R^+-R_C|^2+|R^--R_C|^2
\right)dV_\omega
\leq C\varepsilon(1+\varepsilon)E_C.
\quad}
\tag{12}
\]

The Chern connection is realified when comparing it with the real metric connections. The norm uses the half-real-trace convention of [torsion connection](torsion-connection.md).

## Surviving curvature sector

The Chern torsion identity gives, with the output index lowered,

\[
(R_C)_{i\bar j k\bar\ell}
-(R_C)_{k\bar j i\bar\ell}
=-\nabla_{\bar j}T_{\bar\ell ik}.
\tag{13}
\]

The conjugate identity controls the antiholomorphic-index symmetry defect. Let \(\mathcal K(R_C)\) denote the orthogonal algebraic projection onto tensors with both Kähler symmetries. Finite-dimensional symmetrization and (11) give

\[
\int_Xf|R_C-\mathcal K(R_C)|^2\,dV_\omega
\leq C\varepsilon(1+\varepsilon)E_C.
\tag{14}
\]

Both Ricci contractions are also small in this regime. The mean-curvature estimate already gives
\(E_S\leq C\varepsilon(1+\varepsilon)E_C\), and (5) gives

\[
\int_Xf|\operatorname{Tr}R_C|^2\,dV_\omega
\leq C\varepsilon(1+\varepsilon)E_C.
\tag{15}
\]

Projecting \(\mathcal K(R_C)\) further onto the Ricci-flat algebraic Kähler-curvature space produces a tensor \(W\) satisfying

\[
\boxed{\quad
\int_Xf|R_C-W|^2\,dV_\omega
\leq C\varepsilon(1+\varepsilon)E_C.
\quad}
\tag{16}
\]

This follows because, within the Kähler-curvature space, the orthogonal complement of the kernel of Ricci contraction is controlled by that contraction. All constants are dimensional.

The tensor \(W\) is a pointwise algebraic projection. It is not asserted to be the curvature of a Kähler metric, to satisfy a differential Bianchi identity, or to define a closed Chern–Weil form. Thus (16) does not permit importing global Calabi–Yau rigidity for the torus.

For an actual solution, (4) also gives

\[
\mathcal I_0
\geq\left(1-\frac{2\sqrt6}{3}\varepsilon\right)
\frac{E_T}{\alpha'}.
\tag{17}
\]

The missing projective term is therefore positive and of the leading energy scale when \(\varepsilon\) is small; it has not been estimated by \(M E_T\).

## No pointwise positive-current conclusion

Even a Ricci-flat algebraic Kähler curvature tensor need not have a nonnegative Pontryagin \((2,2)\)-form.

At a unitary point let

\[
B=
\begin{pmatrix}
-1&0&1\\
0&-1&1\\
1&1&-2
\end{pmatrix}.
\]

Specify the Kähler curvature tensor by
\(R_{i\bar i k\bar k}=B_{ik}\), impose the Kähler symmetries, and set the remaining independent entries to zero. Its matrix coefficients are

\[
R_{i\bar i}=\operatorname{diag}(B_{i1},B_{i2},B_{i3}),
\qquad
R_{i\bar j}=B_{ij}\mathbf e_{ij}\quad(i\ne j),
\]

where \(\mathbf e_{ij}\) is a matrix unit on the tangent fiber. The row and column sums of \(B\) vanish, so both Ricci contractions vanish. Direct contraction gives

\[
|R|^2=14,\qquad
\operatorname{Tr}R^2
=-2E_1\wedge E_2+8E_1\wedge E_3+8E_2\wedge E_3,
\tag{18}
\]

where \(E_j=i\,dz_j\wedge d\bar z_j\).

For the positive reference form
\(\eta=E_1+E_2+LE_3\),

\[
\operatorname{Tr}R^2\wedge\eta=(16-2L)dV_\omega.
\tag{19}
\]

It changes sign even though the curvature tensor is exactly Ricci-flat and Kähler. Consequently the zero topological pairing of \(c_2\) with a fixed closed positive reference form cannot be combined with (16) by a pointwise positivity argument.

## Pointwise anomaly also leaves this sector

A local construction shows that the full pointwise anomaly equation does not remove the primitive Kähler-curvature sector, even for arbitrarily small \(\alpha'|R_C|\).

Put

\[
\phi_W=-\tfrac12\left(
|z_1|^4+|z_2|^4-4|z_1|^2|z_2|^2
\right),
\qquad \Delta_{\mathbb C}\phi_W=0.
\]

For a Hermitian matrix \(A\), write

\[
Q_A=A_{i\bar j}z_i\bar z_j,\qquad
r_z^2=\sum_j|z_j|^2,\qquad
\phi_A=\frac{r_z^2Q_A}{5}
-\frac{\operatorname{Tr}A}{40}r_z^4.
\]

Then \(\Delta_{\mathbb C}\phi_A=Q_A\). Define

\[
\mathsf H=I+
\Delta_{\mathbb C}(\phi_W+\phi_A)I
-\left((\phi_W+\phi_A)_{i\bar j}\right),
\qquad G=\operatorname{adj}\mathsf H.
\]

The matrix is positive near the origin and satisfies
\(\sum_j\partial_j\mathsf H_{ij}=0\) identically. Thus it gives exact local conformal balance. At the origin \(G=I\) and \(dG=0\), so torsion vanishes. The contribution from \(\phi_W\) is a nonzero Ricci-flat Kähler curvature tensor of norm squared \(24\), with \(P_C=24E_1\wedge E_2\).

At that point, the coefficient matrix of \(\Lambda D\omega\) is exactly
\[
A+(\operatorname{Tr}A)I.
\]
This is an invertible linear map on Hermitian matrices. Therefore the finite-dimensional implicit-function theorem solves the full pointwise anomaly equation for small \(\alpha'>0\), with

\[
A(\alpha')
=12\alpha'\operatorname{diag}(1,1,-1)+O((\alpha')^2).
\]

Here injectivity of \(\Lambda:\Lambda^{2,2}\to\Lambda^{1,1}\) ensures that the contracted equation is the full form equation. Along this branch,

\[
|R_C|^2-|S|^2=24+O(\alpha')>0,\qquad
|R_C||T|^2=0,\qquad
\alpha'|R_C|\longrightarrow0.
\]

These metrics satisfy anomaly only at the chosen point, not on a neighborhood or a compact torus. They exclude a pointwise proof of (1), not its global integrated version. The Hodge estimate above uses compactness precisely where these local jets do not.

## Remaining signed estimate

The later [positive-potential argument](positive-potential.md) proves the weaker signed bound with a logarithmic flag-oscillation factor and gives a new conditional gap for arbitrary torus metrics. Its universal off-diagonal estimate does not yet control the diagonal potential energy without that factor, so the intrinsic target (1) remains open.

The proposed estimate (1) has neither a proof nor a counterexample in this exploration. The determinant-trace term is controlled, and actual weak-curvature solutions have small torsion derivatives and small departures from Ricci-flat Kähler algebraic curvature. The remaining projective Chern–Weil term still carries the leading positive energy.

The tests in [curvature defect](curvature-defect-test.md) likewise isolate a weighted projective term in a broad nondiagonal product family. The earlier bad connection and mean-curvature-ratio examples do not disprove (1); their signed curvature has stronger cancellations.

The subsequent [global curvature barrier](global-curvature.md) rules out closing the estimate through a universal off-shell bound of total curvature by the two Ricci energies, torsion derivatives, and quartic torsion, even with one fixed full harmonic mean. Its signed ratio still tends to zero, so it does not disprove (1). The missing use of the unweighted torsion cost remains essential.

A further argument must use global information beyond the pointwise curvature algebra and beyond the vanishing topological pairing with an arbitrary positive reference form. No tangent-instanton equation has been assumed, and no positive Hull-curvature bulk term has been replaced by zero.
