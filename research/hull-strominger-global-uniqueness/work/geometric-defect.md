# Geometric anomaly defect of a normalized concentrating family

Date: 2026-11-15. The analytic reciprocal construction gives remote approximate metrics for one actual fixed standard-embedding datum. Balance, HYM, determinant normalization, and the linear harmonic condition hold exactly. The anomaly defect tends to zero in every fixed background smooth norm, at the precise order of the coupling, while the metric collapses and develops an exponentially large peak. Its dimensionless intrinsic anomaly defect stays bounded away from zero. Thus these are not near-solutions in an intrinsic rescaled sense, and are not counterexamples to uniqueness. The derivation awaits separate review.

## One fixed allowed datum

Use the Fermat K3, the fixed reference \(\kappa_t\), and the analytic family from [analytic Lagrangian concentration](analytic-lagrangian.md). Its notation gives

\[
\kappa_{s_\varepsilon}^2=\kappa_t^2,
\quad s_\varepsilon\longrightarrow s_*<0<t,
\quad v_\varepsilon=W_{s_\varepsilon,\varepsilon}^{-1},
\quad a_\varepsilon=\alpha'_\varepsilon v_\varepsilon,
\]

\[
H_{\kappa_t}(a_\varepsilon\kappa_{s_\varepsilon})=\kappa_t,
\qquad
\alpha'_\varepsilon\log(1/\varepsilon)\longrightarrow A_*>0.
\tag{1}
\]

Fix an elliptic curve \(C\), its flat form \(E_C\), and a constant \(c_0>0\). On the fixed product \(X=S\times C\), take

\[
\omega_0=\kappa_t+c_0E_C,
\qquad E=\pi_S^*T^{1,0}S.
\]

Fix the product holomorphic volume form and the determinant section induced by the K3 holomorphic two-form. The reference tangent metric of \(\kappa_t\), adjusted by a constant to normalize its determinant, gives \(h_0\). Its irreducible \(\mathrm{SU}(2)\) connection is HYM on the product, so \(E\) is stable for the reference class. The equality \(c_2(E)=c_2(TX)\) holds in integral cohomology. This is one allowed datum, fixed before \(\varepsilon\) varies.

Define

\[
\omega_\varepsilon=a_\varepsilon\kappa_{s_\varepsilon}+c_0E_C,
\qquad
h_\varepsilon=h_{\kappa_{s_\varepsilon}},
\tag{2}
\]

where the latter is the determinant-normalized base tangent metric, pulled back to \(X\). These metrics are positive and spatially real analytic. Since the base volumes agree, the determinant normalization uses one constant convention throughout.

The product calculation gives exactly

\[
d(\|\Omega\|_{\omega_\varepsilon}\omega_\varepsilon^2)=0,
\qquad F_{h_\varepsilon}\wedge\omega_\varepsilon^2=0,
\qquad |s|_{\det h_\varepsilon}=1,
\qquad H_{\omega_0}\omega_\varepsilon=\omega_0.
\tag{3}
\]

The last condition is the harmonic normalization equivalent to the corrected Aeppli condition on actual solutions. Since these metrics fail anomaly, no Aeppli class of the curvature-corrected expression is asserted. The canonical pluriclosed projection \(\omega_\varepsilon-B_0D\omega_\varepsilon\) does have the reference Aeppli class.

## Exact anomaly defect

Put \(D=i\partial\bar\partial\), \(\kappa=\kappa_{s_\varepsilon}\), and define the full form defect

\[
\mathcal A_\varepsilon
=D\omega_\varepsilon
-\alpha'_\varepsilon
\left(\operatorname{Tr}R_{\omega_\varepsilon}^2
-\operatorname{Tr}F_{h_\varepsilon}^2\right).
\tag{4}
\]

The tangent Chern connection has base block \(R_\kappa-\partial\bar\partial\log a_\varepsilon I_2\) and a flat fiber block. Ricci flatness gives \(\operatorname{Tr}R_\kappa=0\), while \(F_{h_\varepsilon}=R_\kappa\) up to the fixed bundle identification. Thus

\[
\operatorname{Tr}R_{\omega_\varepsilon}^2
-\operatorname{Tr}F_{h_\varepsilon}^2
=-2(D\log a_\varepsilon)^2.
\]

