# Curved normalized scalar equation on a compact Lagrangian tube

Date: 2026-11-15. The canonical potential of [the compact tube](compact-tube.md), used in [the geometric core](geometric-core.md), preserves the exact scalar cancellations and the weighted quadratic nonlinearity on a curved analytic Kähler surface. In analytic Morse normal-bundle coordinates, the linearized equation differs from its connection-covariant fiber model by \(O(\sqrt\varepsilon)\) on the scaled core and bridge, and by \(O(r)\) on the exterior \(r\gtrsim\sqrt\varepsilon\). A literal \(O(r)\) estimate at the center for positive parameter would omit first-order connection terms; the correct global bound is \(O(\sqrt q)\) in the weighted jet. This note supplies the curved algebra, radial denominator, global frame, and adjoint bookkeeping. It does not independently prove the global analytic energy or nonlinear existence theorem. This is an exploration derivation awaiting separate review.

## Canonical Morse bundle and normalization

Let \((S,J,\kappa)\) be an analytic Kähler surface, \(g=\kappa(\cdot,J\cdot)\), and let \(L\) be the fixed compact analytic Lagrangian surface. The canonical germ satisfies
\[
Dw_0=\kappa/2,\qquad w_0=dw_0=0\text{ on }L,
\qquad D=i\partial\bar\partial.
\tag{1}
\]
Set \(h=g/2\). The normal Hessian of \(w_0\) equals \(g|_{NL}\), so its quadratic normal term is \(|n|_h^2\).

There is an analytic, fiber-preserving Morse tubular map with
\[
w_0=|x|_{h_N}^2=:r^2,
\qquad q=\varepsilon+r^2,
\qquad Dq=\kappa/2.
\tag{2}
\]
One global construction starts with the analytic metric normal exponential map. Taylor's integral formula in each vector fiber gives
\(w_0(\exp_p n)=A(p,n)[n,n]\), where \(A\) is analytic, symmetric, positive, and \(A(p,0)=h_N\). The positive square root of the \(h_N\)-self-adjoint endomorphism corresponding to \(A\) gives an analytic fiber coordinate change. It is the identity to first order on the zero section. This construction is compatible with normal-bundle changes of frame and with the isometries preserving the canonical data.

The pulled-back metric and complex structure agree at the zero section with the connection-product model determined by \(h_L\), \(h_N\), and \(NL=-JTL\), and differ from it by \(O(r)\). All coefficients are analytic. The induced normal connection corresponds under \(-J\) to the Levi–Civita connection of \(h_L\): this follows from \(\nabla^gJ=0\) and the tangential/normal splitting of \(\nabla^g_TU\) for \(T,U\in TL\).

In a local \(h_N\)-orthonormal normal frame, the normalization of the volume form is
\[
dV_\kappa
=2\,dx_1dx_2\,dA_{g|L}\,(1+O(r))
=2r\,dr\,d\theta\,dA_{g|L}\,(1+O(r)).
\tag{3}
\]
Thus the normal mass coefficient for \(q^{-1}\) is \(2\pi\operatorname{Area}_g(L)\), not the coefficient obtained by identifying the coordinate area with the induced Riemannian area.

## Exact curved scalar algebra

At a point choose a \(\kappa\)-unitary complex frame. Let
\[
b=\partial q,\qquad t=|b|_\kappa^2,
\qquad C_q=(q-4t)I+4bb^*.
\tag{4}
\]
The canonical identity gives \(\operatorname{Hess}_{\mathbb C}q=I/2\) in this frame. No flatness of the real coordinates is assumed.

For \(W=q e^\varphi\), \(\varphi=q^2H\), \(v=W^{-1}\), define the source by
\[
Dv\wedge\kappa+2(D\log v)^2
=\sigma\,\kappa^2/2.
\tag{5}
\]
Writing \(u=\log W\), the exact pointwise scalar identity is
\[
\sigma=e^{-u}\left[-\operatorname{tr}\operatorname{Hess}_{\mathbb C}u
+|\partial u|_\kappa^2\right]
+4\det\operatorname{Hess}_{\mathbb C}u.
\tag{6}
\]
In particular the source at \(H=0\) is exactly zero on the curved tube, as already follows from \(Dq=\kappa/2\) and the closed-coefficient identity.

