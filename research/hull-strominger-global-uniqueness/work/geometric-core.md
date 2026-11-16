# A normalized Lagrangian core for an actual bundle source

Date: 2026-11-15. The negative-source neighborhood of [geometric bundle](geometric-bundle.md) and the fixed-base normalization of [finite-part normalization](finite-part-normalization.md) can be realized in one fixed datum. The Lagrangian tori and both finite-part wells can all be placed inside the prescribed negative-source neighborhoods. A variable cubic reciprocal coefficient then matches the geometric source exactly on the zero section for every positive core parameter. A stronger interpolation ideal preserves that equality during globalization and exact harmonic normalization.

This is equality on the concentration surface, together with first-jet agreement of the limiting source. It does not establish the anomaly equation on an open tube or on the compact surface. The derivation awaits separate review.

## Selection inside the negative-source neighborhood

Fix the \(\Gamma\)-linearized stable bundle \(V\) supplied by [geometric bundle](geometric-bundle.md) first. It has rank two, trivial determinant, and \(c_2(V)=24\), and is stable for all the nearby classes needed below. Its source for the Ricci-flat form \(\kappa_s\) is

\[
\Psi_s=\operatorname{Tr}R_{\kappa_s}^2-\operatorname{Tr}F_{h_s}^2
=\sigma_s\,dV_0,
\qquad
dV_0=\frac{\kappa_s^2}{2}=\frac{\bar\kappa^2}{2}.
\tag{1}
\]

The charge-one localization in that note gives an ambient negative-source neighborhood meeting \(\Sigma_0\) at a point with stabilizer \(\langle\tau_0\rangle\). After shrinking its four translates, there are an invariant neighborhood \(U\), numbers \(\beta,s_B>0\), and

\[
\sigma_s\le-\beta\quad\text{on }U,
\qquad |s|<s_B.
\tag{2}
\]

All constants here depend on the already selected smooth bundle; the bubbling sequence used to obtain it is no longer varied.

The local disk required by the Lagrangian construction exists in any prescribed open disk of \(U\cap\Sigma_0\). A quantitative way to choose it before fixing the reference parameter is to put

\[
b=\left.\partial_s^2\kappa_s\right|_{s=0,\Sigma_0}.
\]

This ambient two-form on the curve is analytic, and

\[
\int_{\Sigma_0}b=\int_{\Sigma_0}\bar\kappa>0.
\tag{3}
\]

Thus its zero set contains no open disk. Choose a smaller disk \(D\Subset U\cap\Sigma_0\), avoiding the nongeneric orbit locus, on which \(|b|\ge b_0>0\). Equality \(\kappa_s|_{\Sigma_0}=\kappa_{-s}|_{\Sigma_0}\) gives

\[
\zeta_t|_D=t b+O(t^3),
\qquad
\zeta_t=\dot\kappa_t.
\tag{4}
\]

Choose a sufficiently small fixed \(t>0\), with \(3t/2<s_B\), and fix \(\kappa_t\) as reference. Then \(|\zeta_t|\ge c_Dt\) on \(D\). Equivalently, for any one small \(t>0\), the positive curve integral of \(\zeta_t\) and analyticity already show it cannot vanish on any prescribed open curve disk.

Choose tangent circles and their center domain compactly inside \(D\), and use one normal Moser map for all of them. For sufficiently small normal radius \(\delta\), every resulting torus lies in \(U\). The limiting circle moment has \(s\)-derivative at least \(c_Dt^2\) on \([-3t/2,-t/2]\); its endpoint margins have order \(t^3\). The uniform \(C^1_s\) circle-torus error is \(O(\delta^2)\). Therefore the conservative choice

\[
\delta^2\le c t^3
\tag{5}
\]

together with the containment bound preserves the simple root. Constants can be fixed after the bundle, disk, and tangent-circle family have been chosen.

The sign-change selection of [finite-part normalization](finite-part-normalization.md) also localizes. Suppose every center/radius root had a moment function

\[
F_s=\frac{\kappa_s\wedge\zeta_t}{\kappa_t^2}
\]

that failed to take both signs inside the one selected neighborhood of its torus. It would be one-sided there. Its zero area average would force \(F_s=dF_s=0\) on that torus, regardless of which sign occurred. Every geometric derivative of the fixed-\(s\) moment would vanish, so the simple root would be independent of center and radius, hence equal to \(-t\). Those tori sweep an open set inside \(U\), forcing analytic \(F_{-t}\) to vanish identically. This contradicts \(\int_S\kappa_{-t}\wedge\zeta_t=2tV>0\).

