# Canonical reciprocal tube around a compact Lagrangian

Date: 2026-11-15. The source-free reciprocal core can be constructed on one fixed neighborhood of an entire compact real-analytic Lagrangian surface in a real-analytic Kähler surface. The local potentials glue uniquely; there is no monodromy obstruction. The inverse mass has an explicit logarithmic coefficient. This removes a geometric uncertainty in [reciprocal limit](reciprocal-limit.md), but does not correct the core to a nonzero geometric source or solve the compact anomaly equation. The derivation awaits separate review.

## Canonical potential germ

Let \((S,J,\kappa)\) be a real-analytic Kähler surface and let \(L\subset S\) be a compact embedded real-analytic Lagrangian surface. Use \(D=i\partial\bar\partial\) and the Riemannian convention \(g(\cdot,\cdot)=\kappa(\cdot,J\cdot)\), so \(dV_g=\kappa^2/2\).

There is a unique real-analytic function germ \(w\) along \(L\) such that

\[
\boxed{\quad Dw=\frac12\kappa,\qquad w|_L=0,\qquad dw|_L=0.\quad}
\tag{1}
\]

To construct it locally, choose an analytic Kähler potential \(p\) with \(Dp=\kappa/2\). The complex one-form \(2\partial p\) restricts to a closed real-analytic form on \(L\), because

\[
d(2\partial p)=2iDp=i\kappa
\]

and \(\kappa|_{TL}=0\). On a simply connected patch of \(L\), take a complex-valued primitive \(F_L\). A real-analytic function on a real-analytic maximally totally real submanifold has a unique local holomorphic extension \(F\). This follows directly by complexifying local real-analytic coordinates on the submanifold: their complexification is a local holomorphic coordinate map because total reality makes its complex derivative invertible.

The covectors \(dF\) and \(2\partial p\) agree on \(TL\); both are complex linear, so they agree on the ambient tangent space at points of \(L\). Also \(d\operatorname{Re}F_L=d(p|_L)\). Choose the real integration constant so that \(\operatorname{Re}F_L=p|_L\). Then

\[
w=p-\operatorname{Re}F
\]

satisfies (1) on that patch.

For uniqueness, the difference of two such potentials is real analytic and pluriharmonic. Locally write it as \(\operatorname{Re}H\) for a holomorphic function \(H\). Its zero differential along \(L\) implies \(dH=0\) there. The holomorphic identity theorem on a maximally totally real analytic submanifold gives \(dH=0\) on a neighborhood. Its real constant is zero because the difference vanishes on \(L\).

Thus local potentials agree as germs on every overlap along \(L\). They glue to a unique germ along the whole surface. Compactness supplies a finite cover and a common open neighborhood representing that germ. The primitives \(F_L\) need not individually extend around a loop: the uniquely normalized real potentials already agree on overlaps, which is the relevant gluing statement.

## Quadratic normal minimum

Since \(dw=0\) on \(L\), differentiating that identity in a tangent direction shows that the real Hessian of \(w\) vanishes whenever one of its arguments is tangent to \(L\). Along \(L\), the Kähler identity for a real function at a critical point is

\[
Dw(X,JX)
=\frac12\left(\nabla^2w(X,X)+\nabla^2w(JX,JX)\right).
\]

For tangent \(X\), equation (1) therefore gives

\[
\nabla^2w(JX,JX)=g(X,X).
\]

The Lagrangian condition identifies \(JTL\) with the full normal bundle. Polarization shows that the normal Hessian is exactly the normal metric. In Riemannian normal coordinates \(n\in N_pL\),

\[
\boxed{\quad
w(\exp_p n)=\frac12|n|_g^2+O(|n|_g^3).
\quad}
\tag{2}
\]

The remainder is uniform over compact \(L\). After shrinking to a fixed tubular neighborhood \(U\), the function is nonnegative, vanishes exactly on \(L\), and has a nondegenerate quadratic minimum in every normal fiber. In particular \(c|n|^2\leq w\leq C|n|^2\) there.

## Exact source-free family on a fixed tube

For every \(\varepsilon>0\), set

\[
v_\varepsilon=(\varepsilon+w)^{-1}.
\]

The closed-coefficient scalar identity is

\[
Dv\wedge\kappa+2(D\log v)^2
=Dv\wedge\bigl(\kappa-2D(v^{-1})\bigr).
\]

By (1), its right side vanishes for \(v_\varepsilon\). Hence

\[
\boxed{\quad
Dv_\varepsilon\wedge\kappa
+2(D\log v_\varepsilon)^2=0
\quad\text{on the same fixed }U\text{ for every }\varepsilon>0.
\quad}
\tag{3}
\]

These are smooth positive functions on the tube, including its zero section. Their tangential dependence and the curvature of \(\kappa\) are retained exactly. No flat normal bundle, product coordinate system, minimality, or special Lagrangian assumption is required beyond the stated real-analytic Lagrangian hypotheses.

## Exact logarithmic coefficient

Choose \(U\) to be a sufficiently small fixed normal disk bundle. Its volume density in tubular coordinates is

\[
dV_g=(1+O(|n|))\,d^2n\,dA_g(p).
\]

Using (2), replacing \(w\) by \(|n|^2/2\) changes the inverse integral by a bounded quantity independent of \(\varepsilon\). Indeed the error is bounded fiberwise by a constant times

\[
\int_0^{r_0}\frac{r^4}{(\varepsilon+r^2)^2}\,dr=O(1).
\]

The volume-density error is similarly bounded by \(C\int_0^{r_0}r^2/(\varepsilon+r^2)\,dr\). The leading normal integral is

\[
\int_{|n|<r_0}\frac{d^2n}{\varepsilon+|n|^2/2}
=2\pi\log\frac{\varepsilon+r_0^2/2}{\varepsilon}.
\]

Consequently

\[
\boxed{\quad
\int_Uv_\varepsilon\,\frac{\kappa^2}{2}
=2\pi\operatorname{Area}_g(L)\log(1/\varepsilon)+O(1).
\quad}
\tag{4}
\]

For a disconnected compact Lagrangian, the coefficient is the sum of the component areas. The formula concerns the unnormalized Riemannian volume; normalized means acquire the corresponding fixed total-volume factor.

## Symmetry and geometric scope

Uniqueness makes the potential natural under every local holomorphic isometry preserving \(L\). It is also invariant under an antiholomorphic isometry preserving \(L\): for such a map \(\tau\), \(D(w\circ\tau)=-\tau^*Dw\), while \(\tau^*\kappa=-\kappa\), so (1) is preserved. This can be used with real loci in a fixed complex structure.

The rotated Fermat K3 examples in [base class](base-class.md) supply actual compact real-analytic Lagrangians to which this construction applies. It settles the existence of a global tubular source-free core around those surfaces. It does not rotate a varying Ricci-flat family while keeping its complex structure fixed, and it does not establish harmonic normalization of a compact extension.

For a nonzero geometric K3 source, analyticity prevents an exact source-free open patch in a compact solution, as shown in [geometric source](geometric-source.md). Thus (3) can only be a leading model requiring a source correction throughout the tube. The local tangential resonance and the global exterior matching questions remain. Neither the canonical germ nor its logarithmic mass proves the existence of a compact branch for one fixed geometric source.
