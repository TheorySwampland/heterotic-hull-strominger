# Intrinsic curvature gap

Date: 2026-11-15. Status: an anisotropy-independent curvature gap is proved for the full diagonal conformally balanced torus ansatz. An auxiliary conformal Hessian calculation identifies a different weight giving an exact integrated connection identity. Later work proves a larger bound for the real Hessian class and disproves the unrestricted connection estimate even with a fixed harmonic target; links below record these developments. The general intrinsic curvature gap for actual solutions remains unresolved. This note is exploration work awaiting independent review.

## Setting

Let \(X\) be a complex three torus with a fixed global parallel holomorphic frame and holomorphic volume form. Write \(\nabla_0\) for its flat connection and

\[
f=\|\Omega\|_\omega,\qquad dV_\omega=\omega^3/6,
\qquad A=\nabla_\omega^{1,0}-\nabla_0^{1,0}.
\]

Norms use \(\omega\) on form indices and its induced Hermitian Hilbert–Schmidt norm on endomorphism indices. In particular, orthonormal complex exterior monomials have norm one. The gauge reduction from [global compactness](global-compactness.md) gives \(F_h=0\). Assume

\[
d(f\omega^2)=0,\qquad
i\partial\bar\partial\omega=\alpha'\operatorname{Tr}(R_\omega\wedge R_\omega).
\tag{1}
\]

Define the weighted torsion and connection energies

\[
E=\int_X f|\partial\omega|_\omega^2dV_\omega,
\qquad E_A=\int_X f|A|_\omega^2dV_\omega.
\tag{2}
\]

## Reflection identity

Put \(a=\partial\log f\). Conformal balance and the Lefschetz decomposition give

\[
\partial\omega=\psi-\tfrac12a\wedge\omega,
\qquad \psi\wedge\omega=0.
\]

Consequently

\[
\partial(f\omega)=f\bigl(\psi+\tfrac12a\wedge\omega\bigr).
\]

The primitive and nonprimitive components are orthogonal. Changing the sign of the second component therefore preserves the norm, proving the exact identity

\[
\boxed{\quad |\bar\partial(f\omega)|_\omega=f|\partial\omega|_\omega.\quad}
\tag{3}
\]

This holds for every conformally balanced threefold metric, without a diagonal assumption.

## Connection criterion

The weighted torsion identity in [global estimate](global-estimate.md) and the flat reference transgression yield

\[
\begin{aligned}
E
&=\alpha'\int_X\operatorname{Tr}(R_\omega\wedge R_\omega)\wedge f\omega,\\
R_\omega&=\bar\partial A,\\
\operatorname{Tr}(R_\omega\wedge R_\omega)
&=\bar\partial\operatorname{Tr}(A\wedge R_\omega),\\
E&=\alpha'\int_X\operatorname{Tr}(A\wedge R_\omega)
                 \wedge\bar\partial(f\omega).
\end{aligned}
\tag{4}
\]

Here \(\bar\partial R_\omega=0\), and the last equality is Stokes' theorem with a degree-three transgression form. At a point, use an \(\omega\)-unitary coframe to write \(A=A_i\theta^i\) and \(R=R_{j\bar k}\theta^j\wedge\bar\theta^k\). Then

\[
\begin{aligned}
|\operatorname{Tr}(A\wedge R)|^2
&=\sum_{i<j,k}|\operatorname{Tr}(A_iR_{j\bar k}-A_jR_{i\bar k})|^2\\
&\leq 2\sum_{i\ne j,k}|A_i|^2|R_{j\bar k}|^2
\leq 2|A|^2|R|^2.
\end{aligned}
\tag{5}
\]

The scalar exterior pairing of complementary degree-three forms has norm one. Combining (3)–(5) with Cauchy–Schwarz gives the intrinsic estimate

