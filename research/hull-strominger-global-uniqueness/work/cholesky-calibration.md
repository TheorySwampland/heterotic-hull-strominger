# Cholesky energy calibration

Date: 2026-11-15. The previously constructed fixed-mean counterexample to the coordinate-connection estimate does not refute the positive Cholesky-potential estimate. Its Cholesky energy and torsion energy have the same logarithmic order, uniformly in the parameter used to fix the full harmonic mean. A Taub–NUT core gives a different local effect: diagonal Cholesky energy grows cubically while its off-diagonal energy grows linearly. The uncontrolled first-derivative cost of compact gluing prevents that core calculation from becoming a counterexample. These are exploration derivations awaiting separate review.

## Surface and balanced extension

Use the actual periodic Kähler matrix \(K_\delta\) from [complex connection](complex-connection.md), with exponent \(a=1/4\). Write

\[
\rho=\det K_\delta,\qquad u=\log\rho,\qquad
Z=(K_\delta)_{z\bar z},\qquad v=\log Z,
\]

\[
F_\delta=\int|\partial u|_{K_\delta}^2dV_{K_\delta},
\qquad
V_\delta=\int|\partial v|_{K_\delta}^2dV_{K_\delta}.
\]

The physical tangent matrix of the base is \(K_\delta^T\). Its Cholesky diagonal is \((Z,\rho/Z)\); denote its strictly lower connection form by \(\phi_K\). The following discussion uses the same ordered coordinate flag throughout.

On the product with the inactive elliptic factor, take the whole family used for full normalization:

\[
G_{\delta,T}=\operatorname{diag}((\rho+T)K_\delta,\rho),
\qquad T\geq0.
\tag{1}
\]

Put \(h=\rho+T\), \(q=\log h\), and \(s=\rho/(\rho+T)\). Then \(\partial q=s\partial u\), with \(0\leq s\leq1\). Its Cholesky diagonal logarithms are

\[
q+v,\qquad q+u-v,\qquad u,
\tag{2}
\]

and its strictly lower form is \(\phi_K\), extended by zero in the third direction. Multiplying the base block by \(h\) does not change the ratio of its two Cholesky diagonal entries.

Since \(f\,dV_G=h\,dV_K\) and every derivative lies in the base, contraction introduces the cancelling factor \(h^{-1}\). Thus, suppressing the fixed elliptic volume,

\[
\begin{aligned}
E_\Pi(\delta,T)
=\int\bigl(&|\partial(q+v)|_K^2
+|\partial(q+u-v)|_K^2
+|\partial u|_K^2+2|\phi_K|_K^2\bigr)dV_K,\\
E_T(\delta,T)
&=\int(1+s^2)|\partial u|_K^2dV_K.
\end{aligned}
\tag{3}
\]

In particular,

\[
F_\delta\leq E_T(\delta,T)\leq2F_\delta,
\qquad E_\Pi(\delta,T)\geq F_\delta.
\tag{4}
\]

The universal off-diagonal flag bound in [positive potential](positive-potential.md), applied to (1), gives

\[
\int|\phi_K|_K^2dV_K\leq CE_T(\delta,T)\leq2CF_\delta.
\]

Therefore

\[
E_\Pi(\delta,T)\leq C(F_\delta+V_\delta)
\tag{5}
\]

with a constant independent of both \(\delta\) and \(T\). Only the diagonal quantity \(V_\delta\) needs a new estimate.

## Uniform diagonal energy

Recall the notation of the periodic construction:

\[
d=\delta^2,\quad t=|w|^2,\quad M=t+d,\quad P=M^a,
\qquad
Z=\ell+B P,\quad B=b_{z\bar z},
\]

inside the normal coordinate disk. The second diagonal entry of \(K_\delta\) is denoted by \(T_K\), to distinguish it from the balanced parameter in (1). It satisfies \(T_K\leq CM^{a-1}\) in this disk. The positive cofactor matrix gives

