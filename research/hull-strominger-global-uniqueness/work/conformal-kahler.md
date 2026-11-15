# Conformally Kähler torus reduction

This note studies the Chern anomaly equation on a complex three torus with trivial normalized line bundle. It derives the equation for the conformally Kähler ansatz and excludes the separated product family. It does not establish rigidity for every conformally Kähler metric or produce a nonflat seed. The derivations are exploratory results awaiting independent review.

## Balance determines the conformal factor

Let \(\kappa\) be any Kähler form on the torus and write

\[
\omega=e^u\kappa.
\]

Since \(\|\Omega\|_\omega=e^{-3u/2}\|\Omega\|_\kappa\), conformal balance is

\[
d\bigl(e^{u/2}\|\Omega\|_\kappa\,\kappa^2\bigr)=0.
\]

Wedge multiplication by \(\kappa^2\) is injective on one forms, so

\[
u=-2\log\|\Omega\|_\kappa+c.
\]

In a constant holomorphic coordinate frame with \(\kappa=iK_{j\bar k}dz^j\wedge d\bar z^k\), this says \(u=\log\det K+c'\). Every Kähler metric therefore supplies a conformally balanced metric by this prescription; balance alone does not force flatness.

## Exact anomaly equation

Use the Chern convention \(R_\kappa=\bar\partial(K^{-1}\partial K)\), and set

\[
A=\partial\bar\partial u,
\qquad D=i\partial\bar\partial.
\]

Because \(u=\log\det K+c'\),

\[
\operatorname{Tr}R_\kappa=-A.
\]

Conformal scaling gives

\[
R_\omega=R_\kappa-A\operatorname{Id},
\]

and, in rank three,

\[
\operatorname{Tr}R_\omega^2
=\operatorname{Tr}R_\kappa^2
-2A\wedge\operatorname{Tr}R_\kappa+3A^2
=\operatorname{Tr}R_\kappa^2+5A^2.
\]

The normalized line metric is flat. The anomaly equation is therefore exactly

\[
D(e^u)\wedge\kappa+5\alpha'(Du)^2
=\alpha'\operatorname{Tr}R_\kappa^2.
\tag{1}
\]

This is an equality of \((2,2)\) forms, not merely its scalar trace. The source on the right need not vanish pointwise even though the tangent bundle is topologically trivial. It is this source which prevents direct reuse of the source free product maximum principle.

For example, wedge (1) with \(\kappa\) and use the Kähler Chern–Weil algebraic identity, with norms induced by \(\kappa\) and \(-\operatorname{Tr}\) on unitary curvature. If \(\Delta u=\Lambda_\kappa Du\), the resulting scalar equation is

\[
2e^u\bigl(\Delta u+|\partial u|_\kappa^2\bigr)
=\alpha'\Bigl(|R_\kappa|_\kappa^2
+4|Du|_\kappa^2-5(\Delta u)^2\Bigr).
\tag{2}
\]

Here the identities are \(D(e^u)\wedge\kappa^2=2\Delta(e^u)\,dV_\kappa\), \((Du)^2\wedge\kappa=((\Delta u)^2-|Du|^2)dV_\kappa\), and \(\operatorname{Tr}R_\kappa^2\wedge\kappa=(|R_\kappa|^2-|\operatorname{Ric}_\kappa|^2)dV_\kappa\), with \(|\operatorname{Ric}_\kappa|=|Du|\). The curvature norm term on the right of (2) has no usable pointwise sign relative to the other terms. An extremum of \(u\) alone does not make it disappear.

## Separated product exclusion

Let the torus be a product of three elliptic curves and assume

\[
\kappa=\sum_{j=1}^3 f_j(z_j,\bar z_j)\eta_j,
\qquad
\eta_j=i\,dz_j\wedge d\bar z_j,
\qquad f_j>0.
\]

Put \(u_j=\log f_j\). Up to a positive constant multiplier, balance prescribes

\[
u=u_1+u_2+u_3,
\qquad
\omega=\sum_i g_i\eta_i,
\qquad
g_i=e^{u_1+u_2+u_3+u_i}.
\]

The logarithm of each diagonal entry is a sum of functions of separate complex coordinates. Consequently every diagonal Chern curvature entry is a sum of forms proportional to the \(\eta_j\), and \(\operatorname{Tr}R_\omega^2\) is a linear combination only of \(\eta_j\wedge\eta_k\). In particular its component with holomorphic indices \(\{i,j\}\) and antiholomorphic indices \(\{i,k\}\) is zero whenever \(i,j,k\) are distinct.

The corresponding component of \(D\omega\) comes only from \(Dg_i\wedge\eta_i\). Its vanishing forces

\[
\partial_j\bar\partial_k g_i
=g_i\, (\partial_j u_j)(\bar\partial_k u_k)=0,
\qquad i,j,k\text{ distinct}.
\tag{3}
\]

If two of the real functions \(u_j,u_k\) were nonconstant, each would have a point at which its indicated first derivative was nonzero. The coordinates vary independently, so their product would be nonzero at a point of the product torus, contradicting (3). Thus at most one \(u_j\) is nonconstant.

Suppose it is \(u_1\). Then every Chern curvature component has legs only in the first elliptic direction, hence \(\operatorname{Tr}R_\omega^2=0\). Anomaly forces \(D\omega=0\). Its \(\eta_1\wedge\eta_2\) component is a positive constant multiple of \(D f_1\wedge\eta_2\), so \(f_1\) is harmonic on the compact first elliptic curve and hence constant. Therefore all \(f_j\), and \(\omega\), are constant.

The separated conformally Kähler ansatz supplies no nonflat seed at any coupling. This argument uses the full form equation; solving only the scalar trace (2) could miss the obstruction (3).

## Remaining route

A Kähler potential depending jointly on all three directions leaves \(\operatorname{Tr}R_\kappa^2\) in (1), with no sign established here. The real Hessian family \(K_{ij}=\delta_{ij}+\partial_{x_i}\partial_{x_j}\phi\), for periodic \(\phi(x_1,x_2,x_3)\), is a concrete joint family. It gives \(\omega=(\det K)\kappa\), but the anomaly equation still has multiple independent components. The separated product calculation does not exclude this family.

Any nonflat solution of the full equation would feed the [torus covering reduction](torus-covering.md). A finite coupling numerical solution of only the scalar trace would be insufficient.
