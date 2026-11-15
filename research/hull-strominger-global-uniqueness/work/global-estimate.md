# Global estimate route

Date: 2026-11-15. Status: exact integral identity and obstruction to a simple energy proof; the global proposition remains unresolved. The derivation below is original working mathematics, not an assertion of novelty. It has not received an independent review.

## Convention

Use the equation and ordinary trace convention in the [problem statement](../input/99-hull-strominger-global-uniqueness.md). Set

\[
f=\|\Omega\|_\omega,\qquad u=\log f,\qquad dV_\omega=\frac{\omega^3}{6}.
\]

Norms of endomorphism-valued forms use the positive inner product \(-\operatorname{Tr}(AB)\) on skew-Hermitian endomorphisms. Both Chern curvatures are unitary for their own bundle metrics; the base-form norm below always uses \(\omega\).

## Weighted torsion identity

Conformal balance implies

\[
2\partial\omega\wedge\omega=-\partial u\wedge\omega^2.
\]

Thus the Lefschetz decomposition of the \((2,1)\)-form \(\partial\omega\) is

\[
\partial\omega=\psi-\frac12\partial u\wedge\omega,
\qquad \psi\wedge\omega=0.
\]

For every real \(p\), compactness and Stokes' theorem give

\[
\begin{aligned}
0
&=\int_X i\partial(f^p\bar\partial\omega\wedge\omega),\\
\int_X f^p i\partial\bar\partial\omega\wedge\omega
&=-\int_X f^p i\partial\omega\wedge\bar\partial\omega
+\frac p2\int_X f^p i\partial u\wedge\bar\partial u\wedge\omega^2.
\end{aligned}
\]

The pointwise Hermitian identities are

\[
i\psi\wedge\bar\psi=-|\psi|^2dV_\omega,
\qquad
i\partial u\wedge\bar\partial u\wedge\omega^2
=2|\partial u|^2dV_\omega,
\]

and

\[
|\partial\omega|^2=|\psi|^2+\frac12|\partial u|^2.
\]

The primitive and nonprimitive terms are orthogonal. Therefore

\[
\boxed{
\int_X f^p i\partial\bar\partial\omega\wedge\omega
=\int_X f^p\left(|\psi|^2+
\left(p-\frac12\right)|\partial u|^2\right)dV_\omega.
}
\tag{1}
\]

In particular, the choice \(p=1\) produces precisely the full torsion norm:

\[
\boxed{
\int_X f i\partial\bar\partial\omega\wedge\omega
=\int_X f|\partial\omega|^2dV_\omega.
}
\tag{2}
\]

For a skew-Hermitian endomorphism-valued \((1,1)\)-form \(A\), the primitive decomposition yields

\[
\operatorname{Tr}(A\wedge A)\wedge\omega
=\left(|A|^2-|\Lambda_\omega A|^2\right)dV_\omega.
\tag{3}
\]

Insert the anomaly equation in (2) and use \(\Lambda_\omega F_h=0\). The result is

\[
\boxed{
\int_X f|\partial\omega|^2dV_\omega
=\alpha'\int_X f
\left(|R_\omega|^2-|\Lambda_\omega R_\omega|^2-|F_h|^2\right)dV_\omega.
}
\tag{4}
\]

No tangent-bundle instanton equation was used or inferred.

## Consequence at zero coupling

