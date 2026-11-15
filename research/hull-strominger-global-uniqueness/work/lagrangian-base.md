# Fixed-reference normalization with a Lagrangian reciprocal tube

Date: 2026-11-15. The fixed-reference construction in [base pair](base-pair.md) can be carried onto compact real-analytic Lagrangian concentration surfaces in the original, fixed complex structure of the Fermat K3. Four small normal-circle tori replace the complex coordinate curve. Two scalar implicit-function arguments give exact harmonic normalization and logarithmic reciprocal concentration for the same reference metric throughout. No hyperkähler rotation of a varying metric is used.

This establishes compatibility of the harmonic normalization with the totally real geometry required by [reciprocal limit](reciprocal-limit.md). It does not solve the anomaly equation or realize a geometric curvature source. The derivation awaits separate review.

## Fixed datum and scalar moment

The subsequent [analytic upgrade](analytic-lagrangian.md) replaces the smooth global extension by analytic reciprocals and sources on one common complexification, preserving the fixed-reference normalization and positive closed coefficient. It still does not impose a prescribed geometric source.

Use the notation and proved symmetry statements of [base pair](base-pair.md). On the Fermat quartic, let

\[
\Gamma=\langle\sigma_0^2,\sigma_1^2,\sigma_2^2,\sigma_3^2\rangle
\cong(\mathbb Z/2)^3,
\qquad
[\kappa_s]=\sqrt{1+s^2}[\bar\kappa]+s[\eta_0],
\qquad
\kappa_s^2=\bar\kappa^2.
\tag{1}
\]

All these Ricci-flat Kähler forms use the same complex structure. The group preserves every \(\kappa_s\). Fix one sufficiently small \(t>0\), and fix \(\kappa_t\) as the reference for the rest of the construction. Write

\[
V=\int_S\bar\kappa^2,
\qquad dV_0=\frac{\bar\kappa^2}{2},
\qquad \zeta_t=\left.\partial_s\kappa_s\right|_{s=t},
\qquad
F_s=\frac{\kappa_s\wedge\zeta_t}{\bar\kappa^2}.
\tag{2}
\]

The form \(\zeta_t\) spans the entire \(\Gamma\)-invariant primitive \(\kappa_t\)-harmonic space. Consequently, for a positive \(\Gamma\)-invariant function \(v\), the sole primitive normalization equation is

\[
\int_S vF_s\,dV_0=0.
\tag{3}
\]

Every other primitive harmonic moment follows by averaging over \(\Gamma\). The trace is then normalized by multiplying \(v\) by a positive constant.

Let \(\Sigma=\{x_0=0\}\cap S\) and \(\tau=\sigma_0^2\). The symmetry calculation in [base pair](base-pair.md) gives equality of ambient forms

\[
\kappa_s|_\Sigma=\kappa_{-s}|_\Sigma.
\]

Thus, pointwise on \(\Sigma\),

\[
F_{-t}=0,
\qquad
\left.\partial_sF_s\right|_{s=-t}
=-\frac{\zeta_t^2}{\bar\kappa^2}
=\frac12|\zeta_t|_{\kappa_t}^2.
\tag{4}
\]

Moreover \(\zeta_t\) is nonzero somewhere on \(\Sigma\), since

\[
\int_\Sigma\zeta_t
=\frac{t}{\sqrt{1+t^2}}\int_\Sigma\bar\kappa>0.
\tag{5}
\]

These are the only special Fermat identities needed below.

## An equivariant Lagrangian circle torus

Choose a point \(p\in\Sigma\) with \(\zeta_t(p)\ne0\) and \(x_1x_2x_3\ne0\). The effective group \(\Gamma/\langle\tau\rangle\) has order four and acts freely near the orbit of such a point. Choose a coordinate disk \(D\Subset\Sigma\) whose four orbit disks are disjoint and on which \(\zeta_t\) is nowhere zero. A small coordinate circle \(\gamma\Subset D\) is a real-analytic embedded loop. Restrict \(s\) to a compact interval about \(-t\).

