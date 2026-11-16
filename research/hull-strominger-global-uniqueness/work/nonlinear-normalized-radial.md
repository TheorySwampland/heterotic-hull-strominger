# Exact nonlinear normalized radial equation

Date: 2026-11-15. The reciprocal scalar equation for \(w=q\exp(q^2H)\) can be solved exactly for the real radial second derivative of \(H\), as long as a weighted two-jet stays small. Its normalized nonlinearity is quadratic with an extra factor \(q^2\). This gives an explicit analytic Cauchy–Kowalevski normal form at each positive radius and parameter. It does not by itself prove a uniform nonlinear continuation radius. This is an exploration derivation awaiting separate review.

## Scalar density

Use \(D=i\partial\bar\partial\), \(\kappa=i\sum_jdz_j\wedge d\bar z_j\), \(z_j=x_j+i y_j\), and
\[
q=\varepsilon+|x|^2,\qquad
w=q e^\varphi,\qquad \varphi=q^2H,\qquad v=w^{-1}.
\]
The prescribed scalar source is defined by
\[
Dv\wedge\kappa+2(D\log v)^2
=\sigma\,\frac{\kappa^2}{2}.
\tag{1}
\]
Let
\[
u=\log w,\qquad U=\operatorname{Hess}_{\mathbb C}u,
\qquad a=\partial u.
\]
The scalar equation is exactly
\[
\boxed{\qquad
\sigma=e^{-u}\left(-\operatorname{tr}U+|a|^2\right)+4\det U.
\qquad}
\tag{2}
\]
Indeed, \(\operatorname{Hess}_{\mathbb C}(e^{-u})=e^{-u}(-U+aa^*)\), and the density of \(2(Du)^2\) relative to \(\kappa^2/2\) is \(4\det U\).

Put
\[
E=e^{-\varphi},\qquad
c=\partial\varphi,\qquad B=\operatorname{Hess}_{\mathbb C}\varphi,
\qquad
A=(\varepsilon-3|x|^2)I+4xx^T.
\tag{3}
\]
Since
\[
U_0:=\operatorname{Hess}_{\mathbb C}\log q
=\frac{I}{2q}-\frac{xx^T}{q^2},
\qquad U=U_0+B,
\]
expanding the two-dimensional determinant in (2) gives
\[
\begin{aligned}
\sigma={}&\frac{|x|^2-\varepsilon}{q^3}(E-1)
+\frac{A:B}{q^2}
+\frac{1-E}{q}\operatorname{tr}B\\
&+\frac{2E}{q^2}\operatorname{Re}(x\cdot\overline c)
+\frac E q|c|^2+4\det B.
\end{aligned}
\tag{4}
\]
There is no source term at \(H=0\): the base \(q^{-1}\) has zero scalar source.

## Linear part and quadratic remainder

For \(h=\partial H\) and \(G=\operatorname{Hess}_{\mathbb C}H\),
\[
c=2qHx+q^2h,
\]
\[
B=qH I+2Hxx^T+2q(xh^*+hx^T)+q^2G.
\tag{5}
\]
Substitution into the terms linear in \(H\) gives the already established operator
\[
\mathcal L_\varepsilon H
=12H+12x\cdot\partial_xH+
A:(D_x^2H+D_y^2H).
\tag{6}
\]
More precisely, (4) is the exact decomposition
\[
\boxed{\qquad \sigma=\tfrac14\mathcal L_\varepsilon H+\mathcal R(H),\qquad}
\tag{7}
\]
where
\[
\begin{aligned}
\mathcal R(H)={}&
\frac{|x|^2-\varepsilon}{q^3}(E-1+\varphi)
+\frac{1-E}{q}\operatorname{tr}B\\
&+\frac{2(E-1)}{q^2}\operatorname{Re}(x\cdot\overline c)
+\frac E q|c|^2+4\det B.
\end{aligned}
\tag{8}
\]
This formula retains the exact exponentials; no series truncation is being made.

For \(\varepsilon>0\), define the physical weighted two-jet size
\[
J_q(H)=|H|+\sqrt q\,|DH|+q|D^2H|.
\tag{9}
\]
The real inequality \(|x|\leq\sqrt q\), together with (5), gives
\[
|c|\leq Cq^{3/2}J_q(H),\qquad |B|\leq CqJ_q(H).
\]
Using \(|e^{-\varphi}-1|\leq e^{|\varphi|}|\varphi|\) and
\(|e^{-\varphi}-1+\varphi|\leq C e^{|\varphi|}|\varphi|^2\) in (8),
\[
\boxed{\qquad
|\mathcal R(H)|\leq
C e^{Cq^2|H|}\,q^2 J_q(H)^2.
\qquad}
\tag{10}
\]
On a set where \(q^2J_q(H)\) and \(q^2J_q(\widetilde H)\) are bounded, the corresponding pointwise Lipschitz estimate is
\[
|\mathcal R(H)-\mathcal R(\widetilde H)|
\leq Cq^2\left[J_q(H)+J_q(\widetilde H)\right]
J_q(H-\widetilde H).
\tag{11}
\]
In particular the derivatives of \(\mathcal R\), regarded as a function of the two-jet, have sizes
\[
|\mathcal R_{D^2H}|\leq Cq^3J_q(H),\qquad
|\mathcal R_{DH}|\leq Cq^{5/2}J_q(H),\qquad
|\mathcal R_H|\leq Cq^2J_q(H)
\tag{12}
\]
when \(q^2J_q(H)\) is small. These are finite-dimensional jet estimates; they are not yet estimates for an inverse between analytic function spaces.

