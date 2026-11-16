# Nonlinear fixed-source tube at positive parameter

Date: 2026-11-15. For the flat scalar model with periodic tangential variables, a fixed analytic source admits exact nonlinear positive reciprocal solutions on one fixed real normal ball for every sufficiently small positive parameter. The construction uses a nonlinear elliptic inner problem, analytic continuation through the sonic region, and a uniformly damped nonlinear exterior evolution. It allows the complex normal radius to shrink with the parameter and does not require a smooth parameter extension through zero.

This is a new exploration derivation awaiting separate review. Its three construction steps are proved in [the nonlinear inner theorem](tangential-nonlinear-inner.md), [the analytic bridge](nonlinear-analytic-bridge.md), and [the nonlinear exterior theorem](tangential-analytic-principal.md). The exact nonlinear radial algebra is in [nonlinear-normalized-radial.md](nonlinear-normalized-radial.md). The result concerns a flat periodic local model. Curved background coefficients, a compact K3 construction, and matching to an exterior geometric solution are not covered by this theorem.

## Fixed-source existence

Let
\[
z_j=x_j+i y_j,\qquad
x\in\mathbb R^2,\quad y\in\mathbb T^2,
\qquad
\kappa=i\sum_{j=1}^2dz_j\wedge d\bar z_j,
\qquad D=i\partial\bar\partial.
\]
Let \(\sigma(x,y)\) be a fixed real-analytic function, periodic in \(y\), with a bounded holomorphic extension to a fixed complex normal neighborhood of \(x=0\) and a fixed tangential strip.

**Theorem.** There are constants \(R>0\), \(\varepsilon_*>0\), and \(B<\infty\), depending on the source and its analytic neighborhood, such that for every \(0<\varepsilon\le\varepsilon_*\) there is a real smooth function \(H_\varepsilon\) on
\(\overline B_R(\mathbb R^2)\times\mathbb T^2\) for which
\[
q_\varepsilon=|x|^2+\varepsilon,
\qquad
w_\varepsilon=q_\varepsilon
\exp(q_\varepsilon^2H_\varepsilon),
\qquad v_\varepsilon=w_\varepsilon^{-1}>0
\tag{1}
\]
solves the original fixed-source equation
\[
\boxed{\qquad
Dv_\varepsilon\wedge\kappa
+2(D\log v_\varepsilon)^2
=\sigma(x,y)\frac{\kappa^2}{2}.
\qquad}
\tag{2}
\]
The bound
\[
\sup_{x,y}\left(
|H_\varepsilon|
+\sqrt{q_\varepsilon}|DH_\varepsilon|
+q_\varepsilon|D^2H_\varepsilon|
\right)\le B
\tag{3}
\]
is uniform in positive parameter. In particular, after reducing \(R\) and \(\varepsilon_*\) if needed,
\[
\frac12q_\varepsilon\le w_\varepsilon\le2q_\varepsilon.
\tag{4}
\]
The construction retains positive angular and physical tangential analytic widths throughout the two annular steps. The inner normal analytic radius is proportional to \(\sqrt\varepsilon\). No common complex normal ball, and no smooth extension of \(H_\varepsilon\) through \(\varepsilon=0\), is asserted.

For the normal mass and rescaled profile, uniformly in \(y\),
\[
\int_{B_R}v_\varepsilon(x,y)\,dx
=\pi\log(1/\varepsilon)+O(1),
\qquad
\int_{B_R}v_\varepsilon(x,y)^2\,dx
=\frac\pi\varepsilon+O(1),
\tag{5}
\]
and for bounded scaled normal sets,
\[
\varepsilon v_\varepsilon(\sqrt\varepsilon X,y)
\longrightarrow\frac1{1+|X|^2}.
\tag{6}
\]
The source \(\sigma\) is identical for every member of the family. Neither a source approximation nor a parameter-dependent source is used.

## Exact nonlinear equation and radial denominator