Put \(E=e^{-\varphi}\), \(c=\partial\varphi\), and \(B=\operatorname{Hess}_{\mathbb C}\varphi\). The product rule gives exactly
\[
c=2qHb+q^2\partial H,
\]
\[
B=qHI+2Hbb^*
+2q\bigl(b(\partial H)^*+(\partial H)b^*\bigr)
+q^2\operatorname{Hess}_{\mathbb C}H.
\tag{7}
\]
Expanding the two-dimensional determinant in (6) yields
\[
\boxed{\qquad
\sigma=\tfrac14\mathcal L_{\kappa,\varepsilon}H
+\mathcal R_\kappa(H),
\qquad}
\tag{8}
\]
where the exact linear operator is
\[
\boxed{\quad
\mathcal L_{\kappa,\varepsilon}H
=12H+24\operatorname{Re}\langle b,\partial H\rangle_\kappa
+4\operatorname{tr}\!\left(C_q\operatorname{Hess}_{\mathbb C}H\right),
\quad}
\tag{9}
\]
and the exact remainder is
\[
\begin{aligned}
\mathcal R_\kappa(H)={}&
\frac{2t-q}{q^3}(E-1+\varphi)
+\frac{1-E}{q}\operatorname{tr}B\\
&+\frac{2(E-1)}{q^2}\operatorname{Re}\langle b,c\rangle_\kappa
+\frac E q|c|_\kappa^2+4\det B.
\end{aligned}
\tag{10}
\]
The zeroth-order coefficient \(12\) is exact; curvature does not create a zeroth-order discrepancy. For example, (9) can also be obtained directly from
\[
\delta\sigma
=q^{-3}\operatorname{tr}\!\left(C_q\operatorname{Hess}_{\mathbb C}(q^3H)\right),
\qquad C_qb=qb.
\]

On the real tube, the Morse estimate gives \(t\leq Cr^2\leq Cq\). With covariant derivatives in the fixed analytic metric, set
\[
J_q(H)=|H|+\sqrt q\,|\nabla H|+q|\nabla^2H|.
\]
Equations (7)–(10) give the uniform bounds
\[
|\mathcal R_\kappa(H)|
\leq C e^{Cq^2|H|}q^2J_q(H)^2,
\tag{11}
\]
\[
|\mathcal R_\kappa(H)-\mathcal R_\kappa(\widetilde H)|
\leq Cq^2\bigl[J_q(H)+J_q(\widetilde H)\bigr]
J_q(H-\widetilde H),
\tag{12}
\]
on bounded weighted-jet sets. Its jet derivatives have the same sizes as in the flat calculation: \(q^3J_q\) for a Hessian derivative, \(q^{5/2}J_q\) for a first-derivative entry, and \(q^2J_q\) for a value derivative. There is no curvature-generated source pole.

For clarity, the \(q^2\) in (11) is a real weighted estimate, using \(|dq|^2\leq Cq\); it is not an assertion that every coefficient in the holomorphic remainder belongs to the ideal \((q^2)\). Holomorphic pole removal itself is exact. Write \(W=q+q^3h\), where \(h=(e^{q^2H}-1)/q^2\) is analytic, and set \(A=-h/(1+q^2h)\), \(K=Dq=\kappa/2\), \(P=i\partial q\wedge\bar\partial q\), and
\(M_h=i(\partial q\wedge\bar\partial h+\partial h\wedge\bar\partial q)\). The coordinate-free identity from [analytic Lagrangian concentration](analytic-lagrangian.md) is
\[
\begin{aligned}
D(W^{-1})\wedge(\kappa-2DW)
={}&6hK^2+6K\wedge M_h+2qK\wedge Dh\\
&-4P\wedge Dh-2D(qA)\wedge D(q^3h).
\end{aligned}
\tag{13}
\]
Every term is analytic across the full moving complex divisor. This identity is tensorial, so changes of coordinates, metric coefficients, and complex-structure coefficients cannot introduce uncancelled scalar poles.

## Invariant principal tensor and radial denominator

In terms of \(h=g/2\), the exact real form of (9) is
\[
\mathcal L_{\kappa,\varepsilon}H
=12H+6\langle dq,dH\rangle_h
+\mathsf P_q:\nabla_h^2H,
\tag{14}
\]
where
\[
\mathsf P_q
=(q-|dq|_h^2)h^{-1}
+\nabla_hq\otimes\nabla_hq
+J\nabla_hq\otimes J\nabla_hq.
\tag{15}
\]
This expression retains the full ambient Hessian and therefore all first-order connection terms in nongeodesic coordinates.

