# Prescribed-source tubes with a variable opening

Date: 2026-11-15. The coefficient-stable curved construction in [curved fixed-source tube](curved-fixed-source-tube.md) applies to every fixed positive analytic opening function on the compact Lagrangian torus. The opening is extended pluriharmonically, so the exact source-free cancellation is retained. A parameter-dependent normal Morse map restores the universal inner operator and the fixed sonic scaling. The resulting exact prescribed-source solutions have a computable finite-part moment shift while their outer traces converge to the same singular germ.

This supplies an actual local moment parameter for the fixed geometric source, including nonconstant openings. It does not construct a compatible compact exterior. The derivation is new and awaits separate review.

## Opening theorem

Let \((S,J,\kappa)\) be the analytic Kähler surface, let \(L\) be the compact analytic Lagrangian torus or finite union of such tori used in the geometric construction, and fix an analytic source \(\Psi=\sigma\kappa^2/2\) near \(L\). Let \(w\) be the canonical potential,

\[
Dw=\frac12\kappa,
\qquad w=dw=0\text{ on }L,
\qquad D=i\partial\bar\partial.
\]

For any positive real-analytic function \(b_L\) on \(L\), take its holomorphic extension germ \(B\), and put

\[
b=\operatorname{Re}B,
\qquad q_{\varepsilon,b}=w+\varepsilon b.
\tag{1}
\]

Then \(Db=0\), \(b|_L=b_L\), and \(db|_{NL}=0\). On a sufficiently small fixed tube, \(b>0\) and

\[
Dq_{\varepsilon,b}=\kappa/2.
\tag{2}
\]

**Theorem.** There are a fixed physical tube \(U\) about \(L\), \(\varepsilon_*>0\), and \(C<\infty\), depending on the fixed source, geometry, and opening, such that for every \(0<\varepsilon\le\varepsilon_*\) there is a smooth real solution

\[
W_{\varepsilon,b}=q_{\varepsilon,b}
\exp(q_{\varepsilon,b}^2H_{\varepsilon,b})>0,
\qquad v_{\varepsilon,b}=W_{\varepsilon,b}^{-1},
\]

\[
\boxed{\quad
Dv_{\varepsilon,b}\wedge\kappa
+2(D\log v_{\varepsilon,b})^2=\Psi
\quad\text{on }U,
\quad}
\tag{3}
\]

with uniform weighted two-jet and the angular/tangential analytic state bounds of the curved theorem. The normal complex neighborhood may shrink with \(\varepsilon\). If \(\sigma|_L<0\), the construction gives

\[
\kappa-2DW_{\varepsilon,b}>0
\tag{4}
\]

on a smaller fixed real tube.

The theorem is uniform and continuous for openings in a fixed compact finite-dimensional analytic parameter family with a common positive lower bound on \(L\) and fixed analytic neighborhoods. There is no smallness requirement on \(b_L-1\). Constants and tube size may depend on that chosen opening family. The remainder of this section verifies the coefficient hypotheses of the curved theorem; it does not invoke an unstated global continuation principle.

## Reduction to the curved coefficient class

Begin in the analytic normal Morse coordinates of [curved normalized tube](curved-normalized-tube.md), with \(w=|x|^2\) and normal metric \(g_N=2I\) along \(L\). Since \(b_N|_L=0\), the fiberwise analytic Morse lemma with parameter \(\varepsilon\) gives coordinates \(z_\varepsilon\), preserving the base point \(y\), such that

\[
q_{\varepsilon,b}=\varepsilon b_L(y)+|z_\varepsilon|^2,
\qquad
z_\varepsilon(0,y)=0,
\qquad
D_xz_\varepsilon|_{x=0}=I+O(\varepsilon).
\tag{5}
\]

For example, subtract the fiber minimum \(\varepsilon b_L\), use Taylor's integral formula for its positive normal Hessian, and take the analytic positive matrix square root. This construction is global in the analytic normal frame of the torus and equivariant under the finite symmetry group.

Set \(z_\varepsilon=\sqrt{b_L(y)}\,\xi\), and write \(r=|\xi|\). Then the exact profile is

\[
\boxed{\quad q_{\varepsilon,b}=b_L(y)(\varepsilon+r^2).\quad}
\tag{6}
\]

The pulled-back normal metric on the zero section is \(2b_LI+O(\varepsilon)\). Its mixed normal–tangent block vanishes there, and away from the section the geometric discrepancy has the usual \(O(r)\) analytic bounds. Derivatives of \(b_L\) enter as fixed analytic coefficients.

