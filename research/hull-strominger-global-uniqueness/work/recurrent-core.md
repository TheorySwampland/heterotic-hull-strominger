# Recurrent core and determinant cost

Date: 2026-11-15. The recurrent-end modification of [the Taub–NUT construction](global-curvature.md) encounters a global obstruction that is invisible to radial capacity. A whole fixed nonflat standard ALG core cannot be inserted into a complex two-torus while preserving both its hyperkähler metric and its parallel volume form. If the volume form is allowed to change, any holomorphic Kähler insertion pays a strictly positive determinant Dirichlet cost on the core itself, uniformly over hyperkähler rotation. Standard ALH cores have an additional smooth embedding obstruction. These results rule out the proposed fixed-core construction with vanishing torsion energy; they do not prove the general signed estimate. The new derivation awaits separate review.

## Capacity motivation

For the balanced product family

\[
G=\operatorname{diag}(hK,\rho),\qquad
\rho=\det K,\quad u=\log\rho,\quad v=\log h,
\]

on a complex two-torus times an elliptic curve, suppress the fixed third-factor volume. The exact torsion energy is

\[
E_T=\int\bigl(|\partial u|_K^2+|\partial v|_K^2\bigr)dV_K.
\tag{1}
\]

The scalar part of the signed curvature pairing is already controlled by \(CM E_T\), where \(M=\|R_G\|_\infty\); the remaining term is

\[
\mathcal I_0=\int h^{-1}
\operatorname{Tr}\left(R_K-\tfrac12\operatorname{Tr}R_K I_2\right)^2.
\tag{2}
\]

See [the product reduction](curvature-defect-test.md). The important feature of (1) is that its Dirichlet integrand has no factor \(h^{-1}\).