\[
\rho|\partial\log Z|_K^2
\leq2\left(
T_K\frac{|Z_z|^2}{Z^2}
+\frac{|Z_w|^2}{Z}
\right).
\tag{6}
\]

All constants below are independent of \(d\). Outside the inner normal disk, the coefficients have a fixed positive floor and uniformly bounded derivatives, so that part of \(V_\delta\) is bounded.

In the inner disk there are three base regions.

* On the core, \(\ell=0\), \(B=1\), and \(Z=P\). Hence \(Z_z=0\), while
    \[
    \frac{|Z_w|^2}{Z}
    =a^2M^{a-2}t\leq CM^{a-1}.
    \]
    This is integrable uniformly in \(d\).
* Where \(\ell\) turns on, still \(B=1\), and \(|\ell_z|^2\leq C\ell^{7/4}\). Thus
    \[
    T_K\frac{|Z_z|^2}{Z^2}
    \leq CM^{a-1}\frac{\ell^{7/4}}{(\ell+M^a)^2}
    \leq CM^{3a/4-1}.
    \]
    Also \(|Z_w|^2/Z\leq CM^{a-1}\). At \(a=1/4\), the worse exponent is \(-13/16>-1\).
* Where \(b\) changes, \(\ell=L>0\) is constant, \(Z\geq L/2\), and \(Z_z=B_zP\). The two terms in (6) are bounded respectively by
    \[
    CM^{3a-1},\qquad CM^{2a-1}.
    \]
    Both are uniformly integrable for the fixed positive exponent \(a=1/4\).

Radial integration in the complex \(w\)-plane is a fixed multiple of \(dt\). These bounds prove

\[
\boxed{\qquad V_\delta\leq C.\qquad}
\tag{7}
\]

The estimate covers the complete periodic construction, including both gluing regions; it is not merely a punctured-core calculation.

## The determinant energy really is logarithmic

The earlier note supplies \(F_\delta\leq C(1+\log(1/\delta))\). A matching lower bound follows from a fixed positive-area base region on which \(b=b_*>0\), \(\ell=L>0\), and the off-diagonal coefficient vanishes. There

\[
\rho=LT_K,
\qquad
T_K=\kappa+b_*aM^{a-2}(d+at)
+\frac{M^{-a-1}}{1-a}(d+(1-a)t).
\]

Choose a fixed sufficiently small \(t_0>0\) and a fixed sufficiently large \(A>1\). For \(Ad\leq t\leq t_0\), the \(b_*a^2t^{a-1}\) term dominates the other terms, and its differentiated version dominates their derivatives. Increasing \(A\) and decreasing \(t_0\), independently of \(d\), gives

\[
\left|\frac{\partial_tT_K}{T_K}\right|\geq\frac c t.
\]

The Fisher density is exactly \(L t|\partial_t\log T_K|^2\) on this region. Therefore

\[
F_\delta\geq c\int_{Ad}^{t_0}\frac{dt}{t}
\geq c\log(1/\delta)-C.
\]

Together with the upper bound, this proves

\[
F_\delta\asymp\log(1/\delta)
\quad\text{as }\delta\downarrow0.
\tag{8}
\]

Equations (4), (5), (7), and (8) now imply, uniformly for all \(T\geq0\),

\[
\boxed{\quad
\frac12\leq\frac{E_\Pi(\delta,T)}{E_T(\delta,T)}\leq C
\quad\text{for sufficiently small }\delta.
\quad}
\tag{9}
\]

Thus the same metrics have a divergent coordinate-connection ratio and a bounded Cholesky-potential ratio.

## Full harmonic mean

The normalization in [fixed harmonic mean](normalized-connection.md) chooses \(T=T_\delta\), passes to an elliptic covering in the inactive third coordinate, and rescales the full metric by a constant. Estimate (9) is uniform in \(T\), including this choice.

