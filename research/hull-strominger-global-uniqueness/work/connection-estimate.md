# Intrinsic connection estimate

Date: 2026-11-15. Status: universal weighted connection estimates are proved for all positive periodic real Hessian metrics in two and three real dimensions. In three dimensions the half-density estimate yields an intrinsic Chern-curvature gap for conformally Kähler metrics with three active real coordinates. A companion complex construction disproves the corresponding unrestricted estimate; the final scope paragraph links it. This is exploration work awaiting independent review.

The main three-dimensional result is

\[
\int_{\mathbb T^3}\sqrt{\det H}\,|D^3\phi|_H^2dx
\leq\frac32\int_{\mathbb T^3}\sqrt{\det H}\,|d\log\det H|_H^2dx,
\qquad H=B+D^2\phi>0.
\]

No bound on eigenvalues or determinant oscillation is assumed. The original determinant weight also satisfies a universal estimate, with constant \(9/2+3\sqrt2\). A surface calculation first introduces the global frame; the three-dimensional argument controls its additional quadratic curvature term.

## Surface estimate

Let

\[
H=B+D^2\phi>0
\]

be a smooth periodic real Hessian metric on a two-dimensional torus, where \(B\) is any constant positive definite matrix and \(\phi\) is periodic. Put

\[
\rho=\det H,\qquad u=\log\rho,\qquad C_{ijk}=\partial_iH_{jk}=\partial_i\partial_j\partial_k\phi,
\]

and define the pointwise quantities and their determinant-weighted integrals by

\[
e=H^{ia}H^{jb}H^{kc}C_{ijk}C_{abc},\qquad
q=H^{ij}u_i u_j,
\qquad
E=\int_{\mathbb T^2}\rho e\,dx,\quad
F=\int_{\mathbb T^2}\rho q\,dx.
\]

Then

\[
\boxed{\ |E-F|\leq\frac{2}{\sqrt3}\sqrt{EF},\qquad E\leq3F.\ }
\]

The constant does not depend on the eigenvalue ratio, determinant oscillation, or mean matrix \(B\). No optimality assertion is made for the coefficient \(3\). In particular, no degeneration within this entire periodic two-dimensional Hessian class can make \(E/F\) diverge. This rules out the proposed strategy of embedding and periodically gluing a local determinant-one Hessian surface while making its determinant-gradient energy negligible.

The proof below is self-contained. Its essential input is a global orthonormal frame whose connection is controlled intrinsically by the cubic tensor. In dimension two the frame connection is abelian, which removes its quadratic curvature term.

## Frame

Use the fixed global affine coordinate frame on the torus. The positive square root \(S=H^{1/2}\) defines a smooth periodic orthonormal vector frame

\[
e_a=(S^{-1})^i{}_a\partial_i.
\]

Because \(H\) is Hessian, its Levi-Civita connection matrices in the affine frame are

\[
\Gamma_i=\frac12H^{-1}\partial_iH.
\]

Consequently its connection in the orthonormal frame is

\[
\Omega_i=S\partial_i(S^{-1})+S\Gamma_iS^{-1}.
\]

To evaluate this at a chosen point, make a constant orthogonal change of affine coordinates that diagonalizes \(H\) at that point. Write \(H=\operatorname{diag}(\lambda_1,\lambda_2)\) there. The change of coordinates is constant, so no derivative of a diagonalizing eigenbasis occurs. Differentiating \(S^2=H\) gives

\[
(\partial_iS)_{ab}
=\frac{(\partial_iH)_{ab}}{\sqrt{\lambda_a}+\sqrt{\lambda_b}}.
\]

Substitution yields

\[
\Omega_{ab}(e_c)
=\eta_{ab}\widehat C_{abc},\qquad
\eta_{ab}=\frac{\sqrt{\lambda_b}-\sqrt{\lambda_a}}
{2(\sqrt{\lambda_a}+\sqrt{\lambda_b})},\qquad
\widehat C_{abc}
=\frac{C_{abc}}{\sqrt{\lambda_a\lambda_b\lambda_c}}.
\]

