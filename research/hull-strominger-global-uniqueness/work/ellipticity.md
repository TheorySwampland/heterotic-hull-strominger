# Ellipticity of the Chern equation

Date: 2026-11-15. Status: principal-symbol calculation, sufficient curvature-small criterion, and an exact local solution with singular symbol. These results do not settle the compact global problem and await independent review.

## Scope

The [problem](../input/99-hull-strominger-global-uniqueness.md) requires smooth positive solutions but places no ellipticity restriction on them. The supplied [Collins–Picard–Yau source](../input/arxiv-2211.03784v1/source/main.tex), in its subsection “Ellipticity and regularity,” proves regularity in a region where \(|\alpha'R_\omega|_\omega\) is sufficiently small. That discussion concerns the actual Chern connection determined by \(\omega\), so it applies to the differential operator relevant here. It does not prove that all positive solutions enter this region.

The calculation below shows that positivity and even the full equations on a neighborhood do not imply ellipticity. The counterexample to automatic local ellipticity is noncompact and does not contradict the stated global uniqueness proposition.

## Closed balanced variable

Set

\[
\Psi=f\omega^2,\qquad f=\|\Omega\|_\omega.
\]

Fix a point and use a unitary frame there, so \(g=I\). A metric variation is represented by a Hermitian matrix \(H=g^{-1}\delta g\). Its variation of \(\Psi\) is

\[
\delta\Psi
=f\left(2\omega\wedge\delta\omega
-\frac12\operatorname{tr}(H)\omega^2\right).
\tag{1}
\]

For a nonzero real cotangent vector, rotate the unitary frame so its \((1,0)\) part is a multiple of \(dz_1\). The principal constraint \(d\delta\Psi=0\) is equivalent to

\[
dz_1\wedge\delta\Psi=d\bar z_1\wedge\delta\Psi=0.
\]

In matrix terms this gives

\[
H_{1\bar2}=H_{1\bar3}=0,
\qquad
H_{1\bar1}=H_{2\bar2}+H_{3\bar3}.
\]

Thus every allowed principal variation has the form

\[
H=H(B)=
\begin{pmatrix}
\operatorname{tr}B&0\\
0&B
\end{pmatrix},
\qquad B\in\operatorname{Herm}(2).
\tag{2}
\]

Writing \(E_j=i dz_j\wedge d\bar z_j\) and \(\omega_B=iB_{a\bar b}dz_a\wedge d\bar z_b\) for \(a,b\in\{2,3\}\), equation (1) becomes simply

\[
\delta\Psi=2fE_1\wedge\omega_B.
\tag{3}
\]

This identifies the closed-symbol domain and the anomaly-symbol target with the same four-real-dimensional space \(\operatorname{Herm}(2)\).

## Principal symbol

For the tangent Chern connection,

\[
\delta R=\bar\partial\partial_\nabla H,
\]

whose second-order part is \(-\partial\bar\partial H\). Let

\[
L(\omega)=i\partial\bar\partial\omega
-\alpha'\operatorname{Tr}(R_\omega\wedge R_\omega).
\]

The second-order part of its variation is

\[
\delta L
\simeq i\partial\bar\partial
\left(\delta\omega-2i\alpha'\operatorname{Tr}(R_\omega H)\right).
\tag{4}
\]

Here \(\simeq\) omits terms with at most one derivative of the variation; it does not omit a background-curvature term. Put \(\mathcal K=iR_\omega\), an endomorphism-valued real \((1,1)\)-form with Hermitian coefficient matrices in a unitary frame. Let \(\Pi_\xi\) restrict a real \((1,1)\)-form to the complex two-plane perpendicular to \(\xi^{1,0}\), identified with a Hermitian matrix there.

After removing the common nonzero scalar Fourier factor, the symbol on the closed balanced variable is

\[
\boxed{
S_\xi(B)=B-2\alpha'\Pi_\xi
\operatorname{Tr}\!\left(\mathcal K H(B)\right).
}
\tag{5}
\]

At zero curvature this is the identity. In the system including a bundle metric, the HYM symbol supplies a positive scalar Laplacian on its metric variation. Its dependence on the base metric has no derivatives of that variation, while the anomaly equation has an off-diagonal second-order term involving the bundle variation. The principal system is consequently triangular. The metric block (5) is the relevant possible loss of ellipticity; the local example below uses rank one with fixed normalized metric, so no bundle block is present at all.

## Sufficient curvature criterion

Use Hilbert–Schmidt norms for Hermitian matrices and the corresponding form norms in the unitary frame. Equation (2) gives

\[
|H(B)|^2=|B|^2+|\operatorname{tr}B|^2\leq3|B|^2.
\]

Contraction and orthogonal projection therefore imply

\[
|(S_\xi-I)B|
\leq2\sqrt3\,\alpha'|R_\omega|\,|B|.
\tag{6}
\]

In these norm conventions, the explicit sufficient condition

\[
2\sqrt3\,\alpha'|R_\omega|<1
\tag{7}
\]

makes the symmetric part of every normalized symbol positive definite. This reproduces the curvature-small mechanism in the supplied regularity argument. The numerical constant is only a sufficient bound, not a sharp ellipticity threshold. Neither the corrected class nor a small numerical value of \(\alpha'\) establishes (7).

## Exact local solution with singular symbol

Fix any \(\alpha'>0\). On an open neighborhood of the origin in \(\mathbb C^3\), put

\[
a=(2\alpha')^{-1/2},\qquad
q=1+a(z_2+\bar z_2),
\]

and restrict to the open set \(q>0\). Take the standard holomorphic volume form, the trivial line bundle with constant normalized metric, and

\[
\omega=E_1+qE_2+qE_3.
\tag{8}
\]

A constant rescaling of the standard volume form can normalize \(f=q^{-1}\); its constant factor does not affect the equations. Directly,

\[
f\omega^2=2(E_1E_2+E_1E_3+qE_2E_3).
\]

This form is closed because \(q\) depends only on the second coordinate. The function \(q\) is pluriharmonic, so

\[
i\partial\bar\partial\omega=0.
\]

The Chern curvature is diagonal:

\[
R_\omega
=\operatorname{diag}\left(0,-\partial\bar\partial\log q,
-\partial\bar\partial\log q\right)
=-i\frac{a^2}{q^2}E_2\,\operatorname{diag}(0,1,1).
\tag{9}
\]

All entries have the same decomposable two-form factor, hence

\[
\operatorname{Tr}R_\omega^2=0.
\]

The bundle curvature also vanishes. Thus (8) solves every differential equation of the prescribed Chern system on this neighborhood, for the chosen coupling. It is positive and smooth. It is generally non-Kähler; compactness is essential in the integrated zero-coupling rigidity argument.

At the origin \(q=1\) and \(g=I\). For the symbol direction \(dz_1\), take a diagonal allowed variation

\[
H=\operatorname{diag}(b+c,b,c).
\]

Equations (5) and (9), with \(2\alpha'a^2=1\), yield

\[
S_{dz_1}\begin{pmatrix}b&0\\0&c\end{pmatrix}
=\begin{pmatrix}-c&0\\0&c\end{pmatrix}.
\tag{10}
\]

In particular,

\[
H=\operatorname{diag}(1,1,0),\qquad
\delta\Psi=2E_1E_2\ne0,
\]

lies in the closed-symbol domain and the anomaly symbol annihilates it. This is a genuine kernel, not merely a negative eigenvalue of an otherwise invertible symbol.

One can also check the cancellation without equation (5): for the Fourier variation \(H e^{itx_1}\), let \(k=t^2/4\). The two principal contributions at the origin are

\[
i\partial\bar\partial\delta\omega=-kE_1E_2,
\qquad
-2\alpha'\operatorname{Tr}(R_\omega\wedge\delta R)
=2\alpha'a^2kE_1E_2,
\]

which sum to zero.

## Global implication and limitation

There is no automatic local ellipticity theorem based solely on positivity, conformal balance, HYM, and the Chern anomaly equation: the exact solution (8) violates it. Any proof that compact solutions in the fixed corrected class belong to the elliptic component must use a global ingredient.

This construction supplies no compact solution. In particular, its positive nonconstant pluriharmonic function cannot extend to a compact complex torus as a global function, and it does not satisfy a globally prescribed corrected Aeppli class. It is therefore not a counterexample to the research proposition. Its contribution is to identify a concrete obstruction to extending the scalar maximum-principle argument to the full system without an additional global estimate.