Since \(dq=2r\,dr\), the radial principal coefficient has the exact identity
\[
\mathsf P_q(dr,dr)=q|dr|_h^2.
\tag{16}
\]
The term involving \(J\nabla q\) annihilates \(dr\); the other two terms cancel the apparent tangential-eigenvalue contribution. In the Morse tube,
\[
|dr|_h^2=\frac{t}{r^2}=1+O(r).
\tag{17}
\]
Thus the radial coefficient is \(q(1+O(r))\), uniformly without any \(r/\varepsilon\) denominator.

The nonlinear principal matrix is still given invariantly by
\[
T_W=4W\operatorname{Hess}_{\mathbb C}\log W-I,
\qquad K_W=\frac{q^2}{W}\operatorname{cof}T_W.
\]
Choose the first unitary complex direction parallel to \(b=\partial q\), and its orthogonal complement as direction two. The exact coefficient of \(H_{rr}\) in \(4\sigma\) is
\[
\boxed{\quad
\mathfrak a_r
=q|dr|_h^2
\left[2-e^{-q^2H}+4q^2H+4q^3H_{2\bar2}\right].
\quad}
\tag{18}
\]
The transverse complex Hessian entry contains no \(H_{rr}\), because its principal direction annihilates \(dr\). It can contain first radial derivatives through the connection, which are part of the lower jet. Therefore the equation remains affine in \(H_{rr}\) and has an exact radial analytic normal form. From (17),
\[
\left|\mathfrak a_r/q-1\right|
\leq C r+Cq^2J_q(H),
\tag{19}
\]
and \(\mathfrak a_r\geq q/2\) after shrinking the physical tube and the weighted-jet bound. This is the curved denominator required by radial continuation.

## Global angular and horizontal frame

Suppose first that \(L\) is oriented, as are the tori in the geometric construction. On the unit normal bundle, let \(V\) be the vertical circle generator. The identification \(NL=-JTL\) turns a unit normal vector and its oriented perpendicular into a pair of tangent vectors. Lift them horizontally using the induced metric connection, obtaining the globally defined rotating fields \(Y_r,Y_\perp\). They preserve \(r\). With a consistent orientation convention their brackets are
\[
[V,Y_r]=Y_\perp,\qquad [V,Y_\perp]=-Y_r,
\qquad [Y_r,Y_\perp]=-\mathcal K_L V,
\tag{20}
\]
where \(\mathcal K_L\) is the curvature of \(h_L\); changing the convention changes only the last sign. Put \(D_r=r\partial_r\). Then
\[
[D_r,V]=0,\quad [D_r,rY_j]=rY_j,
\quad [rY_r,rY_\perp]=-r^2\mathcal K_LV.
\tag{21}
\]
The first two angular/horizontal brackets are already present in the flat rotating frame. The new curvature bracket carries \(r^2\). Derivatives of the analytic curvature coefficient obey the same weighted order, with uniform analytic bounds on the compact unit bundle.

The intrinsic connection model of the linear operator is
\[
\begin{aligned}
\mathcal L^{\rm mod}_\varepsilon
={}&q\partial_r^2+\left(\frac\varepsilon r+9r\right)\partial_r
+\left(\frac\varepsilon{r^2}-3\right)V^2+12\\
&+qY_r^2+(\varepsilon-3r^2)Y_\perp^2.
\end{aligned}
\tag{22}
\]
The horizontal squares retain the Levi–Civita connection of the induced metric on \(L\). One must not replace them by globally constant coordinate derivatives unless that metric and its connection actually have that form.

In regular adapted Cartesian normal frames, the second-order coefficient difference between (14) and (22) is \(O(rq)\); the first-order difference is \(O(q)\). The latter includes the ambient connection minus the product connection, including the second fundamental form. There is no zeroth-order difference. Consequently, with \(D_0\) denoting the regular vertical/horizontal frame derivatives,
\[
\left|\left(\mathcal L_{\kappa,\varepsilon}
-\mathcal L^{\rm mod}_\varepsilon\right)H\right|
\leq C\left(rq|D_0^2H|+q|D_0H|\right)
\leq C\sqrt q\,J_q(H).
\tag{23}
\]
Covariant and regular-frame weighted jets are uniformly equivalent after shrinking the tube. A bound \(CrJ_q\) everywhere, including \(r=0\) for positive \(\varepsilon\), is generally too strong: the coordinate first-order terms can contain \(\varepsilon\) times a nonzero connection drift there. Formula (23) includes those terms rather than dropping them.