In particular \(|\eta_{ab}|\leq1/2\), and \(\widehat C\) remains fully symmetric. The square-root frame is smooth even when eigenvalues coincide; diagonalization is only a device for the pointwise calculation.

Let \(\beta=\Omega_{12}\) be the scalar connection form. If

\[
a=\widehat C_{111},\quad b=\widehat C_{112},\quad
c=\widehat C_{122},\quad d=\widehat C_{222},
\]

then

\[
e=a^2+3b^2+3c^2+d^2,\qquad
|\beta|_H^2=\eta_{12}^2(b^2+c^2)\leq\frac{e}{12}.
\]

This estimate uses the full Hessian symmetry, including the multiplicity three of each mixed cubic component.

## Integration

For a real Hessian metric, substituting \(\Gamma_i=\tfrac12H^{-1}\partial_iH\) in the curvature formula cancels the fourth derivatives and gives

\[
\operatorname{Scal}_H=\frac14(e-q).
\]

For example, at a point with \(H=I\), contraction of the quadratic curvature formula gives

\[
4\operatorname{Scal}_H
=\sum_{i,j,k}C_{ijk}^2
-\sum_k\left(\sum_i C_{iik}\right)^2.
\]

Set \(dV_H=\sqrt\rho\,dx\) and \(w=\sqrt\rho\). Since the structure group is \(\mathrm{SO}(2)\), Cartan's formula has no quadratic connection term and reads

\[
d\beta=\pm K_H\,dV_H,\qquad
\operatorname{Scal}_H=2K_H.
\]

The sign depends on the convention for the connection form and will disappear after taking an absolute value. Periodicity and integration by parts therefore imply

\[
\begin{aligned}
|E-F|
&=8\left|\int_{\mathbb T^2}w\,d\beta\right|\\
&=8\left|\int_{\mathbb T^2}dw\wedge\beta\right|\\
&\leq4\int_{\mathbb T^2}w\,|du|_H|\beta|_H\,dV_H\\
&\leq\frac{2}{\sqrt3}
\int_{\mathbb T^2}w\sqrt{qe}\,dV_H\\
&\leq\frac{2}{\sqrt3}\sqrt{EF}.
\end{aligned}
\]

Here \(dw=\tfrac12w\,du\), and \(w\,dV_H=\rho\,dx\) is exactly the original determinant weight. If \(F=0\), this inequality gives \(E=0\). Otherwise \(x=\sqrt{E/F}\) satisfies

\[
x^2-\frac{2}{\sqrt3}x-1\leq0,
\]

whose positive root is \(\sqrt3\). Hence \(E\leq3F\).

## Conformal Kähler consequence

On the product complex three-torus, take

\[
K=H(x_1,x_2)\oplus1,\qquad z^j=x_j+iy_j,\qquad
G=(\det K)K=e^uK.
\]

The real Hessian condition makes \(K\) Kähler. Let \(A_K\) and \(A_G\) be the respective Chern connections minus the connection of the constant holomorphic coordinate frame. Normalize the holomorphic volume form so that

\[
f=(\det G)^{-1/2}=e^{-2u}.
\]

With \(\omega_G=iG_{j\bar k}dz^j\wedge d\bar z^k\), the conformal formulas in complex dimension three are

\[
\begin{aligned}
A_G&=A_K+\partial u\,I,\\
f|A_G|_G^2\,dV_G
&=\left(|A_K|_K^2+5|\partial u|_K^2\right)dV_K,\\
f|\partial\omega_G|_G^2\,dV_G
&=2|\partial u|_K^2\,dV_K.
\end{aligned}
\]

The middle identity uses \(\operatorname{Tr}A_K=\partial u\). Because all coefficients depend only on the real coordinates, \(\partial_{z^i}=\tfrac12\partial_{x_i}\) on them, and therefore

