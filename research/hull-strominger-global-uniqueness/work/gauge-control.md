# Gauge curvature control

Date: 2026-11-15. The stronger weighted Hodge estimate extends from the flat-reference case to every allowed datum. The gauge HYM equation gives a favorable pointwise term in the scalar balance identity. Consequently a bound on dimensionless tangent Chern curvature also controls dimensionless gauge curvature, without a separate gauge supremum hypothesis. Torsion derivatives and departures from Ricci-flat Kähler algebraic curvature remain small relative to total tangent-curvature energy. This is an estimate for actual solutions, not compactness or global uniqueness. The derivation awaits separate review.

## Full coupled setting

Let \((\omega,h)\) be any smooth positive solution of the equations in the research problem, on any allowed compact threefold. Define

\[
f=\|\Omega\|_\omega,\quad u=\log f,\quad
R=R_\omega,\quad F=F_h,\quad S=\Lambda_\omega R,
\quad M=\|R\|_{L^\infty(\omega)},\quad\varepsilon=\alpha'M.
\]

The real Hermitian coefficient matrix of \(S\) is used when taking its ordinary scalar trace. Its norm is the usual curvature norm. Let

\[
\begin{aligned}
s&=|\partial\omega|^2=|T|^2, & J&=\int_Xfs^2\,dV_\omega,\\
E_T&=\int_Xfs\,dV_\omega,&
E_C&=\int_Xf|R|^2\,dV_\omega,\\
E_S&=\int_Xf|S|^2\,dV_\omega,&
E_F&=\int_Xf|F|^2\,dV_\omega.
\end{aligned}
\]

The weighted torsion identity is

