# Finite-part tuning and a fixed nonreference base

Date: 2026-11-15. The finite part left untuned in [analytic Lagrangian concentration](analytic-lagrangian.md) can be made exactly zero while preserving the canonical moving divisor, every logarithmic moment coefficient, and the positive closed coefficient. The initial loop and normal-circle radius can be selected so that the required moment function takes both signs. Shallow exterior wells then give opposite finite parts; divisor-preserving analytic approximation and convex interpolation attain zero.

A further small unit correction gives exact harmonic normalization for a single fixed nonreference Ricci-flat base, as well as the same fixed reference and complex structure. The generated sources converge on one common complex neighborhood to a fixed nonzero analytic source, with an exponentially small scalar residual in the inverse coupling scale. The sources still vary; neither exact fixed-source correction nor geometric bundle-source realization is proved. The derivation awaits separate review.

## Selecting a sign-changing moment

Retain the Fermat surface, the fixed reference \(\kappa_t\), the Ricci-flat family \(\kappa_s\), the group \(\Gamma\), and

\[
\zeta_t=\dot\kappa_t,
\qquad
F_s=\frac{\kappa_s\wedge\zeta_t}{\kappa_t^2},
\qquad
dV_0=\frac{\kappa_t^2}{2},
\qquad
V=\int_S\kappa_t^2.
\tag{1}
\]

This section refines the initial loop choice in [Lagrangian base](lagrangian-base.md), keeping \(\kappa_t\) fixed. Choose a coordinate disk \(D\subset\Sigma_0\) with \(|\zeta_t|\ge c_0>0\) and four disjoint orbit disks. Fix a small circle radius \(r>0\), and let

\[
\gamma_p(u)=p+r e^{iu}
\]

for centers \(p\) in a connected open coordinate ball \(P\), with all these circles contained in a compact subdisk of \(D\). Use the same analytic normal Moser map \(\Psi_s\) for all the circles. The four-component tori are

\[
L_{s,p,\delta}
=\Gamma\cdot\Psi_s\bigl(\gamma_p\times\{|v|=\delta\}\bigr).
\tag{2}
\]

For all sufficiently small positive \(\delta\), the uniform area-moment argument gives a smooth simple root \(s(p,\delta)\), with

\[
\frac{\int_{L_{s,p,\delta}}F_s\,dA_{g_s}}
{\operatorname{Area}_{g_s}(L_{s,p,\delta})}=0,
\qquad
s(p,\delta)\longrightarrow-t
\quad(\delta\downarrow0).
\tag{3}
\]

The derivative of this normalized moment with respect to \(s\) is uniformly positive near the roots. This follows from the limit

\[
\left.\partial_sF_s\right|_{s=-t,\Sigma_0}
=\frac12|\zeta_t|_{\kappa_t}^2>0
\]

and the uniform \(C^1_s\) area estimate of the circle construction.

At least one choice \((p,\delta)\) makes \(F_{s(p,\delta)}\) take both signs on \(S\). Suppose otherwise. For every negative \(s\) under consideration,

\[
\int_S\kappa_s\wedge\zeta_t
=V\left(\frac{t\sqrt{1+s^2}}{\sqrt{1+t^2}}-s\right)>0.
\tag{4}
\]

Consequently every root function in the supposition must be globally nonnegative. Its zero area moment then forces \(F_s=0\) on the entire torus. Since a smooth nonnegative function has zero differential on its zero set, \(dF_s=0\) there as well.

Differentiate the area moment at fixed \(s\) with respect to any center or radius parameter. The moving-surface term contains \(dF_s\), and the measure-variation term contains \(F_s\); both vanish. Implicit differentiation of (3), using its positive \(s\)-derivative, therefore gives

\[
ds(p,\delta)=0.
\]

On the connected parameter domain the root is constant, and its limit as \(\delta\downarrow0\) makes that constant \(-t\). Thus \(F_{-t}\) vanishes on all the tori (2). Their union contains an open subset: the translated circles sweep an open set in the base disk, and the normal circles with varying positive radius sweep a punctured normal disk, all through the same map \(\Psi_{-t}\). Real analyticity then implies \(F_{-t}\equiv0\) on the connected K3. This contradicts (4), whose value at \(-t\) is \(2tV\).

Fix one successful center and radius once and for all. Write

\[
s_*=s(p,\delta),\qquad
\kappa=\kappa_{s_*},\qquad
L=L_{s_*},\qquad
F=F_{s_*}.
\tag{5}
\]

The nearby family \(L_s\) still has a simple area-moment root at \(s_*\), and \(F\) has positive and negative open sets. Both sign sets contain points outside \(L\) with free \(\Gamma\)-orbit. This selection proves existence of a suitable geometry; sign change is not asserted for every possible earlier loop choice. The selected geometry and its canonical divisor stay fixed throughout the tuning below.

