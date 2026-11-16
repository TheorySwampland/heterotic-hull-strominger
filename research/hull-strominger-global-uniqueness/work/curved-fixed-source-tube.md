# Fixed-source nonlinear tube around the geometric Lagrangian torus

Date: 2026-11-15. The positive-parameter fixed-source tube extends to the fixed analytic Kähler surface and compact analytic Lagrangian tori used in [geometric-core.md](geometric-core.md). The inner problem is global on the normal disk bundle, and the continuation uses one global analytic norm with variable metric and connection coefficients retained. The new geometric errors are integrable in logarithmic radial time; they do not create a loss proportional to \(\log(1/\varepsilon)\).

This is a new exploration derivation awaiting separate review. The supporting arguments are [curved-normalized-tube.md](curved-normalized-tube.md), [curved-inner-core.md](curved-inner-core.md), [global-inner-inverse.md](global-inner-inverse.md), and [curved-torus-analytic-energy.md](curved-torus-analytic-energy.md). No fixed-source equation on the whole compact K3 is asserted. Extending and matching the solution outside this tube remains separate.

## Fixed geometric theorem

Fix an analytic Kähler surface \((S,J,\kappa)\), a compact embedded analytic Lagrangian torus \(L\), and a real-analytic source \(\sigma\) near \(L\). A finite disjoint union of such tori is allowed. Fix the canonical analytic germ
\[
Dw_0=\kappa/2,\qquad w_0=dw_0=0\text{ on }L,
\qquad D=i\partial\bar\partial.
\tag{1}
\]
The normal Hessian is positive. Let \(U_R=\{w_0<R^2\}\) be a sufficiently small fixed tubular neighborhood and put \(q_\varepsilon=w_0+\varepsilon\).

**Theorem.** There exist \(R,\varepsilon_*,B>0\), depending only on the fixed analytic geometric datum and source, such that for every \(0<\varepsilon\le\varepsilon_*\) there is a real smooth solution
\[
W_\varepsilon=q_\varepsilon\exp(q_\varepsilon^2H_\varepsilon),
\qquad v_\varepsilon=W_\varepsilon^{-1}>0
\tag{2}
\]
on \(\overline U_R\) satisfying the exact fixed-source equation
\[
\boxed{\qquad
Dv_\varepsilon\wedge\kappa+2(D\log v_\varepsilon)^2
=\sigma\,\frac{\kappa^2}{2}.
\qquad}
\tag{3}
\]
With covariant derivatives in the fixed metric \(g=\kappa(\cdot,J\cdot)\),
\[
\sup_{U_R}
\bigl(|H_\varepsilon|+\sqrt{q_\varepsilon}|\nabla H_\varepsilon|
+q_\varepsilon|\nabla^2H_\varepsilon|\bigr)\le B.
\tag{4}
\]
After reducing \(R\) and \(\varepsilon_*\), one has
\[
\tfrac12q_\varepsilon\le W_\varepsilon\le2q_\varepsilon.
\tag{5}
\]
The source, Kähler form, complex structure, Lagrangian, and bundle data defining the source are all fixed. If a finite group preserves these data and permutes the components of \(L\), the family can be chosen invariant.

If moreover \(\sigma|_L\le-\beta<0\), as in the geometric datum, the same family on a smaller fixed tube satisfies
\[
\boxed{\qquad
\kappa-2DW_\varepsilon
\ge\frac\beta2q_\varepsilon^2\kappa>0.
\qquad}
\tag{6}
\]
No smooth parameter extension at zero and no common complex normal neighborhood are required. The analytic constructions at positive parameter may have normal complex radius proportional to \(\sqrt\varepsilon\).

For every fixed smooth test function \(F\),
\[
\int_{U_R}v_\varepsilon F\,dV_\kappa
=2\pi\log(1/\varepsilon)\int_L F|_L\,dA_g+O(1),
\tag{7}
\]
and, for \(F\) of class \(C^2\),
\[
\int_{U_R}v_\varepsilon^2F\,dV_\kappa
=\frac{2\pi}{\varepsilon}\int_L F|_L\,dA_g
+O\bigl(\log(1/\varepsilon)\bigr).
\tag{8}
\]
The constants may depend on the fixed test function and tube. In particular the first-mass growth relevant to small coupling and the normal concentration profile are retained.

## Global coordinate and exact curved equation