For adjoints, let \(\mu\) be the Liouville measure \(d\theta\,dA_{g|L}\) on the unit bundle. The three fields \(V,Y_r,Y_\perp\) have zero divergence for \(\mu\). Write the actual volume as
\[
dV_\kappa=2r\,dr\,\nu(r,\cdot)\mu,
\qquad \nu=1+O(r).
\]
Thus, on a fixed-radius slice with measure \(\nu\mu\),
\[
V^*=-V-V\log\nu=-V+O(r),
\]
\[
(rY_j)^*=-rY_j-rY_j\log\nu=-rY_j+O(r^2).
\tag{24}
\]
For the full volume,
\[
D_r^*=-D_r-2-D_r\log\nu=-D_r-2+O(r).
\tag{25}
\]
In particular the variation of the slice measure along logarithmic radial time is \(O(r)\). These are the additional adjoint terms in an energy computation; they do not have an order-one curvature contribution hidden at the limiting core.

Normal orthonormal changes of trivialization have
\(r'=r\), \(\theta'=\theta+\psi(p)\), with analytic base-coordinate changes. They therefore mix only angular and base variables, and preserve the smooth-radial/analytic-angular-and-base class used by continuation. For a nonorientable \(L\), work on the orientation double cover; \(V\) and the perpendicular fields change sign compatibly and the tensorial equations descend. The actual geometric datum consists of orientable tori. Triviality of their normal bundle does not make its induced connection flat.

## Size in the three radial regions

On an inner ball \(r\leq C_0\sqrt\varepsilon\), use normal scale \(x=\sqrt\varepsilon X\) and tangential derivative scale \(\sqrt\varepsilon\nabla_L\). Equation (23), including its connection drift, is an \(O(\sqrt\varepsilon)\) perturbation in the weighted two-jet. The same holds on a bounded scaled bridge \(c\sqrt\varepsilon\leq r\leq\sqrt\varepsilon\). The nonlinear perturbation remains \(O(\varepsilon^2)\) there by (11).

On the exterior \(r\geq c\sqrt\varepsilon\), \(q\asymp r^2\). In the fields \(D_r,V,rY_r,rY_\perp\), the linear geometric coefficient error and its fixed weighted derivatives are \(O(r)\); the nonlinear coefficient error is \(O(q^2J_q)=O(r^4J_q)\). Along logarithmic radial time,
\[
\int_{r_0}^R r\,d\log r=R-r_0,
\qquad
\int_{r_0}^R r^2\,d\log r\leq R^2/2.
\tag{26}
\]
Thus the geometric principal/adjoint errors and connection-curvature commutators have uniform integrable budgets. This is the coefficient statement needed for an \(O(R)\) geometric radius or amplitude loss. A global analytic energy estimate must still implement these covariant derivatives and the analytic atlas; integrability alone is not a replacement for that estimate.

## Leading-profile residual and positivity implication

Let \(\pi\) be the Morse bundle projection, \(\sigma_0=\sigma|_L\), and
\[
H_{\rm lead}
=\frac{\sigma_0\circ\pi}{3}
\left(1-\frac{Q_c^3\varepsilon^3}{q^3}\right).
\tag{27}
\]
The normal part of (22) applied to this profile is \(4\sigma_0\circ\pi\). Its horizontal contribution is \(O(q)\), the geometric discrepancy is \(O(\sqrt q)\) by (23), the source difference \(\sigma-\sigma_0\circ\pi\) is \(O(r)\), and its nonlinear remainder is \(O(q^2)\). Therefore its full curved source residual is \(O(\sqrt q)\) in the same weighted local analytic jet scales. In particular it is \(O(\sqrt\varepsilon)\) on the inner and bridge regions.

If a separately established continuation estimate gives an exact solution with \(J_q(H-H_{\rm lead})\leq C\sqrt q\), then (1) gives the geometric closed-coefficient expansion
\[
\kappa-2D(qe^{q^2H})
=-(\sigma_0\circ\pi)q^2\kappa
-4(\sigma_0\circ\pi)q\,i\partial q\wedge\bar\partial q
+O(q^{5/2}).
\tag{28}
\]
The normal-constant term \(-Q_c^3\varepsilon^3(\sigma_0\circ\pi)/3\) in \(q^3H_{\rm lead}\) contributes only \(O(q^3)\) after applying \(D\). Thus the negative source assumption from the geometric datum supplies positivity on a sufficiently small uniform real tube, conditional on that error estimate. This final implication uses the exact canonical identity, not a flat approximation to it.