## The finite part and its sharp sign criterion

Use the jointly analytic construction of [analytic Lagrangian concentration](analytic-lagrangian.md), with principal generator \(\mathcal B(s,\varepsilon)\) and local canonical function

\[
q=w_s+\varepsilon,
\qquad Dw_s=\frac12\kappa_s.
\]

The allowed reciprocals have the common local jet

\[
W_{s,\varepsilon}=q-cq^3+O(q^4),\qquad c>0.
\tag{6}
\]

For a fixed such family, define its unnormalized primitive moment by

\[
M(s,\varepsilon)=\int_SW_{s,\varepsilon}^{-1}F_s\,dV_0.
\]

Its expansion is

\[
M(s,\varepsilon)
=A(s)\log(1/\varepsilon)+B(s)
+\varepsilon\log(1/\varepsilon)C(s)+O(\varepsilon),
\tag{7}
\]

where

\[
A(s)=2\pi\int_{L_s}F_s\,dA_{g_s},
\qquad A(s_*)=0,\qquad A'(s_*)>0.
\]

Changing the multiplier of \(\mathcal B\) by \(\exp(\mathcal B^3P)\) changes the inverse by a function holomorphic across the full moving divisor. Its integrated moment changes by an analytic function of \((s,\varepsilon)\). Hence every logarithmic coefficient, including \(A\) and \(C\), remains fixed. The finite part can change.

For a nonzero moment function with zero area mean on \(L\), sign change is necessary for a zero finite part. Indeed, if \(F\ge0\), then \(F=dF=0\) on \(L\), so \(F=O(\operatorname{dist}^2)\). Since \(W_{s_*,0}\) is comparable to \(\operatorname{dist}^2\), the quotient \(F/W_{s_*,0}\) is integrable and

\[
B(s_*)=\int_S\frac{F}{W_{s_*,0}}\,dV_0>0.
\tag{8}
\]

The same argument gives a negative finite part if \(F\le0\) and is not zero. This obstruction does not need the positive closed-coefficient condition. The remaining argument proves that sign change is sufficient within that condition and the fixed divisor jets.

## Exterior wells with opposite finite parts

Choose invariant smooth functions \(\chi_\pm\), with \(0\le\chi_\pm\le1\), supported in disjoint invariant open sets outside \(L\), such that

\[
\pm F\ge m_\pm>0\quad\text{on }\operatorname{supp}\chi_\pm,
\qquad
\chi_\pm=1\text{ on compact sets }K_\pm
\]

of positive volume. They can be constructed on disjoint small balls about free orbit points and averaged over their disjoint translates.

The canonical concave cutoff can have an arbitrarily small exterior constant. Choose such an extension \(u\) of \(w_{s_*}\), with its nonconstant region disjoint from both bump supports, and put

\[
W_{\rm ref}=u-cu^3.
\]

It has the exact canonical cubic germ near \(L\), is positive off \(L\), and satisfies

\[
\kappa-2DW_{\rm ref}\ge3cu^2\kappa.
\tag{9}
\]

Write its exterior constant as \(h>0\). Take it small enough that

\[
2h|D\chi_\pm|\le\frac12\kappa.
\]

For \(0<\tau<h\), define

\[
W_{\pm,\tau}=W_{\rm ref}-(h-\tau)\chi_\pm.
\tag{10}
\]

These functions retain the original germ near \(L\), remain positive elsewhere, and equal \(\tau\) on \(K_\pm\). Their finite parts use the common canonical regularization near \(L\); for example, replace \(u-cu^3\) by \((u+\varepsilon)-c(u+\varepsilon)^3\) and leave the bump term fixed. Any smooth continuation away from the surface with the same zero-parameter value gives the same finite part. On the corresponding support,

\[
\kappa-2DW_{\pm,\tau}
=\kappa+2(h-\tau)D\chi_\pm\ge\frac12\kappa.
\tag{11}
\]

Outside that support, (9) remains valid. Thus each finite \(\tau>0\) is an admissible smooth endpoint at zero core parameter.

The finite-part change is an ordinary integral supported away from the singular surface:

\[
B_{\pm,\tau}-B_{\rm ref}
=\int_SF\left(\frac1{W_{\pm,\tau}}-\frac1{W_{\rm ref}}\right)dV_0.
\tag{12}
\]

All contributions on the support have the selected sign. In particular,

