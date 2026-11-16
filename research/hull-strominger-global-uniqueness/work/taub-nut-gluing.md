# Determinant cost of the Euclidean Taub–NUT gluing

Date: 2026-11-15. The Euclidean-ball regularized-maximum construction in [Taub–NUT core](taub-nut-core.md) cannot make determinant Fisher energy smaller than the cubic diagonal energy of a large Taub–NUT core. Its cost is much larger: if the exact Taub–NUT region contains a Euclidean ball of radius \(A\), the Fisher energy is at least \(c_mA^4\log A\), uniformly over the outer radius and the smooth maximum profile. The proof uses a volume-preserving logarithmic coordinate chart and a Schur-complement lower bound. It concerns this specific gluing architecture, not every possible Kähler extension. The derivation awaits separate review.

## Gluing hypothesis

Fix the positive Taub–NUT mass \(m\), with the normalization \(\det K_{\rm TN}=1\). Write its potential as

\[
\Phi=2r+2m(r^2+y^2),
\qquad
|z_1|^2=(r+y)e^{4my},\qquad
|z_2|^2=(r-y)e^{-4my}.
\tag{1}
\]

Let \(0<A<B\), \(A^2<c<B^2\), and \(\lambda>0\). The existing construction takes a smooth convex regularized maximum of

\[
\Phi+\lambda c\qquad\text{and}\qquad
\lambda(|z_1|^2+|z_2|^2),
\tag{2}
\]

equal to the first function on \(|z|\leq A\) and equal to the second near \(|z|=B\). Let \(K\) be its complex Hessian, subsequently extended by the flat metric outside the ball and periodized. Define

\[
U=\log\det K,
\qquad
F(K)=\int|\partial U|_K^2dV_K.
\]

All determinant conventions in this note use the original holomorphic volume form \(dz_1\wedge dz_2\).

The outer ordering alone forces a lower bound for \(\lambda\). At the balanced point \(|z_1|=|z_2|=B/\sqrt2\), one has \(r=B^2/2\), \(y=0\), and

\[
\Phi=B^2+\frac m2B^4.
\]

Thus equality with the second branch near the outer sphere requires

\[
\lambda(B^2-c)>B^2+\frac m2B^4,
\qquad
\boxed{\quad \frac{\lambda}{B^2}>\frac m2.\quad}
\tag{3}
\]

The strict inequality may be replaced by a weak one without affecting the estimates.

## Logarithmic Darboux coordinate

On \(z_1z_2\ne0\), use

\[
\sigma=\log z_1,
\qquad w=z_1z_2.
\]

The imaginary part of \(\sigma\) is understood modulo \(2\pi\); local branches give the same metric identities. Crucially,

\[
dz_1\wedge dz_2=d\sigma\wedge dw.
\tag{4}
\]

The coordinate Jacobian is one, so the determinant and its logarithm are unchanged.

For a positive Hermitian matrix in these coordinates, define its Schur complement

\[
\mathscr S(K)
=K_{w\bar w}
-\frac{|K_{\sigma\bar w}|^2}{K_{\sigma\bar\sigma}}
=\frac{\det K}{K_{\sigma\bar\sigma}}.
\tag{5}
\]

It is concave and monotone on the positive cone. Indeed, it is the infimum over \(a\in\mathbb C\) of the linear expression \(K((a,1),(a,1))\). These two elementary properties also hold when a positive semidefinite term is added to the matrix.

For Taub–NUT, direct differentiation of (1) gives

\[
(K_{\rm TN})_{\sigma\bar\sigma}
=\frac{2r}{1+4mr},
\qquad
\boxed{\quad
\mathscr S(K_{\rm TN})
=2m+\frac1{2r}\geq2m.
\quad}
\tag{6}
\]

For example, \(\partial_\sigma=z_1\partial_{z_1}-z_2\partial_{z_2}\). In the logarithmic variables \(s_j=\log|z_j|^2\), its squared norm is \(\Phi_{s_1s_1}+\Phi_{s_2s_2}-2\Phi_{s_1s_2}\), which simplifies to the first expression in (6). Determinant one and (4) give the second.

For the flat branch, put \(q=|z_1|^2+|z_2|^2\). Then

\[
(\lambda I)_{\sigma\bar\sigma}=\lambda q,
\qquad
\mathscr S(\lambda I)=\frac\lambda q.
\tag{7}
\]

Throughout the ball \(q\leq B^2\), equations (3) and (7) bound this Schur complement below by \(m/2\).

## Uniform control through the smooth maximum

Let \(\theta\in[0,1]\) be the partial derivative of the regularized maximum with respect to its first argument. Its Hessian has the form

\[
K=\theta K_{\rm TN}+(1-\theta)\lambda I+Q,
\qquad Q\geq0.
\tag{8}
\]

The additional term is the positive rank-one Hessian term from the convex smoothing. Concavity and monotonicity in (5), followed by (6)–(7), give

\[
\boxed{\quad
\mathscr S(K)\geq\frac m2
\quad\text{throughout }q\leq B^2.
\quad}
\tag{9}
\]