In the inner scaling \(\xi=\sqrt\varepsilon X\), with tangential derivatives scaled by \(\sqrt\varepsilon\), the leading normal operator is precisely the universal operator \(\mathcal L_1\). The factor \(b_L\) in (6) cancels the inverse normal-metric factor. The leading tangential principal matrix is multiplied by the positive analytic function \(b_L\), which is allowed in the curved inner theorem. Tangential derivatives of this factor, and the tangential component of \(dq\), contribute \(O(\sqrt\varepsilon)\) coefficient errors. The \(O(\varepsilon)\) dependence of the Morse coordinate map is smaller. The exact conjugation by \(q^3\) still gives a divergence-form elliptic inner equation without a zeroth-order term, because (2) holds.

Thus the same fixed scaled inner disk \(|X|<c<1/\sqrt3\), uniformly elliptic inverse, and \(\varepsilon^2\)-small nonlinear contraction apply. The angular complex-rotation coercivity condition retains its leading factor \(1-3c^2-4c^2\sinh^2(\operatorname{Im}\theta)\); positive bounded factors depending on \(b_L\) and the \(O(\sqrt\varepsilon)\) corrections do not remove its strict margin. All physical tangential analytic widths are chosen after the fixed opening family.

One radial identity requires care. Since

\[
dq=2b_Lr\,dr+(\varepsilon+r^2)db_L,
\]

it is not generally parallel to \(dr\). The collinearity identity for the unit opening is therefore replaced by an estimate from the invariant principal tensor

\[
\mathsf P_q=(q-|dq|_{g/2}^2)(g/2)^{-1}
+\nabla_{g/2}q\otimes\nabla_{g/2}q
+J\nabla_{g/2}q\otimes J\nabla_{g/2}q.
\]

The zero-section metric above and (6) give

\[
\mathsf P_q(dr,dr)
=(\varepsilon+r^2)\,[1+O(r+\varepsilon)].
\tag{7}
\]

The tangential part of \(dq\) contributes only \(O((\varepsilon+r^2)^2)\). The complex Hessian contribution of any one real second derivative \(H_{rr}\) has rank one, so the full determinant equation remains affine in that derivative. Its nonlinear relative coefficient error is \(O(q^2J_q(H))\). Equation (7) therefore gives a positive radial denominator on the inner–outer bridge, with the same finite angular action as in the curved proof.

On \(r\ge\sqrt\varepsilon\), the normalized normal part is the universal damped radial operator. The remaining linear geometric coefficients are \(O(r)\), with constants depending on \(b_L\); terms such as \(\varepsilon/r\) are bounded by \(r\), and an \(O(\varepsilon)\) metric correction is bounded by \(r^2\). The horizontal principal part is \(r^2\) times an analytic matrix, including the positive factor \(b_L\). Connection, measure, and frame derivatives have the same integrable weighted orders as in [curved torus analytic energy](curved-torus-analytic-energy.md). The exact cancellation and weighted nonlinear remainder remain valid because of (2) and \(|dq|^2\le Cq\). In particular the nonlinear error is still \(q^2\), or \(O(r^4)\), times an analytic weighted-jet expression.

These are exactly the inner, bridge, and exterior coefficient hypotheses of the curved existence proof. They supply (3). For negative source, its leading profile in these coordinates is

\[
H_{\rm lead}
=\frac{\sigma|_L\circ\pi}{3}
\left(1-\frac{(1+c^2)^3\varepsilon^3b_L^3}{q^3}\right).
\tag{8}
\]

The bounded correction has weighted size \(O(\sqrt q)\). The normal-constant term in \(q^3H_{\rm lead}\) has second derivative \(O(\varepsilon^3)\); the other terms yield

\[
\kappa-2DW_{\varepsilon,b}
=-(\sigma|_L\circ\pi)q^2\kappa
-4(\sigma|_L\circ\pi)q\,i\partial q\wedge\bar\partial q
+O(q^{5/2}),
\]

proving (4).

Finally, the parameter Morse maps are \(F_\varepsilon=F_0+O(\varepsilon)\), uniformly on fixed smaller coordinate tubes. The radii in (6) are comparable to physical normal radius because \(b_L\) is bounded above and below. Their images therefore contain one fixed physical tube. Restricting all solutions to that tube avoids an implicit parameter-dependent matching domain. The same reasoning is uniform on a compact opening-parameter set. The inner contraction and radial continuation also give continuous dependence on that parameter for each positive \(\varepsilon\).

## The same singular limit for every opening

Let \(H_0\) be the unique normalized singular correction for \(w\) and \(\Psi\) from [singular source](singular-source.md). It is independent of the opening, since every profile (1) has the same zero-parameter potential \(w\). Consider the approximate regularization

\[
\overline W_{\varepsilon,b}
=q_{\varepsilon,b}\exp(q_{\varepsilon,b}^2H_0).
\tag{9}
\]

The pole-cancellation formula is jointly analytic in \(q\), \(dq\), the metric, and \(H_0\). As \(q_{\varepsilon,b}-w=\varepsilon b\), its source differs from \(\Psi\) by \(O(\varepsilon)\) on a common complex neighborhood, uniformly for a compact opening family.