Set \(f=4\sigma\). In real variables the equation is exactly
\[
f=\mathcal L_\varepsilon H
+\Delta(qE)
+16\det\operatorname{Hess}_{\mathbb C}(q^2H),
\qquad
E=\frac{e^{-q^2H}-1+q^2H}{q^2},
\tag{7}
\]
with the removable entire extension of the displayed quotient and
\[
\mathcal L_\varepsilon H
=12H+12x\cdot\partial_xH
+\bigl[(\varepsilon-3|x|^2)I+4xx^\top\bigr]:
(D_x^2H+D_y^2H).
\]
The nonlinear remainder is quadratic in the weighted two-jet and has an extra factor \(q^2\). On bounded weighted-jet sets,
\[
|\text{remainder}|
\le Cq^2\left(|H|+\sqrt q|DH|+q|D^2H|\right)^2.
\tag{8}
\]

At a radial frame \(x=(r,0)\), the coefficient of \(H_{rr}\) is exactly
\[
a_r=q\left[2-e^{-q^2H}+4q^2H+4q^3H_{2\bar2}\right].
\tag{9}
\]
It is independent of \(H_{rr}\). Thus the equation has an analytic radial normal form whenever the weighted jet is bounded and \(q^2B\) is sufficiently small; then \(a_r\ge q/2\). This remains true through the moving sonic hypersurface, whose degeneracy involves another principal direction.

## Inner nonlinear data

Let \(\rho_0=1/\sqrt3\). For any fixed \(c<\rho_0\), scale
\[
X=x/\sqrt\varepsilon,\qquad Y=y/\sqrt\varepsilon,
\qquad Q=1+|X|^2.
\]
Equation (7) becomes
\[
L_1H+\varepsilon^2\mathcal N_{\varepsilon^2}(H)
=4\sigma(\sqrt\varepsilon X,\sqrt\varepsilon Y).
\tag{10}
\]
On \(|X|<c\), impose \(H=0\) at the normal boundary. The exact conjugation \(J=Q^3H\) changes the linear equation into a uniformly elliptic equation without a zeroth-order term. A normal barrier and uniform local Schauder estimates give an inverse independent of the length of the scaled tangential torus. The nonlinear map in (10) takes the scaled \(C^{2,\alpha}\) space to \(C^{0,\alpha}\), with uniform local Lipschitz bounds. Its prefactor \(\varepsilon^2\) therefore gives an actual contraction for every sufficiently small positive parameter.

This supplies an exact solution on \(|x|\le c\sqrt\varepsilon\), with uniform scaled two-jet bound and boundary data
\[
H=0,\qquad
g_\varepsilon(\theta,y)
=\sqrt\varepsilon\,H_r(c\sqrt\varepsilon e_\theta,y).
\tag{11}
\]
These data have a fixed physical tangential strip and the explicit uniform angular strip
\[
\delta(c)=\frac12\operatorname{arsinh}
\frac{\sqrt{1-3c^2}}{2c}.
\tag{12}
\]
The quantitative angular width follows by complex normal rotation. The normal part remains unchanged, while the real part of the tangential quadratic form is bounded below by
\[
1-3c^2-4c^2\sinh^2(\operatorname{Im}\theta).
\]
On the strip in (12), complex mode inverses follow from Kato comparison and parameter-scaled normal Schauder estimates. Their Fourier-Wiener sums support the same nonlinear contraction. Details are in [tangential-inner-inverse.md](tangential-inner-inverse.md).

The small factor \(\varepsilon^2\), rather than a small source amplitude, is used here. Constants may deteriorate as \(c\) approaches \(\rho_0\), but \(c\) will be chosen once before \(\varepsilon_*\).

## Analytic passage across the sonic region