Near \(D\), take holomorphic coordinates \((z,w)\) with

\[
\Sigma=\{w=0\},\qquad \tau(z,w)=(z,-w).
\]

Writing \(w=u+iv\), let \(b_s(z)=g_s(\partial_u,\partial_u)|_{w=0}>0\), where \(g_s\) is the metric of \(\kappa_s\). Hermitian symmetry and \(\tau\)-invariance imply that the tangent and normal planes are orthogonal there, and the normal metric is \(b_s(du^2+dv^2)\).

On a neighborhood of the zero section in \(D\times\mathbb R^2\), define

\[
E_s(z,x,y)=\left(z,\frac{x+iy}{\sqrt{b_s(z)}}\right),
\qquad
\omega_s^{\rm mod}=\pi^*(\kappa_s|_D)+dx\wedge dy.
\tag{6}
\]

The closed real-analytic form

\[
\beta_s=E_s^*\kappa_s-\omega_s^{\rm mod}
\]

vanishes as a full ambient bilinear form along the zero section. It is invariant under \((z,x,y)\mapsto(z,-x,-y)\). Put \(h_r(z,v)=(z,rv)\), \(R=x\partial_x+y\partial_y\), and

\[
\lambda_s=\int_0^1r^{-1}h_r^*(\iota_R\beta_s)\,dr.
\tag{7}
\]

The relative homotopy formula gives \(d\lambda_s=\beta_s\), and \(\lambda_s=O(|v|^2)\). The interpolation \(\omega_s^{\rm mod}+q\beta_s\), \(0\le q\le1\), is symplectic on a uniform sufficiently small neighborhood. Its Moser vector field is defined by

\[
\iota_{X_{s,q}}(\omega_s^{\rm mod}+q\beta_s)=-\lambda_s.
\]

The time-one flow \(\phi_s\) exists near \(\gamma\times\{0\}\), is equivariant under \(v\mapsto-v\), and fixes the zero section to first order. Therefore

\[
\Psi_s=E_s\circ\phi_s,
\qquad
\Psi_s^*\kappa_s=\omega_s^{\rm mod}.
\tag{8}
\]

The displayed radial homotopy and analytic ODE prove real analyticity in the spatial variables and smooth dependence on \(s\) directly; no choice of a global analytic normal connection is required.

For \(0<\delta<\delta_0\), define

\[
T_{s,\delta}
=\Psi_s\bigl(\gamma\times\{x^2+y^2=\delta^2\}\bigr),
\qquad
L_{s,\delta}
=\bigcup_{g\in\Gamma/\langle\tau\rangle}gT_{s,\delta}.
\tag{9}
\]

The product in the first expression is Lagrangian for \(\omega_s^{\rm mod}\): each summand restricts to zero because it sees only one of the two circle directions. Thus \(T_{s,\delta}\) is an embedded real-analytic Lagrangian torus for \(\kappa_s\). It is \(\tau\)-invariant, so the second expression is well defined. Shrinking \(\delta_0\) makes its four components disjoint. The resulting compact surface is \(\Gamma\)-invariant and Lagrangian, hence totally real for the original fixed complex structure. The circles in (9) have fixed radius in the symplectic normal model, including its Moser correction.

## Area limit and first scalar root

Let \(\mu_{s,\delta}\) be normalized \(g_s\)-area on \(L_{s,\delta}\). Let \(\mu_{s,0}\) be normalized \(g_s\)-arclength on the four orbit loops. Then for every smooth family of test functions \(f_s\),

\[
\int f_s\,d\mu_{s,\delta}
=\int f_s\,d\mu_{s,0}+O_{C^1_s}(\delta^2).
\tag{10}
\]

