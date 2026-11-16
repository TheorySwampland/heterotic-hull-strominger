# Nonlinear fixed-source solution on the elliptic inner core

Date: 2026-11-15. A prescribed analytic scalar source admits an actual nonlinear reciprocal solution on every sufficiently small inner core \(|x|<c\sqrt\varepsilon\), with any fixed \(c<1/\sqrt3\). The normalized correction is uniformly bounded, and its normal Cauchy data have an angular analytic strip of uniform width and a fixed physical tangential analytic strip. This supplies controlled nonlinear data for outward continuation. It does not cross the sonic region or produce a solution on a fixed real normal radius.

This is a new exploration derivation awaiting separate review. The uniform elliptic inverse and analytic-coordinate-parameter argument are detailed in [tangential-inner-inverse.md](tangential-inner-inverse.md). The scalar normalization and principal symbol agree with [tangential-sonic-geometry.md](tangential-sonic-geometry.md).

## Statement

Let \(\sigma(x,y)\) be a fixed real-analytic function near \(\{x=0\}\times\mathbb T^2\), periodic in \(y\). Suppose it has a bounded holomorphic extension to a fixed complex normal neighborhood and a tangential strip of width \(a>0\). Fix
\[
0<c<\frac1{\sqrt3},\qquad 0<\alpha<1.
\]
There exist \(\varepsilon_*>0\) and \(B<\infty\) such that, for every \(0<\varepsilon\le\varepsilon_*\), one can solve
\[
Dv_\varepsilon\wedge\kappa
+2(D\log v_\varepsilon)^2
=\sigma(x,y)\frac{\kappa^2}{2}
\tag{1}
\]
on \(\{|x|<c\sqrt\varepsilon\}\times\mathbb T^2\), with
\[
q=|x|^2+\varepsilon,\qquad
w_\varepsilon=v_\varepsilon^{-1}
=q\exp(q^2H_\varepsilon),\qquad
H_\varepsilon\big|_{|x|=c\sqrt\varepsilon}=0.
\tag{2}
\]
The correction has a uniform scaled \(C^{2,\alpha}\) bound. In particular,
\[
\|H_\varepsilon\|_{L^\infty}\le B,
\qquad
e^{-C B\varepsilon^2}
\le\frac{w_\varepsilon}{q}
\le e^{C B\varepsilon^2}.
\tag{3}
\]
No smallness assumption on the fixed source amplitude is required; reducing \(\varepsilon_*\) supplies the small parameter.