The actual torus has an analytic parametrization by \(\mathbb T^2\). Analytic Gram–Schmidt and \(JTL=NL\) give a global analytic normal frame. A fiberwise analytic Morse change gives one global normal-disk parametrization
\[
\Phi(x,y),\qquad y\in\mathbb T^2,
\qquad w_0\circ\Phi=|x|^2=r^2.
\tag{9}
\]
The coordinate normal metric is \(2I\) on the zero section, the mixed metric block is zero there, and the tangent metric remains an arbitrary positive analytic matrix depending on \(y\). No flatness of that matrix or of the normal connection is assumed.

At a point, choose a \(\kappa\)-unitary complex frame and write
\[
b=\partial q,\qquad t=|b|_\kappa^2,
\qquad C_q=(q-4t)I+4bb^*.
\]
The exact curved normalized equation is
\[
4\sigma=\mathcal L_{\kappa,\varepsilon}H
+4\mathcal R_\kappa(H),
\]
\[
\mathcal L_{\kappa,\varepsilon}H
=12H+24\operatorname{Re}\langle b,\partial H\rangle_\kappa
+4\operatorname{tr}(C_q\operatorname{Hess}_{\mathbb C}H),
\tag{10}
\]
with
\[
|\mathcal R_\kappa(H)|\le Cq^2J_q(H)^2,
\qquad
J_q(H)=|H|+\sqrt q|\nabla H|+q|\nabla^2H|,
\tag{11}
\]
on bounded weighted-jet sets. The same analytic jet derivative bounds hold as in the flat calculation. The pure profile \(q^{-1}\) has exactly zero source because \(Dq=\kappa/2\); there is no curvature-generated pole or zeroth-order source error.

The linearization in a reciprocal variation \(J_0\) is the exact closed-coefficient operator
\[
D\mathcal F_\kappa|_q[J_0]
=-2D(q^{-1})\wedge DJ_0
=q^{-3}\bigl(q\kappa-4i\partial q\wedge\bar\partial q\bigr)\wedge DJ_0.
\tag{12}
\]
Thus the conjugated inner operator has no zeroth-order term and is divergence form. First-order terms appearing in Morse coordinates are retained as coordinate connection terms.

The normal model is universal along the zero section. The precise regular-frame error estimate is
\[
|\bigl(\mathcal L_{\kappa,\varepsilon}-\mathcal L^{\rm mod}_\varepsilon\bigr)H|
\le C\bigl(rq|D_0^2H|+q|D_0H|\bigr)
\le C\sqrt q\,J_q(H).
\tag{13}
\]
Consequently the error is \(O(\sqrt\varepsilon)\) on the scaled core and bridge, and \(O(r)\) on \(r\ge c\sqrt\varepsilon\). The bound is not incorrectly replaced by \(O(r)\) at the positive-parameter center.

The equation is affine in \(H_{rr}\). Its exact radial coefficient is
\[
q|dr|_{g/2}^2
\left[2-e^{-q^2H}+4q^2H+4q^3H_{2\bar2}\right],
\qquad |dr|_{g/2}^2=1+O(r),
\tag{14}
\]
where the transverse unitary direction annihilates \(dr\). It is at least \(q/2\) on a sufficiently small tube with bounded weighted jet. This supplies a genuine analytic radial normal form through the moving sonic region.

## Global inner construction

Fix \(c<1/\sqrt3\) and impose \(H=0\) on \(r=c\sqrt\varepsilon\). Scale \(x=\sqrt\varepsilon X\), \(y=\sqrt\varepsilon Y\). The domain is one fixed normal disk times a long torus. The pulled-back complex structure and form remain variable; the canonical identity scales exactly to
\(D_\varepsilon Q=\omega_\varepsilon/2\), \(Q=1+|X|^2\).

Conjugating by \(J_0=Q^3H\) gives a uniformly elliptic Dirichlet operator with no zeroth-order term. Its real supremum estimate follows from the normal barrier \(c^2-|X|^2\). For complex angular rotation, its density-weighted divergence coefficient has the leading form
\[
\mu_0(y)Q^{-3}
\begin{pmatrix}
A_1(X)&0\\
0&G(y)^\top A_1(R_\theta X)G(y)
\end{pmatrix}
+O(\sqrt\varepsilon),
\tag{15}
\]
where \(A_1=(1-3|X|^2)I+4XX^\top\). Hence the full complex coefficient is strictly accretive on the explicit angular strip
\[
\delta(c)=\frac12\operatorname{arsinh}
\frac{\sqrt{1-3c^2}}{2c}
\tag{16}
\]
for small parameter. A fixed small complex base strip is allowed as well.