\[
|A_K|_K^2=\frac14e,\qquad
|\partial u|_K^2=\frac14q,\qquad
dV_K=\rho\,dV_0.
\]

After integrating the flat spectator coordinates, the real estimate gives

\[
\int |A_K|_K^2\,dV_K
\leq3\int|\partial u|_K^2\,dV_K.
\]

Thus the original, unmodified conformally balanced weight satisfies

\[
\boxed{\ \int f|A_G|_G^2\,dV_G
\leq4\int f|\partial\omega_G|_G^2\,dV_G.\ }
\]

For the ordered Chern torsion tensor \(T^k{}_{ij}\), whose squared norm is twice \(|\partial\omega_G|^2\), the coefficient is \(2\).

## Three-dimensional frame identity

Now let \(H=B+D^2\phi>0\) be a smooth periodic Hessian metric on \(\mathbb T^3\). Retain \(\rho,u,e,q\) and the globally defined orthonormal frame \(e_a\) from above, with all indices now ranging over three values. Put

\[
V_a=\sum_b\Omega_{ab}(e_b),\qquad
V=\sum_aV_ae_a,\qquad
X=\sum_{a,b,c}\Omega_{ab}(e_c)\Omega_{cb}(e_a),\qquad
Q=|V|^2-X.
\]

For any orthonormal frame, expanding the curvature form \(d\Omega+\Omega\wedge\Omega\) gives

\[
\boxed{\quad \operatorname{Scal}_H=2\operatorname{div}_H V+Q.\quad}
\tag{1}
\]

For clarity, \(\operatorname{div}_H e_a=-V_a\). The derivative part of the scalar contraction is \(2\sum_a e_a(V_a)\). The Lie bracket contribution is \(-2X\), and the quadratic curvature contribution is \(-|V|^2+X\). Thus the scalar is \(2\sum_a e_a(V_a)-|V|^2-X=2\operatorname{div}_H V+|V|^2-X\), proving (1). This fixes the sign to agree with \(\operatorname{Scal}_H=(e-q)/4\).

The square-root frame formula proved above remains valid in dimension three. At a chosen point diagonalize \(H\) by a constant orthogonal change and write

\[
c_{abc}=\frac{C_{abc}}{\sqrt{\lambda_a\lambda_b\lambda_c}},\qquad
r_{ab}=\frac{\sqrt{\lambda_b}-\sqrt{\lambda_a}}
{\sqrt{\lambda_a}+\sqrt{\lambda_b}},\qquad
\Omega_{ab}(e_c)=\tfrac12r_{ab}c_{abc}.
\]

The tensor \(c\) is fully symmetric and \(e=\sum_{a,b,c}c_{abc}^2\). Order the eigenvalues \(\lambda_1\leq\lambda_2\leq\lambda_3\), and put

\[
\alpha=r_{12},\qquad \beta=r_{23},\qquad \gamma=r_{13},
\qquad 0\leq\alpha,\beta\leq\gamma<1.
\]

Expanding \(Q\), the squares of repeated-index cubic components cancel between \(|V|^2\) and \(X\). What remains is

\[
\begin{aligned}
Q=\tfrac12\bigl(&\alpha\gamma c_{122}c_{133}
-\alpha\beta c_{112}c_{233}
+\beta\gamma c_{113}c_{223}\\
&-(\alpha\gamma-\alpha\beta+\beta\gamma)c_{123}^2\bigr).
\end{aligned}
\tag{2}
\]

The last coefficient in parentheses is nonnegative, because \(\gamma\geq\beta\). Dropping that nonpositive contribution and applying \(2|ab|\leq a^2+b^2\) to the other three terms gives

\[
Q\leq\frac14\sum_{a\ne b}c_{abb}^2\leq\frac{e}{12}.
\tag{3}
\]

The last inequality uses the multiplicity three of each repeated-index component in \(e\). The same component calculation gives

