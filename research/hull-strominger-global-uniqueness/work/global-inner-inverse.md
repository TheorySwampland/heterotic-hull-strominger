# Uniform complex Dirichlet inverse on a long inner tube

Date: 2026-11-15. A strongly accretive complex divergence operator on a fixed normal disk times a long tangential torus has a uniform Dirichlet inverse in Hölder spaces. The proof replaces a maximum principle by a weighted local energy estimate. It permits variable tangential coefficients and therefore does not require Fourier-mode decoupling. The resulting inverse supports an analytic nonlinear contraction and analytic parameter pullbacks.

This is a supporting analytic lemma for the curved inner-core construction. Accretivity must be checked for the full density-weighted divergence coefficient after complex pullback. The lemma does not establish that geometric coefficient calculation. The new derivation awaits separate review.

## Uniform hypothesis

Fix \(c,L_0>0\), \(0<\alpha<1\), and
\[
\Omega_L=D_c\times\mathbb T_L^2,
\qquad D_c\subset\mathbb R^2,
\qquad L\ge L_0.
\]
Write \(Z=(X,Y)\) for the four real coordinates. The normal boundary condition is \(u=0\) on \(\partial D_c\times\mathbb T_L^2\), and functions are periodic in \(Y\). Consider
\[
\mathscr A u=-\partial_i(a^{ij}(Z)\partial_j u)=m(Z)f(Z).
\tag{1}
\]
Assume, uniformly in \(L\) and in any auxiliary parameters,
\[
\operatorname{Re}\sum_{i,j}a^{ij}\zeta_j\overline{\zeta_i}
\ge\delta|\zeta|^2
\quad\text{for every }\zeta\in\mathbb C^4,
\qquad
\|a\|_{C^{1,\alpha}}\le\Lambda,
\qquad
\|m\|_{C^{0,\alpha}}\le M.
\tag{2}
\]
The coefficient and density may be complex. Positivity of \(m\) is not required. The full coefficient \(a\), including any density factor introduced in writing the geometric equation in divergence form, must satisfy (2).

The \(C^{1,\alpha}\) condition on \(a\) is intentional: after expanding the divergence, \(\partial_i a^{ij}\) is a first-order coefficient that must be controlled in \(C^{0,\alpha}\) for a \(C^{2,\alpha}\) estimate. A bound only in \(C^{0,\alpha}\) for divergence coefficients is not the stated hypothesis.

**Lemma.** Under (2), equation (1) has a unique solution in \(C^{2,\alpha}_0(\Omega_L;\mathbb C)\), and
\[
\boxed{\quad
\|u\|_{C^{2,\alpha}(\Omega_L)}
\le C(c,L_0,\alpha,\delta,\Lambda,M)
\|f\|_{C^{0,\alpha}(\Omega_L)}.
\quad}
\tag{3}
\]
In particular, the constant is independent of the tangential volume.

## Weighted local energy

Let \(C_P\) be the Dirichlet Poincaré constant of the fixed normal disk, in the convention
\[
\|v\|_{L^2(D_c)}\le C_P\|\nabla_Xv\|_{L^2(D_c)}.
\]
For each \(Y_0\in\mathbb T_L^2\), use the Lipschitz weight
\[
W(Y)=e^{-\gamma d_L(Y,Y_0)},
\]
where \(d_L\) is the flat torus distance. Then \(|\nabla W|\le\gamma W\) almost everywhere, and \(W\) is constant in the normal fibers. Applying Poincaré fiberwise gives
\[
\|Wu\|_2\le C_P\|W\nabla_Xu\|_2
\le C_P\|W\nabla u\|_2.
\tag{4}
\]

Test the weak form of (1) with \(W^2u\) and take real parts. If \(E=\|W\nabla u\|_2\), accretivity and (4) imply
\[
\delta E^2
\le \|Wmf\|_2\|Wu\|_2
+2\Lambda\gamma E\|Wu\|_2
\le C_P\|Wmf\|_2E+2\Lambda\gamma C_PE^2.
\]
Choose a fixed
\[
0<\gamma\le\frac{\delta}{4\Lambda C_P}.
\]
It follows that
\[
\|W\nabla u\|_2+\|Wu\|_2
\le C\|Wmf\|_2.
\tag{5}
\]
The Lipschitz weight is an admissible weak test multiplier; smoothing it is also possible with the same estimates.

The weighted volume is bounded independently of \(L\). Represent the flat torus by the square centered at \(Y_0\). Its distance to the center is the Euclidean norm on that square, so
\[
\int_{\Omega_L}W^2
\le |D_c|\int_{\mathbb R^2}e^{-2\gamma|Y|}\,dY
=\frac{\pi|D_c|}{2\gamma^2}.
\tag{6}
\]
Consequently the right side of (5) is at most \(C\|f\|_\infty\). On every fixed-radius base neighborhood of \(Y_0\), the weight has a fixed positive lower bound. Hence every fixed-size interior or boundary coordinate patch satisfies
\[
\|u\|_{L^2(\text{patch})}\le C\|f\|_\infty,
\tag{7}
\]
uniformly in its location and in \(L\). This is the replacement for a global complex maximum principle.