Here is the parameter estimate. The pulled-back metric \(G_s=\Psi_s^*g_s\) equals \(g_s|_{TD}+dx^2+dy^2\) along the zero section. Its tangent and normal blocks are even in \((x,y)\), and its mixed block is odd, by \(\tau\)-invariance. Parametrizing one torus by \((u,\theta)\mapsto\Psi_s(\gamma(u),\delta e^{i\theta})\) gives

\[
dA_{s,\delta}
=\delta|\gamma'(u)|_{g_s}(1+O(\delta^2))\,du\,d\theta.
\tag{11}
\]

The estimate holds uniformly after one \(s\)-derivative. The linear normal term of \(f_s\circ\Psi_s\) integrates to zero around the circle, proving (10). In particular,

\[
\operatorname{Area}_{g_s}(L_{s,\delta})
=8\pi\delta\operatorname{Length}_{g_s}(\gamma)+O(\delta^3).
\]

Define

\[
\Phi_\delta(s)=\int_{L_{s,\delta}}F_s\,d\mu_{s,\delta}.
\tag{12}
\]

At \(\delta=0\), equation (4) implies

\[
\Phi_0(-t)=0,
\qquad
\Phi_0'(-t)
=\frac12\int|\zeta_t|_{\kappa_t}^2\,d\mu_{-t,0}>0.
\tag{13}
\]

Although the arclength measure depends on \(s\), its derivative contributes zero at \(-t\), because \(F_{-t}\) vanishes pointwise on the fixed loops. By (10), for every sufficiently small \(\delta>0\), there is a unique nearby root

\[
s_\delta=-t+O(\delta^2),
\qquad \Phi_\delta(s_\delta)=0,
\qquad \Phi_\delta'(s_\delta)>0.
\tag{14}
\]

This follows either from the parameter implicit-function theorem or from uniform positivity of the derivative and opposite endpoint signs. Choose one such \(\delta\) and keep it fixed from now on. Write \(L_s=L_{s,\delta}\). All subsequent \(s\) lie in a fixed small interval \(I\subset(-3t/2,-t/2)\) about \(s_\delta\).

## A global reciprocal function

The canonical construction in [compact tube](compact-tube.md) gives a unique real-analytic germ \(w_s\) along \(L_s\) with

\[
Dw_s=\frac12\kappa_s,
\qquad w_s=dw_s=0\text{ on }L_s,
\qquad
w_s=\frac12\operatorname{dist}_{g_s}(\cdot,L_s)^2+O(\operatorname{dist}^3).
\tag{15}
\]

The family can be represented on a smooth family of uniform tubes and depends smoothly on \(s\). To see the parameter statement, use the local potential and holomorphic-extension construction in that note with parameter-dependent analytic charts. The Ricci-flat family and the Moser construction above have analytic spatial coefficients with uniform local analytic bounds on compact parameter intervals. Local potential subtraction therefore depends smoothly on \(s\); uniqueness glues the resulting families. Compactness supplies uniform tube sizes after shrinking \(I\). The same uniqueness makes \(w_s\) invariant under \(\Gamma\).

Choose a smooth increasing concave function \(\chi\) that equals the identity near zero and is a positive constant before the outer boundary of these tubes. Extend

\[
u_s=\chi(w_s)
\]

by that constant on the complement. This defines a smooth nonnegative \(\Gamma\)-invariant global function with zero set exactly \(L_s\). It equals \(w_s\) on a common inner tube. With \(D=i\partial\bar\partial\),

