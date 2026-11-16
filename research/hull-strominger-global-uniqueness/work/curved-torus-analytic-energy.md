# Global analytic energy on the curved Lagrangian torus

The actual concentration surface in [geometric core](geometric-core.md) admits global periodic analytic coordinates and a global analytic normal frame. These coordinates justify a Fourier analytic norm, but do not make the induced metric or connection constant. Variable tangential principal coefficients, the normal connection, and the first curved corrections can all be included with explicitly integrable radial radius costs.

This note proves the global frame and norm construction and the energy estimate for the curved coefficient class stated below. The exact curved linearization and its zero-section jet verify that class for the canonical scalar core; no flat-metric identity is being asserted. The derivation is new and awaits independent review.

## Actual analytic parametrization

For one component of the fixed \(L\), [Lagrangian base](lagrangian-base.md) supplies the explicit map

\[
F(u,v)=\Psi_{s_*}\bigl(\gamma(u),\delta e^{iv}\bigr),
\qquad (u,v)\in\mathbb T^2.
\]

The coordinate circle \(\gamma\) and the Moser map \(\Psi_{s_*}\) are real analytic. The tube map is an embedding, so \(F\) is an analytic diffeomorphism onto this component and \(F_u,F_v\) are everywhere independent.

Apply Gram–Schmidt to these two fields using the fixed analytic Kähler metric. Every denominator is positive on the compact torus, so the positive square roots and the resulting oriented orthonormal frame \(e_1,e_2\) are globally real analytic. Since \(L\) is Lagrangian,

\[
\nu_1=Je_1,\qquad \nu_2=Je_2
\]

form a global analytic orthonormal frame of \(NL\). Consequently

\[
S(NL)\cong\mathbb T^2\times S^1
\]

analytically. The three periodic variables will be denoted \((y_1,y_2,\theta)\).

The construction respects the group action. The component stabilizer \(\tau\) acts by \(v\mapsto v+\pi\); differentiation of \(F(u,v+\pi)=\tau F(u,v)\), followed by the metric and complex-structure invariance, gives equivariance of both frames. Transport the frame to the other three components. Then \(\Gamma\) acts by component permutations and torus translations. A finite sum of the norms below is therefore a global norm on the full \(L\), invariant under this action.

## Canonical radius

The analytic metric normal map gives product coordinates \((y,z)\) near the zero section. For the canonical function \(w\), Taylor's formula gives

\[
w(y,z)=\tfrac12z^\top B(y,z)z,
\qquad
B(y,z)=2\int_0^1(1-t)\operatorname{Hess}_z w(y,tz)\,dt,
\qquad B(y,0)=I.
\]

For uniformly small \(z\), the principal square root \(B^{1/2}\) is analytic and

\[
X=B(y,z)^{1/2}z
\]

is a uniform analytic fibre diffeomorphism with derivative \(I+O(|z|)\). It preserves the base coordinate and is equivariant. Thus \(w=|X|^2/2\); setting \(r=|X|/\sqrt2\) gives \(w=r^2\) and a global punctured tube

\[
(0,R)\times\mathbb T^3
\]

on each component. This Morse adjustment may create \(O(r)\) corrections in the ambient operator. It does not flatten the ambient metric.

## Analytic coefficient norm

Fix the product frame above. For a periodic coefficient \(h\), use the Wiener norm

\[
\|h\|_{\sigma,\rho}
=\sum_{\ell\in\mathbb Z,\ k\in\mathbb Z^2}
e^{\sigma|\ell|+\rho|k|_1}|\widehat h_{\ell,k}|.
\]

It is a Banach algebra. Every fixed analytic metric, frame, connection, and source coefficient extends to a complex product strip of uniform positive width by compactness. On any strictly smaller strip its Wiener norm is finite: Cauchy's estimate gives exponential decay of Fourier coefficients, and the reserved strip margin makes their weighted sum summable. The same argument controls any fixed number of coefficient derivatives. All resulting constants are independent of \(\varepsilon\).

