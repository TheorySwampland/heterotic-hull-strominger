# Uniform elliptic inverse on the scaled inner tube

Date: 2026-11-15. On a fixed scaled normal disk strictly inside the sonic radius, the normalized operator has a Dirichlet inverse whose Hölder norm is independent of the length of the scaled tangential torus. This gives an ordinary contraction for a second-order analytic nonlinear remainder carrying the factor \(\varepsilon^2\). An analytic coordinate-parameter argument supplies a uniform angular strip for the boundary flux and a uniform scaled-normal analytic radius in the interior.

This is a supporting analytic lemma. The exact nonlinear rescaling must be supplied separately before applying the contraction to the scalar source equation. The new derivation awaits separate review.

## Scaled domain and conjugation

Fix \(0<c<1/\sqrt3\), \(0<\alpha<1\), and a lower torus-length bound \(L_0>0\). Set
\[
\Omega_L=D_c\times(\mathbb R/L\mathbb Z)^2,
\qquad L\ge L_0,
\qquad D_c=\{X\in\mathbb R^2:|X|<c\},
\]
\[
Q=1+|X|^2,\qquad
A=(1-3|X|^2)I+4XX^\top.
\]
The scaled normalized operator is
\[
\mathcal L_1H
=12H+12X\cdot\partial_XH
+A:(D_X^2H+D_Y^2H).
\tag{1}
\]
Impose \(H=0\) on \(\partial D_c\times\mathbb T_L^2\), with periodicity in \(Y\).

Put \(J=Q^3H\). Direct conjugation gives
\[
\mathcal L_1H=Q^{-3}\mathcal BJ,
\qquad
\mathcal B=A:(D_X^2+D_Y^2).
\tag{2}
\]
The eigenvalues of \(A\) are \(Q\) in the normal radial direction and \(1-3|X|^2\) in the normal angular direction. Hence the four-dimensional principal matrix \(\operatorname{diag}(A,A)\) has ellipticity bounds
\[
(1-3c^2)I\le\operatorname{diag}(A,A)\le(1+c^2)I.
\tag{3}
\]
They are independent of \(L\). The conjugated operator has no zeroth-order term, which permits the maximum-principle argument below; the positive zeroth-order term in (1) should not be treated directly by that argument.

## Uniform Dirichlet estimate

For \(\psi(X)=c^2-|X|^2\),
\[
\mathcal B\psi=-2\operatorname{tr}A=-4(1-|X|^2).
\]
If \(\mathcal BJ=F\) with zero Dirichlet boundary data, comparison with multiples of \(\psi\) gives
\[
\|J\|_{C^0(\Omega_L)}
\le\frac{c^2}{4(1-c^2)}\|F\|_{C^0(\Omega_L)}.
\tag{4}
\]
This estimate has no dependence on the tangential torus length.