\[
\boxed{\quad E\leq\sqrt2\,\alpha'\|R_\omega\|_{L^\infty(\omega)}E_A^{1/2}E^{1/2}.\quad}
\tag{6}
\]

Thus an estimate \(E_A\leq C E\), with a constant independent of eigenvalue ratios, would imply intrinsic curvature-gap rigidity whenever \(\sqrt{2C}\,\alpha'\|R_\omega\|_\infty<1\). Equation (6) itself incurs no comparison with a background metric.

## Diagonal connection bound

Suppose the metric is diagonal in the global flat holomorphic frame:

\[
\omega=i\sum_{j=1}^3g_j\,dz_j\wedge d\bar z_j,
\qquad g_j>0,
\qquad v_j=\log g_j.
\]

Set \(q=\sqrt{g_1g_2g_3}\). Conformal balance is exactly

\[
\partial_i(q/g_i)=0,
\quad\text{hence}\quad
\partial_i v_i=\sum_{j\ne i}\partial_i v_j.
\tag{7}
\]

The diagonal Chern connection and the exterior derivative have norms

\[
|A|_\omega^2=\sum_{i,j}g_i^{-1}|\partial_i v_j|^2,
\qquad
|\partial\omega|_\omega^2=\sum_{i\ne j}g_i^{-1}|\partial_i v_j|^2.
\tag{8}
\]

For each fixed \(i\), equation (7) and Cauchy–Schwarz imply

\[
|\partial_i v_i|^2\leq 2\sum_{j\ne i}|\partial_i v_j|^2.
\]

Inserting this into (8) proves the pointwise, intrinsic connection bound

\[
\boxed{\quad |A|_\omega^2\leq 3|\partial\omega|_\omega^2.\quad}
\tag{9}
\]

If torsion is instead measured by the ordered tensor convention \(T^k{}_{ij}=A^k{}_{ij}-A^k{}_{ji}\), then \(|T|^2=2|\partial\omega|^2\), so (9) reads \(|A|^2\leq\tfrac32|T|^2\). No eigenvalue comparison occurs in either formula.

## Diagonal rigidity theorem

**Proposition.** Every smooth diagonal solution of (1) satisfying

\[
\boxed{\qquad \sqrt6\,\alpha'\|R_\omega\|_{L^\infty(\omega)}<1\qquad}
\tag{10}
\]

is translation invariant. With the prescribed harmonic normalization \(H_0\omega=\omega_0\), it equals the reference metric.

**Proof.** Integrating (9) gives \(E_A\leq3E\). Equation (6) therefore gives \(E\leq\sqrt6\,\alpha'\|R\|_\infty E\), so (10) forces \(E=0\). Equation (9) then gives \(A=0\), hence all metric coefficients are constant in the fixed frame. The harmonic normalization fixes those constants. \(\square\)

The numerical constant is a sufficient, nonsharp value for the norm convention stated above. The result covers variable determinant and arbitrary dependence on the allowed coordinates in the full diagonal family. It strengthens the anisotropy-weighted criterion in [diagonal torus equation](torus-diagonal.md): a nonflat diagonal solution must now satisfy

\[
\alpha'\|R_\omega\|_{L^\infty(\omega)}\geq\frac1{\sqrt6},
\]

irrespective of its condition number. It does not bound curvature using the coupling or prove the original unrestricted small-coupling proposition.

## General connection obstruction

The pointwise bound (9) cannot extend to arbitrary matrix metrics. Locally take a nonlinear volume-preserving holomorphic map

\[
F(z_1,z_2,z_3)=(z_1+c z_2^2,z_2,z_3),\qquad c\ne0,
\]

and pull back the constant Kähler metric. Its determinant is one and its torsion is zero, so it is conformally balanced, but its Chern connection relative to the original constant frame is nonzero at the origin. This is a local obstruction to a pointwise intrinsic inequality only: the map does not descend to a torus, and the example does not disprove an integrated bound.

The proposed global step was:

\[
\int_Xf|A|_\omega^2dV_\omega
\stackrel{?}{\leq}C_3\int_Xf|\partial\omega|_\omega^2dV_\omega
\]

for all conformally balanced torus metrics. The later [fixed harmonic mean construction](normalized-connection.md) disproves this estimate even with one fixed harmonic normalization. Equation (6) remains valid, but an estimate restricted to actual anomaly solutions, or another mechanism, is needed to close the general intrinsic curvature argument.

## Auxiliary conformal Hessian identity

There is a useful integrated identity for a generally nondiagonal subclass, although that subclass is already unconditionally rigid under the anomaly equation by the elliptic-factor argument in [explicit branch](explicit-branch.md). The new content here is the connection identity and its weight, rather than another exclusion of an unresolved solution family.

First let \(K\) be any Kähler matrix on a complex three torus, and put

\[
\rho=\det K,\qquad u=\log\rho,\qquad G=\rho K,
\qquad \omega_G=\rho\omega_K.
\]

Then \(\det G=\rho^4\), \(f=\rho^{-2}\), and \(f\omega_G^2=\omega_K^2\), so \(G\) is conformally balanced. Moreover

\[
A_G=A_K+\partial u\,I,\qquad
\operatorname{Tr}A_K=\partial u,\qquad
\partial\omega_G=\partial u\wedge\omega_G.
\]

The pointwise conformal transformation gives

\[
\begin{aligned}
f|A_G|_G^2dV_G
&=\bigl(|A_K|_K^2+5|\partial u|_K^2\bigr)dV_K,\\
f|\partial\omega_G|_G^2dV_G
&=2|\partial u|_K^2dV_K.
\end{aligned}
\tag{11}
\]

Thus the unweighted connection estimate in this family would control the full Kähler connection energy by the determinant Fisher energy, both measured with \(dV_K\).

There is an exact identity before contracting the derivative indices with the variable inverse metric. Write \(K=K_0+(\partial_a\bar\partial_b\varphi)\) in a fixed flat frame. For any fixed indices \(i,j\), differentiation of \(u=\log\det K\) gives

\[
u_{i\bar j}
=\operatorname{Tr}(K^{-1}\partial_i\bar\partial_jK)
-\operatorname{Tr}(K^{-1}(\bar\partial_jK)K^{-1}(\partial_iK)).
\]

The Kähler cofactor is divergence free. The entrywise relation
\(\partial_i\bar\partial_j K_{a\bar b}=\partial_a\bar\partial_b K_{i\bar j}\) therefore gives, by periodic integration by parts,
\(\int\rho\operatorname{Tr}(K^{-1}\partial_i\bar\partial_jK)\,dV_0=0\).
Also \(\int\rho u_{i\bar j}\,dV_0=-\int\rho u_i u_{\bar j}\,dV_0\). Thus

\[
\boxed{\quad
\int_X\rho\operatorname{Tr}(K^{-1}(\bar\partial_jK)K^{-1}(\partial_iK))\,dV_0
=\int_X\rho u_i u_{\bar j}\,dV_0.
\quad}
\tag{11a}
\]

This holds for general Kähler potentials on the torus, without a real Hessian restriction or a convexity assumption on \(-\log\rho\). It controls the connection with derivative indices contracted against any fixed positive matrix. It does not permit insertion of the spatially varying \(K^{-1}\) after integration. For example, if \(mI\leq K\leq MI\), it yields only

\[
\int_X|A_K|_K^2dV_K
\leq\frac{M}{m}\int_X|\partial u|_K^2dV_K.
\tag{11b}
\]

Consequently the ordinary cofactor integration identity still loses a metric comparison factor. A global intrinsic estimate requires an additional argument or a different weight.

Now specialize to

\[
K=H(x_1,x_2)\oplus1,
\qquad H_{ij}=\partial_{x_i}\partial_{x_j}\theta>0,
\]

where \(\theta\) is a positive quadratic form plus a smooth periodic function. Its Hessian is globally defined on the real two torus. Put

\[
C_{ijk}=\partial_i\partial_j\partial_k\theta,
\quad
\mathcal C=H^{ia}H^{jb}H^{kc}C_{ijk}C_{abc},
\quad
\mathcal F=H^{ia}\partial_i\log\rho\,\partial_a\log\rho.
\]

For the real Hessian metric \(H_{ij}dx_i dx_j\), the Christoffel symbol is \(\Gamma^k_{ij}=\tfrac12H^{k\ell}C_{ij\ell}\). Fourth derivatives cancel from its Riemann tensor, leaving

\[
R_{ijkl}=\tfrac14H^{ms}(C_{mil}C_{sjk}-C_{mik}C_{sjl}),
\qquad
\operatorname{Scal}_H=\tfrac14(\mathcal C-\mathcal F).
\]

This curvature formula also appears in [Kolesnikov, §3, equation (3.9)](https://arxiv.org/html/1201.2342#S3). Only this local tensor formula is used; no convexity-dependent transport estimate is imported.

Gauss–Bonnet on the real two torus gives

\[
\int_{\mathbb T^2}\sqrt\rho\,\mathcal C\,dx
=\int_{\mathbb T^2}\sqrt\rho\,\mathcal F\,dx.
\tag{12}
\]

Since the coefficients depend only on \(x_1,x_2\), complex derivatives contribute a factor \(1/2\). Consequently

\[
|A_K|_K^2=\mathcal C/4,
\qquad |\partial u|_K^2=\mathcal F/4,
\qquad dV_K=\rho\,dV_0.
\]

Multiplying the densities in (11) by \(\rho^{-1/2}=f^{1/4}\) converts them to the half-density in (12). After integrating over the flat spectator coordinates, one obtains the exact nonlinear connection identity

\[
\boxed{\quad
\int_Xf^{5/4}|A_G|_G^2dV_G
=3\int_Xf^{5/4}|\partial\omega_G|_G^2dV_G.
\quad}
\tag{13}
\]

This is not a pointwise identity. It uses global topology and the specified two-real-variable Hessian structure.

The changed weight also fits the anomaly equation. For any conformally Kähler metric above, put \(E_p=\int f^p|\partial\omega_G|^2dV_G\). The general weighted identity from [global estimate](global-estimate.md), specialized to pure trace torsion, reads

\[
\int_Xf^pi\partial\bar\partial\omega_G\wedge\omega_G
=(2p-1)E_p.
\]

On the other hand,

\[
\partial(f^p\omega_G)=(1-2p)f^p\partial\omega_G.
\]

For \(p>1/2\), these identical positive factors cancel in the transgression estimate, giving

\[
E_p\leq\sqrt2\,\alpha'\|R_G\|_\infty
\left(\int_Xf^p|A_G|^2dV_G\right)^{1/2}E_p^{1/2}.
\tag{14}
\]

Taking \(p=5/4\) and applying (13) recovers the intrinsic threshold (10) for this subclass without determinant oscillation or anisotropy bounds. As noted above, its rigidity conclusion is weaker than the existing all-coupling elliptic-factor result. The analytic lesson is that the useful global connection estimate may require a weight different from \(f\), and pure trace torsion allows such a change without weakening the curvature absorption.

## Three-coordinate sign obstruction

The half-density identity (12) has neither an equality nor a one-sided extension to three active real Hessian coordinates. This can be seen arbitrarily close to the flat metric by an exact Fourier calculation.

On \((\mathbb R/2\pi\mathbb Z)^3\), put

\[
\begin{aligned}
\phi_s&=\cos x_1+\cos x_2+\cos(x_1+x_3)+s\cos(x_2+x_3),\qquad s\in\{-1,1\},\\
H_{\varepsilon,s}&=I+\varepsilon D^2\phi_s,
\qquad \rho_{\varepsilon,s}=\det H_{\varepsilon,s}.
\end{aligned}
\]

Since the sum of the squared lengths of the four frequency vectors is six, \(\|D^2\phi_s\|_{\mathrm{op}}\leq6\), and \(H_{\varepsilon,s}>0\) for \(|\varepsilon|<1/6\). The frequency vectors span all three real directions. Define \(\mathcal C\) and \(\mathcal F\) as above, now with all indices ranging over \(1,2,3\), and use normalized torus average \(\langle\cdot\rangle\). Then

\[
\boxed{\quad
J_s(\varepsilon):=\left\langle\sqrt{\rho_{\varepsilon,s}}(\mathcal C-\mathcal F)\right\rangle
=\frac{s}{16}\varepsilon^4+O(\varepsilon^6).
\quad}
\tag{15}
\]

Here is the coefficient calculation. Set \(S=D^2\phi_s\), \(C=D^3\phi_s\), and

\[
U_i=C_{ijj},\qquad V_i=S_{jk}C_{ijk},\qquad W_i=(S^2)_{jk}C_{ijk}.
\]

Write \(\mathcal C=\sum_{r\geq2}\varepsilon^r c_r\) and \(\mathcal F=\sum_{r\geq2}\varepsilon^r f_r\). Expanding \(H^{-1}=I-\varepsilon S+\varepsilon^2S^2+O(\varepsilon^3)\) gives

\[
\begin{aligned}
c_2&=C_{ijk}C_{ijk},
&f_2&=U_iU_i,\\
c_3&=-3S_{ia}C_{ijk}C_{ajk},
&f_3&=-2U_iV_i-S_{ij}U_iU_j,\\
c_4&=3(S^2)_{ia}C_{ijk}C_{ajk}
      +3S_{ia}S_{jb}C_{ijk}C_{abk},
&f_4&=V_iV_i+2U_iW_i+2S_{ij}U_iV_j+(S^2)_{ij}U_iU_j.
\end{aligned}
\]

The volume expansion is

\[
\sqrt\rho=1+\frac{\varepsilon}2\operatorname{tr}S
+\varepsilon^2\left(\frac{(\operatorname{tr}S)^2}{8}-\frac{\operatorname{tr}(S^2)}4\right)
+O(\varepsilon^3).
\]

Only zero-frequency quartets contribute to the integrated fourth-order coefficient. Their exact contributions are

| Term | Normalized average |
| --- | --- |
| \(c_4-f_4\) | \(0\) |
| \(\tfrac12\operatorname{tr}S\,(c_3-f_3)\) | \(s/4\) |
| \(\bigl((\operatorname{tr}S)^2/8-\operatorname{tr}(S^2)/4\bigr)(c_2-f_2)\) | \(-3s/16\) |

The accompanying [exact Fourier calculation](intrinsic-gap-quartic.py) evaluates all 216 ordered zero-frequency quartets using integer tensor contractions and rational final coefficients; running it with `uv run` reproduces the table for both signs. The second-order term vanishes frequency by frequency. Translation by \((\pi,\pi,0)\) changes \(\phi_s\) to \(-\phi_s\), making \(J_s\) even in \(\varepsilon\); hence the remainder after fourth order is \(O(\varepsilon^6)\).

In particular, the total scalar curvature of the real Hessian metric, and the difference between the two complex half-density energies, are \(J_s/4\) and have opposite signs for the two choices of \(s\). For \(K=H_{\varepsilon,s}\), \(G=(\det K)K\), the difference between the two sides of (13) is the same \(J_s/4\), up to the fixed spectator-volume normalization. Thus the exact constant-three identity at weight \(f^{5/4}\), and either one-sided comparison with that same constant, fail in three active real directions.

These metrics are not asserted to solve the anomaly equation. This sign calculation by itself does not disprove a connection inequality with a larger constant. The subsequent [real Hessian estimate](connection-estimate.md) proves such a bound with constant \(13/4\) at weight \(f^{5/4}\), while the [normalized complex construction](normalized-connection.md) disproves an unrestricted estimate for every fixed weight \(f^p\), \(p\geq1\). Neither conclusion settles the anomaly equation outside the stated ansatz.