The needed global complex inverse does not use translation invariance or mode decoupling. Fiberwise Dirichlet Poincaré and the test weight
\(e^{-\gamma d(Y,Y_0)}\) give a local \(L^2\) bound independent of the long torus volume. Uniform complex scalar Dirichlet Schauder estimates then give a \(C^{0,\alpha}\to C^{2,\alpha}\) inverse. This is proved in [global-inner-inverse.md](global-inner-inverse.md).

The exact nonlinear equation has prefactor \(\varepsilon^2\) in the scaled remainder. Uniform contraction gives the actual fixed-source inner solution. Analytic parameter pullbacks and uniqueness provide global boundary flux analytic in \((\theta,y)\), with width (16) in \(\theta\), fixed physical width in \(y\), and uniform bounds. Real base shifts pull back the geometry and source together; their use does not assume a translation-invariant metric. These are Cauchy data for one global scalar solution on the disk bundle.

## Global curved bridge and exterior

The actual circle bundle is analytically \(\mathbb T^2\times S^1\) in the chosen frame. Use the global Wiener norm
\[
\|u\|_{s,a}=\sum_{\ell\in\mathbb Z,\ k\in\mathbb Z^2}
e^{s|\ell|+a|k|_1}|\widehat u_{\ell,k}|.
\tag{17}
\]
All fixed geometric coefficients have finite norms after one fixed strip reservation. Frame changes compare these norms on smaller fixed strips; no analytic partition of unity or repeated radial patching cost is used.

On the bridge \(r=\sqrt\varepsilon\rho\), \(c\le\rho\le1\), the geometric normal error is \(O(\sqrt\varepsilon)\). Variable tangential principal coefficients have the form \(\varepsilon B(y,\theta,\rho)D_y^2H\), which costs \(C\sqrt\varepsilon\) of tangential radius. Curvature contributes an additional \(C_\mu\sqrt\varepsilon\) to the angular budget of the regularized bridge energy. Its total angular loss is bounded by
\[
\mathfrak B(c)+\frac\mu2(1-c)+C_\mu\sqrt\varepsilon+C_M\varepsilon^2,
\tag{18}
\]
where \(\mathfrak B(c)=O((1/\sqrt3-c)^{3/2})\). Since \(\delta(c)\asymp(1/\sqrt3-c)^{1/2}\), choose \(c\) and fixed strip margins first, then \(\mu\), and finally \(\varepsilon_*\). The global bridge reaches \(r=\sqrt\varepsilon\) with bounded weighted jet and positive analytic widths.

For the exterior, the universal normal operator has the same damped coefficients as in the flat proof. Its leading horizontal term is \(r^2B(y,\theta,\varepsilon/r^2)D_y^2H\), with variable analytic matrix \(B\). In the global Fourier norm this costs only \(Cr\partial_aN\), since the mode energy controls \(r|k|H\). In the weighted state \(rD_yH\), differentiating \(B\) gives \(r^3B_yH_{yy}\), which is \(O(r)N\), not an order-one error. The angular coefficient derivative is assigned to the same \(Cr\partial_aN\) radius budget.