## Exact coefficient of the radial derivative

At a point with \(r=|x|>0\), rotate the real normal plane and the corresponding complex frame so \(x=(r,0)\). Write \(y_r\) and \(y_\perp\) for the tangential directions parallel and perpendicular to \(x\). Only the entry \(B_{1\bar1}\) depends on \(H_{rr}\), with coefficient \(q^2/4\). The determinant in (2) is affine in this entry. Therefore the full equation is affine in \(H_{rr}\), even though it is nonlinear in other second derivatives.

Differentiating (2) with respect to \(H_{rr}\) gives the following exact coefficient in \(4\sigma\):
\[
\boxed{\quad
\mathfrak a_r
=q\left[2-e^{-q^2H}+4q^2H+4q^3H_{2\bar2}\right].
\quad}
\tag{13}
\]
Here \(H_{2\bar2}\) is the transverse complex Hessian entry in the rotated frame, and does not contain \(H_{rr}\). In polar normal variables it is
\[
4H_{2\bar2}
=\frac1rH_r+\frac1{r^2}H_{\theta\theta}
+H_{y_\perp y_\perp}.
\tag{14}
\]
The sum of the first two terms in (14) is the transverse Cartesian normal Hessian. Its polar singularities should not be estimated separately at the center.

Equations (9) and (13) imply
\[
\left|\frac{\mathfrak a_r}{q}-1\right|
\leq Cq^2J_q(H)
\tag{15}
\]
under the same smallness condition. In particular, \(\mathfrak a_r\geq q/2\) when \(q^2J_q(H)\) is sufficiently small. The radial principal coefficient cannot vanish in this regime, including at the sonic hypersurface where a different eigenvalue vanishes.

Let \(\mathcal R^\circ\) denote (8) with \(H_{rr}\) set to zero, while retaining all other jet variables. Since the equation is affine in \(H_{rr}\), it becomes exactly
\[
\begin{aligned}
\mathfrak a_r H_{rr}={}&4\sigma
-\left(\frac\varepsilon r+9r\right)H_r
-\left(\frac\varepsilon{r^2}-3\right)H_{\theta\theta}
-12H\\
&-qH_{y_r y_r}
-(\varepsilon-3r^2)H_{y_\perp y_\perp}
-4\mathcal R^\circ.
\end{aligned}
\tag{16}
\]
Every second derivative on the right contains at most one radial derivative. The expression is analytic in its jet variables and in the analytic source wherever \(r>0\), \(\varepsilon>0\), and \(\mathfrak a_r\ne0\). Thus (16) is a genuine analytic Cauchy–Kowalevski normal form, with an explicit denominator estimate rather than an unspecified noncharacteristic hypothesis.

On an annulus beginning at \(r=b\sqrt\varepsilon\), the ratios \(q/r^2\) are bounded by constants depending only on \(b\). Consequently the polar factors in (16) can be expressed in scaled radial/angular norms without an additional singularity at the type-change circle. This algebra does not control the analytic radii of the solution during continuation: a fixed physical continuation radius still requires an estimate that propagates the weighted jet bound and the relevant angular and tangential analytic widths.

## Inner scaling

For a local tangential center \(y_0\), scale all spatial variables by
\[
X=x/\sqrt\varepsilon,\qquad
Y=(y-y_0)/\sqrt\varepsilon,\qquad
q=\varepsilon Q,\qquad Q=1+|X|^2.
\]
Then the linear operator is exactly \(\mathcal L_1\), and the weighted jet becomes
\[
|H|+\sqrt Q\,|D_{X,Y}H|+Q|D_{X,Y}^2H|.
\]
Equation (7) takes the form
\[
\sigma(\sqrt\varepsilon X,y_0+\sqrt\varepsilon Y)
=\tfrac14\mathcal L_1H+\varepsilon^2\widetilde{\mathcal R}_\varepsilon(H),
\]
where \(\widetilde{\mathcal R}_\varepsilon\) has the same quadratic weighted-jet bound on fixed scaled regions. Thus the inner nonlinear perturbation is genuinely of order \(\varepsilon^2\). Uniformly analytic data on a fixed noncharacteristic scaled Cauchy patch give a uniform local Cauchy–Kowalevski problem for sufficiently small \(\varepsilon\). This observation does not choose the Cauchy data needed for extension through the whole sonic circle, and does not supply the outer fixed-radius continuation estimate.