Consequently one can fix a loop/radius choice with simple root \(s_*<0\), compact Lagrangian \(L=L_{s_*}\subset U\), and both signs of \(F_{s_*}\) occurring inside \(U\). Both finite-part bumps can therefore be supported in \(U\), away from \(L\). Freeze

\[
\kappa=\kappa_{s_*},\qquad \Psi=\Psi_{s_*}=\sigma\,dV_0.
\tag{6}
\]

The bundle, reference, nonreference base, and concentration surface are now fixed, and \(\sigma\le-\beta\) near \(L\).

## Variable cubic coefficient and the source jet

Let \(w\) be the canonical analytic germ with \(Dw=\kappa/2\), \(w=dw=0\) on \(L\), and put

\[
q=\varepsilon+w,
\qquad
K=Dq=\frac12\kappa,
\qquad
P_q=i\partial q\wedge\bar\partial q.
\]

For an analytic function \(h\), set \(W=q+q^3h+O(q^4)\), and write

\[
M_h=i(\partial q\wedge\bar\partial h+\partial h\wedge\bar\partial q).
\]

Then

\[
\kappa-2DW
=-3hq^2\kappa-12hqP_q-6q^2M_h-2q^3Dh+O(q^3).
\tag{7}
\]

If \(h|_L\le-m<0\), the first two terms are positive. Since \(|dq|^2\le Cq\) on the real tube, the derivative terms have size \(O(q^{5/2})+O(q^3)\). Thus (7) is positive on a sufficiently small uniform tube for every small \(\varepsilon>0\).

The source \(\mathcal F_\kappa(W^{-1})=D(W^{-1})\wedge(\kappa-2DW)\) remains holomorphic across the moving complex divisor by the cancellation formula in [analytic Lagrangian concentration](analytic-lagrangian.md). At the limiting real zero section its scalar density is \(3h|_L\). The cubic value

\[
h|_L=\frac13\sigma|_L
\tag{8}
\]

therefore matches the geometric source there and has the correct sign for (7).

The extension of that value matters. At \(\varepsilon=0\), the first tangential derivative of the generated density is \(3\partial_T h\), whereas its first normal derivative is \(6\partial_Nh\). This follows from the source terms \(6hK^2+6K\wedge M_h\); every other term has at least quadratic normal order. Thus taking \(h=\sigma/3\) in the ambient tube generally doubles the desired first normal derivative.

Let \(\pi\) be the analytic metric normal projection onto \(L\), chosen equivariantly. The negative analytic extension

\[
h_0=\frac{\sigma+\sigma\circ\pi}{6}
\tag{9}
\]

has the required value (8) and normal derivative \(\partial_N\sigma/6\). It matches the full first source jet on \(L\) at zero parameter.

## Exact source restriction for each positive parameter

The value on \(L\) can be matched exactly for every small parameter without solving a tangential differential equation. Set

\[
h_\varepsilon=h_0+w(r_\varepsilon\circ\pi),
\qquad
W^{\rm loc}_\varepsilon=q+q^3h_\varepsilon.
\tag{10}
\]

On \(L\), the value and differential of \(h_\varepsilon\) equal those of \(h_0\), while

\[
Dh_\varepsilon=Dh_0+r_\varepsilon K.
\tag{11}
\]

Thus only the value of \(r_\varepsilon\), not its derivatives, enters the source restriction. To see its nonsingular dependence explicitly, write on \(L\)

\[
a=h_0,
\qquad C=Dh_0+rK,
\qquad P_h=i\partial h_0\wedge\bar\partial h_0,
\qquad d=1+\varepsilon^2a.
\]

Direct differentiation gives

\[
\begin{aligned}
\mathcal F_\kappa((W^{\rm loc}_\varepsilon)^{-1})|_L
={}&\frac{6a(1+3\varepsilon^2a)}{d^2}K^2
+\frac{2\varepsilon(1+6\varepsilon^2a)}{d^2}K\wedge C
+\frac{2\varepsilon^4}{d^2}C^2\\
&-\frac{12\varepsilon^5a}{d^3}K\wedge P_h
-\frac{4\varepsilon^6}{d^3}C\wedge P_h.
\end{aligned}
\tag{12}
\]

Its density relative to \(dV_0=\kappa^2/2\) is

\[
3h_0+\varepsilon\bigl(\Lambda_\kappa Dh_0+r\bigr)+O(\varepsilon^2).
\tag{13}
\]

Since \(3h_0|_L=\sigma|_L\), the source discrepancy divided by \(\varepsilon\) extends analytically to zero. Its \(r\)-derivative there is one. The pointwise analytic implicit-function theorem gives a unique analytic family \(r_\varepsilon\), starting at \(-\Lambda_\kappa Dh_0\), such that

