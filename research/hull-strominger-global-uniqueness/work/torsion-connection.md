# Torsion connection route

Date: 2026-11-15. A transgression from the Chern connection to the Hull connection replaces the large flat-coordinate connection by a tensor controlled by torsion. It does not yet give an intrinsic curvature gap: an uncontrolled positive Hull-curvature energy remains. An exact local balanced example shows that the additional curvature cannot be bounded pointwise by Chern curvature and torsion squared, even at a jet satisfying anomaly. These are exploration derivations awaiting separate review.

## Convention

Restrict to a datum with flat Kähler reference. The bundle reduction in [flat reference gap](global-compactness.md) gives \(F_h=0\). Write

\[
D=i\partial\bar\partial,\qquad
P_C=\operatorname{Tr}_{\mathbb C}(R_C\wedge R_C),\qquad
f=\|\Omega\|_\omega,\qquad
\mathcal E_T=\int_X f|\partial\omega|_\omega^2\,dV_\omega.
\]

The equations and the existing weighted torsion identity are

\[
D\omega=\alpha'P_C,\qquad
d(f\omega^2)=0,\qquad
\mathcal E_T=\alpha'\int_XP_C\wedge f\omega.
\tag{1}
\]

Use the real metric convention \(\omega=g(J\cdot,\cdot)\), and define

\[
H=i(\partial-\bar\partial)\omega,\qquad
\nabla^\pm=\nabla^g\pm\tfrac12H.
\tag{2}
\]

The metric raises the last index of \(H\) in (2). With this convention \(\nabla^+\) is Bismut and \(\nabla^-\) is Hull. In particular,

\[
dH=-2D\omega=-2\alpha'P_C.
\tag{3}
\]

The sign and normalization in (3) are fixed by this note's definition, not borrowed from a differently normalized physical Bianchi identity.

The Hull connection need not preserve \(J\). Define its Pontryagin form using the real tangent bundle:

\[
\operatorname{tr}_*(A)=\tfrac12\operatorname{Tr}_{\mathbb R}(A),
\qquad
P^-=\operatorname{tr}_*(R^-\wedge R^-).
\tag{4}
\]

On the realification of a unitary complex connection, \(\operatorname{tr}_*\) agrees with the real part of the ordinary complex trace, so this convention recovers \(P_C\). The positive inner product on skew real endomorphisms is \(-\operatorname{tr}_*(AB)\).

## Exact Hull defect

Conformal balance with a nowhere-zero holomorphic volume form gives Bismut \(\mathrm{SU}(3)\) holonomy. This can also be seen directly from the trace constraint. In a holomorphic coordinate frame, if \(t_i=\operatorname{Tr}\Gamma^C_i\), balance gives

\[
\sum_kT^k{}_{ik}=\tfrac12t_i,\qquad
t_i=-2\partial_i\log f.
\]