On an abstract end with radial area density \(A(r)\), the least radial Dirichlet cost for changing a scalar by \(L\) between radii \(R\) and \(R'\) is

\[
\frac{L^2}{\displaystyle\int_R^{R'}A(r)^{-1}\,dr}.
\tag{3}
\]

This follows directly from Cauchy–Schwarz, with equality when the radial derivative is proportional to \(A^{-1}\). An ALG end has \(A(r)\asymp r\), while a standard ALH end has \(A(r)\asymp1\). Hence increasingly long logarithmic or linear transitions make this cost arbitrarily small. This is the proposed improvement over Taub–NUT, whose radial resistance \(\int_R^\infty A^{-1}\) is finite. Formula (3) alone says nothing about inserting the end and its curved core into the fixed complex torus.

## Period obstruction

Let \((X,g,\omega_1,\omega_2,\omega_3)\) be a hyperkähler four-manifold. Let \(N\Subset X\) be a connected smooth compact domain satisfying

\[
H^1(N;\mathbb R)=0.
\tag{4}
\]

Suppose that a smooth compact oriented two-cycle \(\gamma\subset\operatorname{int}N\) has nonzero period vector

\[
\mathbf p=
\left(\int_\gamma\omega_1,
\int_\gamma\omega_2,
\int_\gamma\omega_3\right),
\qquad A:=|\mathbf p|>0.
\tag{5}
\]

For any map \(\Phi:N\to Y\) into a real four-torus, the induced homomorphism

\[
\pi_1(N)\longrightarrow\pi_1(Y)=\mathbb Z^4
\]

vanishes: it factors through the finitely generated group \(H_1(N;\mathbb Z)\), which is torsion by (4). Thus \(\Phi\) lifts to the contractible universal cover \(\mathbb R^4\). Every closed two-form \(\eta\) on \(Y\) consequently satisfies

\[
\int_\gamma\Phi^*\eta=0.
\tag{6}
\]

Choose any hyperkähler rotation, writing its Kähler form as \(\omega_I\) and its parallel holomorphic volume form as
\(\Omega_I=\omega_J+i\omega_K\). Suppose that \(Y\) is a complex two-torus with a Kähler form \(\kappa\) and a translation-invariant holomorphic volume form \(\Omega_Y\). A holomorphic insertion preserving the metric has

\[
\Phi^*\kappa=\omega_I.
\tag{7}
\]

Equation (6) first forces \(\int_\gamma\omega_I=0\). Rotation preserves the Euclidean norm of the period vector, so

\[
\left|\int_\gamma\Omega_I\right|=A.
\tag{8}
\]

If also \(\Phi^*\Omega_Y=c\Omega_I\) for a nonzero constant \(c\), equations (6) and (8) contradict each other. This proves the obstruction for every rotation; removing holomorphic curves by rotating the complex structure does not remove their three real periods.

The argument uses no assertion that \(\gamma\) is spherical or has negative self-intersection.

## Quantitative determinant cost

There is a stronger conclusion when the volume multiplier is allowed to vary. Fix \(N,g,\gamma\) as above. There exists \(e_N>0\), depending on this fixed core and cycle, such that every holomorphic Kähler insertion of a neighborhood of \(N\) into a complex two-torus satisfies

\[
\boxed{\quad
\int_N|\partial u|_g^2dV_g\geq e_N,
\quad}
\tag{9}
\]

where \(u\) is the logarithm of the determinant of the inserted metric relative to the torus holomorphic volume. The bound is independent of the rotation, the target torus, its Kähler extension, and the constant normalization of its volume form.

To prove this, write

\[
\Phi^*\Omega_Y=c\Omega_I.
\tag{10}
\]

The function \(c\) is holomorphic and nowhere zero. Condition (4) makes its homomorphism \(\pi_1(N)\to\pi_1(\mathbb C^*)\) trivial, so it has a single-valued holomorphic logarithm. Divide \(c\) by its value at one fixed interior point \(p\), and write the resulting function as \(e^F\), with \(F(p)=0\). Constant division does not change the zero period in (6), or any logarithmic derivative. Therefore

\[
\int_\gamma e^F\Omega_I=0.
\tag{11}
\]

Let \(q=\operatorname{Re}F\). The function \(q\) is harmonic for the fixed metric \(g\), regardless of the rotation. Choose a connected compact neighborhood \(N'\Subset\operatorname{int}N\) containing \(p\), \(\gamma\), and paths of uniformly bounded length from \(p\) to all points of \(\gamma\). Interior estimates for harmonic one-forms give

\[
\sup_{N'}|dq|_g
\leq C_N\|dq\|_{L^2(N,g)}.
\tag{12}
\]

For example, \(dq\) is a harmonic one-form, and the local elliptic estimate on a finite fixed ball cover gives (12). No boundary condition is needed. The Cauchy–Riemann equation gives
\(|d\operatorname{Im}F|_g=|dq|_g\), so integrating along the fixed paths yields

\[
\sup_\gamma|F|
\leq C_N'\|dq\|_{L^2(N,g)}.
\tag{13}
\]

All constants are uniform over the hyperkähler sphere because the Riemannian metric and the path geometry are fixed.

The norm of \(\Omega_I\) is also uniform over rotation. Put

\[
B=\sup_I\int_\gamma|\Omega_I|_g\,dA_g<\infty.
\]

Subtract (11) from the unweighted volume period and use (8) and (13):

\[
\begin{aligned}
A
&=\left|\int_\gamma(1-e^F)\Omega_I\right|\\
&\leq B\left(
\exp\bigl(C_N'\|dq\|_{L^2(N,g)}\bigr)-1
\right).
\end{aligned}
\tag{14}
\]

Consequently

\[
\int_N|dq|_g^2dV_g
\geq\frac{1}{(C_N')^2}
\left[\log\left(1+\frac AB\right)\right]^2>0.
\tag{15}
\]

Because the inserted metric is exactly the hyperkähler metric while its coordinate volume is multiplied by \(c\),

\[
u=\text{constant}-2\log|c|
=\text{constant}-2q.
\tag{16}
\]

The usual fixed real/complex norm conversion now proves (9).

This is a lower bound for the actual determinant term in (1). It is unaffected by making \(h\) arbitrarily large outside the core. Holomorphicity is essential: arbitrary smooth multipliers would not satisfy the interior estimate used to control their values on the cycle from their Dirichlet energy.

The same fixed-core obstruction persists under small \(C^1\) errors in metric matching, with the rotation and complex structure matched exactly. Indeed, if the pulled-back Kähler metric is \(\widetilde g\to g\) in \(C^1(N)\), its zero Kähler period gives \(\int_\gamma\omega_I=o(1)\), so the absolute volume period in (8) is at least \(A/2\). Also (16) becomes
\(u=\text{constant}-2q+\log(dV_{\widetilde g}/dV_g)\), whose last term tends to zero in \(C^1\). The argument (12)–(15), still applied to the holomorphic function for the fixed hyperkähler complex structure, retains a positive lower bound after absorbing this error.

## Application to standard ALG and ALH

For a nonflat standard ALG or ALH instanton, sufficiently large compact truncations are homotopy equivalent to the complete manifold, because the end is a compact cross-section times a ray. Chen–Chen prove \(b_1=0\) and identify, after rotation, the manifold with a rational elliptic surface minus one fiber. A compact regular elliptic fiber in the complement has strictly positive Kähler area, hence a nonzero period vector as in (5). These are the needed classification inputs. [Chen–Chen, Theorems 1.2–1.3 and 3.2, Definitions 2.3–2.6](https://arxiv.org/html/1603.08465).

Thus a single sufficiently large fixed core supplies \(N\) and \(\gamma\) for (9). Any proposed gluing preserving that core and making the right side of (1) tend to zero is impossible, even if it allows a varying holomorphic volume multiplier. The obstruction is a cost on the core, not the capacity of its distant end.

In particular, no claim that every ALG core contains a \((-2)\)-sphere is needed. In the type \(\mathrm{II}^*\) case, the second homology is generated by a regular fiber; its holomorphic two-form period in the elliptic complex structure is zero while its Kähler period is positive. The triple period in (5) therefore remains nonzero. [Lee–Lin, §3.1.4](https://arxiv.org/html/2208.13083#S3.SS1.SSS4).

For standard ALH there is also a purely smooth obstruction. Its underlying manifold is the minimal resolution of \((\mathbb R\times\mathbb T^3)/\mathbb Z_2\). [Chen–Chen, Theorem 3.4](https://arxiv.org/html/1603.08465#S3). The eight quotient singularities yield embedded spheres of self-intersection \(-2\). An embedding of a core containing one such sphere into a four-torus would make that sphere nullhomotopic, since \(\pi_2(\mathbb T^4)=0\). Its ambient homology class and self-intersection would then be zero, contradicting preservation of its normal bundle. This obstruction is independent of rotation and of any metric or volume matching.

The abstract period and energy argument also applies to the distinct \(\mathrm{ALH}^*\) models described as a weak del Pezzo surface minus a smooth anticanonical elliptic curve. Their first integral homology is torsion, and the tube cycles from the elliptic curve have nonzero holomorphic-volume periods. [Lee–Lin, equation (2.1) and Remark 2.3](https://arxiv.org/html/2208.13083#S2). A sufficiently large fixed compact core therefore satisfies (4)–(5). The standard ALH eight-sphere argument is not being asserted for these models.

## Consequence for the signed estimate

Consider the intended construction with one fixed nonflat recurrent Ricci-flat core, fixed core metric scale, and \(h\) constant on the core. The surviving curvature contribution is fixed up to the reciprocal constant \(h^{-1}\). The determinant term in (1) is at least \(e_N\); taking the radial transition farther away cannot make \(E_T\) vanish. Allowing a constant core value \(h=H\) does not repair this: both the core curvature pairing and the core curvature supremum scale by \(H^{-1}\), while its determinant Dirichlet cost remains unchanged. Thus this modification of the Taub–NUT construction supplies no unbounded signed-defect ratio from a fixed core by capacity alone.

The bound is not universal over varying core geometries. Its constant can deteriorate if the cycle or its period degenerates, the interior geometry collapses, or the core is excised so that (4) or the cycle is lost. No claim is made about inserting only a coordinate patch, gluing after removing cycles, or preserving the metric only on a sequence of nonuniform pieces. Global harmonic normalization does not repair the forbidden exact insertion, but (9) should be applied at the fixed core scale rather than interpreted as a scale-independent lower bound for \(E_T\) itself.

The unresolved estimate remains

\[
\mathcal I_0\leq C M E_T
\]

for arbitrary balanced products, or a corresponding solution-specific bound. The period argument identifies a necessary cost for one natural recurrent-core construction; it does not bound arbitrary weighted projective Chern charge, and it imposes no tangent instanton equation.