\[
\begin{aligned}
B_{+,\tau}-B_{\rm ref}
&\ge m_+\operatorname{Vol}_0(K_+)(\tau^{-1}-h^{-1})\longrightarrow+\infty,\\
B_{-,\tau}-B_{\rm ref}
&\le-m_-\operatorname{Vol}_0(K_-)(\tau^{-1}-h^{-1})\longrightarrow-\infty.
\end{aligned}
\tag{13}
\]

Choose two finite values \(\tau_+,\tau_-\) giving strict opposite signs. The construction uses only these finite endpoints. No uniform analytic neighborhood as the auxiliary well depth tends to zero is required, and no additional zero surface occurs at either chosen endpoint.

## Analytic endpoints and an attained zero

Use the same principal generator \(\mathcal B\), the same initial interpolated multiplier, and the same cubic jet (6) for both endpoints. The quotient-approximation argument in [analytic Lagrangian concentration](analytic-lagrangian.md) applies separately to the smooth references (10). It produces jointly analytic families

\[
W_\pm=\mathcal B e^{G_\pm}
\tag{14}
\]

with real invariant multipliers, positive closed coefficient, and the required opposite finite-part signs at \((s_*,0)\).

For completeness, the approximation preserves the finite part as well as positivity. At the center it has the form

\[
W_\pm=W_{\pm,\tau_\pm}\exp(\mathcal B_*^3E_\pm),
\qquad \|E_\pm\|_{C^2}\longrightarrow0.
\]

Near \(L\), the inverse difference is \(O(\|E_\pm\|_{C^2}w_{s_*}^2)\), hence integrable with vanishing integral as the approximation improves. On the compact complement, the two fixed positive well depths give ordinary uniform estimates. Thus the finite-part signs in (13) survive sufficiently accurate approximation. The weighted \(C^2\) estimate in the preceding note preserves (9) near the original surface and the strict exterior margins (11).

Convexly interpolate the analytic reciprocals:

\[
W_\lambda=(1-\lambda)W_-+\lambda W_+,
\qquad 0\le\lambda\le1.
\tag{15}
\]

The closed coefficient is the same convex combination of the positive endpoint coefficients. The local jet (6) is unchanged. Moreover

\[
W_\lambda
=\mathcal B\bigl((1-\lambda)e^{G_-}+\lambda e^{G_+}\bigr).
\tag{16}
\]

The bracket is uniformly positive on the compact real slice, including \(L\), for \(\lambda\in[0,1]\). After shrinking one complexification neighborhood and the \((s,\varepsilon)\) disks, it is nowhere zero for this entire interpolation. Thus the full complex zero divisor remains exactly that of \(\mathcal B\), and the pole-cancellation proof gives a common analytic neighborhood for all generated sources.

The difference between any two inverses in (15) is holomorphic across the divisor: (6) makes it \(O(q^2)\) there. Consequently the moment differences are jointly analytic in the ordinary parameters, and all logarithmic coefficients in (7) are identical along the interpolation. In particular the finite part \(B_\lambda(s_*)\) is continuous. Its endpoint signs are strict and opposite, so some \(\lambda_*\in(0,1)\) satisfies

\[
\boxed{\quad B_{\lambda_*}(s_*)=0.\quad}
\tag{17}
\]

This is an attained zero inside the positive analytic construction. The final reciprocal still has only the selected Lagrangian zero surface at \(\varepsilon=0\). Fix \(\lambda_*\) from now on and denote its family by \(\widehat W_{s,\varepsilon}\).

If normalization is imposed by moving the base as in the preceding note, (17) improves its displacement to