The unperturbed angular elliptic passage from \(\rho=c\) to \(\rho_0\), with \(r=\sqrt\varepsilon\rho\), consumes the finite analytic width
\[
\mathfrak B(c)
=\int_c^{\rho_0}
\sqrt{\frac{1-3\rho^2}{\rho^2(1+\rho^2)}}\,d\rho.
\tag{13}
\]
As \(c\uparrow\rho_0\),
\[
\delta(c)\asymp(\rho_0-c)^{1/2},
\qquad
\mathfrak B(c)=O((\rho_0-c)^{3/2}).
\]
Choose \(c\) so close to \(\rho_0\) that \(\mathfrak B(c)<\delta(c)/4\). Use, for example, angular input width \(s_0=\delta(c)/2\). Fixed margins inside the inner strips bound all the Cauchy derivatives needed by the bridge energy, uniformly in \(\varepsilon\).

The bridge uses the state
\[
Z=(H,H_\theta,\sqrt\varepsilon D_yH).
\]
Its energy controls weighted second derivatives of \(H\) and weighted first derivatives of \(H_\rho\). The remaining \(H_{\rho\rho}\) is solved from (9). Regularize the angular energy by a fixed \(\mu>0\) selected from \(s_0-\mathfrak B(c)\). The base angular radius loss is at most
\[
\mathfrak B(c)+\mu(1-c)/2.
\]
The nonlinear analytic map has size \(\varepsilon^2\) on this state. Differentiating it once in \(\theta\), or by \(\sqrt\varepsilon D_y\), loses exactly one analytic radius derivative. No time derivative of a Hessian-dependent coefficient is taken.

The resulting uniform finite-interval energy estimate closes with angular and tangential radius slopes
\[
s'=-v_\mu-C\varepsilon^2M,
\qquad
b'=-C\sqrt\varepsilon(1+\varepsilon^2M),
\tag{14}
\]
where \(M\) is fixed first by the initial data and source bounds. Then \(\varepsilon_*\) is reduced. The angular and tangential output widths remain positive, and the weighted jet remains bounded, throughout
\[
c\sqrt\varepsilon\le r\le\sqrt\varepsilon.
\]
Normal-form-first Fourier Galerkin constructs an exact solution with these estimates; projection is contractive and commutes with transverse differentiation. This is the actual nonlinear bridge in [nonlinear-analytic-bridge.md](nonlinear-analytic-bridge.md), not continuation from an arbitrary small core germ.

At \(r=\sqrt\varepsilon\), its state and radial velocity match the exterior state below. The source is still precisely the prescribed \(\sigma(x,y)\).

## Uniform nonlinear exterior

For \(r\ge\sqrt\varepsilon\), put \(t=\log(r/\sqrt\varepsilon)\), \(s=r^2/\varepsilon\), and use
\[
Z=(H,H_\theta,rD_yH).
\]
The base equation has radial coefficients
\[
b=\frac{8s}{1+s},\qquad
c_0=\frac{12s}{1+s},\qquad
a=\frac{3s-1}{1+s},
\qquad s\ge1.
\]
It has a uniformly damped energy, including the angular derivatives. For a mode of the zero-tangential part, one such energy is
\[
|H_t|^2+(a\ell^2+c_0+2b)|H|^2
+4\operatorname{Re}(H\overline{H_t}).
\]
Adding \(r^2|k|^2|H|^2\) costs only one tangential analytic derivative with coefficient \(Cr\). The corresponding energy for \(rD_yH\) is also uniformly damped. Therefore the long logarithmic interval does not create a \(\log(1/\varepsilon)\) amplitude or radius loss.

After solving (9), the nonlinear radial remainder is \(r^4\) times an analytic function of the controlled jet state. One angular differentiation costs \(Cr^4\partial_sN\); one weighted tangential differentiation costs \(Cr^5\partial_bN\). Here \(N\) is the sum of the analytic mode energies of the state. It already contains weighted degree two of \(H\) and weighted degree one of \(H_t\); the estimate does not conceal a same-radius bound for an uncontrolled second derivative.