This is independent of the width and shape of the smoothing. In particular, making its Hessian very large in a narrow transition does not evade (9).

In complex dimension two, the Fisher density relative to coordinate volume is the cofactor quadratic form. Completing the square in the \(w\)-derivative gives

\[
\begin{aligned}
\det K\,|\partial U|_K^2
&=K_{w\bar w}|U_\sigma|^2
+K_{\sigma\bar\sigma}|U_w|^2
-2\operatorname{Re}(K_{\sigma\bar w}U_\sigma\overline{U_w})\\
&\geq\mathscr S(K)|U_\sigma|^2
\geq\frac m2|U_\sigma|^2.
\end{aligned}
\tag{10}
\]

Fixed real-versus-complex volume factors are absorbed into dimensional constants below.

## A family of crossing paths

Choose the annulus

\[
\frac{A^2}{8}\leq|w|\leq\frac{A^2}{4}.
\tag{11}
\]

For fixed \(w\) and \(\operatorname{Im}\sigma\), write

\[
\operatorname{Re}\sigma=\tfrac12\log|w|+t.
\]

Then \(q=2|w|\cosh(2t)\). At \(t=0\), the point lies strictly inside the inner Euclidean ball, so \(U=0\). At

\[
t_B(w)=\frac12\operatorname{arcosh}\frac{B^2}{2|w|},
\]

it lies on the outer sphere, where \(U=2\log\lambda\). Moreover

\[
0<t_B(w)\leq C+\log(B/A).
\tag{12}
\]

For any real function, \(|U_\sigma|^2\geq\tfrac14|\partial_tU|^2\). Cauchy–Schwarz along each path therefore gives

\[
\int_0^{t_B(w)}|U_\sigma|^2dt
\geq\frac{(\log\lambda)^2}{t_B(w)}
\geq\frac{c(\log\lambda)^2}{1+\log(B/A)}.
\tag{13}
\]

The paths, with \(\operatorname{Im}\sigma\) ranging over one period, form an embedded cylinder bundle in \((\mathbb C^*)^2\). Equation (4) gives its coordinate volume directly; the \(w\)-annulus in (11) has area comparable to \(A^4\). Integrating (10) and (13) yields

\[
\boxed{\quad
F(K)\geq
c_mA^4\frac{(\log\lambda)^2}{1+\log(B/A)}.
\quad}
\tag{14}
\]

Only a subset of the gluing region was used, so adding the rest of the compact metric cannot reduce this lower bound.

## Optimization over the outer radius

For sufficiently large \(A\), depending only on \(m\), write \(x=\log A\geq1\) and \(y=\log(B/A)\geq0\). Equation (3) gives \(\log\lambda\geq x+y\) after increasing the fixed lower threshold for \(A\). The elementary inequality

\[
\frac{(x+y)^2}{1+y}\geq x
\]

then implies the outer-radius-independent bound

\[
\boxed{\qquad F(K)\geq c_mA^4\log A.\qquad}
\tag{15}
\]

Thus enlarging the outer Euclidean ball, choosing a much larger flat coefficient, or altering the convex smoothing cannot make this gluing inexpensive.

To retain the physical Taub–NUT ball \(\{r\leq3R\}\) by this method, the inner Euclidean radius must satisfy

\[
A^2\geq6R\,e^{12mR}.
\tag{16}
\]

Indeed the point \(r=y=3R\) has \(z_2=0\) and \(|z_1|^2=6R e^{12mR}\). Equations (15)–(16) show, for large \(R\),

\[
F(K)\geq c_mR^3e^{24mR}.
\tag{17}
\]

In particular this cost is not \(o(R^3)\), the scale needed to compare with the core diagonal energy in [Cholesky calibration](cholesky-calibration.md).

This comparison concerns the specified physical ball \(\{r\leq3R\}\). The Euclidean ball required by the construction also contains Taub–NUT points with much larger physical radius near \(|z_1|=|z_2|\). No upper bound for the full Cholesky energy of that larger region or of the gluing collar is established here. Therefore (17) alone does not prove that the complete ratio \(E_\Pi/E_T\) is bounded; it rules out the proposed small-cost argument based only on the cubic inner-core contribution.

## Scope

For the balanced product \(G=\operatorname{diag}(hK,\det K)\), its torsion energy contains \(F(K)\) with a positive sign and no reciprocal \(h\)-weight. Consequently the small floor used to suppress second-derivative errors in [global curvature barrier](global-curvature.md) cannot remove (15). Constant fiber adjustments and overall normalization multiply the compared first-derivative energies by a common factor, preserving the comparison with the specified inner-core contribution.

The theorem assumes the precise architecture (2): exact Taub–NUT on a whole Euclidean ball and an isotropic flat quadratic branch outside a larger Euclidean ball, joined by a convex smooth maximum. The large cost arises in part because containing a physical Taub–NUT ball forces an exponentially large Euclidean ball. A shape-adapted domain, a nonquadratic or anisotropic exterior, a different Kähler extension mechanism, or varying core geometry is outside this proof. No universal lower bound for every Taub–NUT insertion and no oscillation-free Cholesky estimate is established here.