\[
\boxed{\quad E_T=\alpha'(E_C-E_S-E_F).\quad}
\tag{1}
\]

In particular \(E_F\leq E_C\) and \(E_T\leq\alpha'E_C\). The fixed reference need not be flat, and the gauge field need not vanish.

## A pointwise gauge bound

The scalar balance identity derived in [conformal tangent rigidity](conformal-tangent.md) is

\[
\Delta_\omega u=s-\frac{D\omega\wedge\omega}{dV_\omega}.
\]

Anomaly and \(\Lambda_\omega F=0\) therefore give the exact pointwise identity

\[
\boxed{\quad
s+\alpha'|F|^2
=\Delta_\omega u+\alpha'\bigl(|R|^2-|S|^2\bigr).
\quad}
\tag{2}
\]

The trace curvature is \(\operatorname{Tr}R=2\partial\bar\partial u\), so the corresponding real coefficient contraction satisfies \(\operatorname{Tr}S=2\Delta_\omega u\). Cauchy–Schwarz and contraction of the base indices yield

\[
|\Delta_\omega u|
\leq\frac{\sqrt3}{2}|S|
\leq\frac32|R|.
\]

Discarding the negative square in (2) proves

\[
\boxed{\quad
|T|^2+\alpha'|F|^2
\leq\frac32|R|+\alpha'|R|^2.
\quad}
\tag{3}
\]

The constant \(3/2\) is sufficient; no optimality is asserted. In particular,

\[
\boxed{\quad
\alpha'\|F\|_{L^\infty(\omega,h)}
\leq\sqrt{\tfrac32\varepsilon+\varepsilon^2}.
\quad}
\tag{4}
\]

Thus weak dimensionless tangent curvature implies weak dimensionless gauge curvature. This does not give a coupling-independent bound for \(\|F\|_\infty\) or \(\|R\|_\infty\). The two curvatures are measured using their own bundle metrics and the same base metric, so no comparison of bundle frames is implicit.

## Quartic input without a gauge supremum assumption

Set \(b_\varepsilon=\tfrac32\varepsilon+\varepsilon^2\). Equations (1) and (3) give

\[
\begin{aligned}
J
&\leq\left(\tfrac32M+\alpha'M^2\right)E_T
\leq b_\varepsilon E_C,\\
(\alpha')^2\int_Xf|R|^4\,dV_\omega
&\leq\varepsilon^2E_C,\\
(\alpha')^2\int_Xf|F|^4\,dV_\omega
&\leq b_\varepsilon E_F
\leq b_\varepsilon E_C.
\end{aligned}
\tag{5}
\]

The last line follows by multiplying the pointwise bound \((\alpha')^2|F|^2\leq b_\varepsilon\) by \(f|F|^2\) and integrating. It is precisely the control needed for the gauge part of anomaly in the Hodge estimate.

## Weighted torsion derivative

For \(H=i(\partial-\bar\partial)\omega\), the exact identity

\[
f*H=-d(f\omega)
\]

holds on every conformally balanced threefold. The weighted Hodge argument in [signed curvature](signed-curvature.md) therefore gives, before using anomaly,

\[
\int_Xf|\nabla^CT|^2\,dV_\omega
\leq C\left(\int_Xf|dH|^2\,dV_\omega+M E_T+J\right).
\tag{6}
\]

For the full coupled system,

\[
dH=-2\alpha'\bigl(\operatorname{Tr}R^2-\operatorname{Tr}F^2\bigr),
\]

so \(|dH|^2\leq C(\alpha')^2(|R|^4+|F|^4)\). The form-wedge and trace bounds use Hilbert–Schmidt Cauchy–Schwarz and can be taken independent of gauge rank. Equations (5) and (6) prove

\[
\boxed{\quad
\int_Xf|\nabla^CT|^2\,dV_\omega
\leq C\varepsilon(1+\varepsilon)E_C.
\quad}
\tag{7}
\]

As before, differences between the Chern curvature and the curvatures of the Levi–Civita, Bismut, and Hull connections are bounded by \(C(|\nabla^CT|+|T|^2)\). Hence

\[
\int_Xf\left(
|R^g-R|^2+|R^+-R|^2+|R^--R|^2
\right)dV_\omega
\leq C\varepsilon(1+\varepsilon)E_C.
\tag{8}
\]

Realification uses the half-real-trace convention already fixed in the connection notes. No flat reference, anisotropy bound, or gauge curvature supremum is used in (7)–(8).

## Ricci contraction

Let \(B\) be the nonnegative torsion input Gram matrix, with \(|B|\leq Cs\). The pointwise metric identity from [integrated Hull energy](hull-energy.md) and full anomaly give

\[
S=B-\alpha'\Lambda_\omega\operatorname{Tr}R^2
+\alpha'\Lambda_\omega\operatorname{Tr}F^2.
\]

Consequently (5) implies

\[
E_S\leq C\left(J+(\alpha')^2\int_Xf(|R|^4+|F|^4)\,dV_\omega\right)
\leq C\varepsilon(1+\varepsilon)E_C.
\tag{9}
\]

The trace-curvature estimate from compact conformal balance is independent of anomaly:

\[
\int_Xf|\operatorname{Tr}R|^2\,dV_\omega
\leq3E_S+2\sqrt6\,M E_T.
\]

Together with (1) and (9), this bounds the other Ricci contraction by \(C\varepsilon(1+\varepsilon)E_C\) as well. Chern torsion identities and finite-dimensional projection therefore produce an algebraic Ricci-flat Kähler curvature tensor \(W\) at each point such that

\[
\boxed{\quad
\int_Xf|R-W|^2\,dV_\omega
\leq C\varepsilon(1+\varepsilon)E_C.
\quad}
\tag{10}
\]

This \(W\) is an algebraic projection, not the curvature of a globally constructed Kähler metric. No differential Bianchi identity or closed Chern–Weil form for \(W\) is asserted.

## Energy balance and limitation

Combining (1) and (9) gives, for small \(\varepsilon\),

\[
\left(1-C\varepsilon(1+\varepsilon)\right)E_C
\leq E_F+\frac{E_T}{\alpha'}
\leq E_C.
\tag{11}
\]

In the flat-reference case the gauge field vanishes and this reduces to the earlier comparison with \(E_T/\alpha'\). For a general datum, the gauge energy remains at leading order. A standard-embedding Ricci-flat reference already has \(E_T=E_S=0\) and \(E_C=E_F>0\), illustrating why that term cannot be discarded.

These estimates broaden the intrinsic weak-curvature description to the full problem. They do not bound \(\varepsilon\) from the fixed datum and small coupling, prevent metric collapse, or force solutions into the local uniqueness neighborhood. They also do not imply the projective domination hypothesis in [conformal tangent rigidity](conformal-tangent.md). The unrestricted compactness and branch questions remain open.
