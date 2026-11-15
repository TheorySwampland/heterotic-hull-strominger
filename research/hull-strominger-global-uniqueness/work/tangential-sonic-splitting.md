# Sonic splitting under Hermitian perturbation

Small Hermitian perturbations can separate the full sonic hypersurface from the hypersurface where the normal two-variable equation becomes hyperbolic. This separation occurs for the admissible fixed periodic perturbation \(H=\tau\sin y_2\) in \(w=q\exp(q^2H)\). It cannot be removed by coordinate changes preserving the function class that is smooth in the normal variable and analytic in the tangential variable for arbitrary functions in that class.

An explicit divergence-free complex-Hessian-cofactor model then shows failure of smooth normal Cauchy propagation from the full sonic surface. The conclusion is an obstruction to extending the existing coercive-core and hyperbolic-exterior inverse by smallness alone. It does not prove nonexistence of every possible inverse for the nonlinear principal operator. This new derivation awaits independent review.

## Fixed normal restriction

Let \(K\) be a two-by-two Hermitian principal matrix and write

\[
K=U+iV,
\qquad
U=\operatorname{Re}K,
\qquad
V=\begin{pmatrix}0&v\\-v&0\end{pmatrix}.
\]

Its realification in the fixed coordinates \((x_1,x_2,y_1,y_2)\) is

\[
\mathcal K=
\begin{pmatrix}U&V\\-V&U\end{pmatrix}.
\]

The normal restriction to covectors spanned by \(dx_1,dx_2\) is \(U\). Direct calculation gives

\[
\det U=\det K+v^2.
\tag{1}
\]

At a full sonic point where \(K\) is positive semidefinite of complex rank one, \(\det K=0\). If \(v\ne0\), (1) implies that \(U\) is strictly positive definite. By continuity, the normal equation remains elliptic on an open collar across the full sonic hypersurface, including part of the side where \(K\) is indefinite.

Therefore a common interface for the two arguments used in the unperturbed inverse requires an additional condition: the normal restriction must also degenerate at the full sonic interface. In the original Hermitian frame this forces \(v=0\) there. Equivalently, the complex null line must contain a nonzero real normal covector, after multiplication by a complex phase. Smallness of \(v\) does not imply this condition.

## Exact admissible perturbation

For the nonlinear scalar ansatz, use the principal matrix supplied by direct differentiation:

\[
C=4w\,\partial\bar\partial\log w-I,
\qquad
K=w\,\operatorname{adj}C.
\tag{2}
\]

The positive scalar multiplier in the linearized equation does not affect the signature or null space. Take

\[
q=\varepsilon+|x|^2,
\qquad
w=q\exp(q^2H),
\qquad
H=\tau\sin y_2.
\]

This \(H\) is fixed, periodic, independent of \(\varepsilon\) and \(x\), and arbitrarily small with \(\tau\). On \(y_2=0\), one has \(w=q\), and the real part of \(\partial\bar\partial(q^2H)\) vanishes. Its mixed entry is

\[
\bigl(\partial\bar\partial(q^2H)\bigr)_{1\bar2}
=i\tau qx_1.
\]

At \(x=(r,0)\), equations (2) consequently give exactly

\[
K=
\begin{pmatrix}
q&-4i\tau q^3r\\
4i\tau q^3r&\varepsilon-3r^2
\end{pmatrix}.
\tag{3}
\]

The real normal block is the unperturbed diagonal matrix. Its sonic radius is

\[
r_b=\sqrt{\varepsilon/3}.
\]

The full Hermitian sonic radius on this ray instead solves

\[
\varepsilon-3r_s^2
=16\tau^2(\varepsilon+r_s^2)^5r_s^2.
\tag{4}
\]

For \(\tau\ne0\), the left side minus the right side is positive at zero, negative at \(r_b\), and strictly decreasing for positive radius. Thus there is a unique \(r_s\in(0,r_b)\). At this full sonic point, \(K\) is positive semidefinite of rank one but

\[
\operatorname{Re}K
=\operatorname{diag}
\left(q,16\tau^2q^5r_s^2\right)>0.
\]

For \(r_s<r<r_b\) on the same ray, the full matrix is indefinite while its normal restriction remains positive. The sonic determinant is simple because the scalar function in (4) has nonzero radial derivative. The radial gap satisfies

