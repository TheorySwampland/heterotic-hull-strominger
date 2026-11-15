# Normalized base-class linearization

A variable Ricci-flat base class is not an independent forcing parameter once the harmonic normalization is imposed. At the reference base, normalization kills every infinitesimal class variation, for any positive warp. At a nonreference base, eliminating the primitive moment gives a rank-one correction to the scalar linearization.

For the Lagrangian tube construction, a finite-part moment determines whether class drift occurs at order \(1/\log(1/\varepsilon)\), or at the much smaller core-opening order \(\varepsilon\). This provides a concrete compatibility condition for a coupled construction. It does not supply a global inverse, a geometric source realization, or an anomaly solution. The derivations await separate review.

## Scalar equation and harmonic moment

Use the invariant K3 reduction in [elliptic K3](elliptic-k3.md). Let \(\kappa_s\) be a smooth one-parameter family of Ricci-flat Kähler forms in the fixed complex structure, with fixed pointwise volume

\[
\kappa_s^2=\kappa_{\rm ref}^2=2dV_0.
\]

The holomorphic bundle is fixed. Restrict to a parameter interval on which it remains stable, and let \(h_s\) be its normalized HYM metric. The scalar equation is

\[
\mathcal R(s,v):=
Dv\wedge\kappa_s+2(D\log v)^2-\psi_s=0,
\qquad
\psi_s=\operatorname{Tr}R_{\kappa_s}^2-\operatorname{Tr}F_{h_s}^2.
\tag{1}
\]

Here \(D=i\partial\bar\partial\). Smooth dependence of the HYM metric is the local dependence used in [local boundary](local-boundary.md).

In the \(\Gamma\)-invariant construction, let \(\zeta\) span the invariant primitive harmonic space for the fixed reference. Put

\[
F_s=\frac{\kappa_s\wedge\zeta}{\kappa_{\rm ref}^2},
\qquad
\mathcal M(s,v)=\int_SvF_s\,dV_0.
\tag{2}
\]

The primitive normalization is \(\mathcal M=0\). The trace determines the coupling:

\[
J(s,v)=\frac1V\int_Sv\,\kappa_s\wedge\kappa_{\rm ref},
\qquad
V=\int_S\kappa_{\rm ref}^2,
\qquad
\alpha'=J^{-1},\qquad a=v/J.
\tag{3}
\]

Thus a coupling sequence can be recovered from (3) after solving (1)–(2). If the coupling is prescribed instead, the trace equation is an additional constraint.

## Exact coupled linearization

At a positive candidate \((s,v)\), write \(q=\dot\kappa_s\), \(\dot\psi=\partial_s\psi_s\), and define

\[
\mathcal L\xi=
D\xi\wedge\kappa_s+
4D\log v\wedge D(\xi/v),
\]

\[
\mathcal B=\dot\psi-Dv\wedge q,
\qquad
m(\xi)=\int_S\xi F_s\,dV_0,
\qquad
M_s=\int_Sv\dot F_s\,dV_0.
\tag{4}
\]

For a reciprocal/core or residual correction, the linear equations with prescribed right sides \(g,\gamma\) have the block form

\[
\boxed{
\begin{pmatrix}
\mathcal L&-\mathcal B\\
m&M_s
\end{pmatrix}
\binom{\xi}{b}
=
\binom{g}{\gamma}.
}
\tag{5}
\]

Here \(\xi=\delta v\) and \(b=\delta s\). The metric contribution \(Dv\wedge q\) is part of \(\mathcal B\); retaining only the source derivative would give a different equation.

If \(M_s\ne0\), the primitive constraint gives

\[
b=\frac{\gamma-m(\xi)}{M_s},
\]

so (5) is exactly equivalent to

\[
\boxed{\quad
\left(\mathcal L+\frac{\mathcal B}{M_s}m\right)\xi
=g+\frac{\mathcal B}{M_s}\gamma.
\quad}
\tag{6}
\]

This is an actual rank-one change of the scalar linearized operator. It is not permission to choose the class forcing independently of the warp correction.

For completeness, trace variation is

\[
\delta J=\frac1V\int_S
(\xi\kappa_s+vbq)\wedge\kappa_{\rm ref},
\qquad
\delta\alpha'=-(\alpha')^2\delta J.
\tag{7}
\]

At fixed coupling one must also impose \(\delta J=0\).

## Adjoint compatibility

With integration of top forms as the pairing, the formal scalar adjoint is

\[
\mathcal L^*\phi
=D\phi\wedge
\left(\kappa_s+\frac4vD\log v\right).
\tag{8}
\]

For every smooth adjoint solution \(\mathcal L^*\phi=0\), equation (5) requires

\[
\boxed{\quad
\int_S\phi\,g=-b\,B_\phi,
\qquad
B_\phi:=\int_S\phi\,\mathcal B.
\quad}
\tag{9}
\]

A single class parameter can therefore remove at most one independent direction among these scalar adjoint tests. The same \(b\) must satisfy the moment equation. Neither sufficiency of these tests nor a closed-range theorem is supplied.