\[
\boxed{\quad
\mathcal F_\kappa((W^{\rm loc}_\varepsilon)^{-1})|_L
=\Psi|_L
\quad\text{for every sufficiently small }\varepsilon>0.
\quad}
\tag{14}
\]

Here restriction means ambient top-form density evaluation along \(L\), not pullback of a four-form to the two-dimensional surface. Compactness makes the parameter interval uniform, and uniqueness preserves \(\Gamma\)-invariance. Negativity of \(h_\varepsilon\) and positivity of (7) persist after shrinking the tube. At zero parameter, the added term \(wr_0\) has zero value and differential on \(L\), so the first-jet agreement obtained from (9) is retained.

## Preserving the core through global normalization

There are two minor extensions of the preceding analytic construction.

First, the variable negative cubic germ admits the required global smooth positive reference. Extend \(h_{\varepsilon=0}\) smoothly to an invariant function \(H\le-m<0\), constant outside a small tube and on both finite-part bump supports. Let \(u\) be a concave canonical cutoff with arbitrarily small maximum, and set \(W_{\rm ref}=u+u^3H\). Its coefficient is

\[
\begin{aligned}
\kappa-2DW_{\rm ref}
={}&(1+3u^2H)(\kappa-2Du)
-3u^2H\kappa-12uH\,i\partial u\wedge\bar\partial u\\
&-6u^2i(\partial u\wedge\bar\partial H+\partial H\wedge\bar\partial u)
-2u^3DH.
\end{aligned}
\tag{15}
\]

Concavity gives \(|du|^2\le Cu\). The last line is bounded by \(C(u^{5/2}+u^3)\), while the first line has the positive margin \(3mu^2\kappa\). A sufficiently small cutoff maximum therefore gives a positive coefficient off \(L\), with the exact local germ (10) at zero parameter. It is constant on the chosen well supports. The same exterior-well crossing is available.

Second, strengthen the Cartan interpolation ideal. Let \(\mathcal B_\varepsilon\) be the global principal generator for \(q=0\), and let \(\mathcal B_0\) be its zero-parameter value, locally \(w\) times a nonvanishing unit. Both divisors lie inside the canonical patch. Prescribe the multiplier of \(\mathcal B_\varepsilon\) using the local model (10), now modulo

\[
\boxed{\quad \mathcal I=(\mathcal B_\varepsilon^3\mathcal B_0^2).\quad}
\tag{16}
\]

This principal coherent ideal is supported on the union of the moving and zero-parameter divisors, where the same local model is defined. Cartan B applies exactly as before. The global-local reciprocal difference is \(q^4w^2\) times a holomorphic function. Since \(w=dw=0\) on \(L\), this difference has zero spatial two-jet there for every \(\varepsilon\). Therefore it preserves (14).

Use the same ideal for the analytic approximation of the two finite-part endpoints, their convex interpolation, and the final unit correction imposing exact normalization at fixed \(\kappa\). At the center, the approximation quotient now has denominator \(\mathcal B_0^5\); it is smooth because the reference agrees with the prescribed local model. The stronger vanishing improves the weighted positivity estimate. The inverse differences are still holomorphic across the moving divisor, so every logarithmic moment coefficient is preserved. The final finite-part derivative in direction \(F_{s_*}\) is

\[
-\int_S W_0^{-1}\mathcal B_0^5F_{s_*}^2\,dV_0<0,
\]

so the fixed-base normalization argument is unchanged.

Consequently there are global analytic positive weights with one fixed reference \(\kappa_t\), one fixed nonreference base \(\kappa\), and the actual fixed bundle \(V\), satisfying exact harmonic normalization and positive closed coefficient. Their generated sources \(\widehat\Psi_\varepsilon\) have one common analytic neighborhood and satisfy

\[
\widehat\Psi_\varepsilon|_L=\Psi|_L\quad(\varepsilon>0),
\qquad
j^1_L(\widehat\Psi_0-\Psi)=0.
\tag{17}
\]

The original logarithmic mass and fixed-base unit parameter scale \(O(\varepsilon\log(1/\varepsilon))\) remain available. The analytic endpoint replacements and corrections are global functions; their smooth precursor wells being supported in \(U\) does not make the final analytic modifications compactly supported.

Equation (17) is the achieved geometric matching. The difference \(\widehat\Psi_0-\Psi\) away from \(L\) is not controlled by this argument, and equality on an open tube is not obtained. The global source realization and exact nonlinear correction remain separate tasks.
