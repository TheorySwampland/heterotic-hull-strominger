# Positive closed coefficient for the nonlinear flat tube

Date: 2026-11-15. Suppose the fixed analytic source in [the nonlinear flat-tube theorem](nonlinear-fixed-source-tube.md) satisfies
\[
\sigma_0(y):=\sigma(0,y)\le-\beta<0.
\]
After reducing the fixed real normal radius and the positive parameter range, the constructed family has
\[
\boxed{\qquad
\mathcal B_\varepsilon:=\kappa-2Dw_\varepsilon
\ge\frac\beta2q_\varepsilon^2\kappa>0,
\qquad q_\varepsilon=|x|^2+\varepsilon.
\qquad}
\tag{1}
\]
The form is closed by its definition. This is an additional flat local result for the same exact fixed-source family; it does not assert a curved or global extension. The derivation awaits separate review. The six construction notes remain unchanged.

## Leading Dirichlet profile

Let \(c<1/\sqrt3\) be the fixed inner Dirichlet radius used in the master theorem, and set
\[
Q_c=1+c^2,\qquad
H_{\rm lead}(x,y,\varepsilon)
=\frac{\sigma_0(y)}3
\left(1-\frac{Q_c^3\varepsilon^3}{q^3}\right).
\tag{2}
\]
This profile vanishes at \(r=c\sqrt\varepsilon\). Since
\(L_\varepsilon^x1=12\) and \(L_\varepsilon^x(q^{-3})=0\), it satisfies exactly
\[
L_\varepsilon^xH_{\rm lead}=4\sigma_0(y).
\tag{3}
\]
Its weighted second jet is uniformly bounded. Write
\[
E=H_\varepsilon-H_{\rm lead},\qquad
J_q(E)=|E|+\sqrt q\,|DE|+q|D^2E|.
\]
The comparison estimate needed below is
\[
\boxed{\qquad J_q(E)\le C\sqrt q\qquad}
\tag{4}
\]
throughout a fixed smaller real tube, uniformly in positive parameter. All derivatives here are real spatial derivatives.

## Inner and bridge comparison

In scaled coordinates \(X=x/\sqrt\varepsilon\), with physical \(y\) retained, the difference has zero inner Dirichlet data and satisfies
\[
\widehat L_\varepsilon E
=4\bigl[\sigma(\sqrt\varepsilon X,y)-\sigma_0(y)\bigr]
-\varepsilon A_1:D_y^2H_{\rm lead}
-\varepsilon^2\mathcal N_\varepsilon(H_\varepsilon).
\tag{5}
\]
The three right-hand terms have norms \(O(\sqrt\varepsilon)\), \(O(\varepsilon)\), and \(O(\varepsilon^2)\), respectively, in the uniform rotated Fourier-Wiener Hölder spaces of [the inner inverse](tangential-inner-inverse.md). The first estimate is the analytic normal Taylor estimate for the fixed source. The last follows from the already established bounded nonlinear solution, rather than a new perturbative construction.

The uniform inverse therefore gives a scaled \(C^{2,\alpha}\) error of size \(O(\sqrt\varepsilon)\), including the analytic boundary flux after fixed strip margins. In particular,
\[
\sqrt\varepsilon\,H_{\varepsilon,r}
\big|_{r=c\sqrt\varepsilon}
=\frac{2c}{Q_c}\sigma_0(y)+O(\sqrt\varepsilon).
\tag{6}
\]
This proves (4) on the inner disk.

The same size persists on the bridge \(c\sqrt\varepsilon\le r\le\sqrt\varepsilon\). To see this without constructing another nonlinear inverse, write the exact normalized equation as
\[
\mathcal L_\varepsilon H_\varepsilon
+\mathscr N_\varepsilon(H_\varepsilon)=4\sigma,
\qquad
\mathscr N_\varepsilon(H_\varepsilon)=O(q^2).
\]
Then
\[
\mathcal L_\varepsilon E
=4(\sigma-\sigma_0)
-A_\varepsilon:D_y^2H_{\rm lead}
-\mathscr N_\varepsilon(H_\varepsilon).
\tag{7}
\]
On the bounded scaled bridge, its forcing is \(O(\sqrt\varepsilon)\). The same holds after \(\partial_\theta\) and \(\sqrt\varepsilon D_y\), using fixed smaller strips inside those already provided for \(H_\varepsilon\). Cauchy estimates apply to the known analytic remainder. The linear bridge energy from [nonlinear-analytic-bridge.md](nonlinear-analytic-bridge.md), with these source bounds and the incoming error (5), gives a weighted state and velocity of size \(O(\sqrt\varepsilon)\). The radial equation recovers the second radial derivative. Since \(q\asymp\varepsilon\) on this annulus, (4) follows there as well.

## Exterior comparison with shifted damping