There are \(\delta>0\), \(a'>0\), independent of \(\varepsilon\), such that the outgoing normal derivative
\[
g_\varepsilon(\theta,y)
=\sqrt\varepsilon\,
\partial_rH_\varepsilon(c\sqrt\varepsilon\,e_\theta,y)
\tag{4}
\]
extends holomorphically to
\[
|\operatorname{Im}\theta|<\delta,
\qquad |\operatorname{Im}y|<a',
\]
with a uniform bound. One can take the explicit angular width
\[
\delta=\frac12\operatorname{arsinh}
\left(\frac{\sqrt{1-3c^2}}{2c}\right).
\tag{4a}
\]
The boundary value of \(H_\varepsilon\) is exactly zero. Every strictly smaller scaled normal disk also has a uniform scaled normal analytic radius; in physical coordinates that radius is proportional to \(\sqrt\varepsilon\).

The branch can be chosen smoothly, in fact locally analytically, in every positive parameter neighborhood. No smoothness at \(\varepsilon=0\) is asserted or needed here.

## Exact nonlinear rescaling

Use
\[
X=x/\sqrt\varepsilon,\qquad
Y=y/\sqrt\varepsilon,\qquad
Z=X+iY,\qquad
Q=1+|X|^2,\qquad t=\varepsilon^2.
\]
The scaled tangential torus has period \(2\pi/\sqrt\varepsilon\). Denote the correction in these variables again by \(H\). Then
\[
w=\varepsilon Q e^{tQ^2H},\qquad
v=\varepsilon^{-1}Q^{-1}e^{-tQ^2H}.
\]
Let \(\mathsf H_Z\) denote the complex Hessian in \(Z\), with \(\partial_{Z_j}=(\partial_{X_j}-i\partial_{Y_j})/2\). Define
\[
E_t(Q,H)
=\frac{e^{-tQ^2H}-1+tQ^2H}{t^2Q^2},
\tag{5}
\]
using its removable extension \(E_0=Q^2H^2/2\). The identities
\[
Q^{-1}e^{-tQ^2H}
=Q^{-1}-tQH+t^2QE_t,
\qquad
\log(Q^{-1}e^{-tQ^2H})=-\log Q-tQ^2H
\]
and the quadratic determinant expansion in complex dimension two give the exact equation
\[
\boxed{\quad
L_1H+t\mathcal N_t(H)=4\sigma_\varepsilon(X,Y),
\quad}
\tag{6}
\]
where
\[
\sigma_\varepsilon(X,Y)=\sigma(\sqrt\varepsilon X,\sqrt\varepsilon Y),
\]
\[
L_1H
=12H+12X\cdot\partial_XH
+A_1:(D_X^2H+D_Y^2H),
\qquad
A_1=(1-3|X|^2)I+4XX^\top,
\tag{7}
\]
and
\[
\mathcal N_t(H)
=\Delta_{X,Y}(QE_t(Q,H))
+16\det\bigl(\mathsf H_Z(Q^2H)\bigr).
\tag{8}
\]
In particular, all apparent singular quotients in the nonlinear remainder are removable. The small coefficient is exactly \(t=\varepsilon^2\), including the terms involving tangential derivatives.

The scaling of the scalar source is material. The physical source equals \(\varepsilon^{-2}\) times the source computed from \(Q^{-1}e^{-tQ^2H}\) in the \(Z\) coordinates. The first nonzero term of that latter source is \(tL_1H/4\), so it yields (6), with the original fixed source \(\sigma\).

## Uniform elliptic inverse

Set \(\Omega_\varepsilon=D_c\times\mathbb T^2_{2\pi/\sqrt\varepsilon}\), where \(D_c=\{|X|<c\}\). The two eigenvalues of \(A_1\) are
\[
1+|X|^2,\qquad 1-3|X|^2.
\]
Both are bounded below by positive constants on \(\overline D_c\). Thus the full four-dimensional matrix acting on \((X,Y)\) is uniformly elliptic.

The zeroth-order term in \(L_1\) is removed exactly by
\[
J=Q^3H,
\qquad
L_1H=Q^{-3}A_1:(D_X^2J+D_Y^2J).
\tag{9}
\]
Zero Dirichlet data for \(H\) are equivalent to zero Dirichlet data for \(J\). The barrier
\[
\psi(X)=c^2-|X|^2
\]
satisfies
\[
A_1:(D_X^2\psi+D_Y^2\psi)
=-4(1-|X|^2)\le-4(1-c^2).
\]
The maximum principle therefore bounds \(J\) in supremum norm by a fixed multiple of the source supremum norm, independently of the length of the tangential torus.

Boundary and interior Schauder estimates on fixed-size charts, combined with this barrier, yield
\[
\|L_1^{-1}f\|_{C^{2,\alpha}(\Omega_\varepsilon)}
\le C_c\|f\|_{C^{0,\alpha}(\Omega_\varepsilon)}.
\tag{10}
\]
The constants are independent of \(\varepsilon\) for \(0<\varepsilon\le1\). The local charts, coefficient bounds, and overlap multiplicities are uniform; taking supremum norms does not introduce the number of charts. Existence follows from the classical elliptic Dirichlet continuity method on each finite torus. Details and primary references are given in [the inner-inverse note](tangential-inner-inverse.md).

## Nonlinear contraction

The scaled source satisfies a uniform \(C^{0,\alpha}\) bound because it is the restriction of a fixed analytic source to \((\sqrt\varepsilon X,\sqrt\varepsilon Y)\). On any fixed ball
\(\|H\|_{C^{2,\alpha}}\le B\), formula (8) defines an analytic, locally Lipschitz map into \(C^{0,\alpha}\), with bounds independent of the tangential torus length and of small \(t\). It contains at most two derivatives of \(H\), products of such derivatives, and an analytic exponential. Hölder product constants are uniform on these domains.

Choose \(B\) larger than twice the uniform norm of \(4L_1^{-1}\sigma_\varepsilon\). The map
\[
H\longmapsto L_1^{-1}
\left(4\sigma_\varepsilon-t\mathcal N_t(H)\right)
\tag{11}
\]
preserves this ball and is a contraction once \(t=\varepsilon^2\) is sufficiently small. This proves the exact nonlinear solution of (6), and hence of (1), with the original fixed source.

The contraction takes place in the complexification of the Hölder spaces as well. The expression (8) is holomorphic there: the complex Hessian is a complex-linear differential operator, and its determinant is a polynomial. For real source, conjugation and uniqueness give a real correction. Positivity of \(w\) then follows from (2).

The nonlinear solution remains on the elliptic branch. Its scaled \(C^{2,\alpha}\) bound and the exact symbol in [tangential-sonic-geometry.md](tangential-sonic-geometry.md) show that the scaled principal matrix differs from the uniformly positive base matrix by \(O(\varepsilon^2)\). Reducing \(\varepsilon_*\) preserves a fixed ellipticity constant on \(D_c\).

## Uniform analytic Cauchy data

The analytic regularity needed for continuation follows from parameter-dependent copies of the same contraction. The angular width can be quantified by coercivity, instead of relying on an unspecified small Neumann neighborhood.

For normal rotations \(R_\theta\), pull the full real-coordinate equation back by \((X,Y)\mapsto(R_\theta X,Y)\). For real \(\theta\), the normal disk and its zero Dirichlet boundary condition are preserved. After the conjugation (9), the rotated linear operator is
\[
A_1(X):D_X^2J+A_1(R_\theta X):D_Y^2J.
\]
For a purely imaginary angle \(\theta=is\), the smaller eigenvalue of the real part of the second matrix is
\[
1-3|X|^2-4|X|^2\sinh^2s.
\]
A real part of \(\theta\) only rotates this matrix. Therefore, putting
\[
\delta_{\max}(c)=\operatorname{arsinh}
\left(\frac{\sqrt{1-3c^2}}{2c}\right),\qquad
\delta=\tfrac12\delta_{\max}(c),
\]
one has
\[
\operatorname{Re}A_1(R_\theta X)
\ge\tfrac34(1-3c^2)I
\qquad (|\operatorname{Im}\theta|\le\delta).
\]

This yields a uniform inverse throughout that explicit strip. For a scaled tangential Fourier frequency \(\eta\), the normal equation is
\[
A_1(X):D_X^2J_\eta-V_\eta(X)J_\eta=Q^3f_\eta,
\qquad V_\eta=\eta^\top A_1(R_\theta X)\eta,
\]
with zero boundary data and \(\operatorname{Re}V_\eta\ge c_0|\eta|^2\). Kato's modulus inequality, the normal barrier above, and a constant barrier give
\[
\|J_\eta\|_\infty
\le C(1+|\eta|^2)^{-1}\|Q^3f_\eta\|_\infty.
\]
Apply normal scalar boundary and interior Schauder estimates on balls of radius comparable to \((1+|\eta|^2)^{-1/2}\). The complex potential becomes a bounded zeroth-order coupling after rescaling; interpolation absorbs it into the usual scalar estimate. Restoring the Fourier factor then gives
\[
\|J_\eta(X)e^{i\eta\cdot Y}\|_{C^{2,\alpha}(\Omega_\varepsilon)}
\le C
\|Q^3f_\eta(X)e^{i\eta\cdot Y}\|_{C^{0,\alpha}(\Omega_\varepsilon)},
\]
uniformly in \(\eta\), the torus length, and the displayed complex-angle strip. Using the full joint mode Hölder norm is essential: it includes the frequency factor \(|\eta|^\alpha\) that controls boundary layers. A normal-only Hölder estimate with this same uniform constant would be false.

Sum these mode norms with the physical tangential Fourier weight \(e^{a'|\xi|}\), where \(\eta=\sqrt\varepsilon\xi\) and \(a'<a\). The resulting Wiener–Hölder spaces are Banach algebras with uniform product constants. The rotated nonlinear remainder still maps the order-two space analytically and locally Lipschitzly to the order-zero space. Its coefficients are bounded on the complex-angle strip. The fixed source has a uniformly bounded weighted norm there for sufficiently small \(\varepsilon\). Consequently the \(\varepsilon^2\) contraction holds uniformly on this entire strip, after reducing \(\varepsilon_*\) as needed. Constants may deteriorate as \(c\uparrow1/\sqrt3\); the permitted reduction of \(\varepsilon_*\) absorbs this deterioration.

The resulting solution is holomorphic in \(\theta\). For real \(\theta\), uniqueness identifies it with \(H(R_\theta X,Y)\). Boundary restriction and radial differentiation are bounded operations on the order-two space, so the boundary radial flux has precisely the angular strip in (4a), together with the fixed physical tangential strip from the Fourier weight. Rotation preserves the radial derivative and the boundary value is exactly zero. The mode estimate and its norm bookkeeping are detailed in [the inner-inverse note](tangential-inner-inverse.md).

For a complex physical tangential shift \(\zeta\), use the source
\[
\sigma(\sqrt\varepsilon X,\sqrt\varepsilon Y+\zeta).
\]
The flat operator and boundary condition are translation invariant in \(Y\). The same contraction is uniform for \(\zeta\) in a fixed smaller physical tangential strip. Real shifts identify the resulting family with \(H(X,Y+\zeta/\sqrt\varepsilon)\). Combining the rotation and translation parameters proves the joint strip statement (4).

Finally, on a strictly smaller normal disk, use real diffeomorphisms
\[
\Phi_\tau(X)=X+\chi(X)\tau,
\]
where \(\chi\) equals one on a chosen interior patch and vanishes near the boundary. Their pulled-back coefficients depend analytically on the parameter \(\tau\), regardless of the fact that \(\chi\) is only smooth in \(X\). For small \(\tau\), the transformed operator is again a uniformly small bounded perturbation of \(L_1\), and the source is holomorphic in \(\tau\). Uniform contraction and uniqueness identify the real-parameter solution with \(H\circ\Phi_\tau\). On the patch where \(\chi=1\), this gives a normal holomorphic extension with a fixed scaled radius. A finite collection of uniform interior patches gives the stated normal analytic radius on every compact scaled subdisk.

## Scope for continuation

At \(r=c\sqrt\varepsilon\), the reciprocal Cauchy data satisfy
\[
w=q,
\qquad
\partial_rw=2c\sqrt\varepsilon
+\varepsilon^{5/2}(1+c^2)^3g_\varepsilon(\theta,y).
\tag{12}
\]
Thus their deviation from the pure reciprocal profile is small, while the normalized derivative \(g_\varepsilon\) has uniform analytic control.

These are actual fixed-source nonlinear data, rather than a formal expansion or a linear response. The unresolved step is continuation from this elliptic inner core through the moving sonic region and then to a fixed real normal radius, with bounds strong enough to keep \(H\) controlled. Nothing in the inner contraction supplies that continuation automatically.

There is, however, a useful quantitative compatibility with the remaining unperturbed elliptic bridge. Set \(\rho_0=1/\sqrt3\). The integral of its angular exponential-growth coefficient is
\[
\mathcal B(c)=\int_c^{\rho_0}
\sqrt{\frac{1-3\rho^2}{1+\rho^2}}\,\frac{d\rho}{\rho}.
\tag{13}
\]
As \(c\uparrow\rho_0\),
\[
\delta(c)\asymp(\rho_0-c)^{1/2},\qquad
\mathcal B(c)=O((\rho_0-c)^{3/2}),
\qquad
\frac{\mathcal B(c)}{\delta(c)}\longrightarrow0.
\tag{14}
\]
Thus the starting radius can be chosen so that the explicitly supplied angular strip exceeds the linear bridge cost by any fixed factor. This removes an arithmetic mismatch between those two widths. A nonlinear bridge and fixed-radius continuation still require their own estimates.