Choose a fixed coordinate radius smaller than both the normal boundary chart radius and \(L_0/4\). Interior and boundary Schauder estimates on such charts have uniform constants: the boundary is a product of one fixed circle with a flat torus, and the coefficients depend only on \(X\). Taking suprema of these local estimates does not introduce the number of charts. Hölder quotients for pairs farther apart than the fixed chart radius are controlled by the supremum norm of the corresponding derivative. Therefore
\[
\|J\|_{C^{2,\alpha}(\Omega_L)}
\le C\left(\|F\|_{C^{0,\alpha}(\Omega_L)}+\|J\|_{C^0(\Omega_L)}\right),
\tag{5}
\]
with \(C=C(c,\alpha,L_0)\) independent of \(L\). The standard local boundary and global Schauder estimates used here are stated and proved in [Viaclovsky's MIT Lecture 14](https://ocw.mit.edu/courses/18-156-differential-analysis-spring-2004/ce79c61af06dfa75f3bc665ffa43c2ef_da3.pdf). The independence of the large torus length follows from the fixed-chart argument just given, not from an unspecified diameter-dependent global constant.

Existence can be obtained by the continuity method; see [MIT Lecture 15](https://ocw.mit.edu/courses/18-156-differential-analysis-spring-2004/23ec7373e584754f3ddf0157ac29d664_da4.pdf). There is also a direct variational construction. With \(\mu=Q^{-3}\),
\[
\operatorname{div}_X(\mu A)=0,
\qquad
\mathcal BJ=Q^3\operatorname{div}_{X,Y}
\left(\mu\operatorname{diag}(A,A)\nabla J\right).
\]
The Dirichlet Poincaré inequality in the fixed normal disk, applied for each \(Y\), gives coercivity independently of \(L\). Lax–Milgram yields a weak solution, and local boundary and interior regularity yield the classical solution. Uniqueness follows from (4).

Multiplication by \(Q^{\pm3}\) is uniformly bounded on the relevant Hölder spaces. Combining (2), (4), and (5) therefore proves
\[
\boxed{\quad
\mathcal L_1:C^{2,\alpha}_0(\Omega_L)\longrightarrow C^{0,\alpha}(\Omega_L)
\text{ is invertible},\qquad
\|\mathcal L_1^{-1}f\|_{2,\alpha}\le C_*\|f\|_{0,\alpha},
\quad}
\tag{6}
\]
where \(C_*\) is independent of \(L\). The subscript zero denotes the normal Dirichlet condition, not a condition in the periodic variables.

## Nonlinear contraction criterion

Suppose the exact rescaled equation has the form
\[
\mathcal L_1H+\varepsilon^2\mathcal N_\varepsilon(H)=f_\varepsilon,
\qquad H|_{\partial D_c}=0,
\tag{7}
\]
and assume the following bounds are independent of \(\varepsilon\) and \(L\):

* \(\|f_\varepsilon\|_{0,\alpha}\le G\).
* On each fixed ball \(\|H\|_{2,\alpha}\le M\), the map \(\mathcal N_\varepsilon:C^{2,\alpha}\to C^{0,\alpha}\) has a uniform bound and a uniform Lipschitz constant.
* The nonlinear map has a complex analytic extension on a neighborhood of that ball when analytic parameter dependence is required.

These are ordinary Banach-space bounds for an analytic second-order expression. Products and analytic functions of the second jet are locally Lipschitz from \(C^{2,\alpha}\) to \(C^{0,\alpha}\); the Hölder multiplication constants do not depend on the size of the torus.

Choose a ball with radius larger than \(2C_*G\). For sufficiently small \(\varepsilon\), the map
\[
H\longmapsto\mathcal L_1^{-1}
\left(f_\varepsilon-\varepsilon^2\mathcal N_\varepsilon(H)\right)
\tag{8}
\]
maps that ball strictly into itself and is a contraction. The smallness threshold is independent of \(L\). This proves a unique solution in that ball, with a uniform \(C^{2,\alpha}\) bound. No derivative-loss iteration is involved on this strictly elliptic inner domain.

For the geometric scaling \(X=x/\sqrt\varepsilon\), \(Y=y/\sqrt\varepsilon\), one has \(L=2\pi/\sqrt\varepsilon\). A fixed analytic source \(\sigma(x,y)\) gives a uniformly bounded scaled Hölder source \(\sigma(\sqrt\varepsilon X,\sqrt\varepsilon Y)\). Thus the long tangential torus does not weaken the small factor \(\varepsilon^2\).

## Uniform analytic angular strip

Assume in addition that the coefficients of the equation and the source have uniform analytic extensions in the normal variables on a neighborhood of \(\overline D_c\), and that the nonlinear map in (7) is analytic in its second jet. This holds for a flat analytic scalar expression after a valid rescaling and for a source analytic on a fixed physical normal neighborhood, after restricting the positive parameter range.

Use the complex rotation
\[
R_\theta=
\begin{pmatrix}\cos\theta&-\sin\theta\\\sin\theta&\cos\theta\end{pmatrix}.
\]
For real \(\theta\), put \(H_\theta(X,Y)=H(R_\theta X,Y)\). The normal domain and zero boundary condition are unchanged. In the linear part, normal rotation covariance gives
\[
\mathcal L_{1,\theta}
=12+12X\cdot\partial_X
+A(X):D_X^2
+\bigl[R_\theta A(X)R_\theta^\top\bigr]:D_Y^2.
\tag{9}
\]
Its coefficients depend analytically on \(\theta\). Near any real rotation angle,
\[
\|\mathcal L_{1,\theta}-\mathcal L_{1,\theta_0}\|_{C^{2,\alpha}\to C^{0,\alpha}}
\le C|\theta-\theta_0|,
\tag{10}
\]
uniformly in \(L\). The real-angle operators have the same uniform elliptic inverse estimate. A Neumann perturbation therefore gives a uniformly bounded complex inverse for \(|\operatorname{Im}\theta|<\delta\), after choosing one sufficiently small \(\delta>0\). The pulled-back source and nonlinear map have the same uniform analytic parameter dependence on a possibly smaller strip.

The contraction (8), now with the rotated coefficients, remains uniform on this complex strip. Its iterates are holomorphic in \(\theta\) and converge uniformly in \(C^{2,\alpha}\), so its fixed point is holomorphic there. For real \(\theta\), uniqueness identifies the fixed point with \(H(R_\theta X,Y)\). Hence the normal angular variable admits a complex strip of width \(\delta\) independent of \(\varepsilon\) and \(L\).

The trace map and the normal derivative trace are bounded on \(C^{2,\alpha}\). Since real rotation commutes with the normal radial derivative, the boundary data
\[
H(c,\vartheta,Y)=0,
\qquad \partial_rH(c,\vartheta,Y)
\]
have the same uniform angular analytic strip, with the flux bounded in the corresponding \(C^{1,\alpha}\)-valued holomorphic norm. This is a scaled-normal statement; the physical normal radius is proportional to \(\sqrt\varepsilon\).

## Interior normal analytic radius

There is also an elementary analytic parameter argument for normal translations. Fix \(c'<c\) and \(X_0\in\overline D_{c'}\). Choose a smooth cutoff \(\chi\) equal to one near \(X_0\) and zero near \(\partial D_c\), with cutoff norms bounded uniformly in \(X_0\). For small real \(\tau\in\mathbb R^2\),
\[
\Phi_\tau(X)=X+\chi(X)\tau
\]
is a diffeomorphism of the disk that fixes its boundary. Pull back the complete equation by \(\Phi_\tau\), leaving \(Y\) unchanged. Its coefficients depend analytically on complex \(\tau\): derivatives of the inverse Jacobian are rational analytic functions of \(\tau\) near zero, and the original analytic coefficients and source are evaluated at \(\Phi_\tau(X)\). The transformed operator differs from the original one by \(O(|\tau|)\) in the norm \(C^{2,\alpha}\to C^{0,\alpha}\), uniformly in \(L\).

A sufficiently small complex parameter polydisk preserves the inverse estimate and contraction. For real \(\tau\), uniqueness identifies the resulting solution with \(H\circ\Phi_\tau\). At \(X_0\), where \(\chi=1\), this is \(H(X_0+\tau,Y)\). Holomorphy in \(\tau\) therefore gives a normal analytic radius \(\delta_X>0\), uniform for \(|X_0|\le c'\), \(L\ge L_0\), and sufficiently small \(\varepsilon\).

This argument requires no analytic cutoff in \(X\): the cutoff is smooth in \(X\), while the transformed equation is analytic in the finite-dimensional translation parameter. Tangential complex translations can be introduced simultaneously when the source has a uniform physical tangential analytic strip. Establishing that stronger physical strip is a separate source-parameter step; the elliptic inverse above does not force its width to shrink with the scaled torus.

## Quantitative complex angular strip

The preceding small-perturbation argument can be strengthened to an explicit strip. Put
\[
\sigma_{\max}
=\operatorname{arsinh}\left(\frac{\sqrt{1-3c^2}}{2c}\right),
\qquad
\boxed{\quad\sigma_0=\frac12\sigma_{\max}.\quad}
\tag{11}
\]
The estimates below hold uniformly for every complex rotation parameter \(\theta\) with \(|\operatorname{Im}\theta|\le\sigma_0\), and for every real part of \(\theta\). The nonlinear smallness threshold may depend on \(c\) and this strip.

For a purely imaginary angle \(i\sigma\), the real part of the rotated tangential coefficient has radial and angular eigenvalues
\[
1+|X|^2+4|X|^2\sinh^2\sigma,
\qquad
1-3|X|^2-4|X|^2\sinh^2\sigma.
\]
A real rotation conjugates this real part by a real orthogonal matrix. Consequently
\[
\operatorname{Re}\bigl[R_\theta A(X)R_\theta^\top\bigr]
\ge\delta_c I,
\qquad
\delta_c:=1-3c^2-4c^2\sinh^2\sigma_0
\ge\frac34(1-3c^2)>0.
\tag{12}
\]
The final inequality uses \(\sinh(\sigma_{\max}/2)\le\tfrac12\sinh\sigma_{\max}\). Thus the specified strip has a quantitative positive ellipticity margin, not merely a perturbative existence radius.

After the conjugation \(J=Q^3H\), take one scaled tangential Fourier frequency \(\eta=2\pi n/L\), \(n\in\mathbb Z^2\). Its normal Dirichlet equation is
\[
A(X):D_X^2u-V_{\eta,\theta}(X)u=F(X),
\qquad
V_{\eta,\theta}=\eta^\top R_\theta A(X)R_\theta^\top\eta,
\tag{13}
\]
and \(\operatorname{Re}V_{\eta,\theta}\ge\delta_c|\eta|^2\).

### Complex comparison

Although the potential is complex, the normal principal coefficient is real and positive. For a classical complex solution and \(t>0\), set
\[
v_t=(|u|^2+t^2)^{1/2}-t.
\]
The scalar chain rule and positivity of \(A\) give
\[
\begin{aligned}
\bigl(A:D_X^2-\operatorname{Re}V_{\eta,\theta}\bigr)v_t
&\ge
\operatorname{Re}\left(\frac{\bar u}{\sqrt{|u|^2+t^2}}F\right)
+\operatorname{Re}V_{\eta,\theta}
\left(t-\frac{t^2}{\sqrt{|u|^2+t^2}}\right)\\
&\ge-|F|.
\end{aligned}
\tag{14}
\]
Here \(v_t=0\) on the normal boundary. This is a direct regularized Kato comparison; it requires no maximum principle for a general elliptic system.

The barrier used in (4) remains valid because its additional potential contribution is nonpositive. For \(\eta\ne0\), the constant barrier \(\|F\|_\infty/(\delta_c|\eta|^2)\) is valid as well. Comparing \(v_t\) with both barriers and letting \(t\downarrow0\) proves
\[
\boxed{\quad
\|u\|_\infty
\le C(c,\sigma_0)(1+|\eta|^2)^{-1}\|F\|_\infty.
\quad}
\tag{15}
\]
Existence for (13) follows from the complex Lax–Milgram theorem applied to
\[
\int_{D_c}Q^{-3}A\nabla u\cdot\nabla\bar v
+\int_{D_c}Q^{-3}V_{\eta,\theta}u\bar v.
\]
Its real part is coercive by (12) and the normal Dirichlet Poincaré inequality. Normal scalar elliptic regularity supplies the classical solution for Hölder forcing. Uniqueness follows from (15).

### Frequency-uniform Hölder estimate

Let \(\mu=(1+|\eta|^2)^{1/2}\), and write
\[
M_F=\|F\|_\infty+\mu^{-\alpha}[F]_{\alpha;D_c}.
\]
Apply normal interior or boundary Schauder estimates on charts of radius proportional to \(\mu^{-1}\). After this rescaling, the normal principal coefficient remains uniformly real elliptic, and \(\mu^{-2}V_{\eta,\theta}\) is a uniformly bounded complex zeroth-order coefficient in \(C^{0,\alpha}\). The real and imaginary parts are therefore coupled only by bounded zeroth-order terms. Applying scalar Schauder to both components and absorbing these terms by Hölder interpolation gives the usual local estimate with a uniform constant. Thus no Schauder theorem for complex principal systems is needed; the scalar estimates cited above suffice.

Using (15) in these rescaled estimates gives, for \(j=0,1,2\),
\[
\|D_X^ju\|_\infty\le C\mu^{j-2}M_F,
\qquad
[D_X^ju]_{\alpha;D_c}\le C\mu^{j-2+\alpha}M_F.
\tag{16}
\]
For the last Hölder estimate, close pairs lie in a scaled chart, while pairs farther apart than a constant times \(\mu^{-1}\) are controlled by the supremum estimate. The constants are independent of \(\eta\) and \(L\), but can depend on \(c,\alpha,\sigma_0\).

It is essential to use the Hölder norm of the full Fourier mode, including the tangential variables. Uniformly in the allowed torus lengths and frequencies,
\[
\|F(X)e^{i\eta\cdot Y}\|_{C^{0,\alpha}(\Omega_L)}
\asymp [F]_{\alpha;D_c}+\mu^\alpha\|F\|_\infty.
\tag{17}
\]
The upper bound follows from the elementary Hölder estimate for an exponential. For the lower bound, fix \(X\) near a maximum of \(|F|\) and change the phase by \(\pi\) using a tangential displacement of length at most \(\pi/|\eta|\); the zero frequency is covered by the supremum term.

Every tangential derivative contributes a factor of \(\eta\). Combining (16) with (17), including mixed normal–tangential derivatives and their Hölder quotients, yields
\[
\boxed{\quad
\|u(X)e^{i\eta\cdot Y}\|_{C^{2,\alpha}(\Omega_L)}
\le C
\|F(X)e^{i\eta\cdot Y}\|_{C^{0,\alpha}(\Omega_L)}.
\quad}
\tag{18}
\]
This is the uniform mode estimate required for the complex rotation argument. An estimate using only \(\|F\|_{C^{0,\alpha}(D_c)}\) on the right would omit the tangential Hölder contribution and does not follow from this proof.

### Fourier Wiener contraction

For \(a\ge0\), define
\[
\|U\|_{\mathcal W_a^{j,\alpha}(L)}
=\sum_{n\in\mathbb Z^2}e^{a|n|}
\left\|U_n(X)e^{2\pi i n\cdot Y/L}\right\|_{C^{j,\alpha}(\Omega_L)}.
\tag{19}
\]
These are Banach algebras for fixed \(j\), with constants independent of \(L\). Indeed, the Hölder product inequality is uniform on these flat product domains, and \(e^{a|n+m|}\le e^{a|n|}e^{a|m|}\). Derivatives of order at most two map \(\mathcal W_a^{2,\alpha}\) boundedly into \(\mathcal W_a^{0,\alpha}\).

Summing (18) and undoing the bounded multiplication by \(Q^3\) proves
\[
\|\mathcal L_{1,\theta}^{-1}f\|_{\mathcal W_a^{2,\alpha}(L)}
\le C\|f\|_{\mathcal W_a^{0,\alpha}(L)},
\qquad |\operatorname{Im}\theta|\le\sigma_0,
\tag{20}
\]
uniformly in \(L\). The inverse is holomorphic in the rotation parameter: local operator-norm Neumann expansions establish holomorphy at each parameter, and the uniform invertibility just proved covers the whole strip.

Analytic second-order nonlinear expressions are locally Lipschitz from \(\mathcal W_a^{2,\alpha}\) to \(\mathcal W_a^{0,\alpha}\), by the same algebra property. Therefore the contraction (8), applied to the rotated equation, remains valid uniformly on the entire explicit strip (11), after reducing \(\varepsilon_*\) if necessary. Its fixed point is holomorphic in \(\theta\) and has the resulting angular boundary-flux strip of width \(\sigma_0\).

For the physical scaling \(L=2\pi/\sqrt\varepsilon\), the mode frequency is \(\eta=\sqrt\varepsilon n\), while the Wiener weight in (19) is \(e^{a|n|}\). A source holomorphic in a strictly larger physical tangential strip controls (19) uniformly, including the factor \((1+\varepsilon|n|^2)^{\alpha/2}\) in (17). A fixed physical normal analytic neighborhood also contains all complex rotated scaled disks when \(\varepsilon_*\) is sufficiently small. Thus the quantitative angular width in (11) is compatible with a fixed smaller physical tangential strip.