\[
s_\varepsilon-s_*
=-\frac{C(s_*)}{A'(s_*)}\,\varepsilon
+O\!\left(\frac{\varepsilon}{\log(1/\varepsilon)}\right).
\tag{18}
\]

There is a stronger way to impose normalization while keeping the base fixed.

## Exact normalization at one fixed base

Fix the single nonreference base \(\kappa=\kappa_{s_*}\) and its function \(F\) in (5). Introduce a fresh small real parameter \(\mu\) by

\[
\widetilde W_{\varepsilon,\mu}
=\widehat W_{s_*,\varepsilon}
\exp\bigl(\mu\mathcal B(s_*,\varepsilon)^3F\bigr).
\tag{19}
\]

It preserves the canonical moving divisor and all logarithmic coefficients. For sufficiently small \(|\mu|\), the positive closed coefficient persists: the cubic jet controls a uniform inner tube, and strict positivity at \(\mu=0\) controls the exterior compact set. The source remains jointly holomorphic in the spatial variables, \(\varepsilon\), and \(\mu\) on a common neighborhood.

Let

\[
m(\varepsilon,\mu)
=\int_S\widetilde W_{\varepsilon,\mu}^{-1}F\,dV_0.
\]

The tuned finite part and zero leading area moment give

\[
m(\varepsilon,0)
=C(s_*)\varepsilon\log(1/\varepsilon)+O(\varepsilon).
\tag{20}
\]

The derivative in the unit parameter has the nonzero limit

\[
\partial_\mu m(\varepsilon,\mu)\longrightarrow-D_*,
\qquad
D_*=
\int_S\widehat W_{s_*,0}^{-1}\mathcal B_*^3F^2\,dV_0>0
\tag{21}
\]

as \((\varepsilon,\mu)\to(0,0)\). The integrand extends analytically across \(L\). In fact this derivative is jointly analytic through \(\varepsilon=0\), because the factor \(\mathcal B^3\) cancels the reciprocal pole.

The scalar parameter implicit-function argument therefore gives a unique small choice

\[
\mu_\varepsilon
=\frac{C(s_*)}{D_*}\,
\varepsilon\log(1/\varepsilon)+O(\varepsilon),
\qquad
m(\varepsilon,\mu_\varepsilon)=0.
\tag{22}
\]

Only continuity at the endpoint and the nonzero \(\mu\)-derivative are needed; the branch is smooth for positive \(\varepsilon\). No analyticity of \(\mu_\varepsilon\) at zero is asserted.

Define

\[
v_\varepsilon=\widetilde W_{\varepsilon,\mu_\varepsilon}^{-1},
\qquad
J_\varepsilon=\frac1V\int_Sv_\varepsilon\kappa\wedge\kappa_t,
\qquad
\alpha'_\varepsilon=J_\varepsilon^{-1},
\qquad
a_\varepsilon=\alpha'_\varepsilon v_\varepsilon.
\tag{23}
\]

The trace normalization is exact, (22) is the sole invariant primitive moment, and group averaging supplies every other primitive moment. Thus

\[
\boxed{\quad
H_{\kappa_t}(a_\varepsilon\kappa)=\kappa_t,
\qquad
\kappa^2=\kappa_t^2,
\qquad
\kappa\ne\kappa_t,
\qquad
\kappa-2D\!\left(\frac{\alpha'_\varepsilon}{a_\varepsilon}\right)>0.
\quad}
\tag{24}
\]

Both the reference and the nonreference base are fixed throughout this family. The weights are positive and real analytic. Their reciprocal limit is \(\widehat W_{s_*,0}\), with exactly the fixed compact Lagrangian Morse–Bott zero surface \(L\).

## The fixed-limit scalar residual

Let \(\mathcal S(\varepsilon,\mu)\) denote the exact generated source of \(\widetilde W_{\varepsilon,\mu}^{-1}\) for the fixed operator

\[
\mathcal F_\kappa(v)=Dv\wedge\kappa+2(D\log v)^2.
\]

The divisor cancellation proves joint holomorphy and uniform boundedness on one fixed smaller complexification neighborhood \(U'\). Put

\[
\mathcal S_0=\mathcal S(0,0).
\]

It is a fixed analytic four-form with integral zero. Its density relative to \(\kappa^2/2\) equals \(-3c\) along \(L\), so it is nonzero. Joint analytic estimates and (22) give the precise fixed-limit residual

\[
\boxed{\quad
\|\mathcal F_\kappa(v_\varepsilon)-\mathcal S_0\|_{U'}
=O\bigl(\varepsilon\log(1/\varepsilon)\bigr).
\quad}
\tag{25}
\]

The norm can be taken on the holomorphic source density relative to the fixed nonvanishing volume form. The same statement holds on a smaller neighborhood with any fixed number of derivatives by Cauchy estimates.

If

\[
\Lambda=\frac{4\pi}{V}
\int_L\frac{\kappa\wedge\kappa_t}{\kappa_t^2}\,dA_g>0,
\]

then the trace mass satisfies

\[
J_\varepsilon=\Lambda\log(1/\varepsilon)+O(1).
\]

Thus (25) is also

\[
O\!\left((\alpha'_\varepsilon)^{-1}
\exp\left[-\frac1{\Lambda\alpha'_\varepsilon}\right]\right).
\tag{26}
\]

This is an approximate solution for the one fixed, freely generated source \(\mathcal S_0\), with a fixed base and exact harmonic normalization. The exact equation solved by each member still has source \(\mathcal S(\varepsilon,\mu_\varepsilon)\). No correction making that source exactly \(\mathcal S_0\) is constructed.

No identification of \(\mathcal S_0\), or of the varying exact sources, with the curvature difference dictated by an allowed fixed stable bundle has been made. The remaining tasks are geometric source realization and exact fixed-source correction. The finite-part obstruction and the associated normalization drift no longer prevent pursuing those tasks in this selected fixed-reference, fixed-base geometry.