No partition of unity is used. A change of analytic normal frame is also harmless after a fixed strip reservation. Write its gauge as an analytic map \(h:\mathbb T^2\to S^1\), so that the fibre coordinate \(\zeta=e^{i\theta}\) changes to \(h(y)^{-1}\zeta\). The gauge need not have a global real-valued logarithm. Its complex extension is nonzero on a thin base strip and satisfies \(|\log|h(y)||\le C_h\rho'\) there. Therefore

\[
\rho'<\rho,\qquad \sigma'+C_h\rho'<\sigma
\]

ensure inclusion of the transformed smaller complex product domain in the original one. A further fixed margin gives a bounded comparison of Wiener norms. Thus changing frames costs fixed analytic width, rather than an \(\varepsilon\)-dependent loss.

## Variable tangent coefficient

Use the normalized radial base from [analytic exterior](tangential-analytic-principal.md), with \(t=\log(r/r_0)\), \(r_0\ge\sqrt\varepsilon\), and its uniformly damped coefficients \(a,b,c\). For a Fourier mode \((\ell,k)\), let

\[
e_{\ell,k}^2
=|H_t|^2+
\bigl(a\ell^2+c+2b+r^2|k|_2^2\bigr)|H|^2
+4\operatorname{Re}(H\overline{H_t}).
\]

Uniform coercivity gives

\[
|H_t|+(1+|\ell|+r|k|_2)|H|\le C e_{\ell,k}.
\tag{1}
\]

Let \(\mathcal E=\sum e^{\sigma|\ell|+\rho|k|_1}e_{\ell,k}\). If \(B^{ij}(r,y,\theta)\) is an arbitrary matrix coefficient with uniformly bounded analytic Wiener norm, then

\[
r^2B^{ij}\partial_{y_i}\partial_{y_j}H
\]

costs only \(Cr\partial_\rho\mathcal E\). Indeed, its incoming mode \((\ell',k')\) satisfies

\[
r^2|k'|_2^2|H_{\ell',k'}|
\le Cr|k'|_1e_{\ell',k'}.
\]

The coefficient convolution is bounded by the Banach-algebra inequality and

\[
e^{\sigma|\ell|+\rho|k|_1}
\le e^{\sigma|\ell-\ell'|+\rho|k-k'|_1}
e^{\sigma|\ell'|+\rho|k'|_1}.
\]

This proof allows full \((y,\theta)\)-dependence of \(B\). It neither diagonalizes a variable tangent Laplacian nor assumes that the induced torus metric is flat. A fixed coordinate volume is sufficient because all tangential terms are estimated as forcing against the radial mode energy.

## Normal connection

In the reference normal-bundle frame, the horizontal lift is

\[
D_i=\partial_{y_i}-\omega_i(y)\partial_\theta.
\]

The connection coefficients are analytic and periodic. The vertical generator is global and

\[
[D_i,\partial_\theta]=0,
\qquad
[D_i,D_j]=-F_{ij}(y)\partial_\theta,
\qquad F_{ij}=\partial_i\omega_j-\partial_j\omega_i.
\]

Expand the horizontal tangent term exactly:

\[
\begin{split}
r^2B^{ij}D_iD_jH={}&r^2B^{ij}H_{y_i y_j}
-r^2B^{ij}\omega_jH_{y_i\theta}
-r^2B^{ij}\omega_iH_{\theta y_j}\\
&+r^2B^{ij}\omega_i\omega_jH_{\theta\theta}
-r^2B^{ij}(\partial_i\omega_j)H_\theta.
\end{split}
\]

By (1), the two mixed terms cost \(Cr^2\partial_\rho\mathcal E\), the pure angular term costs \(Cr^2\partial_\sigma\mathcal E\), and the last term costs \(Cr^2\mathcal E\). For example,

\[
r^2|\ell'||k'|_1|H_{\ell',k'}|
\le Cr^2|k'|_1e_{\ell',k'},
\qquad
r^2|\ell'|^2|H_{\ell',k'}|
\le Cr^2|\ell'|e_{\ell',k'}.
\]

Curvature commutators have the form \(r^2F_{ij}\partial_\theta\), so they have the same integrable lower-order bound. The fixed reference connection is a bookkeeping device; ambient corrections introduced by the metric tube and the Morse adjustment remain in the coefficient remainder below.

## Curved coefficient class

For the canonical core, let \(D=i\partial\bar\partial\), \(Dq=\kappa/2\), \(dV_\kappa=\kappa^2/2\), and put

\[
P_q=i\partial q\wedge\bar\partial q,
\qquad
M_H=i(\partial q\wedge\bar\partial H+\partial H\wedge\bar\partial q).
\]

The exact curved linearization is

\[
4\delta\sigma
=12H+
4\frac{3\kappa\wedge M_H+(q\kappa-4P_q)\wedge DH}{dV_\kappa}.
\tag{L}
\]

In the analytic Morse fibre coordinates \(w=|x|^2\), its zero-section metric jet is

\[
g_{xx}=2I,\qquad g_{xy}=0,\qquad g_{yy}=h(y).
\]

The paired tangent frame is \(T_a=\sqrt2e_a\); its coordinate coefficients vary analytically with \(y\). The normal radial coefficients obtained from (L) are the universal leading coefficients \(a,b,c\), while the leading horizontal principal block is \(r^2B(y,\theta,\varepsilon/r^2)\). Every remaining normal weighted coefficient vanishes at \(r=0\) and is \(O(r)\); mixed normal-horizontal entries are \(O(r^2)\) in polar coordinates. Thus there is no order-one geometric error in the damped normal block.

These are analytic-norm statements: the coefficient difference from its zero-section jet is divisible by \(r\) in the analytic coordinate ring. Compactness and a fixed complex strip reservation bound the analytic quotient and its required coefficient derivatives uniformly for \(\varepsilon/r^2\in[0,1]\).

Here is a quantitative operator statement to which a curved scalar expansion can be matched. Suppose, after dividing by a radial coefficient \(1+O(r)\), the equation consists of the damped radial base, the horizontal term above, and analytic remainders of the following sizes in the fixed coefficient norm:

* Normal-normal terms \(H_{t\theta},H_{\theta\theta}\): coefficients \(O(r)\).
* Normal-tangent terms \(D_yH_t,D_yH_\theta\): coefficients \(O(r^2)\).
* Tangent-tangent remainder \(D_y^2H\): coefficients \(O(r^3)\).
* Lower terms expressed against \(H,H_t,H_\theta,rD_yH\): coefficients \(O(r)\).

These are the general first-order Taylor sizes when the principal normal block agrees with its orthonormal model on the zero section: a physical principal correction \(O(qr)\), with \(q\asymp r^2\), becomes respectively \(O(r),O(r^2),O(r^3)\) after radial normalization. Real analyticity and vanishing on the zero section give the same bounds in a reserved analytic coefficient norm. If the scalar expansion has additional cancellation, its stronger orders can be retained.

Each displayed term has a direct bound. Normal-normal terms cost \(Cr\partial_\sigma\mathcal E\); normal-tangent terms cost \(Cr^2\partial_\rho\mathcal E\); the tangent-tangent remainder costs \(Cr^2\partial_\rho\mathcal E\); lower terms cost \(Cr\mathcal E\). In particular the leading variable tangent metric still costs \(Cr\partial_\rho\mathcal E\), as proved above.

The weighted differentiated state is

\[
Z=(H,H_\theta,r\partial_{y_1}H,r\partial_{y_2}H).
\]

It is equivalent, up to fixed analytic coefficient bounds and strip reservation, to using the horizontal derivatives. Its energies control the weighted second jets as in the flat calculation. The only potentially unsuppressed derivative of the leading tangent block is the \(\theta\)-commutator \(r^2B_\theta D_y^2H\); assign it to \(Cr\partial_\rho N\), not to an order-one amplitude coefficient. The weighted base derivative gives

\[
r^3 B_{y_i}D_y^2H,
\]

which is bounded by \(CrN\) because the state controls \(r^2D_y^2H\). The remaining geometric coefficient commutators have an \(r\) factor or a stronger factor. Thus no curvature commutator produces a nonintegrable constant growth term.

Combining the mode estimates gives

\[
N'\le-\gamma N
+\bigl[\sigma'+C(r+r^2)\bigr]\partial_\sigma N
+\bigl[\rho'+C(r+r^2)\bigr]\partial_\rho N
+CrN+C\mathcal S.
\tag{2}
\]

Here \(C\) depends on the fixed compact geometry, the chosen analytic margins, and the stated coefficient bounds, but not on \(\varepsilon\). The constant \(\gamma>0\) is the common damped-state rate. For a nonlinear remainder satisfying the earlier weighted-jet bounds, add \(C_Br^4\) to the angular and amplitude coefficients and \(C_Br^5\) to the tangential radius coefficient.

Choose

\[
\sigma'=-C(r+r^2)-C_Br^4,
\qquad
\rho'=-C(r+r^2)-C_Br^5.
\]

Since \(dt=dr/r\), their total losses are bounded by

\[
C\left[R-r_0+\frac{R^2-r_0^2}{2}\right]
+\frac{C_B}{4}(R^4-r_0^4)
\]

and

\[
C\left[R-r_0+\frac{R^2-r_0^2}{2}\right]
+\frac{C_B}{5}(R^5-r_0^5),
\]

respectively. A fixed sufficiently small \(R\) preserves positive radii and absorbs \(Cr+C_Br^4\) into the damping. Consequently

\[
N(t)\le e^{-\gamma t/2}N(0)
+C\int_0^t e^{-\gamma(t-s)/2}\mathcal S(s)\,ds.
\tag{3}
\]

There is no loss proportional to \(\log(R/r_0)\). Every new geometric radius or amplitude contribution is integrable as \(r_0\to0\).

## Global bridge

The same product-frame norm applies to the fixed scaled annulus in [nonlinear analytic bridge](nonlinear-analytic-bridge.md). Put \(\varrho=r/\sqrt\varepsilon\in[c,1]\), and write its angular coefficient as

\[
a_{\mathrm{br}}(\varrho)
=\frac{1-3\varrho^2}{\varrho^2(1+\varrho^2)}.
\]

For a fixed \(\mu>0\), use the regularized mode weight

\[
\omega_{\ell,k}^2
=1+\bigl(|a_{\mathrm{br}}|+\mu^2\bigr)\ell^2
+\varepsilon|k|^2
\]

and the differentiated state \((H,H_\theta,\sqrt\varepsilon D_yH)\). The curved normal remainders are \(O(\sqrt\varepsilon)\) on this fixed scaled annulus; the leading horizontal term is \(\varepsilon B(y,\theta,\varrho)D_y^2H\), and connection corrections carry \(\varepsilon\).

Variable coefficients cause no new global difficulty. The same Wiener convolution gives

\[
\varepsilon|k'|^2|H_{\ell',k'}|
\le\sqrt\varepsilon|k'|e_{\ell',k'},
\]

so an arbitrary analytic \(B(y,\theta,\varrho)\) costs \(C_\mu\sqrt\varepsilon\) of tangential radius per unit \(\varrho\). In the weighted \(y\)-equation, differentiation of \(B\) gives

\[
\varepsilon^{3/2}B_yH_{yy}
=\sqrt\varepsilon B_y(\varepsilon H_{yy}),
\]

which is bounded by \(C\sqrt\varepsilon N\), since the displayed second jet is already controlled. The normal angular perturbation costs \(C_\mu\sqrt\varepsilon\) of angular radius, using \(\omega\ge\mu|\ell|\). Expanding the connection as above gives smaller \(O(\varepsilon)\) angular and mixed contributions. There is no variable order-one vertical principal coefficient: the leading normal block is the universal one verified from (L).

Let

\[
\mathfrak B(c)=\int_c^{1/\sqrt3}\sqrt{
\frac{1-3\varrho^2}{\varrho^2(1+\varrho^2)}}\,d\varrho.
\]

The regularized base bridge therefore retains the quantitative angular loss

\[
\mathfrak B(c)+\frac\mu2(1-c)+C_\mu\sqrt\varepsilon,
\]

and tangential loss \(C_\mu\sqrt\varepsilon\), before the already controlled \(\varepsilon^2\) nonlinear corrections. Constants depend on the fixed geometry, analytic strip margins, \(c\), and \(\mu\), but not on \(\varepsilon\). The lower-order energy factor is bounded by \(\exp(C_\mu(1-c))\), because the scaled interval has fixed length. On a bounded jet state the nonlinear \(\varepsilon^2\) remainders are absorbed exactly as in the linked bridge argument.

Thus the verified bridge estimate has a global curved replacement in the same analytic Wiener norm, with the same compatible data convention. Its endpoint state agrees with the exterior state because \(r=\sqrt\varepsilon\) and \(\partial_{\log r}=\partial_\varrho\) at \(\varrho=1\).

## Global scope

Equations (2) and (3) are global estimates on the actual product circle bundle, with variable analytic metric and connection coefficients. They patch over all four components by a finite direct sum and preserve the group-invariant subspace. No additional local-to-global analytic partition is required.

For a curved nonlinear construction, the remaining input is compatible analytic Cauchy data on the global product surface and the nonlinear weighted-jet bounds used in the last part of (2). The topology, the variable linear coefficients in (L), and the connection patching impose no further obstruction for this particular \(L\).