\[
\begin{aligned}
V_1&=\tfrac12(\alpha c_{122}+\gamma c_{133}),\\
V_2&=\tfrac12(-\alpha c_{112}+\beta c_{233}),\\
V_3&=\tfrac12(-\gamma c_{113}-\beta c_{223}),
\end{aligned}
\qquad
|V|^2\leq\frac12\sum_{a\ne b}c_{abb}^2\leq\frac e6.
\tag{4}
\]

Equations (3) and (4) contain no eigenvalue comparison factor.

## Three-dimensional energy estimate

Define

\[
E_\tau=\int_{\mathbb T^3}\rho^\tau e\,dx,
\qquad F_\tau=\int_{\mathbb T^3}\rho^\tau q\,dx.
\]

For \(\tau=1/2\), the measure is exactly \(dV_H\), so the divergence in (1) integrates to zero. Combining (1), (3), and the Hessian scalar identity gives

\[
\frac{E_{1/2}-F_{1/2}}4
=\int_{\mathbb T^3}Q\,dV_H
\leq\frac{E_{1/2}}{12}.
\]

Therefore

\[
\boxed{\qquad E_{1/2}\leq\frac32 F_{1/2}.\qquad}
\tag{5}
\]

This includes genuinely three-coordinate metrics. The opposite-sign quartic examples in [intrinsic gap](intrinsic-gap.md) ruled out equality and either one-sided estimate with constant one; they are consistent with (5).

More generally, write \(\rho^\tau dx=w\,dV_H\), where \(w=\rho^{\tau-1/2}\). Integrating the divergence in (1) gives

\[
\frac{E_\tau-F_\tau}{4}
=\int\rho^\tau Q\,dx
-2(\tau-\tfrac12)\int\rho^\tau\langle du,V\rangle_H\,dx.
\]

Equations (3) and (4), followed by Cauchy–Schwarz, imply

\[
E_\tau\leq\frac32F_\tau
+2\sqrt6\,|\tau-\tfrac12|\sqrt{E_\tau F_\tau}.
\]

Solving this quadratic inequality proves, for every fixed real exponent \(\tau\),

\[
\boxed{\quad
E_\tau\leq C_\tau F_\tau,
\qquad
C_\tau=
\left(\sqrt6\,|\tau-\tfrac12|
+\sqrt{6(\tau-\tfrac12)^2+\tfrac32}\right)^2.
\quad}
\tag{6}
\]

If \(F_\tau=0\), the preceding inequality directly gives \(E_\tau=0\), so no division by a vanishing energy is needed. In particular the original determinant weight satisfies

\[
\boxed{\quad E_1\leq\left(\frac92+3\sqrt2\right)F_1.\quad}
\tag{7}
\]

Thus no smooth periodic degeneration of a real Hessian metric in dimension three can make the ratio requested in the original connection question diverge.

## Intrinsic curvature consequence

On a product complex three torus, now take

\[
K=H(x_1,x_2,x_3),\qquad G=\rho K,\qquad \rho=\det K,
\qquad f=\rho^{-2}.
\]

There is no requirement that any complex coordinate be inactive. The Hessian symmetry makes \(K\) Kähler, and \(G\) is conformally balanced. For any exponent \(p\), the same conformal calculation as above yields

\[
\begin{aligned}
f^p|A_G|_G^2dV_G
&=\rho^{3-2p}\bigl(|A_K|_K^2+5|\partial u|_K^2\bigr)dV_0,\\
f^p|\partial\omega_G|_G^2dV_G
&=2\rho^{3-2p}|\partial u|_K^2dV_0.
\end{aligned}
\]

Since \(|A_K|_K^2=e/4\) and \(|\partial u|_K^2=q/4\), equation (6), with \(\tau=3-2p\), gives

\[
\int f^p|A_G|_G^2dV_G
\leq\frac{C_{3-2p}+5}{2}
\int f^p|\partial\omega_G|_G^2dV_G.
\tag{8}
\]

At the original weight \(p=1\), the coefficient is \(19/4+(3/2)\sqrt2\). The strongest coefficient furnished by this proof occurs at \(p=5/4\):