## Complex scalar boundary regularity

The principal scalar symbol is
\[
p(Z,\xi)=a^{ij}(Z)\xi_i\xi_j.
\]
For real \(\xi\), (2) gives \(\operatorname{Re}p\ge\delta|\xi|^2\). The homotopy from \(p\) to \(|\xi|^2\) through their convex combinations stays elliptic. For a nonzero boundary tangential covector, the quadratic polynomial in the normal covariable has no real roots throughout this homotopy, and its leading coefficient remains nonzero. It therefore retains one root in each half-plane. This proves proper ellipticity and the complementing condition for the scalar Dirichlet boundary operator.

The needed complex scalar Dirichlet Schauder theory is stated in Nirenberg's [*On elliptic partial differential equations*, Lecture VII, pp. 151–154](https://www.numdam.org/item/ASNSP_1959_3_13_2_115_0.pdf). Lecture III discusses the complex strongly elliptic setting, and Lecture VII formulates the proper-ellipticity condition and the boundary estimates. Thus a general real-system maximum principle is neither asserted nor used.

Take coordinate patches of one fixed radius below the boundary chart radius and \(L_0/4\). The boundary of \(D_c\times\mathbb T_L^2\) has uniform chart norms, and the coefficient bounds in (2) are uniform. Local interior and boundary Schauder estimates therefore yield
\[
\|u\|_{C^{2,\alpha}(\Omega_L)}
\le C\left(\|mf\|_{C^{0,\alpha}(\Omega_L)}
+\|u\|_{C^0(\Omega_L)}\right),
\tag{8}
\]
with a constant independent of the number of patches. For Hölder quotients across distant patches, the supremum derivative bounds suffice.

The lower norm in (8) can be replaced by the uniformly local \(L^2\) norm. On fixed-size interior or boundary patches, interpolation gives, for any \(t>0\),
\[
\|u\|_\infty
\le t\|u\|_{C^{2,\alpha}(\Omega_L)}
+C_t\sup_{\text{patch}}\|u\|_{L^2(\text{patch})}.
\tag{9}
\]
Uniformity follows from the fixed chart geometry; equivalently, a ball on which \(|u|\) stays above half its maximum, together with the gradient bound and Young's inequality, proves this interpolation estimate. Insert (9) into (8), choose \(t\) small enough to absorb its first term, and use (7). This proves (3).

Existence first follows weakly from the complex Lax–Milgram theorem: accretivity and the fiber Poincaré inequality make the form coercive on the normal-Dirichlet, tangentially periodic \(H^1\) space. Complex elliptic Dirichlet regularity then gives the stated Hölder solution. One can alternatively approximate the coefficients and forcing smoothly, use the uniform estimates above, and pass to the unique weak limit. Uniqueness follows directly by testing the homogeneous equation with \(u\).

## Analytic parameter and nonlinear consequence

Suppose \(a_p,m_p\) depend holomorphically on a finite-dimensional complex parameter \(p\), as maps into the coefficient spaces in (2), and satisfy those bounds throughout a parameter set. Then
\[
\mathscr A_p:C^{2,\alpha}_0\longrightarrow C^{0,\alpha}
\]
is a holomorphic operator family with a uniformly bounded inverse. A local Neumann expansion proves that \(p\mapsto\mathscr A_p^{-1}\) is holomorphic; the uniform existence result covers the whole parameter set.

In particular, once complex normal rotation has been shown geometrically to preserve the accretivity margin on a specified strip, estimate (3) holds on that strip even when the coefficients vary along the base. Small complex base shifts are also allowed: if their coefficient perturbation is \(O(|p|)\) in the uniform scaled norms, the inverse persists on a parameter neighborhood whose size is independent of the tangential length. This is the analytic estimate needed for a fixed physical base-analytic radius after the scaled torus length tends to infinity.

For an equation
\[
\mathscr A_pu+\varepsilon^2\mathcal N_{\varepsilon,p}(u)=m_pf_{\varepsilon,p},
\qquad u|_{\partial D_c}=0,
\tag{10}
\]
assume uniform bounds on the forcing and uniform local analytic and Lipschitz bounds
\[
\mathcal N_{\varepsilon,p}:C^{2,\alpha}\longrightarrow C^{0,\alpha}
\]
on one fixed ball. Hölder multiplication constants are independent of the size of the torus. Estimate (3) then makes
\[
u\longmapsto\mathscr A_p^{-1}
\left(m_pf_{\varepsilon,p}-\varepsilon^2\mathcal N_{\varepsilon,p}(u)\right)
\]
a uniform contraction for sufficiently small \(\varepsilon\). The fixed point is holomorphic in \(p\), because its holomorphic iterates converge uniformly. The same argument applies after bounded conjugation by fixed powers of \(Q\).

The absence of an uncontrolled zeroth-order term in (1) is essential to the coercive proof. Terms whose total operator norm \(C^{2,\alpha}\to C^{0,\alpha}\) is uniformly small can be handled afterward by the inverse estimate and a Neumann perturbation. An arbitrary zeroth-order or first-order perturbation is not covered merely by the stated principal accretivity.