For \(r\ge\sqrt\varepsilon\), put
\[
U=E/r,\qquad t=\log(r/\sqrt\varepsilon),\qquad s=r^2/\varepsilon.
\]
The normalized base coefficients are
\[
b=\frac{8s}{1+s},\quad c_0=\frac{12s}{1+s},\quad
a=\frac{3s-1}{1+s},\qquad s\ge1.
\]
Because \(E=rU\), its radial coefficients become
\[
b_U=b+2,\qquad c_U=c_0+b+1.
\tag{8}
\]
They retain uniform damping. With cross coefficient two, the energy
\[
|U_t|^2+a|U_\theta|^2+(c_U+2b_U)|U|^2
+4\operatorname{Re}(U\overline{U_t})
\]
is uniformly coercive. Its differentiated coefficients satisfy
\[
-2(b_U-2)\le-8,\qquad a_t-4a\le-2,
\]
\[
(c_U)_t+2(b_U)_t-4c_U
=-\frac{4(21s^2+4s+1)}{(s+1)^2}\le-26.
\tag{9}
\]
For the weighted tangential state \(rD_yU\), the radial coefficients return exactly to \(b,c_0\), whose damping was established in the exterior theorem.

After radial normalization of (7) and division by \(r\), the forcing and its required state derivatives are uniformly bounded. Indeed,
\[
\sigma(x,y)-\sigma_0(y)=O(r),\qquad
A_\varepsilon:D_y^2H_{\rm lead}=O(q),\qquad
\mathscr N_\varepsilon(H_\varepsilon)=O(q^2),
\]
and \(q\asymp r^2\) in the exterior. Division by \(r\) leaves orders \(1,r,r^3\). The bounded multiplier \(r^2/q\) from radial normalization does not change them. The same estimates hold after \(\partial_\theta\) and \(rD_y\), on fixed smaller analytic strips. For the nonlinear remainder this follows by Cauchy estimates on the known bounded weighted jet, not by differentiating an unknown coefficient in radial time.

The incoming Cauchy data for \(U\) and its weighted state are uniformly bounded because the bridge error is \(O(\sqrt\varepsilon)\) at \(r=\sqrt\varepsilon\). The shifted damped energy therefore bounds that state uniformly to a fixed smaller \(R\). The base tangential term consumes only \(C(R-\sqrt\varepsilon)\) of tangential analytic width; reduce \(R\) once to preserve a fixed margin. No new angular-radius loss or nonlinear existence argument is needed.

The radial equation recovers \(U_{tt}\), so the full weighted second jet of \(U\) is bounded. Since \(E=rU\) and \(q\asymp r^2\), this proves (4) throughout the exterior. Combining the three regions proves the global comparison.

## Closed-coefficient expansion

Set
\[
F=\frac{\sigma_0(y)}3(q^3-Q_c^3\varepsilon^3).
\]
From (4) and the exponential remainder,
\[
w_\varepsilon=q+F+q^3E
+q\bigl(e^{q^2H_\varepsilon}-1-q^2H_\varepsilon\bigr),
\]
\[
\left|\operatorname{Hess}_{\mathbb C}(q^3E)\right|
\le Cq^{5/2},\qquad
\left|\operatorname{Hess}_{\mathbb C}
\bigl[q(e^{q^2H_\varepsilon}-1-q^2H_\varepsilon)\bigr]\right|
\le Cq^4.
\tag{10}
\]
The exact leading complex Hessian is
\[
\begin{aligned}
\operatorname{Hess}_{\mathbb C}F
={}&\frac{\sigma_0}{2}q^2I+2\sigma_0q\,xx^\top
+\frac{q^3-Q_c^3\varepsilon^3}{12}D_y^2\sigma_0\\
&+\frac{i}{2}q^2
\bigl[x(\nabla_y\sigma_0)^\top-(\nabla_y\sigma_0)x^\top\bigr].
\end{aligned}
\tag{11}
\]
The tangential Hessian term is \(O(q^3)\); the mixed normal-tangential term is \(O(q^{5/2})\). Since \(Dq=\kappa/2\), equations (10)–(11) give
\[
\boxed{\quad
\mathcal B_\varepsilon
=-\sigma_0 q^2\kappa
-4\sigma_0q\,i\partial q\wedge\bar\partial q
+O(q^{5/2}),
\quad}
\tag{12}
\]
in the fixed flat Hermitian norm, uniformly in positive parameter and \(y\).

When \(\sigma_0\le-\beta\), both displayed leading terms are nonnegative and the first is at least \(\beta q^2\kappa\). Reduce \(R\) and then \(\varepsilon_*\le R^2\) so that the error is bounded by \((\beta/2)q^2\kappa\). This proves (1) on a fixed real tube for every sufficiently small positive parameter, for the already constructed exact fixed-source family.