\[
\boxed{\quad
\int f^{5/4}|A_G|_G^2dV_G
\leq\frac{13}{4}
\int f^{5/4}|\partial\omega_G|_G^2dV_G.
\quad}
\tag{9}
\]

If \(G\) additionally solves the torus anomaly equation with vanishing gauge curvature, the weighted transgression estimate in [intrinsic gap](intrinsic-gap.md) applies. In the conformally Kähler sector, its two factors \(2p-1\) cancel for every \(p>1/2\). Inserting (9) at \(p=5/4\) therefore proves the following sufficient criterion:

\[
\boxed{\qquad
\sqrt{\frac{13}{2}}\,\alpha'\|R_G\|_{L^\infty(G)}<1
\quad\Longrightarrow\quad G\text{ is constant}.
\qquad}
\tag{10}
\]

The harmonic normalization then gives \(\omega_G=\omega_0\). This is independent of anisotropy, determinant oscillation, and closeness to the reference. It applies to the entire three-active-real-coordinate conformal Hessian class, beyond the previously excluded elliptic-factor product subclass.

## Complex frame obstruction

The real square-root frame argument does not transfer directly to an arbitrary complex Kähler metric. Let \(S=K^{1/2}\) and use the canonical unitary frame. Its Chern connection has

\[
\mathcal B^{1,0}=S^{-1}\partial S,
\qquad \mathcal B^{0,1}=-\bar\partial S\,S^{-1}.
\]

At a point where \(K=\operatorname{diag}(\lambda_1,\lambda_2,\lambda_3)\), write

\[
c_{ib\bar a}
=\frac{\partial_iK_{b\bar a}}{\sqrt{\lambda_i\lambda_b\lambda_a}}.
\]

Kähler symmetry exchanges \(i,b\), but does not supply the full three-index symmetry used in (2). The normalized unitary connection coefficient is

\[
(\mathcal B^{1,0})^a{}_{b,i}
=\frac{\sqrt{\lambda_b}}{\sqrt{\lambda_a}+\sqrt{\lambda_b}}\,c_{ib\bar a}.
\]

For \(\lambda=(\delta,1,1)\), take only \(c_{23\bar1}=c_{32\bar1}=c\ne0\). The determinant gradient vanishes, while

\[
\frac{|\mathcal B^{1,0}|^2}{|A_K|^2}
=\frac1{(1+\sqrt\delta)^2}\longrightarrow1.
\]

This jet is realized by pulling back \(\operatorname{diag}(\delta,1,1)\) under the local volume-preserving holomorphic shear

\[
F(z)=(z_1+\kappa z_2z_3,z_2,z_3),\qquad \kappa=\delta^{-1/2}c.
\]

Its determinant is constant, its curvature is zero, and the connection relative to the original flat coordinate frame is nonzero. Thus a universal strict improvement below one in this unitary-connection norm cannot replace the real Hessian component estimate. The shear is only local and does not descend to the torus. This diagnoses a failure of the particular frame extension; it does not refute a global complex connection estimate.

## Scope

The surface result is an analytic estimate within an already rigid anomaly ansatz. The three-dimensional estimate is a genuine extension of the intrinsic curvature-gap method to a generally nondiagonal class with all three real directions active. Neither estimate assumes the anomaly equation; that equation enters only the curvature-gap consequence.

The proof depends on the full symmetry of the real Hessian cubic tensor and the dimension-three bound (3). An arbitrary complex Kähler metric has different first-derivative symmetry. The companion [complex construction](complex-connection.md) now disproves the unrestricted weighted estimate for such metrics, and [its balanced extension](normalized-connection.md) retains the divergent ratios with a fixed full harmonic target. Those metrics fail anomaly, so a solution-specific intrinsic gap remains possible. No unconditional upper bound on \(\alpha'\|R_G\|_\infty\) follows, and the original global small-coupling uniqueness proposition is still open.
