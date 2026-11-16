# Global nonlinear inner core around an analytic Lagrangian torus

Date: 2026-11-15. The nonlinear inner Dirichlet construction extends to the actual fixed analytic Kähler metric and fixed analytic source near a compact analytic Lagrangian torus. The construction is global around the torus. Its Cauchy data have a fixed physical tangential analytic neighborhood and an explicit angular strip whose width has the same leading size as in the flat model.

This is a new exploration derivation awaiting separate review. The global complex Dirichlet estimate used below is proved in [global-inner-inverse.md](global-inner-inverse.md). The canonical potential is supplied by [compact-tube.md](compact-tube.md), and the fixed geometric datum and negative source are supplied by [geometric-core.md](geometric-core.md). Continuation beyond the inner core is a separate argument.

## Fixed geometric datum and coordinate

Fix a real-analytic Kähler surface \((S,J,\kappa)\), a compact embedded analytic Lagrangian torus \(L\), and a fixed analytic source \(\sigma\) near \(L\). Let \(w_0\) be the canonical analytic potential
\[
Dw_0=\kappa/2,\qquad w_0=dw_0=0\text{ on }L.
\tag{1}
\]
No metric, source, or Lagrangian is varied in the construction below.

Choose an analytic parametrization \(\mathbb T^2\to L\). Analytic Gram–Schmidt applied to its coordinate tangent frame gives a global analytic orthonormal frame \(e_1,e_2\) of \(TL\). The normal frame \(-Je_1,-Je_2\) is also analytic. In analytic metric tubular coordinates \(n\),
\[
w_0(y,n)=\tfrac12 n^\top A(y,n)n,
\qquad A(y,0)=I,
\]
with \(A\) analytic and positive near the zero section. The analytic square-root change
\(x=2^{-1/2}A(y,n)^{1/2}n\) is uniformly invertible near the compact zero section. It gives one analytic Morse parametrization
\[
\Phi:D_\rho\times\mathbb T^2\longrightarrow S,
\qquad w_0\circ\Phi=|x|^2.
\tag{2}
\]
This uses the actual torus trivialization \(NL\simeq JTL\); it does not assume an unrelated normal trivialization.

At \(x=0\), the normal metric in these coordinates is \(2I\), the mixed normal–tangent metric block is zero, and the tangent metric is a positive analytic matrix \(h(y)\). All coefficients and their complex extensions have uniform bounds on smaller fixed coordinate neighborhoods. Put
\[
q=\varepsilon+w_0,
\qquad
\Omega_\varepsilon=\{w_0<c^2\varepsilon\},
\qquad 0<c<1/\sqrt3.
\tag{3}
\]

## Statement

For all sufficiently small \(\varepsilon>0\), there is a real solution on the whole disk bundle \(\Omega_\varepsilon\),
\[
w_\varepsilon=q\exp(q^2H_\varepsilon),\qquad
H_\varepsilon|_{\partial\Omega_\varepsilon}=0,
\tag{4}
\]
of the exact fixed-source equation
\[
D(w_\varepsilon^{-1})\wedge\kappa
+2(D\log w_\varepsilon^{-1})^2
=\sigma\,\frac{\kappa^2}{2}.
\tag{5}
\]
The correction has a uniformly bounded scaled \(C^{2,\alpha}\) norm and
\[
w_\varepsilon/q=e^{O(\varepsilon^2)}.
\tag{6}
\]

Let \(r=\sqrt{w_0}\). The boundary function
\[
g_\varepsilon(\theta,y)
=\sqrt\varepsilon\,\partial_rH_\varepsilon
\big|_{r=c\sqrt\varepsilon}
\tag{7}
\]
has a uniformly bounded joint holomorphic extension to an angular strip and a fixed physical base strip. After reducing the parameter interval, one may use the explicit angular width
\[
\delta(c)=\frac12\operatorname{arsinh}
\left(\frac{\sqrt{1-3c^2}}{2c}\right).
\tag{8}
\]
The physical base strip can depend on the chosen analytic parametrization, the geometry, the source, and \(c\), but not on \(\varepsilon\). Estimates on closed smaller strips include all angular and base derivatives by Cauchy estimates.

The statement is global on the torus. A finite disjoint union of such tori is handled componentwise with common constants. If a finite group preserves the fixed geometric datum and the union, uniqueness of the Dirichlet branch preserves that group invariance.

## Exact scaled equation

