# A globally normalized metric with an exact geometric source tube

Date: 2026-11-15. The geometric bundle, singular prescribed-source germ, and opened positive-parameter tube can be combined into one global smooth family. The reference, nonreference Ricci-flat base, and stable bundle are all fixed. The family has positive closed coefficient, exact full harmonic normalization, and the exact geometric scalar anomaly equation on one fixed open neighborhood of its compact Lagrangian concentration surface. Its residual is supported in a fixed exterior region. No compact anomaly solution is asserted. The synthesis awaits separate review.

## Fixed datum

Use the bundle-first selection of [geometric core](geometric-core.md), followed if needed by the small analytic Hamiltonian adjustment in [fixed-source normalization](fixed-source-normalization.md). This fixes the complex K3, the reference \(\kappa_t\), a nonreference Ricci-flat form \(\kappa\), and one \(\Gamma\)-linearized stable bundle \(V\), with

\[
\kappa^2=\kappa_t^2,
\qquad
\Psi=\operatorname{Tr}R_\kappa^2-\operatorname{Tr}F_{h_\kappa}^2
=\sigma\,dV_0,
\qquad dV_0=\kappa^2/2.
\tag{1}
\]

They also fix a compact invariant analytic Lagrangian \(L\), a finite union of tori, on whose neighborhood \(\sigma<0\). For the invariant primitive harmonic direction of the reference, put

\[
F=\frac{\kappa\wedge\zeta_t}{\kappa_t^2},
\qquad
\int_LF\,dA_\kappa=0,
\qquad
F|_L\not\equiv0.
\tag{2}
\]

The last condition is ensured by the Hamiltonian selection. It leaves the reference and bundle fixed and selects the final base and surface once. The full primitive harmonic constraint for invariant weights is the single \(F\)-moment, as in [base pair](base-pair.md).

## A positive global extension of the singular solution

Let \(w\) be the canonical potential along \(L\). The theorem in [singular source](singular-source.md) supplies the unique normalized analytic germ

\[
W_0=w+w^3h,
\qquad
\mathcal F_\kappa(W_0^{-1})=\Psi,
\qquad h|_L=\sigma|_L/3<0,
\tag{3}
\]

where \(\mathcal F_\kappa(v)=Dv\wedge\kappa+2(D\log v)^2\). On a sufficiently small tube, \(h\le-m<0\) and \(\kappa-2DW_0>0\) off \(L\).

Extend \(h\) smoothly and invariantly to a global negative function \(H\le-m<0\), constant outside a fixed neighborhood. Choose a concave canonical cutoff \(u\), equal to \(w\) on a still smaller tube, constant outside the original tube, and with sufficiently small maximum. Then

\[
W_{\rm ref}=u+u^3H
\tag{4}
\]

is nonnegative with zero set exactly \(L\), equals \(W_0\) on a fixed tube \(U_2\), and satisfies

\[
\kappa-2DW_{\rm ref}>0\quad\text{on }S\setminus L.
\tag{5}
\]

Indeed, the coefficient expansion (15) of [geometric core](geometric-core.md) has positive margin \(3mu^2\kappa\), while its remaining derivative terms are \(O(u^{5/2}+u^3)\); the cutoff maximum is chosen after the fixed extension \(H\). No equality to the geometric source is imposed outside \(U_2\).

Let \(B_{\rm ref}\) be the finite part of the full primitive moment of this singular reciprocal, using unit canonical opening near \(L\). It is finite because the logarithmic coefficient in (2) vanishes. This number is fixed before any opening parameter is chosen.

## Exact-source opening and smooth gluing

Write

\[
C_F=2\pi\int_LF^2\,dA_\kappa>0,
\qquad
\lambda_*=B_{\rm ref}/C_F.
\]

Choose a finite closed interval containing \(\lambda_*\) in its interior. For the opening

\[
b_{L,\lambda}=e^{\lambda F|_L},
\]

the theorem of [opened source tube](opened-source-tube.md) gives exact fixed-source positive reciprocals \(W^{\rm tube}_{\varepsilon,\lambda}\) on one common fixed tube, uniformly for \(\lambda\) in that interval. Their closed coefficients are positive. On every closed annulus they converge in \(C^2\), uniformly in \(\lambda\), to the same singular \(W_0\). Higher fixed derivatives converge after restricting the analytic margins and using the radial equation.

Choose fixed nested tubes \(U_{\rm in}\Subset U_{\rm out}\Subset U_2\) inside that common domain, and a smooth invariant cutoff \(0\le\chi\le1\), equal to one on \(U_{\rm in}\) and zero outside \(U_{\rm out}\). Define the global reciprocal

\[
\boxed{\quad
\widetilde W_{\varepsilon,\lambda}
=W_{\rm ref}
+\chi\bigl(W^{\rm tube}_{\varepsilon,\lambda}-W_0\bigr).
\quad}
\tag{6}
\]

