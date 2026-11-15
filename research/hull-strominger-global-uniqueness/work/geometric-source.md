# Geometric source and local matching

The local reciprocal profiles in [reciprocal limit](reciprocal-limit.md) identify a possible concentration mechanism, but a source chosen freely on a smooth surface is not automatically the source of an allowed bundle on a K3 surface. Two restrictions are useful for the next construction attempt. These are working deductions awaiting separate review; neither decides the global research proposition.

## Analyticity of the fixed source

For the product datum, let \(\kappa\) be the Ricci-flat Kähler metric on the K3 surface and let \(h_0\) be the normalized HYM metric of the fixed stable bundle. Then

\[
\psi=\operatorname{Tr}R_\kappa^2-\operatorname{Tr}F_{h_0}^2
\]

is a real analytic top-degree form in holomorphic coordinates.

The metric \(\kappa\) is real analytic by the Kähler–Einstein regularity theorem of [DeTurck–Kazdan, Theorem 6.1](https://www.numdam.org/item/10.24033/asens.1405.pdf). To see the corresponding point for \(h_0\), work in a holomorphic bundle frame and denote its positive Hermitian matrix by \(H\). After multiplication by \(H\), the zero-slope HYM equation has principal part

\[
\kappa^{i\bar j}\partial_i\partial_{\bar j}H
=\kappa^{i\bar j}(\partial_{\bar j}H)H^{-1}(\partial_iH).
\]

This is an elliptic analytic system on the open cone of positive Hermitian matrices. Its coefficients are analytic because \(\kappa\) is analytic; the inverse-matrix operation is analytic on that cone. Analytic elliptic regularity therefore makes \(H\), and then its curvature, real analytic. The same local analytic-regularity argument is explicitly used for HYM metrics in [Chen, Lemma 2.36](https://www.math.stonybrook.edu/alumni/2019-Xuemiao-Chen.pdf), with the local HYM equation and analytic regularity theorem displayed in its proof. Here the extension from a flat analytic background to an analytic Kähler background uses the same scalar elliptic principal symbol.

Consequently, if \(\psi\) vanishes on a nonempty open subset, it vanishes identically on connected \(S\). If \(\psi\not\equiv0\), its zero set has empty interior; in particular it cannot be a nonzero smooth source with support disjoint from an open tube.

This does not say that \(\psi\equiv0\) identifies the bundle with the tangent bundle. The scalar rigidity result only needs equality of the two curvature-square representatives, regardless of whether the bundles are isomorphic.

## No exact zero-coefficient patch in a nonconstant compact solution

Write

\[
w=v^{-1},\qquad B=\kappa-2i\partial\bar\partial w.
\]

The scalar equation is exactly

\[
i\partial\bar\partial v\wedge B=\psi.
\]

Suppose a smooth positive solution for a geometric K3 datum has \(B=0\) on a nonempty open set. Then \(\psi=0\) there, so analyticity forces \(\psi\equiv0\). The compact source-free minimum principle in [the product calculation](k3-product.md) forces \(v\) to be constant everywhere. But then \(B=\kappa>0\), contradicting \(B=0\) on that open set.

Thus **no smooth positive compact solution for an allowed product datum can have \(B=0\) on an open set**, including the source-free datum. The local models with \(D w=\kappa/2\) cannot occur as an exactly preserved open patch of such a solution. A construction would need a correction even inside the concentrating region.

This leaves open asymptotic degeneration \(B_j\to0\), vanishing on a lower-dimensional subset, and singular reciprocal limits. The small term \(w^3\psi\) in the reciprocal equation is compatible with a source-free leading profile even when \(\psi\) never vanishes on the chosen patch.

## Positive closed limits do not force a complex concentration surface

There is also a limitation to a proposed global current argument. For the normalized product ansatz

\[
\omega=f\kappa+\omega_C,
\]

the balanced form is, up to a fixed positive factor,

\[
\Psi=\|\Omega\|_\omega\omega^2
=f\kappa^2+2\kappa\wedge\omega_C.
\]

The varying summand is top degree on the real four-dimensional base. Its closure is automatic for every smooth \(f\), and remains automatic for a measure limit. If the probability measures proportional to \(f_j\kappa^2\) concentrate on a totally real surface \(L\subset S\), their pullbacks still define positive closed \((2,2)\)-currents on \(S\times C\).

No complex-subvariety conclusion follows from closedness and positivity alone in this situation. In particular, a theorem about divisorial positive \((1,1)\)-currents cannot be applied to this varying top-degree base term. The anomaly equation or an additional quantitative estimate must supply any exclusion of this concentration.

## A fixed nonzero source still permits local concentration

The analytic-source restriction is a matching restriction, not a local mass estimate. The flat tube model can be deformed to solve a fixed nonzero analytic source exactly on a fixed neighborhood.

On \(\mathbb C^2\), take \(z_a=x_a+iy_a\), \(\kappa=i\sum_a dz_a\wedge d\bar z_a\), and

\[
s=x_1^2+x_2^2,\qquad
\psi=\sigma(s)\frac{\kappa^2}{2},
\]

where \(\sigma\) is any fixed real analytic function near zero. Seek \(v=v(s)>0\). For \(u=\log v\), the complex Hessian has eigenvalues \(u'/2\) and \(u'/2+su''\), while \(\Delta_\kappa v=v'+sv''\). Therefore the scalar equation becomes

\[
(sv')'+(s(u')^2)'=\sigma(s).
\]

Smoothness at the origin fixes the integration constant. With

\[
h(s)=\frac1s\int_0^s\sigma(t)\,dt,
\qquad h(0)=\sigma(0),
\]

the equation is

\[
v'+\frac{(v')^2}{v^2}=h(s).
\]

In the reciprocal variable this has the branch

\[
\boxed{
w_\varepsilon'(s)=\frac{1+\sqrt{1+4h(s)w_\varepsilon(s)^2}}2,
\qquad w_\varepsilon(0)=\varepsilon>0,
\qquad v_\varepsilon=w_\varepsilon^{-1}.
}
\]

Choose a fixed \(s_0>0\) sufficiently small in terms of a bound on \(h\). The analytic ODE has positive solutions on \([0,s_0]\) for every sufficiently small \(\varepsilon\), with a uniform positive lower bound on the square-root argument. Since \(w'=1+O(w^2)\), elementary ODE estimates give

\[
w_\varepsilon(s)=\varepsilon+s+O\bigl(s(\varepsilon+s)^2\bigr),
\qquad
v_\varepsilon(s)=\frac1{\varepsilon+s}+O(s),
\]

uniformly on that interval. Consequently, over a fixed tube in the two normal variables and a fixed tangential box,

\[
\int v_\varepsilon\,dV_\kappa
\asymp \log(1/\varepsilon)
\longrightarrow\infty.
\]

Every member is a smooth positive exact solution for the same local analytic \(\sigma\); the source does not vary with \(\varepsilon\). Thus a bounded nonzero source does not eliminate the local logarithmic mass mechanism.

For example, if \(\sigma\equiv\sigma_0>0\), write

\[
w=\frac{\sinh t}{2\sqrt{\sigma_0}},\qquad
t_\varepsilon=\operatorname{arsinh}(2\sqrt{\sigma_0}\varepsilon).
\]

The solution is determined implicitly by

\[
\sqrt{\sigma_0}\,s
=t-\tanh(t/2)-t_\varepsilon+\tanh(t_\varepsilon/2).
\]

At the tube center the scalar principal form is negative definite. For \(s=c\varepsilon\), its radial eigenvalue is

\[
\frac{3c-1}{\varepsilon(1+c)^2}+O(\varepsilon),
\]

while the transverse eigenvalue remains negative. Hence these forced profiles also cross a degeneracy surface near \(s=\varepsilon/3\).

This is still a local scalar model. A flat base with a freely chosen nonzero source is not an allowed compact torus datum: the permitted bundle there is flat. A K3 background is curved, and its source generally depends on all variables. The ODE family therefore establishes local persistence of the mechanism under a class of fixed sources, not a compact solution for a geometric K3 source.

If a compact matching construction retained this tube and kept the exterior contribution bounded, its normalized mean would have the form \(M_\varepsilon=C\log(1/\varepsilon)+O(1)\). Restoring the original coupling by \(\alpha'=M_\varepsilon^{-1}\) and \(f=\alpha'v_\varepsilon\) would then require

\[
\varepsilon=\exp\!\left[-\frac1{C\alpha'}+O(1)\right].
\]

This conditional scale is exponentially small in the coupling. A search restricted to power-series perturbations in \(\alpha'\) would not see such a branch. It is a consequence of the local mass asymptotic, not evidence that the compact matching exists.

## Construction requirement

A counterexample based on the local tube model would need all of the following in one fixed datum: a compact scalar solution family for the analytic geometric source, a correction to the local profile compatible with that source, smooth positivity across the changing ellipticity region, and a diverging positive mean. Varying the bundle or its source along the sequence would not negate the problem's quantifiers.

The local model establishes none of these global matching steps. The next useful calculation is a controlled expansion on the curved background with its actual fixed \(\psi\), followed by an exterior matching condition. The radial forced family above handles one local source dependence but does not supply those steps.
