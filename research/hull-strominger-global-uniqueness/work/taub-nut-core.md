# Taub–NUT core and weighted cutoff

Date: 2026-11-15. A complete Ricci-flat Taub–NUT region can be retained exactly inside a smooth Kähler metric on a product complex two-torus. Its cubic volume growth permits a reciprocal cutoff whose weighted Hessian and fourth-gradient costs tend to zero, uniformly in the small positive floor of that cutoff. These are ingredients for a global off-shell curvature construction; they do not solve the anomaly equation. The derivation awaits separate review.

## Fixed complete model

Fix one positive mass parameter in the Taub–NUT metric on the standard holomorphic \(\mathbb C^2\). It is complete, Ricci-flat, and nonflat. The standard complex structure, global potential, and equality of its volume form with Euclidean volume are recorded in [LeBrun's construction](https://www.math.stonybrook.edu/~claude/noisette.pdf) and [Auvray, §1.2](https://arxiv.org/html/1304.3342#S1.SS2).

More explicitly, the LeBrun description introduces nonnegative functions \(u,v\) through

\[
|z_1|=e^{m(u^2-v^2)}u,\qquad
|z_2|=e^{m(v^2-u^2)}v.
\]

A global Kähler potential is a fixed positive multiple of
\(u^2+v^2+m(u^4+v^4)\). Choose its constant normalization once so that

\[
\omega_{\rm TN}=i(K_{\rm TN})_{a\bar b}\,dz_a\wedge d\bar z_b,
\qquad \det K_{\rm TN}=1.
\tag{1}
\]

The functions and metric are invariant under each coordinate phase and under \(z_1\leftrightarrow z_2\). The proper radial function

\[
r=\tfrac12(u^2+v^2)
\]

has the same invariances. Outside the origin, it is the Euclidean radius of the Gibbons–Hawking moment-map coordinates \(y\in\mathbb R^3\).

Only the listed model facts are imported. The cutoff and compact gluing arguments below are derived here.

## Intrinsic annular estimate

Up to the fixed normalization in (1), the Gibbons–Hawking expression is

\[
g_{\rm TN}=V\,|dy|^2+V^{-1}\vartheta^2,
\qquad V=2m+\frac1{2r},
\qquad d\vartheta=*_{\mathbb R^3}dV.
\tag{2}
\]

The circle period is fixed. Its volume density is a fixed constant multiple of
\(V r^2\,dr\,d\Omega\,d\tau\), so for \(R\geq1\),

\[
\operatorname{Vol}_{\rm TN}\{R\leq r\leq2R\}\leq CR^3.
\tag{3}
\]

Moreover,

\[
|dr|_{\rm TN}\leq C,\qquad
|\nabla_{\rm TN}^2r|_{\rm TN}\leq C/r
\quad(r\geq1).
\tag{4}
\]

For the first inequality, \(|dr|^2=V^{-1}\). For the second, use horizontal orthonormal fields \(V^{-1/2}\partial_{y_j}^{\rm hor}\) and the unit vertical field. The derivatives of \(V\), and the curvature of the circle connection, are \(O(r^{-2})\); differentiating the Euclidean radial components contributes \(O(r^{-1})\). All other coefficients in this frame are uniformly bounded at infinity. This proves (4) without an injectivity-radius assumption.

Fix a smooth scalar function \(\chi:[0,\infty)\to[0,1]\), equal to one on \([0,1]\) and zero on \([2,\infty)\), and put

\[
\chi_R=\chi(r/R).
\]

Its transition lies in the annulus in (3). Equations (3)–(4) give

\[
|d\chi_R|\leq C/R,\qquad
|\nabla^2\chi_R|\leq C/R^2.
\tag{5}
\]

Since the metric is Kähler, the complex Hessian is a component of the real Hessian, and obeys the same upper bound.

## Reciprocal cutoff with an arbitrary floor

For any \(0<\delta\leq1\), define

\[
a_{R,\delta}=\chi_R^4+\delta,\qquad
v_{R,\delta}=-\log a_{R,\delta}.
\tag{6}
\]

The small number \(\delta\) may be chosen after the compact metric is constructed; no lower bound depending on \(R\) is required.

Write \(\eta=\chi_R\) temporarily. The identities

\[
da=4\eta^3d\eta,\qquad
\nabla^2a=12\eta^2d\eta\otimes d\eta+4\eta^3\nabla^2\eta
\]

and the bound \(a\geq\eta^4\) give, uniformly in \(\delta\),

\[
\begin{aligned}
a|dv|^4
&=\frac{|da|^4}{a^3}\leq256|d\eta|^4,\\
a|\nabla^2v|^2
&\leq2\frac{|\nabla^2a|^2}{a}
+2\frac{|da|^4}{a^3}
\leq C\left(|\nabla^2\eta|^2+|d\eta|^4\right).
\end{aligned}
\tag{7}
\]

At points where \(\eta=0\), these inequalities hold directly because the displayed derivatives of \(a\) vanish. Thus there is no division by zero in their proof.

Integrating (7) and using (3)–(5) gives

\[
\boxed{\quad
\int_{\mathbb C^2}a_{R,\delta}
\left(|\nabla^2v_{R,\delta}|_{\rm TN}^2
+|dv_{R,\delta}|_{\rm TN}^4\right)dV_{\rm TN}
\leq\frac CR,
\quad}
\tag{8}
\]

uniformly for all \(0<\delta\leq1\). The same estimate holds with the complex Hessian and complex gradient.

The fourth power in (6) is material. It bounds both
\(|da|^4/a^3\) and \(|\nabla^2a|^2/a\) without a logarithmic dependence on the floor. Choosing a linear transition in \(v\) instead would lose this freedom.

## Exact Kähler gluing

Let \(\Phi_{\rm TN}\) be the globally defined strictly plurisubharmonic potential for (1). Fix \(R\). Properness of \(r\) allows Euclidean radii \(0<A_R<B_R\) such that

\[
\{r\leq3R\}\Subset\{|z|<A_R\}\Subset\{|z|<B_R\}.
\]

Choose \(c_R\) strictly between \(A_R^2\) and \(B_R^2\). For sufficiently large \(\lambda_R>0\), the two strictly plurisubharmonic functions

\[
\Phi_{\rm TN}+\lambda_R c_R,\qquad \lambda_R|z|^2
\]

have the following ordering with a fixed positive margin: the first is larger on \(|z|\leq A_R\), while the second is larger near \(|z|=B_R\). This follows by bounding \(\Phi_{\rm TN}\) on the two relevant compact sets and then enlarging \(\lambda_R\).

Take a smooth regularized maximum of these functions, with regularization width smaller than the ordering margin. Concretely,

\[
\mathcal M(x,y)=\tfrac12\bigl(x+y+\beta(x-y)\bigr),
\]

where \(\beta\) is smooth, convex, even, and equals \(|t|\) outside a small interval. Its partial derivatives are nonnegative and sum to one. Its complex Hessian is the corresponding nonnegative combination of the two positive Hessians, plus a positive semidefinite term. Thus the regularized maximum is strictly plurisubharmonic.

The resulting potential \(\Phi_R\) equals \(\Phi_{\rm TN}+\lambda_Rc_R\) on \(|z|\leq A_R\), and equals \(\lambda_R|z|^2\) near \(|z|=B_R\). Extend it by the latter function outside that ball. Then

\[
\psi_R=\Phi_R-\lambda_R|z|^2
\]

is smooth and compactly supported. Choose a square complex torus

\[
Y_R=\mathbb C^2/(L_R\mathbb Z[i])^2
\]

whose fundamental cell contains that support with positive margin, and periodize \(\psi_R\). The form

\[
\omega_{K_R}=\lambda_R\omega_{\rm flat}
+i\partial\bar\partial\psi_R
\tag{9}
\]

is a smooth positive Kähler metric on \(Y_R\), equal to the Taub–NUT metric throughout \(\{r\leq3R\}\). In particular,

\[
\det K_R=1
\]

on the entire transition annulus of \(\chi_R\).

No quantitative bound on the gluing collar is needed here. For each fixed \(R\), all of its curvature and derivative integrals are finite. A later choice of the floor \(\delta_R\) can suppress such finite quantities when they appear multiplied by that floor.

All choices preserve the involutions \(z_j\mapsto-z_j\) and the exchange \(z_1\leftrightarrow z_2\): the potential, Euclidean balls, scalar regularized maximum, and cutoff have these symmetries. The cutoff extends by zero outside the Taub–NUT patch, since it vanishes already where \(r\geq2R\).

## Fixed complex torus and symmetry

Although the intermediate periods \(L_R\) vary, the maps

\[
D_R:(\mathbb C/\mathbb Z[i])^2\longrightarrow Y_R,\qquad
D_R(z)=L_Rz
\]

are biholomorphisms. Pullback therefore realizes all constructions on one fixed product complex torus. This operation preserves ratios of the curvature, torsion-derivative, and torsion-fourth energies: the change in the norm of a fixed holomorphic volume form is spatially constant and common to all three energies.

For a product with a third elliptic curve, a balanced metric of the form

\[
G=\operatorname{diag}(rK_R,\rho_R),
\qquad \rho_R=\det K_R,
\qquad r=a_{R,\delta}^{-1},
\tag{10}
\]

retains those discrete symmetries. Its averaged base off-diagonal entry vanishes by either sign involution, and its two averaged base diagonal entries agree by exchange symmetry. The metric is independent of the third coordinate. These observations provide the moment structure needed for a separate full-harmonic-mean normalization.

## Scope

The geometric mechanism in (8) is the combination of cubic volume growth and a fourth-power reciprocal cutoff. It retains a nonzero Ricci-flat curvature region while making the weighted cutoff cost arbitrarily small. The exact global metric in (9) is Kähler; the balanced metric in (10) is positive and smooth, but no anomaly equation is imposed.

An unweighted gradient integral such as \(\int|dv_{R,\delta}|^2dV_{\rm TN}\) is not controlled by (8) and may grow when the floor decreases. Therefore this construction alone does not refute the signed estimate involving \(\|R_C\|_\infty E_T\), and it does not furnish an anomaly solution or a counterexample to the original uniqueness proposition.