Use
\[
x=\sqrt\varepsilon X,\qquad y=\sqrt\varepsilon Y,
\qquad Q=q/\varepsilon=1+|X|^2,
\qquad t=\varepsilon^2.
\]
The scaled tangential period is \(2\pi/\sqrt\varepsilon\). Pull the complex structure and forms back by this coordinate map, and write
\[
\omega_\varepsilon=\varepsilon^{-1}\kappa,
\qquad D_\varepsilon=i\partial_{J_\varepsilon}\bar\partial_{J_\varepsilon}
\]
for their scaled representatives. The exact canonical identity becomes
\[
D_\varepsilon Q=\omega_\varepsilon/2.
\tag{9}
\]
This exact identity, rather than a quadratic approximation to \(w_0\), keeps the uncorrected core source-free.

For the scaled correction \(H\), set
\[
E_t(Q,H)=\frac{e^{-tQ^2H}-1+tQ^2H}{t^2Q^2},
\qquad E_0=Q^2H^2/2.
\]
The same algebraic expansion used in the flat inner construction gives
\[
\mathcal L_\varepsilon H
+\varepsilon^2\mathcal N_{\varepsilon,t}(H)
=4\sigma_\varepsilon,
\tag{10}
\]
where \(\sigma_\varepsilon=\sigma\circ\Phi(\sqrt\varepsilon X,\sqrt\varepsilon Y)\),
\[
\mathcal L_\varepsilon H
=-8\frac{D_\varepsilon(Q^{-1})\wedge
D_\varepsilon(Q^3H)}{\omega_\varepsilon^2/2},
\tag{11}
\]
and
\[
\mathcal N_{\varepsilon,t}(H)
=\frac{4D_\varepsilon(QE_t)\wedge\omega_\varepsilon
+8\bigl(D_\varepsilon(Q^2H)\bigr)^2}
{\omega_\varepsilon^2/2}.
\tag{12}
\]
All quotients in \(E_t\) are removable. Geometry is retained in \(D_\varepsilon\) and \(\omega_\varepsilon\); equation (10) is exact for the fixed \(\kappa\) and \(\sigma\).

## Global real inverse

Write \(J_0=Q^3H\). The conjugated operator is
\[
\mathcal P_\varepsilon J_0
=-8\frac{D_\varepsilon(Q^{-1})\wedge D_\varepsilon J_0}
{\omega_\varepsilon^2/2}.
\tag{13}
\]
Its coefficient form is closed. Hence it is a divergence-form scalar operator, with no zeroth-order term, with respect to the volume density \(\omega_\varepsilon^2/2\).

Let
\[
R_\varepsilon=|\partial Q|_{\omega_\varepsilon}^2.
\]
The canonical normal Hessian and the Morse coordinate construction give, uniformly on the fixed scaled disk,
\[
R_\varepsilon=|X|^2+O(\sqrt\varepsilon).
\tag{14}
\]
The Hermitian matrix representing the real principal symbol of \(Q^3\mathcal P_\varepsilon\), in an \(\omega_\varepsilon\)-unitary frame, is
\[
A_\varepsilon=(Q-4R_\varepsilon)I
+4\partial Q\otimes\bar\partial Q.
\tag{15}
\]
More explicitly, \(\mathcal P_\varepsilon J_0=4Q^{-3}\operatorname{tr}(A_\varepsilon\mathsf H_{\omega_\varepsilon}J_0)\); the factor four converts the complex Hessian to the real principal symbol.
Its eigenvalues are \(Q\) and \(Q-4R_\varepsilon\). On \(|X|\le c\), they have uniform positive lower bounds when \(\varepsilon\) is small, because
\[
Q-4R_\varepsilon=1-3|X|^2+O(\sqrt\varepsilon).
\]

There is also a global barrier. For \(\psi=c^2-|X|^2=c^2+1-Q\),
\[
\mathcal P_\varepsilon\psi
=4\frac{2R_\varepsilon-Q}{Q^3}
\le-b_c<0.
\tag{16}
\]
Thus the real Dirichlet inverse has a uniform supremum bound. Local boundary and interior Schauder estimates in the scaled coordinates give a uniform \(C^{0,\alpha}\to C^{2,\alpha}\) bound. The boundary geometry, coefficients, and local chart sizes are uniform; the long tangential period does not enter this estimate.

## Explicit complex angular strip

The global oriented normal frame defines fiber rotations
\((x,y)\mapsto(R_\theta x,y)\), preserving \(w_0=|x|^2\). These rotations are intrinsic to the oriented metric normal bundle: oriented orthonormal frame changes commute with them.