\[
r_b-r_s
=\frac{16\tau^2q_s^5r_s^2}{3(r_b+r_s)}
\asymp\tau^2\varepsilon^{11/2}
\]

as \(\varepsilon\downarrow0\) with fixed nonzero sufficiently small \(\tau\). Its small size does not restore smooth Cauchy estimates at arbitrarily high normal frequency.

The calculation is pointwise on \(y_2=0\). The full sonic set may also vary with the tangential variable; no product-shape assumption for that hypersurface is made here.

## Generic tangent dependence

The imaginary perturbation has an exact formula for a general real \(H\):

\[
\operatorname{Im}K_{12}
=-w^2\left[
4q(x_1H_{y_2}-x_2H_{y_1})
+q^2(H_{x_1y_2}-H_{x_2y_1})
\right].
\tag{5}
\]

Indeed, the imaginary part of the complex Hessian entry is one quarter of the difference of the two mixed real derivatives, and \(K_{12}=-wC_{12}\). This verifies (5) directly from (2).

Equivalently, the positively normalized matrix \(G=e^{-2q^2H}K\) satisfies the simpler exact identity

\[
\operatorname{Im}G_{12}
=-4q^3(x_1H_{y_2}-x_2H_{y_1})
-q^4(H_{x_1y_2}-H_{x_2y_1}).
\]

This scalar normalization preserves the sonic set, signature, and normal/full-sonic mismatch.

Assume \(H\) is smooth up to \(\varepsilon=0\), set \(H_0(y)=H(0,y,0)\), and put \(x=\sqrt\varepsilon X\), \(q=\varepsilon Q\). On bounded scaled normal sets,

\[
\operatorname{Im}K_{12}
=-4\varepsilon^{7/2}Q^3
\left[X_1\partial_{y_2}H_0-X_2\partial_{y_1}H_0\right]
+O(\varepsilon^4).
\tag{6}
\]

Thus, along full sonic points with a scaled normal limit \(X_0\) for which the displayed bracket is nonzero, the normal block is strictly positive for every sufficiently small positive parameter. If \(\nabla_yH_0\ne0\), the bracket vanishes only in the two aligned normal directions on a limiting normal circle. The mismatch therefore follows from generic tangential dependence of the core value; it does not require the special sine example. This statement does not identify \(H_0\) with a source coefficient.

## Coordinate change preserving partial analyticity

Consider the local function class consisting of arbitrary smooth functions of \(x\) with real-analytic dependence on \(y\). Suppose a smooth local diffeomorphism

\[
(x,y)\longmapsto(X(x,y),Y(x,y))
\]

preserves that class under pullback for every function in the class. Its normal component must be independent of \(y\).

Indeed, if \(\partial_yX\ne0\) at some point, choose a linear functional \(\ell\) for which \(\ell(X)\) changes nontrivially along a tangential curve. Apply the pullback to a function depending only on \(\ell(X)\), with profile

\[
g(s)=
\begin{cases}
0,&s\le0,\\
e^{-1/s^2},&s>0.
\end{cases}
\]

After translating its argument, the pullback vanishes on one side of the tangential curve but is nonzero on the other. It is not analytic in that tangential variable. Thus class preservation forces \(X=\Phi(x)\). The tangential component may depend smoothly on \(x\) and analytically on \(y\), subject to the usual invertibility conditions.

Under such a coordinate change, the new normal covectors \(dX\) still span the original normal cotangent space. The restricted principal form therefore changes by a real congruence, preserving strict positivity. Consequently the positive normal block at the full sonic points of (3) cannot be converted to a degenerate or hyperbolic normal block by a coordinate change preserving this partial-analytic class.

If a proposed flattening uses \(X(x,y)\) with nontrivial tangential dependence, it requires additional normal analyticity or a different regularity framework. Its compatibility with the present normal Sobolev estimate cannot be inferred from smoothness or smallness of the coordinate change.

## Divergence-free cofactor countermodel

The distinction is visible in a model satisfying a stronger algebraic condition than mere Hermitian symmetry. Put \(z_1=t+iy_1\), \(z_2=s+iy_2\), and