A constant whole-metric rescaling adds constants to the three Cholesky diagonal logarithms and leaves \(\Pi\) unchanged as a differential form. Both \(E_\Pi\) and \(E_T\) scale by the same factor. Multiplication of the inactive fiber coefficient by a constant likewise only changes its logarithm by a constant; both energies acquire the same measure factor. The fiber covering has exactly this local effect and introduces no new derivatives.

Consequently (9) holds for the normalized sequence with the one fixed full harmonic mean specified in that note. The known counterexample to the coordinate estimate therefore does not become a counterexample to the new potential estimate after its exact normalization.

## Taub–NUT diagonal growth

A different local effect occurs in the complete Taub–NUT model used in [Taub–NUT core](taub-nut-core.md). Fix its positive mass \(m\), and write

\[
r=\frac{u^2+v^2}{2},\qquad y=\frac{u^2-v^2}{2},
\qquad
|z_1|^2=(r+y)e^{4my},\qquad
|z_2|^2=(r-y)e^{-4my}.
\]

The normalized potential is \(2r+2m(r^2+y^2)\). Differentiation in \(s_i=\log|z_i|^2\) gives the first metric coefficient

\[
\boxed{\quad
A:=(K_{\rm TN})_{1\bar1}
=e^{-4my}
\frac{1+4m(r-y)+8m^2r(r-y)}{1+4mr}.
\quad}
\tag{10}
\]

For example, its toric first derivative is
\(\partial_{s_1}\Phi=r+y+2m(r^2-y^2)\), which gives (10) after another differentiation and division by \(|z_1|^2\). The companion second diagonal coefficient is obtained by \(y\mapsto-y\); together with the mixed coefficient these have determinant one, as required.

On a fixed angular sector \(|y|\leq r/2\),

\[
\log A=-4my+O(\log r),\qquad
|d(\log A+4my)|_{K_{\rm TN}}\leq C/r.
\]

The Gibbons–Hawking expression gives \(|dy|^2\) bounded above and below by positive constants at large \(r\). Hence \(|d\log A|\geq c>0\) on that sector for sufficiently large radius. Its volume grows like \(R^3\), so

\[
\boxed{\quad
\int_{\{r\leq R\}}|\partial\log A|_{K_{\rm TN}}^2dV_{K_{\rm TN}}
\geq cR^3.
\quad}
\tag{11}
\]

In contrast, the off-diagonal flag energy is only of linear order. Ricci flatness gives \(\Delta\log A=|\phi|^2\). At fixed angular coordinate \(c=y/r\), the mean radial derivative of (10) is

\[
\frac{A_0'(r)}{A_0(r)}
\left(1-\frac{\log(1+2A_0(r))}{2A_0(r)}\right)
-\frac{4m}{1+4mr},
\qquad A_0(r)=4mr+8m^2r^2.
\]

It is asymptotic to \(1/r\); the angular mean of the derivative of \(-4my\) vanishes. The radial divergence formula has flux proportional to \(r^2\) times this mean. Thus

\[
\int_{\{r\leq R\}}|\phi|^2dV_{K_{\rm TN}}\asymp R.
\tag{12}
\]

Equations (11)–(12) isolate a genuine diagonal energy concentration in a Ricci-flat core. They do not contradict the compact flag estimate, whose integration by parts has no boundary; here the boundary flux is essential.

## Limit of the core test

For a general balanced product \(G=\operatorname{diag}(hK,\det K)\), both \(E_\Pi\) and \(E_T\) reduce to first-derivative base energies with the factor \(h\) cancelled. The small reciprocal floor used in [global curvature barrier](global-curvature.md) suppresses curvature-squared and torsion-derivative-squared errors, but it does not suppress these first-derivative costs.

The Taub–NUT construction therefore still lacks an upper bound on the determinant Fisher energy of the compact Kähler gluing region sufficiently small compared with (11). The unweighted cost of the warp cutoff must also be retained. No global divergent \(E_\Pi/E_T\) ratio follows from (11), and no counterexample to the oscillation-free estimate is obtained here.