The normal connection is retained. In a frame \(D_i=\partial_{y_i}-\omega_i(y)\partial_\theta\), its expansions contribute \(r^2\partial_\theta^2\), \(r^2\partial_\theta\partial_y\), and lower terms; its curvature commutator is \(-r^2F_{ij}\partial_\theta\). These are integrable. The remaining geometric principal and lower-order errors are \(O(r)\) in the weighted jet. The exact estimates in [curved-torus-analytic-energy.md](curved-torus-analytic-energy.md) give
\[
\begin{aligned}
N'\le{}&-\gamma N+C\mathcal S+(C_Lr+C_Br^4)(1+N)\\
&+[s'+C_L(r+r^2)+C_Br^4]\partial_sN\\
&+[a'+C_L(r+r^2)+C_Br^5]\partial_aN.
\end{aligned}
\tag{19}
\]
Here \(N\) controls weighted degree two of \(H\) and degree one of \(H_t\). The nonlinear analytic remainder loses one radius derivative because those second jets are already in the state. No time derivative of a Hessian-dependent coefficient is taken.

Choose \(B\) from the bridge data and source bound. Choose a fixed small \(R\) so that \(C_LR+C_BR^4\) is absorbed by damping and
\[
C_L(R+R^2/2)+C_BR^4/4,
\qquad C_L(R+R^2/2)+C_BR^5/5
\tag{20}
\]
fit inside the available angular and base strip margins. Then choose \(\varepsilon_*<R^2\). Every choice is independent of the particular positive parameter. The state bound is uniform and the radial denominator stays positive.

Projecting the solved radial normal form in the global Fourier variables gives finite analytic ODEs with these uniform estimates. Contractive projections, reserved smaller strips, and compactness give an exact solution. Local analytic uniqueness supplies continuation and agreement on overlaps. The three pieces have the same Cauchy data at their interfaces; the nonvanishing radial coefficient determines all higher radial derivatives, so they glue smoothly. The inner problem supplies regularity at the center.

For a finite union of the actual tori, take the finite direct sum of these norms and the smallest of the fixed radii. Uniqueness of the inner Dirichlet branch and analytic Cauchy continuation gives equivariance under every symmetry preserving the datum. This proves (2)–(5) for the fixed curved geometry.

## Negative source and mass

Let \(\sigma_L=\sigma|_L\), extended constantly along the Morse normal fibers, and define
\[
H_{\rm lead}=\frac{\sigma_L}{3}
\left(1-\frac{(1+c^2)^3\varepsilon^3}{q^3}\right).
\]
Its full curved residual has weighted size \(O(\sqrt q)\): the normal leading operator gives \(4\sigma_L\), the geometric discrepancy is (13), the source difference is \(O(r)\), the horizontal contribution is \(O(q)\), and the nonlinear term is \(O(q^2)\).

The uniform inner inverse gives \(O(\sqrt\varepsilon)\) error in the analytic Cauchy norms; the curved bridge preserves that size. In the exterior put \(U=(H-H_{\rm lead})/r\). Its universal normal coefficients become \(b+2,c_0+b+1\), with stronger damping, while the weighted tangential state returns to the original damped coefficients. The curved errors retain order \(r\); the known nonlinear remainder is treated as forcing on fixed smaller analytic strips. The residual divided by \(r\) is bounded. The same energy argument therefore gives
\[
J_q(H-H_{\rm lead})\le C\sqrt q
\tag{21}
\]
on a smaller fixed tube. This is the curved version of [nonlinear-tube-positivity.md](nonlinear-tube-positivity.md), with its geometric source term explicitly included.

Using \(Dq=\kappa/2\), the exact product rule and (21) yield
\[
\kappa-2DW_\varepsilon
=-\sigma_Lq^2\kappa
-4\sigma_Lq\,i\partial q\wedge\bar\partial q
+O(q^{5/2}).
\tag{22}
\]
Thus \(\sigma_L\le-\beta\) implies (6) after shrinking the fixed tube.

For the mass normalization, canonical Morse coordinates satisfy
\[
dV_\kappa=2\,dx_1dx_2\,dA_g(y)
\bigl(1+\ell_y(x)+O(r^2)\bigr),
\]
where \(\ell_y\) is linear in \(x\). The bounds on \(H\) imply
\[
|v-q^{-1}|\le Cq,\qquad |v^2-q^{-2}|\le C.
\]
The first comparison has uniformly integrable error. For the second, the linear normal Taylor terms of the volume density and test function integrate to zero on the normal disks; the quadratic terms contribute at most \(O(\log(1/\varepsilon))\). The radial integrals then give (7) and (8). In particular
\(\varepsilon v_\varepsilon^2dV_\kappa\) converges to \(2\pi dA_g|_L\) as a measure on the tube.

## Uniform coefficient-family scope

The argument is uniform over compact analytic parameter families satisfying the proved coefficient conditions: an exact source-free pure profile with \(Dq_\varepsilon=\kappa/2\); a uniform global Morse parametrization and common physical tube; uniformly accretive complex inner coefficients with the stated analytic strips; the universal leading normalized normal operator with \(O(\sqrt\varepsilon)\) inner/bridge errors; and exterior geometric errors with uniform integrable radius and amplitude bounds. The nonlinear weighted remainder must retain its \(q^2\) factor and the radial normal form must remain affine and noncharacteristic.

These conditions permit a separate verified opening-profile reduction to use the theorem. Positivity of an arbitrary modified profile alone does not verify them. In particular, replacing the exact identity \(Dq=\kappa/2\) by an uncontrolled approximation can create a singular pure-profile source. No such approximation is made for the fixed datum in this theorem.