\[
\kappa_s-2Du_s
=(1-\chi')\kappa_s
-2\chi''i\partial w_s\wedge\bar\partial w_s\ge0.
\tag{16}
\]

For the basic construction one may take \(v_{s,\varepsilon}=(\varepsilon+u_s)^{-1}\). A useful variant makes the closed coefficient strictly positive while keeping the same concentration law. Fix a sufficiently small constant \(c>0\), set

\[
q_{s,\varepsilon}=\varepsilon+u_s,
\qquad
W_{s,\varepsilon}=\psi(q_{s,\varepsilon}),
\qquad \psi(q)=q-cq^3,
\qquad
v_{s,\varepsilon}=W_{s,\varepsilon}^{-1}.
\tag{17}
\]

Choose \(c\) so that \(1-3cq^2>0\) on the full range under consideration. Then \(W>0\) for \(\varepsilon>0\), and the chain rule gives

\[
\begin{aligned}
\kappa_s-2DW_{s,\varepsilon}
&=(1-\psi')\kappa_s
+\psi'(\kappa_s-2Du_s)
-2\psi''i\partial u_s\wedge\bar\partial u_s\\
&\ge3cq_{s,\varepsilon}^2\kappa_s>0.
\end{aligned}
\tag{18}
\]

This is strict positivity for each positive \(\varepsilon\), with no uniform lower bound as \(\varepsilon\downarrow0\). Since \(v_{s,\varepsilon}=q_{s,\varepsilon}^{-1}+O(q_{s,\varepsilon})\), either choice has the same leading logarithmic mass. Below we use (17).

## Logarithmic moment and exact normalization

For a smooth family \(f_s\), the inverse-mass calculation in [compact tube](compact-tube.md), with parameter dependence retained, yields

\[
\int_Sv_{s,\varepsilon}f_s\,dV_0
=2\pi\log(1/\varepsilon)
\int_{L_s}f_s\,dA_{g_s}+O_{C^1_s}(1).
\tag{19}
\]

One way to verify the uniform derivative bound is to use the parameter Morse–Bott lemma in a fixed smooth normal bundle: \(w_s=|y|^2/2\), and the pulled-back ambient volume has density \(1+O(|y|)\) relative to \(dA_{g_s}\,d^2y\). The same estimate holds after an \(s\)-derivative. Subtracting the value of the test density at \(y=0\) leaves a radial integral bounded by \(C\int_0^{r_0}r^2/(\varepsilon+r^2)\,dr\). The integral outside the inner tube is uniformly smooth and bounded. The cubic change in (17) changes these integrals by \(O_{C^1_s}(1)\).

Consequently

\[
\Phi_\varepsilon(s)
:=\frac{\int_Sv_{s,\varepsilon}F_s\,dV_0}
{\int_Sv_{s,\varepsilon}\,dV_0}
=\Phi_\delta(s)+O_{C^1_s}\!\left(\frac1{\log(1/\varepsilon)}\right).
\tag{20}
\]

The positive derivative at the root (14) supplies a second parameter implicit-function argument. For every sufficiently small positive \(\varepsilon\), there is a unique root in \(I\), smooth for positive \(\varepsilon\), with

\[
s_\varepsilon=s_\delta
+O\!\left(\frac1{\log(1/\varepsilon)}\right),
\qquad
\int_Sv_{s_\varepsilon,\varepsilon}F_{s_\varepsilon}\,dV_0=0.
\tag{21}
\]

Set

\[
J_\varepsilon
=\frac1V\int_Sv_{s_\varepsilon,\varepsilon}
\kappa_{s_\varepsilon}\wedge\kappa_t>0,
\qquad
a_\varepsilon=\frac{v_{s_\varepsilon,\varepsilon}}{J_\varepsilon}.
\tag{22}
\]

The trace moment is \(V\), and (21) is the \(\zeta_t\) moment. Averaging all primitive harmonic forms over \(\Gamma\), as in (3), proves the exact statement

\[
\boxed{\quad
H_{\kappa_t}(a_\varepsilon\kappa_{s_\varepsilon})=\kappa_t,
\qquad
\kappa_{s_\varepsilon}^2=\kappa_t^2,
\qquad
s_\varepsilon<0<t.
\quad}
\tag{23}
\]

Thus every weight is strictly positive and smooth, and every candidate base differs from the fixed reference. No closedness of \(a_\varepsilon\kappa_{s_\varepsilon}\) is assumed or used. The surface, complex structure, reference, loop, and radius \(\delta\) have all been fixed before the final parameter \(\varepsilon\) varies.

## Reciprocal scale and limiting surface

Put

\[
P_s=\frac{\kappa_s\wedge\kappa_t}{\bar\kappa^2}>0,
\qquad
\alpha'_\varepsilon=J_\varepsilon^{-1}.
\]

The exact reciprocal of the scaled warp and its asymptotic scale are

\[
\boxed{\quad
\frac{\alpha'_\varepsilon}{a_\varepsilon}
=W_{s_\varepsilon,\varepsilon},
\qquad
\alpha'_\varepsilon\log(1/\varepsilon)
\longrightarrow
\frac{V}{4\pi\displaystyle\int_{L_{s_\delta}}P_{s_\delta}\,dA_{g_{s_\delta}}}>0.
\quad}
\tag{24}
\]

The surfaces \(L_{s_\varepsilon}\) converge smoothly to the fixed compact analytic Lagrangian \(L=L_{s_\delta}\) for \(\kappa_{s_\delta}\). In particular they are all totally real for the same complex structure. The measures have the limit

\[
a_\varepsilon dV_0
\rightharpoonup
\frac{V}{2\displaystyle\int_LP_{s_\delta}\,dA_{g_{s_\delta}}}
\,dA_{g_{s_\delta}}|_L.
\tag{25}
\]

In a smooth family of tube identifications, the reciprocal converges smoothly to \(\psi(u_{s_\delta})\). Along \(L\), its Hessian equals that of the canonical potential, so its leading term is \(\tfrac12\operatorname{dist}_{g_{s_\delta}}^2\). The cubic modification changes neither this normal geometry nor the limiting harmonic moment.

## Generated scalar source and remaining gap

The preceding statement concerns exact harmonic normalization and reciprocal geometry. It is useful to distinguish this from source realization. The cubic variant generates a uniformly smooth scalar source, even across the concentration surface. On the inner tube put \(q=\varepsilon+w_s\) and \(Q=i\partial q\wedge\bar\partial q\). Since \(Dq=\kappa_s/2\), direct differentiation gives

\[
\begin{aligned}
\mathcal F_s(v_{s,\varepsilon})
&:=Dv_{s,\varepsilon}\wedge\kappa_s
+2(D\log v_{s,\varepsilon})^2\\
&=-\frac{3c(1-3cq^2)}{2(1-cq^2)^2}\,\kappa_s^2
+\frac{6c^2q(1+3cq^2)}{(1-cq^2)^3}\,\kappa_s\wedge Q.
\end{aligned}
\tag{26}
\]

Both coefficients extend analytically to \(q=0\). Relative to \(\kappa_s^2/2\), the limiting density on \(L_s\) is \(-3c\). Outside the inner tube, \(u_s\) is bounded below, so all spatial derivatives of the generated source remain bounded there as well. The resulting sources converge smoothly as \((s,\varepsilon)\to(s_\delta,0)\) and have integral zero, by Stokes' theorem. The elementary identity

\[
\mathcal F_s(v)
=Dv\wedge\bigl(\kappa_s-2D(v^{-1})\bigr)
\]

also verifies (26) using (18). If the cubic change is omitted, the same normalized family has a source-free inner tube instead.

These generated smooth sources are not prescribed, need not be real analytic globally, and have not been identified with the curvature difference of any allowed stable bundle. In the chosen constant exterior they even vanish on an open set, so a nonzero analytic geometric source cannot equal them. They are not evidence of a solved anomaly equation. Their role is to show that exact harmonic normalization, compact Lagrangian concentration, logarithmic reciprocal mass, and strict positivity of the closed coefficient can hold simultaneously for one fixed reference.

As in [base pair](base-pair.md), the normalized forms can be lifted to conformally balanced product metrics with a HYM standard-embedding bundle. That lift still fails anomaly for every positive coupling, since its zero-source invariant equation forces a constant warp. A genuine counterexample or rigidity theorem still requires the nonstandard geometric source and the full compact anomaly equation.