Compare the actual correction with \(H_0\) using the same opened operator. Reserve fixed angular and tangential strip margins. Averaged linearization of the solved radial equation retains the \(O(r)\) geometric and \(O(r^4)\) nonlinear coefficient orders, including the transverse derivatives required for its weighted-state energy. The difference source is \(O(\varepsilon)\). With decreasing radii absorbing the one-derivative analytic costs and \(R\) chosen small, the amplitude inequality has the form

\[
\frac{dN_\Delta}{d\log(r/\sqrt\varepsilon)}
\le-\eta N_\Delta+C\varepsilon,
\qquad \eta>0.
\]

The initial weighted state at \(r=\sqrt\varepsilon\) is uniformly bounded. Hence

\[
\boxed{\quad
N_\Delta(r)\le C\left[
\left(\frac{\sqrt\varepsilon}{r}\right)^\eta+\varepsilon\right].
\quad}
\tag{10}
\]

This is the forced difference estimate, rather than an inference from existence or boundedness alone. It proves convergence to \(H_0\) on every closed annulus, and convergence of the fixed-radius Cauchy data to those of the same singular solution for all openings.

The inverse difference between the actual solution and (9) is bounded by \(Cq|H_{\varepsilon,b}-H_0|\). The inner disk contributes \(O(\varepsilon^2)\) to any fixed smooth tested moment; on the exterior, (10) gives an \(O(\varepsilon^\beta)\) bound for some \(\beta>0\), as in [fixed-source normalization](fixed-source-normalization.md). Thus the regular part of the inverse has the same integrated limit for every opening.

## An exact finite-part parameter

For a fixed smooth test \(F\), let

\[
A_F=2\pi\int_LF|_L\,dA_\kappa,
\]

and let \(B_{F,U}\) be the finite part on the fixed tube \(U\) for unit opening and the source-determined singular correction. The normal integral and (10) give

\[
\boxed{\quad
\int_UFv_{\varepsilon,b}\,dV_\kappa
=A_F\log(1/\varepsilon)+B_{F,U}
-2\pi\int_LF|_L\log b_L\,dA_\kappa
+O(\varepsilon^\beta).
\quad}
\tag{11}
\]

The estimate is uniform on any fixed compact opening-parameter set. The coefficient follows from \(b=b_L+O(|n|^2)\) and \(w=|n|^2/2\): subtracting the unit-opening normal integral gives \(-2\pi\log b_L\). The regular inverse corrections have the common limit proved above. Shrinking \(\beta\) absorbs the profile error \(O(\varepsilon\log(1/\varepsilon))\).

Apply the Hamiltonian selection in [fixed-source normalization](fixed-source-normalization.md) to arrange

\[
\int_LF\,dA=0,
\qquad F|_L\not\equiv0,
\]

for the primitive harmonic moment of the fixed reference and selected nonreference base. Put

\[
b_{L,\lambda}=e^{\lambda F|_L},
\qquad
C_F=2\pi\int_LF^2\,dA>0.
\]

Then (11) is

\[
\int_UFv_{\varepsilon,\lambda}\,dV
=B_{F,U}-C_F\lambda+O(\varepsilon^\beta).
\tag{12}
\]

Thus this is an actual fixed-source finite-part parameter, with the base, source, and concentration surface held fixed. For any preselected finite \(\lambda\)-interval the theorem supplies a common smaller tube and uniform estimates. No single tube or uniform bounds for all \(\lambda\in\mathbb R\) are claimed.

In particular an exact tubular primitive-moment root can be obtained. Choose an interval about zero first, and then a sufficiently small physical metric tube within the common existence domain. Since the area moment vanishes, its unit-opening finite part \(B_{F,U}\) tends to zero as the tube radius tends to zero: the leading logarithmic-radius term cancels, and the remaining normal Taylor and singular-correction integrals tend to zero. Consequently the two endpoint limits in (12) have opposite signs. Continuity yields a parameter \(\lambda_\varepsilon\) making the moment exactly zero for every sufficiently small \(\varepsilon\). More precisely, whenever the interval contains \(\lambda_*=B_{F,U}/C_F\) in its interior, a root exists with

\[
\lambda_\varepsilon=\lambda_*+O(\varepsilon^\beta).
\tag{13}
\]

The parameter choice need not be unique. It does not change the prescribed source in (3).

## Compact exterior still required

The finite-part effect in (11) is order one even though every fixed-radius Cauchy trace approaches the same singular trace. This makes the opening a useful parameter for a future matching construction. It does not prove that an exterior solution accepts those Cauchy data.

If a compatible compact exterior were constructed with moment convergence to an opening-independent limit, that exterior would add one fixed constant to \(B_{F,U}\), and the same formula would control the full primitive harmonic normalization over the allowed opening interval. No such exterior family is established here. In particular, arbitrary exact fixed-source inner data or an exact tubular moment do not constitute a compact Hull–Strominger solution.