At \(\alpha'=0\), equation (4) forces \(\partial\omega=0\). Since \(\omega\) is real, it is Kähler. Conformal balance then reduces to \(df\wedge\omega^2=0\), and the Lefschetz isomorphism on one-forms gives \(df=0\). The metric is therefore Ricci-flat.

At zero coupling the corrected class is simply \([\omega]_A=[\omega_0]_A\). On a compact Kähler manifold the natural map from real \((1,1)\) de Rham cohomology to Aeppli cohomology is an isomorphism, so the Kähler classes agree. Calabi–Yau uniqueness gives \(\omega=\omega_0\), and stability plus determinant normalization gives \(h=h_0\).

This is a direct proof of the rigidity needed for a smooth zero-coupling limit. It does not show that every small-coupling solution admits such a limit.

## Obstruction to absorption

Equation (4) implies the conditional estimate

\[
\int_X f|\partial\omega|^2dV_\omega
\leq\alpha'\int_X f|R_\omega|^2dV_\omega.
\tag{5}
\]

The right side contains two derivatives of the metric, while the left side contains one. The fixed corrected class supplies no estimate for the right side. In particular, a bound on \(\alpha'\) is not a bound on \(\alpha'|R_\omega|\), and (5) cannot be closed by absorbing its right side into its left side without an additional inequality.

Pairing the anomaly equation with the fixed closed form \(\omega_0\) gives only

\[
0=\alpha'\int_X
\left(\operatorname{Tr}R_\omega^2-\operatorname{Tr}F_h^2\right)
\wedge\omega_0,
\]

which follows already from equality of second Chern classes. The weight \(f\omega\) in (4) creates positivity of torsion but is not closed, so the corresponding curvature integral is not a fixed topological number.

The choice \(p=2\) in (1) makes the measure \(f^2dV_\omega\) a fixed constant multiple of the volume form determined by \(\Omega\). It gives

\[
\int_X f^2\left(|\psi|^2+\frac32|\partial u|^2\right)dV_\omega
=\alpha'\int_X f^2
\left(|R_\omega|^2-|\Lambda_\omega R_\omega|^2-|F_h|^2\right)dV_\omega.
\tag{6}
\]

This removes one source of varying measure but leaves the unknown metric in every norm and does not close the estimate.

## Oscillatory family outside the anomaly equation

The need to use the anomaly equation in any derivative estimate can be seen explicitly. Take the standard product complex torus with \(z_j=x_j+iy_j\), flat reference

\[
\omega_0=i\sum_{j=1}^3 dz_j\wedge d\bar z_j,
\]

and a fixed amplitude \(A>0\). Put

\[
u_m=A\sin(2\pi m x_1),\qquad
B=\int_0^1e^{A\sin(2\pi x)}\,dx
=\int_0^1e^{-A\sin(2\pi x)}\,dx,
\]

\[
\omega_m=i dz_1\wedge d\bar z_1
+\frac{e^{u_m}}B i dz_2\wedge d\bar z_2
+\frac{e^{-u_m}}B i dz_3\wedge d\bar z_3.
\tag{7}
\]

Then:

* The determinant is the constant \(B^{-2}\), so \(f_m\) is constant.
* The product of the second and third diagonal entries is constant, and every derivative of the other coefficients lies in the first coordinate. Direct expansion therefore gives \(d\omega_m^2=0\).
* Each diagonal entry has average one. The harmonic projection for the flat background is consequently \(H_0\omega_m=\omega_0\). Equivalently, \([\omega_m-B_0(i\partial\bar\partial\omega_m)]_A=[\omega_0]_A\).
* There is a uniform bound \(C(A)^{-1}\omega_0\leq\omega_m\leq C(A)\omega_0\), independent of \(m\).
* The supremum of the torsion norm grows proportionally to \(m\), while the supremum of the Chern-curvature norm grows proportionally to \(m^2\).

This is not a solution family: all Chern-curvature two-forms are proportional to \(dz_1\wedge d\bar z_1\), so \(\operatorname{Tr}R_{\omega_m}^2=0\). With trivial line bundle and its normalized metric, the anomaly equation would force \(\partial\bar\partial\omega_m=0\), which fails for \(A>0\).

The family proves only that conformal balance, the projected class normalization, and even uniform metric equivalence do not by themselves give derivative compactness. It does not refute an estimate using the full system.

## Constant-determinant diagonal torus rigidity

There is also a direct rigidity result beyond a preassigned one-coordinate ansatz. On a product of three elliptic curves, let

\[
\omega=i\sum_{j=1}^3g_j\,dz_j\wedge d\bar z_j,
\qquad g_j>0,
\]

and suppose \(g_1g_2g_3\) is constant. Take the trivial line bundle with its normalized metric, so \(F_h=0\). Then every solution of the conformal-balance and anomaly equations, at any coupling, is a constant diagonal metric.

Indeed, \(f\) is constant and balance says that \(g_jg_k\) is independent of \(z_i\) for each permutation \((i,j,k)\). Constant determinant therefore makes \(g_i\) independent of its own coordinate. Write \(v_i=\log g_i\). Their sum is constant. Differentiate this sum in the two coordinates on which only \(v_i\) depends, or average over the product factors, to obtain global functions \(a,b,c\) on the individual elliptic curves such that

\[
\begin{aligned}
v_1&=k_1+a(z_2)+b(z_3),\\
v_2&=k_2+c(z_1)-b(z_3),\\
v_3&=k_3-c(z_1)-a(z_2).
\end{aligned}
\tag{8}
\]

Here the dependence on a complex coordinate includes dependence on its conjugate; all functions are real.

The Chern curvature matrix is diagonal, with entries \(-\partial\bar\partial v_i\). Each entry is a linear combination of the three forms \(dz_j\wedge d\bar z_j\). Consequently, \(\operatorname{Tr}R_\omega^2\) has no component whose holomorphic and antiholomorphic index sets differ.

Consider in turn the off-diagonal \((2,2)\) components of \(i\partial\bar\partial\omega\). For example, the component with holomorphic indices \(\{1,2\}\) and antiholomorphic indices \(\{1,3\}\) receives a contribution only from \(i\partial\bar\partial g_1\wedge i dz_1\wedge d\bar z_1\). Its vanishing implies

\[
\partial_{z_2}a\,\partial_{\bar z_3}b=0
\quad\text{everywhere.}
\]

The other two choices similarly give

\[
\partial_{z_1}c\,\partial_{\bar z_3}b=0,
\qquad
\partial_{z_1}c\,\partial_{\bar z_2}a=0.
\tag{9}
\]

Since the factors depend on independent elliptic variables, each equality forces one factor to vanish identically. A real function with identically vanishing \(\partial\) is constant, so at most one of \(a,b,c\) is nonconstant.

All curvature two-forms are then supported in a single complex coordinate, and \(\operatorname{Tr}R_\omega^2=0\). The anomaly equation reduces to \(\partial\bar\partial\omega=0\). If, for instance, only \(a\) could vary, the coefficient equation \(\partial_{z_2}\partial_{\bar z_2}e^a=0\) makes \(e^a\) harmonic on its compact elliptic curve and hence constant. The other possibilities are identical. Thus \(\omega\) is constant.

The fixed corrected class then forces this constant metric to equal the flat reference. This proves global uniqueness for this ansatz for all positive couplings; it does not cover diagonal metrics with variable determinant or general nondiagonal metrics.

## Literature boundary

[Garcia-Fernandez–Gonzalez Molina–Streets, arXiv:2408.11674v1](https://arxiv.org/html/2408.11674v1) proves smooth regularity for uniformly elliptic solutions of its Hull–Strominger system. Its introduction explicitly treats the tangent-bundle connection independently of the base metric. The present problem instead fixes that connection to be the Chern connection of \(\omega\) and does not require it to be an instanton. The theorem therefore cannot be imported directly as a regularity theorem for this problem.

The obstruction in this route is specific: an estimate on Chern curvature, or a substitute coercive identity controlling the positive term in (4), is missing. Equations (4)–(6) alone leave room for curvature growing on the small-coupling scale.