For a fixed bootstrap bound \(N\le B\), choose decreasing radii with
\[
s_t=-C_Br^4,\qquad b_t=-C_B(r+r^5).
\]
The amplitude inequality becomes
\[
N_t\le-\gamma N+C\mathcal S+C_Br^4(1+N),
\tag{15}
\]
where \(\mathcal S\) is a fixed analytic source bound and \(\gamma>0\) is independent of the parameter. Choose \(B\) from the bridge output and source bound. Then choose a fixed \(R>0\) so small that the last term in (15) closes a strict bootstrap, the radial denominator remains positive, and
\[
\frac{C_B R^4}{4}<\frac{s_{\rm in}}2,
\qquad
C_B\left(R+\frac{R^5}{5}\right)<\frac{b_{\rm in}}2.
\tag{16}
\]
Also choose \(R\) inside the fixed source neighborhood, including its complex angular continuation. These choices are independent of \(\varepsilon\). Finally reduce \(\varepsilon_*\) so that \(\sqrt\varepsilon<R\).

The annular theorem in [tangential-analytic-principal.md](tangential-analytic-principal.md) now gives an exact solution up to \(r=R\), with positive analytic margins and uniform weighted-jet bound. Its construction projects the solved radial normal form, so the finite Fourier systems and their limits have the same one-radius-derivative estimates. Local analytic uniqueness supplies the continuation on overlapping radial intervals. No coefficient-perturbed Sobolev right inverse or Nash–Moser theorem is invoked.

## Matching and mass profile

The inner, bridge, and exterior solutions have identical Cauchy values at their common circles. Since (9) has a nonzero coefficient, the equation determines every higher radial derivative from the Cauchy data and their transverse derivatives. Thus all jets agree, and the pieces give a real smooth solution on the full normal ball. The inner elliptic solution handles the normal center, where polar coordinates are not used. Equations (3) and (4) follow from the bounds in the three regions and from (1).

For the first normal mass, \(|H_\varepsilon|\le B\) gives
\[
\left|v_\varepsilon-q^{-1}\right|
=q^{-1}\left|e^{-q^2H_\varepsilon}-1\right|
\le Bq\,e^{Bq^2}.
\]
Its integral is bounded uniformly in \(\varepsilon,y\), since \(q\le R^2+\varepsilon_*\). Therefore
\[
\int_{B_R}v_\varepsilon\,dx
=\pi\log\frac{R^2+\varepsilon}{\varepsilon}
+O\bigl(B(R^4+\varepsilon R^2)\bigr)
=\pi\log(1/\varepsilon)+O(1),
\]
where the fixed exponential factor is included in the error constant. This logarithmic first-mass growth is the quantity relevant to the small-coupling normalization in the K3 reduction.

For the second normal mass, the same bound implies
\[
\left|v_\varepsilon^2-q^{-2}\right|
=q^{-2}\left|e^{-2q^2H_\varepsilon}-1\right|
\le2B e^{2B(R^2+\varepsilon_*)^2}.
\]
Consequently,
\[
\int_{B_R}v_\varepsilon^2\,dx
=\pi\left(\frac1\varepsilon-\frac1{R^2+\varepsilon}\right)+O(BR^2),
\]
with the harmless fixed exponential included in the last constant. This proves (5). Equation (6) follows directly from
\[
\varepsilon v_\varepsilon(\sqrt\varepsilon X,y)
=\frac{\exp[-\varepsilon^2(1+|X|^2)^2
H_\varepsilon(\sqrt\varepsilon X,y)]}{1+|X|^2}.
\]
In particular, \(\varepsilon v_\varepsilon^2dx\) converges to \(\pi\delta_0\) in the normal variables, uniformly in the tangential parameter when tested against continuous functions on compact sets.

The freely chosen inner Dirichlet condition selects a positive-parameter branch. It need not agree with the jointly smooth parameter jet at zero; that extra requirement is absent here. Likewise, the shrinking complex normal radius avoids the fixed-complex-domain resonance without altering the prescribed source. The new result is therefore compatible with the earlier analyticity and partial-analytic-coordinate obstructions.