\[
\phi_\delta
=2\delta^2t^2-\frac23t^3+2s^2-4\delta t y_2.
\]

Then

\[
\partial\bar\partial\phi_\delta
=\begin{pmatrix}
\delta^2-t&-i\delta\\
i\delta&1
\end{pmatrix},
\qquad
K_\delta
=\operatorname{adj}(\partial\bar\partial\phi_\delta)
=\begin{pmatrix}
1&i\delta\\
-i\delta&\delta^2-t
\end{pmatrix}.
\tag{7}
\]

Its realification is divergence free directly: its only nonconstant entries are the two diagonal copies of \(\delta^2-t\), located in the \(s\) and \(y_2\) directions. It has simple determinant \(\det K_\delta=-t\), is positive semidefinite for \(t\le0\), and is an arbitrarily small smooth perturbation of \(K_0=\operatorname{diag}(1,-t)\) on a fixed coordinate box.

The principal operator even has the exact smooth frame decomposition

\[
\mathcal P_\delta
=(\partial_t+\delta\partial_{y_2})^2
+(\partial_{y_1}-\delta\partial_s)^2
-t(\partial_s^2+\partial_{y_2}^2).
\]

Thus the sonic surface is noncharacteristic in the normal time direction and an adapted frame normal form exists. The positive frame direction \(\partial_{y_1}-\delta\partial_s\), however, contains a normal derivative. Making it a purely tangential analytic direction requires a new normal coordinate such as \(S=s+\delta y_1\), which fails the class-preservation condition above. The obstruction concerns the regularity splitting, not the existence of a smooth frame normal form.

Take periodic tangential variables \(y\) and a periodic normal angular coordinate \(s\). The coefficients are independent of all three periodic coordinates. Projection to the zero tangential Fourier mode reduces the equation to

\[
u_{tt}+(\delta^2-t)u_{ss}=0.
\tag{8}
\]

At the full sonic initial surface \(t=0\), prescribe zero displacement and smooth normal velocity with positive Fourier coefficients \(g_n=e^{-\sqrt n}\), \(n\ge1\). These data are constant, hence analytic, in the tangential variables. Any periodic smooth solution would have normal Fourier coefficients satisfying

\[
u_n''=n^2(\delta^2-t)u_n,
\qquad u_n(0)=0,\quad u_n'(0)=e^{-\sqrt n}.
\]

For \(0<t\le\delta^2/2\), positive ODE comparison yields

\[
u_n(t)\ge e^{-\sqrt n}
\frac{\sinh(n\delta t/\sqrt2)}{n\delta/\sqrt2}.
\tag{9}
\]

At every such positive time, this sequence grows faster than any polynomial and is not the Fourier sequence of a distribution. Thus the full-sonic Cauchy problem has no smooth solution for these admissible mixed-regularity data. Periodicity and preservation of tangential Fourier modes are explicit hypotheses of this countermodel.

The cofactor model (7) and the admissible nonlinear perturbation (3) serve different purposes. Model (7) disproves the proposed structural implication from cofactor divergence freedom and a simple full-sonic determinant to smooth normal propagation. Formula (3) shows that the normal/full-sonic splitting actually occurs within \(w=q\exp(q^2H)\). Neither statement identifies every possible inverse or boundary selection for the nonlinear problem.

## Consequence for the perturbed inverse strategy

The current construction needs more than a small principal perturbation and cofactor identities. A common inner/outer interface must retain the appropriate normal degeneracy relative to the fixed regularity splitting. After an admissible flattening, the exterior angular operator must remain nonnegative with the required inverse-energy form inequality, while the inner problem must retain a coercive form and controlled commutators at its degeneracy.

Relative tangential derivative bounds are also additional conditions. A rotating null space can violate them even for a positive divergence-free cofactor matrix; [tangential-kernel-rotation.md](tangential-kernel-rotation.md) gives explicit examples and distinguishes an allowed real-coordinate repair from a repair mixing normal and tangential variables. Cofactor divergence freedom is a contracted differential identity and does not enforce those relative form inequalities.

No perturbed inverse on the existing partial-analytic scale follows from the present calculation. A different construction could instead solve across the intervening elliptic normal region, use stronger normal analyticity, or use another function space; each would require new estimates.