Since the coupling is spatially constant and \(a_\varepsilon=\alpha'_\varepsilon v_\varepsilon\),

\[
\boxed{\quad
\mathcal A_\varepsilon
=\alpha'_\varepsilon
\left(Dv_\varepsilon\wedge\kappa
+2(D\log v_\varepsilon)^2\right)
=\alpha'_\varepsilon\mathcal S(s_\varepsilon,\varepsilon).
\quad}
\tag{5}
\]

The last source is the generated analytic source in [analytic Lagrangian concentration](analytic-lagrangian.md), not a bundle source. It converges on a common complexification neighborhood to a nonzero form \(\mathcal S(s_*,0)\). Its density relative to \(\kappa_t^2/2\) equals \(-3c\) on the limiting Lagrangian surface, with \(c>0\) fixed in that construction.

Consequently, for every fixed nonnegative integer \(k\),

\[
\|\mathcal A_\varepsilon\|_{C^k(\omega_0)}
\leq C_k\alpha'_\varepsilon,
\qquad
\|\mathcal A_\varepsilon\|_{C^0(\omega_0)}
\geq c_1\alpha'_\varepsilon
\tag{6}
\]

for all sufficiently small positive \(\varepsilon\). The lower bound follows from the nonzero limiting density. Thus the residual is of order \(\alpha'\), not \(o(\alpha')\). No solve or inverse estimate is used to turn it into zero.

## Metric escape

On the concentrating surface \(L_{s_\varepsilon}\), the defining jet is

\[
W_{s,\varepsilon}=q-cq^3+O(q^4),
\qquad q=\varepsilon+w_s,
\qquad w_s=dw_s=0\text{ on }L_s.
\]

Therefore \(W_{s_\varepsilon,\varepsilon}=\varepsilon(1+O(\varepsilon^2))\) there. Its global maximum converges to a positive finite number. Since the smooth base family is uniformly equivalent to \(\kappa_t\),

\[
\boxed{\quad
\max_S a_\varepsilon\asymp
\frac{\alpha'_\varepsilon}{\varepsilon}\longrightarrow\infty,
\qquad
\min_S a_\varepsilon\asymp\alpha'_\varepsilon\longrightarrow0.
\quad}
\tag{7}
\]

The same upper order for the maximum follows from the uniformly positive local unit \(W/q\), the Morse–Bott lower bound for \(w_s\), and the positive exterior lower bound. Relation (1) makes the peak exponential in the inverse coupling at leading order. In particular the family does not enter any fixed neighborhood of the reference metric despite (6).

## Intrinsic curvature and residual scale

Let \(M_\varepsilon=\|R_{\omega_\varepsilon}\|_{L^\infty(\omega_\varepsilon)}\). The intrinsic curvature is of order the inverse coupling:

\[
1-o(1)\leq\alpha'_\varepsilon M_\varepsilon\leq C.
\tag{8}
\]

For the lower bound, evaluate on \(L_{s_\varepsilon}\). Multiplying the base curvature block by \(W=W_{s_\varepsilon,\varepsilon}\) accounts for the base-form metric rescaling and multiplication by \(\alpha'\). At that surface,

\[
W\,\partial\bar\partial\log W
=\partial\bar\partial W
-W^{-1}\partial W\wedge\bar\partial W
\longrightarrow-\frac i2\kappa_{s_*}.
\]

The background term \(WR_\kappa\) tends to zero. In the complex exterior norm used throughout the curvature notes, the squared norm of \((\kappa/2)I_2\) is one. Thus \(\alpha'|R_{\omega_\varepsilon}|\to1\) uniformly on these surfaces. The gauge curvature instead obeys \(\alpha'|F_{h_\varepsilon}|=W|R_\kappa|\to0\) there.

For the upper bound, \(W\), \(DW\), and the base curvatures are uniformly bounded. Near the surface \(|dW|^2\leq CW\); away from it the denominator has a positive lower bound. The same displayed identity therefore bounds the rescaled curvature uniformly on all of \(S\).

Write \(\mathcal S(s_\varepsilon,\varepsilon)=\sigma_\varepsilon\kappa^2/2\). Because the defect is a base top-degree form, its intrinsic norm has the exact scaling

\[
\boxed{\quad
\alpha'_\varepsilon
\|\mathcal A_\varepsilon\|_{L^\infty(\omega_\varepsilon)}
=\sup_S W_{s_\varepsilon,\varepsilon}^2|\sigma_\varepsilon|
\longrightarrow
\sup_S W_{s_*,0}^2|\sigma_0|>0.
\quad}
\tag{9}
\]

The limit is positive: \(\sigma_0=-3c\) on the zero surface and remains nonzero on an adjacent open set, where \(W_{s_*,0}>0\). Thus the small fixed-background residual in (6) does not represent a vanishing dimensionless intrinsic residual.

## Consequence

For this one fixed datum, no positive residual threshold independent of coupling, measured only in a fixed background smooth norm, can force these otherwise exactly constrained metrics to be close to the reference as \(\alpha'\to0\). They escape by (7) while their anomaly residual tends to zero by (6). An a posteriori theorem would need additional geometric control, a smaller relative tolerance, or a different norm.

The reference pair is an exact solution at every coupling. The entire elliptic-invariant standard-embedding class is already rigid by [elliptic K3 reduction](elliptic-k3.md), so the concentrating family cannot be corrected to another invariant solution of this datum. Equations (8)–(9) quantify its distance from the weak-curvature and small intrinsic-residual regimes. This is an obstruction to an insufficient residual test, not evidence of an additional solution branch or a negative answer to the research proposition.