The coefficient \(B_\phi\) has a useful geometric expression. Chern transgression gives a global \((1,1)\)-form \(\Theta_s\) with \(D\Theta_s=\dot\psi\); the infinitesimal transgression is recorded in [dilaton variation](variational-route.md). Since \(q\) is closed,

\[
\mathcal B=D(\Theta_s-vq),
\qquad
B_\phi=\int_SD\phi\wedge(\Theta_s-vq).
\tag{10}
\]

In particular, the constant adjoint has \(B_1=0\), consistently with the topological source integral and Stokes' theorem. The nonconstant coefficients depend on the actual CY and HYM variations; they are not determined by dimension counting.

The adjoint equations for the full block are also different from the fixed-base ones:

\[
\mathcal L^*\phi+\lambda F_s\,dV_0=0,
\qquad
-B_\phi+\lambda M_s=0.
\tag{11}
\]

Thus eliminating the class can modify the adjoint functions themselves. A scalar cokernel count cannot simply be reused unchanged after coupling.

## Reference-base obstruction

There is an exact simplification at \(\kappa_s=\kappa_{\rm ref}\). Let
\(\eta_1,\ldots,\eta_{19}\) be a basis of reference primitive harmonic \((1,1)\)-forms. Volume-normalized Calabi–Yau class coordinates \(b_i\) can be chosen with

\[
\left.\partial_{b_i}\kappa_b\right|_{b=0}=\eta_i.
\]

The potential derivative is zero because its Laplacian is zero and its mean is fixed; this is the first-order calculation underlying [base drift](base-drift.md).

For the full primitive moments

\[
M_j(b,v)=\int_Sv
\frac{\kappa_b\wedge\eta_j}{\kappa_{\rm ref}^2}\,dV_0,
\]

one has \(M_j(0,v)=0\) for every positive \(v\). Consequently their derivative in \(\xi=\delta v\) vanishes identically. Their class derivative is the weighted Gram matrix

\[
\left.\partial_{b_i}M_j\right|_{b=0}
=-\frac12\int_Sv\,
\langle\eta_i,\eta_j\rangle_{\kappa_{\rm ref}}\,dV_0.
\tag{12}
\]

It is negative definite for every strictly positive \(v\), without a bound on its oscillation. Therefore preservation of the primitive normalization forces

\[
\boxed{\quad \delta b_i=0\quad\text{for every }i.\quad}
\tag{13}
\]

In particular, base-class variation cannot repair a scalar first-order obstruction at a normalized reference-base solution. This is a local linear statement. It does not contradict the nonreference normalized bases in [base pair](base-pair.md), nor give a uniform neighborhood as the warp concentrates.

## Finite-part moment of a reciprocal tube

Now use the nonreference Lagrangian family in [Lagrangian base](lagrangian-base.md). Its leading moment vanishes at a parameter \(s_*\ne s_{\rm ref}\), with a nonzero derivative. The asymptotic can be refined beyond the earlier bounded remainder.

Let \(v_{s,\varepsilon}\) be one of its reciprocal tube families, with
\(v_{s,\varepsilon}=(\varepsilon+u_s)^{-1}+O(\varepsilon+u_s)\)
near \(L_s\), and let \(f_s\) be smooth. Put \(L_\varepsilon=\log(1/\varepsilon)\). Then

\[
\boxed{
\int_Sv_{s,\varepsilon}f_s\,dV_0
=A_f(s)L_\varepsilon+B_f(s)
+\varepsilon L_\varepsilon C_f(s)+O_{C^1_s}(\varepsilon).
}
\tag{14}
\]

Here

\[
A_f(s)=2\pi\int_{L_s}f_s\,dA_{g_s},
\qquad
B_f(s)=\lim_{\varepsilon\downarrow0}
\left(\int v_{s,\varepsilon}f_s\,dV_0-A_f(s)L_\varepsilon\right).
\]

The finite part includes the exterior and the regular cubic modification.

To derive the next coefficient, choose parameter-smooth Morse–Bott normal coordinates in which \(u_s=|y|^2/2\), and write the pulled-back test density as

\[
f_s\,dV_0=\rho_s(x,y)\,dA_{g_s}(x)\,d^2y.
\]

After angular averaging in the normal plane,

\[
\bar\rho_s(x,r)
=\rho_s(x,0)+\frac{r^2}{4}
\operatorname{tr}D_y^2\rho_s(x,0)+O_{C^1_s}(r^3).
\]

The constant term gives \(2\pi\log(1/\varepsilon)\), while the quadratic term contributes
\(-\pi\varepsilon\log(1/\varepsilon)\operatorname{tr}D_y^2\rho_s(x,0)\).
After subtracting those terms, the remaining integral and one parameter derivative are \(O(\varepsilon)\). Hence, in these fixed normal coordinates,

\[
C_f(s)=-\pi\int_{L_s}
\operatorname{tr}D_y^2\rho_s(x,0)\,dA_{g_s}.
\tag{15}
\]