Let \(T_a=\sqrt2 e_a\) be the tangent frame paired with the normal Morse frame. In coordinate components write \(T_a=G_a^{\ j}(y)\partial_{y_j}\). The density-weighted divergence coefficient of the scaled operator, after a complex fiber rotation, has the expansion
\[
a_{\varepsilon,\theta}
=\mu_0(y)Q^{-3}
\begin{pmatrix}
A_1(X)&0\\
0&G(y)^\top A_1(R_\theta X)G(y)
\end{pmatrix}
+O_{C^{1,\alpha}}(\sqrt\varepsilon),
\tag{17}
\]
where \(A_1(X)=(1-3|X|^2)I+4XX^\top\), \(\mu_0(y)>0\), and the coordinates are \((X,Y)\). The estimate is uniform on each fixed complex-angle strip. It follows by Taylor expansion of the analytic Morse-coordinate geometry at \(x=0\). Normal and mixed metric errors are \(O(|x|)\); derivatives in \(Y\) carry \(\sqrt\varepsilon\). Thus connection terms and all scaled first coefficient derivatives satisfy the same uniform bounds. No order-one mixed geometric term remains at the zero section.

For \(\theta=is\), the smaller eigenvalue of \(\operatorname{Re}A_1(R_\theta X)\) is
\[
1-3|X|^2-4|X|^2\sinh^2s.
\]
For \(|\operatorname{Im}\theta|\le\delta(c)\), this is at least \(\tfrac34(1-3c^2)\). Compactness controls the real matrices \(G\) and \(\mu_0\). Equation (17) therefore gives uniform strict accretivity of the full density-weighted complex divergence coefficient after reducing \(\varepsilon_*\). The smallness requirement may depend on \(c\); \(c\) is fixed before \(\varepsilon\) is reduced.

The flat Fourier-mode comparison is no longer available, because the coefficients vary along \(L\). The replacement is the uniform complex inverse proved in [global-inner-inverse.md](global-inner-inverse.md). Its mechanism is concrete. Fiberwise Dirichlet Poincaré is uniform on \(D_c\). Testing the complex divergence equation with \(W^2\bar u\), where
\[
W(Y)=e^{-\gamma d_{\mathbb T^2_{2\pi/\sqrt\varepsilon}}(Y,Y_0)},
\]
and choosing \(\gamma\) sufficiently small absorbs the weight commutator by Poincaré. The weighted volume is bounded uniformly in the torus length. This gives a uniform local \(L^2\) bound from the source supremum norm. Complex scalar Dirichlet Schauder estimates and local interpolation then give
\[
\|\mathcal L_{\varepsilon,\theta}^{-1}f\|_{C^{2,\alpha}}
\le C\|f\|_{C^{0,\alpha}}
\tag{18}
\]
throughout the explicit strip. This argument requires uniform \(C^{1,\alpha}\) bounds on the divergence coefficients, supplied by (17). It does not use a maximum principle for a complex principal operator. The supporting note includes the primary complex elliptic reference and the weighted estimate in full.

## Base analyticity and global compatibility

In the global analytic torus parametrization, use the base shifts
\[
(x,y)\longmapsto(x,y+\zeta).
\tag{19}
\]
For real \(\zeta\), these are global diffeomorphisms preserving \(w_0\) and the Dirichlet boundary. The geometry and the source are pulled back as well; translation invariance of \(\kappa\) is not assumed.

All coordinate coefficients extend analytically to a fixed complex base strip. On the complex-angle strip already chosen, their change under a small imaginary base shift is \(O(|\operatorname{Im}\zeta|)\), uniformly in \(\varepsilon\). Thus one may choose a fixed positive physical base width so that the full divergence coefficient remains strictly accretive. The inverse estimate (18) remains uniform on the resulting product parameter domain.

The inverse depends holomorphically on these parameters: locally this follows from the resolvent identity and a Neumann series, and uniqueness patches the local parameter families over the accretive domain. The nonlinear map (12) is analytic \(C^{2,\alpha}\to C^{0,\alpha}\), with uniform local Lipschitz bounds on that domain. Its prefactor is \(\varepsilon^2\). Uniform contraction therefore gives a bounded solution holomorphic in \((\theta,\zeta)\), after reducing \(\varepsilon_*\) again.

For real parameters, uniqueness identifies this solution with the pullback of the original global Dirichlet solution. Evaluation on the boundary and radial differentiation prove the joint analytic Cauchy-data assertion (7)–(8). This also proves compatibility of the analytic representatives: they are continuations of one global scalar solution, rather than independently chosen local solutions.

Changing the analytic orthonormal normal frame shifts the fiber angle by an analytic base-dependent rotation, or reverses its sign under a reversal of orientation. After fixed strip margins, the same sphere-bundle data have analytic representations in the new frame. No globally single-valued angle function for the frame change is needed; local angle branches differ by integer multiples of \(2\pi\). Thus the construction does not depend on the auxiliary frame.

## Nonlinear contraction and the negative-source coefficient

The uniform inverse and the exact equation (10) give a contraction on a fixed scaled \(C^{2,\alpha}\) ball:
\[
H\longmapsto\mathcal L_\varepsilon^{-1}
\bigl(4\sigma_\varepsilon-\varepsilon^2\mathcal N_{\varepsilon,t}(H)\bigr).
\tag{20}
\]
The source is the original fixed geometric source composed with the coordinate map. No parameter-dependent replacement source is introduced. Real conjugation and uniqueness give the real solution in (4), and its uniform bound gives (6).