The difference is used only where the local functions are defined. Near \(L\), (6) is exactly the smooth positive tube solution. On the transition annulus, \(W_{\rm ref}=W_0\), so (6) is a convex combination of two positive functions. Outside it the reciprocal is \(W_{\rm ref}>0\). Thus the global function is smooth and strictly positive for positive parameter.

Its closed coefficient is positive as well. It is the exact positive tube coefficient on \(U_{\rm in}\), and the fixed coefficient (5) outside \(U_{\rm out}\). On the closed transition annulus, \(\kappa-2DW_0\) has a strict positive lower bound, while the cutoff perturbation tends to zero in \(C^2\). Hence

\[
\kappa-2D\widetilde W_{\varepsilon,\lambda}>0
\tag{7}
\]

uniformly for the chosen compact opening interval and sufficiently small \(\varepsilon\). This argument needs no coefficient margin uniform up to \(L\); the exact tube theorem supplies positivity there.

## Exact full harmonic normalization

Let \(\widetilde v_{\varepsilon,\lambda}=\widetilde W_{\varepsilon,\lambda}^{-1}\). The opening formula, together with convergence on the fixed transition and exterior regions, gives

\[
\int_SF\widetilde v_{\varepsilon,\lambda}\,dV_0
=B_{\rm ref}-C_F\lambda+o(1),
\tag{8}
\]

uniformly on the selected interval. The transition and exterior limits are independent of the opening; their sum with the inner finite part is precisely \(B_{\rm ref}\). The order of selection avoids a circular choice of tube and opening: \(W_{\rm ref}\) and its full finite part are chosen first, the finite opening interval second, and the smaller common gluing tube last.

The endpoint signs in (8) are opposite for small positive \(\varepsilon\). Continuous dependence of the tube construction on \(\lambda\) therefore supplies a choice \(\lambda_\varepsilon\) with

\[
\int_SF\widetilde v_{\varepsilon,\lambda_\varepsilon}\,dV_0=0,
\qquad \lambda_\varepsilon\longrightarrow\lambda_*.
\tag{9}
\]

Set \(V_0=\int_S\kappa_t^2\) and

\[
v_\varepsilon=\widetilde v_{\varepsilon,\lambda_\varepsilon},
\qquad
J_\varepsilon=\frac1{V_0}\int_Sv_\varepsilon\kappa\wedge\kappa_t,
\qquad
\alpha'_\varepsilon=J_\varepsilon^{-1},
\qquad a_\varepsilon=\alpha'_\varepsilon v_\varepsilon.
\tag{10}
\]

The trace and sole invariant primitive moment are exact. Group averaging supplies all other primitive harmonic moments, yielding

\[
\boxed{\quad
H_{\kappa_t}(a_\varepsilon\kappa)=\kappa_t,
\qquad
\kappa-2D\!\left(\frac{\alpha'_\varepsilon}{a_\varepsilon}\right)>0.
\quad}
\tag{11}
\]

Both Kähler forms and the bundle are fixed. The logarithmic trace mass gives \(J_\varepsilon\asymp\log(1/\varepsilon)\), so \(\alpha'_\varepsilon\to0\). No closedness of \(a_\varepsilon\kappa\) is assumed.

## Exact geometric equation on the inner tube

By construction, for every sufficiently small positive parameter,

\[
\boxed{\quad
\mathcal F_\kappa(v_\varepsilon)=\Psi
\quad\text{on the same fixed }U_{\rm in}.
\quad}
\tag{12}
\]

The global scalar residual

\[
\mathcal R_\varepsilon
=\mathcal F_\kappa(v_\varepsilon)-\Psi
\]

is smooth and supported in the fixed closed complement of \(U_{\rm in}\). On every fixed exterior region it converges to the residual generated by \(W_{\rm ref}\); no estimate makes that limiting exterior residual zero. The construction is globally smooth, with analytic exact-source tube data; the cutoff does not produce a globally analytic reciprocal.

On \(S\times C\), take the fixed bundle \(E=\pi_S^*V\), the fixed reference \(\omega_0=\kappa_t+c_0E_C\), and

\[
\omega_\varepsilon=a_\varepsilon\kappa+c_0E_C.
\]

These metrics are globally positive and conformally balanced. The determinant-normalized HYM metric for \((V,\kappa)\) gives the bundle equation for every member, and the full product harmonic normalization follows from (11). The actual geometric scalar reduction makes anomaly exact on \(U_{\rm in}\times C\). Its remaining defect lies in a fixed exterior region. An off-shell corrected Aeppli class is not asserted.

This upgrades the earlier source restriction on \(L\) to an exact equation on an open fixed tube while preserving the global equations and normalization that do not require anomaly. The remaining task is a compact exterior correction for the same source, with compatible Cauchy data and positivity. The family constructed here is not an additional compact Hull–Strominger solution.