The coefficient is intrinsic despite this coordinate formula. If
\(G_f(s,t)=\int_{\{u_s<t\}}f_s\,dV_0\), then
\(G_f(s,t)=A_f(s)t-\tfrac12C_f(s)t^2+o(t^2)\).
Thus \(C_f=-\partial_t^2G_f(s,0)\). In particular, its density Hessian includes the tube Jacobian and the Morse-coordinate correction, not only the normal Hessian of the test function.

The notation \(O_{C^1_s}\) controls the class parameter and its first derivative; it is not a claim about arbitrary \(\varepsilon\)-derivatives.

## Normalization scale

Apply (14) to \(f_s=F_s\), and abbreviate its coefficients by \(A,B,C\). Suppose

\[
A(s_*)=0,\qquad A'(s_*)\ne0.
\]

The primitive root obeys

\[
0=A(s_\varepsilon)L_\varepsilon+B(s_\varepsilon)
+\varepsilon L_\varepsilon C(s_\varepsilon)+O(\varepsilon).
\tag{16}
\]

There are two distinct regimes.

If \(B(s_*)\ne0\), then

\[
\boxed{\quad
s_\varepsilon-s_*
=-\frac{B(s_*)}{A'(s_*)L_\varepsilon}
+O(L_\varepsilon^{-2}).
\quad}
\tag{17}
\]

For the trace put \(P_s=(\kappa_s\wedge\kappa_{\rm ref})/\kappa_{\rm ref}^2\), and define

\[
j_0=\frac{4\pi}{V}\int_{L_{s_*}}P_{s_*}\,dA_{g_{s_*}}>0.
\]

Then \(J=j_0L_\varepsilon+O(1)\), so

\[
s_\varepsilon-s_*
=-\frac{j_0B(s_*)}{A'(s_*)}\alpha'
+O((\alpha')^2),
\qquad
\varepsilon=\exp\!\left[-\frac1{j_0\alpha'}+O(1)\right].
\tag{18}
\]

Thus class drift is algebraic in the coupling and is much larger than core opening. A coupled anomaly construction must first handle that class-direction forcing; it cannot treat the class as an otherwise unused parameter at order \(\varepsilon\).

If instead \(B(s_*)=0\), the leading class drift lies on the core scale:

\[
\boxed{\quad
s_\varepsilon-s_*
=-\frac{C(s_*)}{A'(s_*)}\varepsilon
+O\!\left(\frac{\varepsilon}{L_\varepsilon}\right).
\quad}
\tag{19}
\]

The coefficient is fixed by the primitive moment. A regular unit correction
\(\delta w=\varepsilon w^3P\), with smooth bounded \(P\), changes \(v\) by
\(-\varepsilon wP+O(\varepsilon^2)\). Its primitive moment is only \(O(\varepsilon)\), so it cannot change the leading \(\varepsilon L_\varepsilon\) coefficient in (16). The class coefficient in (19) is therefore not independently adjustable by this ordinary unit correction.

Core motion or additional geometric parameters would have their own moment contributions and must be included explicitly. Formula (19) concerns the specified surface family and normalized core opening.

## When the finite part can be tuned

At the normalization-only level, the finite-part condition is concrete.

If \(F_{s_*}\) is one-sided and not identically zero, then \(A(s_*)=0\) forces it to vanish on \(L_{s_*}\). Nonnegativity gives quadratic vanishing there. The product \(v_{s_*,0}F_{s_*}\) is therefore integrable, and the finite part is its ordinary nonzero signed integral. Thus

\[
B(s_*)\ne0
\]

is forced in this case; the algebraic drift regime cannot be removed by positive exterior weights.

If \(F_{s_*}\) takes both signs on open sets away from the tube, positive bounded additions to \(v\), supported in those sets, change \(B(s_*)\) in either direction while leaving \(A\) and \(C\) unchanged. One can therefore tune \(B(s_*)=0\) for a normalization-only family. This changes its generated scalar source. It is not an available free operation after fixing the geometric anomaly source.

The same distinction applies when analytic unit corrections replace smooth additions: their admissible divisor jets and positivity must be retained, and anomaly still imposes the differential range condition. No tuning of \(B\) for an actual geometric anomaly solution is established here.

## Coupled opening compatibility

At a nonreference normalized tube, the block (5), or its Schur complement (6), is the correct first equation to analyze. In the algebraic regime (17), the leading background correction occurs before the exponentially small core opening. In the tuned regime (19), the opening-order class coefficient is already determined by the next moment coefficient.

For any scalar adjoint test, the class coefficient must consequently satisfy both the geometric pairing (9) and the normalization value supplied by (17) or (19). The core-opening functional in [fixed-source deformation](fixed-source-deformation.md), including its quartic and core-velocity terms in the flat model, must be combined with this determined class contribution rather than cancelled by an arbitrary free parameter.

These are necessary compatibility conditions. A genuine Lyapunov–Schmidt construction would still require a global range theorem, control of its complement, and nonlinear estimates. No such theorem is claimed. What is isolated here is a new prerequisite for the proposed variable-base mechanism: finite-part normalization, geometric source variation, and core opening must be solved on their actual, generally different scales.