For the negative-source datum, write \(\sigma_L=\sigma|_L\), extended constantly in the Morse normal fibers, and put
\[
H_{\rm lead}
=\frac{\sigma_L}{3}
\left(1-\frac{(1+c^2)^3\varepsilon^3}{q^3}\right).
\tag{21}
\]
The frozen normal operator sends this function to \(4\sigma_L\); the curved scaled coefficient error is \(O(\sqrt\varepsilon)\), tangential derivatives cost at least \(O(\varepsilon)\), and the nonlinear term is \(O(\varepsilon^2)\). Also \(\sigma-\sigma_L=O(\sqrt\varepsilon)\) on the inner tube. Applying the same uniform inverse yields
\[
\|H_\varepsilon-H_{\rm lead}\|_{C^{2,\alpha}_{\rm scaled}}
\le C\sqrt\varepsilon.
\tag{22}
\]
The estimate holds on smaller fixed analytic parameter strips as well. In particular,
\[
\sqrt\varepsilon\,\partial_rH_\varepsilon
=\frac{2c}{1+c^2}\sigma_L+O(\sqrt\varepsilon)
\quad\text{on }\partial\Omega_\varepsilon,
\tag{23}
\]
with the corresponding analytic boundary-flux bounds.

Let \(P_q=i\partial q\wedge\bar\partial q\). Since \(Dq=\kappa/2\), (22) and expansion of the exponential give the coordinate-free coefficient estimate
\[
\kappa-2Dw_\varepsilon
=-\sigma_L\bigl(q^2\kappa+4qP_q\bigr)
+O(q^{5/2})\kappa.
\tag{24}
\]
The mixed derivatives of the fixed extension \(\sigma_L\) cost \(O(q^{5/2})\), its second derivatives cost \(O(q^3)\), the error in (22) contributes \(O(q^{5/2})\), and the exponential remainder contributes \(O(q^4)\). Consequently, if \(\sigma_L\le-\beta<0\), then
\[
\kappa-2Dw_\varepsilon
\ge\frac\beta2 q^2\kappa>0
\tag{25}
\]
on the entire inner disk bundle for sufficiently small \(\varepsilon\).

The angular width in (8) is of order \((1/\sqrt3-c)^{1/2}\), while the unperturbed inner-to-sonic coefficient integral is of order \((1/\sqrt3-c)^{3/2}\). The curved construction therefore preserves the quantitative width separation needed by a subsequent bridge argument. Equations (4)–(25) themselves establish only the global nonlinear inner core and its analytic Cauchy data.

## Positive opening factor

A fixed constant positive opening factor is already covered by replacing \(\varepsilon\) with that constant times \(\varepsilon\). There is also a conditional extension useful for a parameter-dependent Morse opening. Suppose an opening family satisfies the exact identity \(Dq_\varepsilon=\kappa/2\), and uniform analytic coordinates give
\[
q_\varepsilon=b_L(y)(\varepsilon+|\xi|^2),
\qquad 0<b_-\le b_L\le b_+,
\]
with normal metric \(2b_LI+O(\varepsilon)\) at the moving zero-normal section, uniformly bounded analytic coordinate changes, and the corresponding \(O(\sqrt\varepsilon)\) scaled coefficient expansion. Then the same proof applies, with constants also depending on these bounds.

Indeed, after \(\xi=\sqrt\varepsilon X\), take \(Q=b_L(y)(1+|X|^2)\). The canonical conjugation (11)–(13) and the \(\varepsilon^2\) nonlinear factor remain exact. The frozen conjugated normal coefficient acquires a positive factor \(b_L^{-3}\); multiplication by \(Q^3\) in the unknown cancels it, leaving the same normalized normal operator \(A_1\). Tangential coefficients change by uniformly positive base-dependent matrices. Fiber rotations preserve \(Q\), and the same angular coercivity condition applies. The fiber barrier is the corresponding positive multiple of the flat barrier, plus an \(O(\sqrt\varepsilon)\) error.

These are explicit hypotheses to check for an opening family. Positivity of \(b_L\) alone is insufficient. In particular, if the canonical identity is dropped and only \(Dq_\varepsilon-\kappa/2=O(\varepsilon)\) is known, the uncorrected source
\[
D(q_\varepsilon^{-1})\wedge(\kappa-2Dq_\varepsilon)
\]
can have size \(O(\varepsilon^{-1})\) on the inner core. A uniformly bounded normalized correction does not automatically cancel that term. Uniform control of the base source and of the full linearization would then require a separate verification.