The holomorphic Bismut coefficients satisfy
\(\Gamma^+_i{}^k{}_j=\Gamma^C_i{}^k{}_j-T^k{}_{ij}\), so
\(\operatorname{Tr}\Gamma^+_i=-\partial_i\log f\). The conjugate coefficient calculation gives \(\operatorname{Tr}\Gamma^+_{\bar i}=-\bar\partial_i\log f\), hence \(\operatorname{Tr}\Gamma^+=-d\log f\). Thus \(\Omega/f\) is parallel. The connection formula is also recorded in [de Lázari–Lotay–Sá Earp–Svanes, Definition 2.6](https://link.springer.com/article/10.1007/s00220-025-05309-2).

The curvature pair-exchange identity is

\[
R^+_{ijkl}-R^-_{klij}=\tfrac12(dH)_{ijkl}.
\tag{5}
\]

It follows by expanding the two metric connections in (2); it is stated in [Ivanov, Remark 1.3](https://arxiv.org/html/0908.2927#S1). The first two indices are the exterior-form indices, and the last two are endomorphism indices lowered by \(g\).

Bismut holonomy says that \(R^+\) is \(\mathfrak{su}(3)\)-valued in its **endomorphism** indices. An instanton condition concerns its **base two-form** indices instead. Let \(\Pi_\perp\) project a base real two-form onto

\[
\mathbb R\omega\oplus
\left(\Lambda^{2,0}\oplus\Lambda^{0,2}\right)_{\mathbb R},
\]

the complement of primitive real \((1,1)\)-forms. Applying this projection to (5) after exchanging the pairs gives

\[
\boxed{\quad
\Pi_\perp R^-=-\tfrac12\Pi_\perp(dH)
=\alpha'\Pi_\perp P_C,
\qquad
|\Pi_\perp R^-|\leq C\alpha'|R_C|^2.
\quad}
\tag{6}
\]

The four-form on the right is viewed as a tensor with two skew pairs. The estimate is exact and dimensional. It does not make \(R^-\) an instanton. It is also not a uniform \(O(\alpha')\) assertion over the solutions in this problem: a branch with \(|R_C|\) of order \(1/\alpha'\) can have an instanton defect of that same order.

## Torsion transgression

Regard the Chern connection as a real metric connection and set

\[
a=\nabla^--\nabla^C.
\]

Both its difference from Levi–Civita and the skew torsion in (2) are algebraic in the Chern torsion. The metric contorsion formula therefore gives the intrinsic bound

\[
|a|_\omega\leq C|\partial\omega|_\omega.
\tag{7}
\]

This estimate has no flat-reference anisotropy factor. The large connection in [the normalized counterexample](normalized-connection.md) is absent from \(a\).

For the path \(\nabla^C+ta\), Chern–Weil transgression gives

\[
P^--P_C=d\mathscr Q,\qquad
\mathscr Q=
\operatorname{tr}_*\left(
a\wedge(R_C+R^-)-\tfrac13a\wedge a\wedge a
\right).
\tag{8}
\]

Indeed \(R^-=R_C+d_Ca+a^2\), so the right side is the usual
\(2\operatorname{tr}_*(aR_C)+\operatorname{tr}_*(a\,d_Ca)
+\tfrac23\operatorname{tr}_*(a^3)\).
The endpoint expression in (8) has no explicit derivative of torsion.

The conformal-balance reflection identity from [intrinsic gap](intrinsic-gap.md) implies

\[
|d(f\omega)|\leq C f|\partial\omega|.
\]

Integrating (8) against \(f\omega\), using (7), yields

\[
\left|
\int_X(P_C-P^-)\wedge f\omega
\right|
\leq C\int_Xf|\partial\omega|^2
\left(|R_C|+|R^-|+|\partial\omega|^2\right)dV_\omega.
\tag{9}
\]

Stokes' sign can be retained explicitly:
\(\int d\mathscr Q\wedge f\omega=\int\mathscr Q\wedge d(f\omega)\).
Consequently (1) becomes

\[
\mathcal E_T
=\alpha'\int_XP^-\wedge f\omega
-\alpha'\int_X\mathscr Q\wedge d(f\omega).
\tag{10}
\]

Let

\[
\varepsilon=
C\alpha'\sup_X
\left(|R_C|+|R^-|+|\partial\omega|^2\right).
\]

Then the exact transgression supplies

\[
\boxed{\quad
(1-\varepsilon)\mathcal E_T
\leq\alpha'\int_XP^-\wedge f\omega
\leq(1+\varepsilon)\mathcal E_T.
\quad}
\tag{11}
\]

This is a useful replacement for a flat-coordinate transgression, but its middle term is not zero or nonpositive.

## The remaining curvature energy

Decompose only the base two-form indices as

\[
R^-=R_8+R_1+R_6,
\]

where the summands are primitive \((1,1)\), a multiple of \(\omega\), and real \((2,0)+(0,2)\), respectively. The Hodge identities in complex dimension three give

\[
\begin{aligned}
P^-\wedge\omega
&=\left(|R_8|^2-2|R_1|^2-|R_6|^2\right)dV_\omega\\
&=\left(|R^-|^2-|\Lambda R^-|^2-2|R_6|^2\right)dV_\omega.
\end{aligned}
\tag{12}
\]

For example, the first sign follows from
\(*\beta=-\beta\wedge\omega\) on primitive real \((1,1)\)-forms and the negative trace of a square of a skew endomorphism. Also
\(|\Lambda R^-|^2=3|R_1|^2\).

Combining (6) and (12) gives

\[
P^-\wedge\omega
\geq\left(|R^-|^2-C(\alpha')^2|R_C|^4\right)dV_\omega.
\tag{13}
\]

Thus approximate instantonicity leaves a **positive**
\(\alpha'\int f|R^-|^2\) contribution in (10). It does not supply a sign that can be absorbed into zero torsion.

Although \(P^-\) is exact on a torus, \(f\omega\) is not generally closed, so exactness does not remove this term. Nor can positivity relative to \(\omega\) simply be transferred to a fixed closed reference. At a unitary point let

\[
\beta=E_1+E_2-2E_3,\qquad
\eta=E_1+E_2+ME_3,\qquad
E_j=i\,dz_j\wedge d\bar z_j.
\]

The scalar unitary curvature \(i\beta\) is primitive for \(\omega=E_1+E_2+E_3\), but

\[
-\beta^2\wedge\eta=(8-2M)dV_\omega
\]

has either sign as the positive reference \(\eta\) varies. This is a pointwise explanation of why the topological pairing with a closed reference does not replace the missing weighted energy bound.

## Local curvature-comparison obstruction

There is no universal pointwise estimate

\[
|R^-|\leq C\left(|R_C|+|\partial\omega|^2\right)
\tag{14}
\]

from conformal balance and the algebra of anomaly at one point.

On a neighborhood in \(\mathbb C^3\), choose a real \(c\ne0\) and the holomorphic coframe

\[
\theta^1=dz_1,\qquad
\theta^2=dz_2,\qquad
\theta^3=dz_3+c z_1^2dz_2,
\qquad
\omega=i\sum_a\theta^a\wedge\bar\theta^a.
\tag{15}
\]

Its determinant is one and its holomorphic volume is \(dz_1\wedge dz_2\wedge dz_3\). In the coefficient convention \(\omega=iG_{j\bar k}dz_j\wedge d\bar z_k\),

\[
G=
\begin{pmatrix}
1&0&0\\
0&1+c^2|z_1|^4&c z_1^2\\
0&c\bar z_1^2&1
\end{pmatrix}.
\]

The matrix \(G^{-1}\) is row-divergence free, so the metric is balanced exactly. Equivalently \(d\omega^2=0\) follows directly from the coframe.

The physical tangent matrix is \(h=G^T=A^*A\), with
\(A=I+c z_1^2E_{32}\), a holomorphic matrix. Hence the Chern connection is

\[
\Gamma^C=A^{-1}\partial A
=2cz_1E_{32}\,dz_1,\qquad R_C=0
\]

on the whole neighborhood. In particular the only nonzero holomorphic Chern coefficient is
\(\Gamma^C_1{}^3{}_2=2cz_1\).
Subtracting Chern torsion swaps its lower indices in the Bismut holomorphic coefficient, giving

\[
\Gamma^+_2{}^3{}_1=2cz_1,\qquad
\left(R^+_{12}\right)^3{}_1=2c.
\tag{16}
\]

At the origin the connection coefficients in these coordinates and the torsion vanish, while the curvature component (16) does not. Directly,

\[
D\omega=4c^2|z_1|^2 E_1\wedge E_2.
\tag{17}
\]

Thus \(D\omega=0\) and \(R_C=0\) at the origin: the full pointwise anomaly equation holds there for every coupling. Also \(dH=0\) there, so (5) transfers the nonzero Bismut curvature to \(R^-\) by pair exchange. The Hull curvature is primitive \((1,1)\) at that point, and its contribution in (12) is strictly positive. This disproves (14), even for such equation-compatible jets. The determinant, exact balance, Chern flatness, component (16), and coefficient (17) were confirmed by exact symbolic differentiation.

The metric fails anomaly away from \(z_1=0\), by (17), and the displayed construction is local. It is not a compact solution or a counterexample to the research proposition. Its role is to show that an endpoint-curvature estimate must use differential or global information beyond the pointwise equations.

## Exact instantonicity would add a new equation

Contracting (5) in the base indices of \(R^-\) gives

\[
\Lambda R^-=-\tfrac12\Lambda(dH),
\tag{18}
\]

because the exchanged Bismut endomorphism indices are primitive. The four-form \(dH\) is of type \((2,2)\). In complex dimension three,

\[
dH=\omega\wedge\beta_0+b\omega^2,\qquad
\Lambda dH=\beta_0+4b\omega,
\]

with \(\beta_0\) primitive. Therefore \(\Lambda R^-=0\) would force \(dH=0\).

Compact conformal balance and \(D\omega=0\) then give zero torsion by the existing energy identity, and the flat-reference normalization gives the reference solution. This explains the force of an exact Hull-instanton assumption, but the problem does not impose it. Ivanov's [equations-of-motion theorem and perturbative discussion](https://arxiv.org/html/0908.2927#S1) do not license adding that condition to the Chern system.

The surviving route is consequently specific: one needs a global estimate for the Hull-curvature term in (10), or a solution-specific control of its relation to Chern curvature and torsion. Torsion transgression removes the disproved coordinate-connection bound from the calculation, but does not itself supply that new estimate.

The follow-up [integrated Hull energy](hull-energy.md) supplies such a comparison after weighted Bochner integration and use of anomaly, despite the pointwise obstruction. It removes the adapted-curvature supremum from the transgression estimate when the dimensionless Chern curvature is small. A positive total curvature energy still remains, so that result is not an unrestricted rigidity theorem.
