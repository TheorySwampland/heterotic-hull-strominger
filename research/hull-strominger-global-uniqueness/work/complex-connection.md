# Complex connection counterexample

Date: 2026-11-15. Status: a smooth periodic Kähler sequence in one fixed Kähler class disproves the proposed universal integrated connection estimate for arbitrary complex Kähler metrics. Its conformally balanced rescaling disproves the corresponding connection estimate for every fixed weight \(f^p\), \(p\geq1\). These are off-shell metrics: they are not anomaly solutions, and their conformal rescalings are not asserted to have one fixed harmonic projection. The derivation is exploration work awaiting independent review.

## Result

There is a product complex three torus and a smooth family of positive Kähler matrices \(K_\delta\), \(0<\delta\leq\delta_0\), in one fixed Kähler class, such that

\[
\rho_\delta=\det K_\delta\geq c>0
\]

uniformly, but, for every fixed real \(\tau\leq1\),

\[
\begin{aligned}
E_{\tau,\delta}
&:=\int\rho_\delta^\tau|A_{K_\delta}|_{K_\delta}^2dV_0
\geq c_\tau\delta^{-1/3},\\
F_{\tau,\delta}
&:=\int\rho_\delta^\tau|\partial\log\rho_\delta|_{K_\delta}^2dV_0
\leq C_\tau\bigl(1+\log(1/\delta)\bigr).
\end{aligned}
\tag{1}
\]

Here \(A_K\) is the Chern connection minus the connection of the global constant holomorphic frame, and \(dV_0\) is its fixed flat volume. Thus \(E_{\tau,\delta}/F_{\tau,\delta}\to\infty\). At \(\tau=1\), these are exactly the connection and determinant-gradient energies with measure \(dV_K\).

The construction first takes place on a product of two elliptic curves with coordinates \((z,w)\); adding a constant third factor changes the energies only by a fixed volume factor. All constants below may depend on the chosen cutoff functions, but not on \(\delta\).

## Singular model

For \(0<a<1\), consider the potential

\[
U_0(z,w)=|z|^2|w|^{2a}+\frac{|w|^{2-2a}}{(1-a)^2}.
\tag{2}
\]

This is the family in [Wang–Wang, Example 1.5](https://arxiv.org/html/2407.21667#S1), with parameter \(\gamma=2a\). Away from \(w=0\), a local holomorphic branch gives

\[
U_0=|z w^a|^2+\left|\frac{w^{1-a}}{1-a}\right|^2.
\]

The developing map \((z,w)\mapsto(zw^a,w^{1-a}/(1-a))\) has determinant one. Hence the complex Hessian of \(U_0\) is locally flat and has determinant one off the singular set. The coordinate connection is nevertheless nonzero. Direct differentiation gives

\[
|A_{K_0}|_{K_0}^2
=3a^2|w|^{2a-2}
+a^2(a+1)^2|z|^2|w|^{6a-4}.
\tag{3}
\]

We take \(a=1/4\), for which the second term is not locally integrable near \(w=0\) on a fixed nonzero \(z\)-annulus. This differs from the more familiar exponent \(a=1/2\): that model has finite connection energy and does not supply the divergent numerator used here.

Set

\[
d=\delta^2,\qquad t=|w|^2,\qquad M=t+d,
\qquad P=M^a,\qquad Q=\frac{M^{1-a}}{(1-a)^2},
\qquad a=\frac14.
\]

The smooth local potential \(U_\delta=|z|^2P+Q\) has

\[
\begin{aligned}
P_{w\bar w}&=aM^{a-2}(d+at)>0,\\
Q_{w\bar w}&=\frac1{1-a}M^{-a-1}(d+(1-a)t)>0,
\end{aligned}
\]

and determinant

\[
\boxed{\quad
\rho_{0,\delta}
=1+\frac a{1-a}\frac dM+a|z|^2dM^{2a-2}
=1+\frac d{3M}+\frac{|z|^2d}{4M^{3/2}}\geq1.
\quad}
\tag{4}
\]

The regularization changes the determinant on the scale \(t\asymp d^{2/3}\), larger than its smoothing scale \(t\asymp d\).

## Periodic construction

Choose concentric coordinate disks

\[
D_1\Subset D_2\Subset D_3\Subset D_4
\]

in the first elliptic curve. Choose smooth periodic functions \(b\geq0\) and \(0\leq\eta\leq1\) with the following properties:

* \(b(z)=|z|^2\) on \(D_3\), and \(b\) is a positive constant outside \(D_4\). It has no zero except \(z=0\).
* \(\eta=0\) on \(D_1\), and \(\eta=1\) outside \(D_2\).

Put \(\ell=L\eta^8\), where \(L>0\) is fixed. Thus \(\ell\) becomes constant before \(b\) changes, and

\[
|\partial_z\ell|^2\leq C\ell^{7/4}.
\tag{5}
\]

Let \(\ell_0>0\) be the average of \(\ell\). The periodic Poisson equation supplies a smooth periodic function \(\psi\) satisfying

\[
\partial_z\partial_{\bar z}\psi=\ell-\ell_0.
\]

In the second elliptic curve choose a small coordinate disk \(|w|<2r_0\). Let \(s(w)\) be a smooth periodic nonnegative function equal to \(|w|^2\) on \(|w|<r_0\), equal to a positive constant outside \(|w|<2r_0\), and bounded below by a positive constant times \(r_0^2\) on the interpolation annulus. Its maximum is at most a fixed multiple of \(r_0^2\). Define globally

\[
P_\delta=(s+d)^{1/4},\qquad
Q_\delta=\frac{16}{9}(s+d)^{3/4}.
\]

These functions have a positive floor outside the inner disk. In particular, this is not a cutoff to zero. Outside \(|w|<r_0\), all their derivatives are uniformly bounded as \(\delta\downarrow0\).

For a fixed sufficiently large \(\kappa>0\), define

\[
\omega_{K_\delta}
=\ell_0 E_z+\kappa E_w
+i\partial\bar\partial\bigl(\psi(z)+b(z)P_\delta(w)+Q_\delta(w)\bigr),
\qquad E_z=i\,dz\wedge d\bar z.
\tag{6}
\]

Every member belongs to the same Kähler class \(\ell_0[E_z]+\kappa[E_w]\). In the fixed coordinate frame its coefficient matrix is

\[
K_\delta=
\begin{pmatrix}
Z&b_z(P_\delta)_{\bar w}\\
b_{\bar z}(P_\delta)_w&T
\end{pmatrix},
\quad
Z=\ell+B P_\delta,\quad B=b_{z\bar z},\quad
T=\kappa+b(P_\delta)_{w\bar w}+(Q_\delta)_{w\bar w}.
\tag{7}
\]

## Positivity and determinant bound

First consider \(|w|<r_0\), where \(s=t\). Wherever \(b=|z|^2\), the matrix in (7) is the positive local Hessian of \(U_\delta\), plus the nonnegative diagonal terms \(\ell E_z+\kappa E_w\). Its determinant is exactly

\[
\rho_\delta=\rho_{0,\delta}+\kappa P+\ell T\geq1.
\tag{8}
\]

Where \(b\) changes, \(\ell=L\) and \(b\geq b_*>0\). Choose \(r_0\) and then \(\delta_0\leq r_0\) small enough that

\[
Z=L+B P\geq L/2,
\qquad
\frac{2|b_z|^2P}{L}\leq b_*/2.
\]

The identity

\[
\frac{|P_w|^2}{P_{w\bar w}}
=\frac{atM^a}{d+at}\leq P
\]

then bounds the Schur complement from below:

\[
T-\frac{|b_zP_{\bar w}|^2}{Z}
\geq\kappa+Q_{w\bar w}+\frac{b_*}{2}P_{w\bar w}>0.
\tag{9}
\]

This also gives a uniform positive determinant lower bound in that region. On the outer normal annulus and exterior, \(Z\) has a uniform positive lower bound: it is \(\ell+P_\delta\) where \(b=|z|^2\), and at least \(L/2\) where \(b\) changes. The remaining coefficients and derivatives are uniformly bounded there. One fixed sufficiently large \(\kappa\) therefore makes the Schur complement at least one throughout that region. Increasing \(\kappa\) only improves (8) and (9).

Thus (6) is positive for every \(0<\delta\leq\delta_0\), and

\[
\boxed{\qquad \rho_\delta\geq c>0\quad\text{globally, uniformly in }\delta.\qquad}
\tag{10}
\]

No flat background coefficient depends on \(\delta\).

## Connection lower bound

Work on a fixed \(z\)-annulus contained in \(D_1\), so \(\ell=0\) and

\[
0<b_0\leq b=|z|^2\leq b_1.
\]

Inside the normal coordinate disk, \(K_{z\bar z}=M^a\). Define

\[
v=\partial_w-\frac{az\bar w}{M}\partial_z,
\qquad e_1=M^{-a/2}\partial_z,
\qquad e_2=M^{a/2}\rho_\delta^{-1/2}v.
\]

These vectors are \(K_\delta\)-orthonormal. Let \(C_{ij\bar k}=\partial_i(K_\delta)_{j\bar k}\), the Chern connection with its output index lowered. Direct differentiation gives

\[
C(v,v,\overline{\partial_z})
=-a(a+1)z\bar w^2M^{a-2}.
\tag{11}
\]

The added constant \(\kappa\) does not enter this component. Evaluating the tensor at the chosen vectors introduces no derivative of the vectors. One orthonormal component of the full norm therefore gives

\[
\boxed{\quad
\rho_\delta|A_{K_\delta}|_{K_\delta}^2
\geq\frac{a^2(a+1)^2b\,t^2M^{3a-4}}{\rho_\delta}.
\quad}
\tag{12}
\]

Set \(\sigma=d^{2/3}\) and restrict to \(\sigma\leq t\leq2\sigma\). On this shell, \(M\asymp\sigma\), and (8) shows that \(1\leq\rho_\delta\leq C\): the term \(dM^{-3/2}\) is bounded, while \(d/M\) and \(\kappa M^{1/4}\) tend to zero. The right side of (12) is at least \(c\,t^{-5/4}\). Radial integration in the complex \(w\)-plane is a fixed constant times \(dt\), and hence

\[
E_{1,\delta}\geq c\int_\sigma^{2\sigma}t^{-5/4}dt
\geq c\sigma^{-1/4}=c\delta^{-1/3}.
\tag{13}
\]

Because the determinant is bounded above and below on this same shell, the identical lower bound holds for \(E_{\tau,\delta}\) at every fixed real exponent \(\tau\).

## Fisher upper bound

Put \(u=\log\rho_\delta\). The positive cofactor matrix and Cauchy–Schwarz bound the full Fisher density by its diagonal terms:

\[
\rho_\delta|\partial u|_{K_\delta}^2
\leq2\bigl(T|u_z|^2+Z|u_w|^2\bigr).
\tag{14}
\]

Outside the inner normal disk, uniform ellipticity and bounded derivatives give an \(O(1)\) contribution. Inside that disk split the base into the following three regions.

On the core \(\ell=0\), \(b=|z|^2\), equation (8) gives

\[
\rho_\delta=1+\frac d{3M}+\frac{bd}{4M^{3/2}}+\kappa M^{1/4},
\qquad
(\rho_\delta)_z=\frac{\bar z d}{4M^{3/2}}.
\]

Using \(T\leq C(bM^{-3/4}+M^{-1/4}+\kappa)\) and \(\rho_\delta\geq1+bd/(4M^{3/2})\) gives

\[
T|u_z|^2
\leq C\bigl(M^{-3/4}+dM^{-7/4}+\kappa dM^{-3/2}\bigr).
\tag{15}
\]

All three terms have uniformly bounded integrals in \(t\). This estimate includes \(z=0\).

On the annulus where \(\ell\) turns on, \(b=|z|^2\geq b_*>0\). There

\[
T\asymp M^{-3/4},\qquad
\rho_\delta\geq1+\ell T,\qquad
u_z=\frac{\ell_zT}{\rho_\delta}+O(1).
\]

The bounded remainder follows because the \(z\)-derivatives of \(\rho_{0,\delta}\) and \(T\) are bounded by fixed multiples of those quantities. Using (5),

\[
\begin{aligned}
T|u_z|^2
&\leq C\frac{T^3\ell^{7/4}}{(1+\ell T)^2}+CT\\
&\leq C(T^{5/4}+T)
\leq C(M^{-15/16}+M^{-3/4}).
\end{aligned}
\tag{16}
\]

This is uniformly integrable in \(t\). The exponent \(15/16<1\) is the reason for using the eighth power in the base cutoff. A cruder bound \(|\ell_z|^2\lesssim\ell\) would not suffice here.

On the remaining base region, \(\ell=L\) is constant and \(b\geq b_*>0\). Equations (7)–(9) give

\[
\rho_\delta\geq cM^{-3/4},\qquad
|(\rho_\delta)_z|\leq CM^{-3/4},\qquad
T\leq CM^{-3/4}.
\]

Consequently \(T|u_z|^2\leq CM^{-3/4}\), again integrable.

For the normal derivative, all three base regions satisfy

\[
|u_w|\leq C\frac{\sqrt t}{M},\qquad
Z\leq C(\ell+M^{1/4}).
\tag{17}
\]

Where \(b=|z|^2\), this follows by differentiating the positive summands in (8), each of whose logarithmic \(t\)-derivatives is bounded by \(C/M\). Where \(\ell=L\), it follows from \(\rho_\delta\gtrsim M^{-3/4}\) and \(|(\rho_\delta)_w|\lesssim\sqrt t\,M^{-7/4}\). Thus

\[
Z|u_w|^2\leq C(\ell+M^{1/4})\frac t{M^2}.
\]

The \(M^{1/4}\) part is uniformly integrable. The other part has at most logarithmic growth, since

\[
\int_0^{r_0^2}\frac{t\,dt}{(t+d)^2}
\leq C+\log(1/d).
\]

Combining the base partitions with (14) proves

\[
\boxed{\quad F_{1,\delta}\leq C\bigl(1+\log(1/\delta)\bigr).\quad}
\tag{18}
\]

Finally, for every fixed \(\tau\leq1\), the uniform determinant lower bound (10) gives

\[
F_{\tau,\delta}
=\int\rho_\delta^{\tau-1}
\rho_\delta|\partial u|_{K_\delta}^2dV_0
\leq c^{\tau-1}F_{1,\delta}.
\]

Together with (13), this proves (1).

For sufficiently small \(\delta\), the determinant is nonconstant: where \(b\) and \(\ell\) are positive constants, its value at \(w=0\) tends to infinity, while its value outside the normal disk stays bounded. Thus the Fisher energies in the ratios are strictly positive.

## Conformally balanced consequence

Extend \(K_\delta\) by a flat complex line, and set

\[
G_\delta=\rho_\delta K_\delta,
\qquad f_\delta=(\det G_\delta)^{-1/2}=\rho_\delta^{-2}.
\]

These metrics are conformally balanced because

\[
f_\delta\omega_{G_\delta}^2=\omega_{K_\delta}^2.
\]

For every fixed exponent \(p\), the conformal identities in [intrinsic gap](intrinsic-gap.md) identify the energy ratio as

\[
\frac{\int f_\delta^p|A_{G_\delta}|_{G_\delta}^2dV_{G_\delta}}
{\int f_\delta^p|\partial\omega_{G_\delta}|_{G_\delta}^2dV_{G_\delta}}
=\frac{E_{3-2p,\delta}+5F_{3-2p,\delta}}{2F_{3-2p,\delta}}.
\]

For every fixed \(p\geq1\), equation (1) therefore gives

\[
\boxed{\quad
\frac{\int f_\delta^p|A_{G_\delta}|^2dV_{G_\delta}}
{\int f_\delta^p|\partial\omega_{G_\delta}|^2dV_{G_\delta}}
\longrightarrow\infty.
\quad}
\tag{19}
\]

This disproves a universal off-shell nonlinear Korn estimate at both the original weight \(f\) and the weight \(f^{5/4}\) used successfully in the real Hessian class. It is consistent with [the real Hessian theorem](connection-estimate.md): the present potentials are genuinely complex, and the required full real cubic symmetry is absent.

## Scope

The sequence is smooth and positive on one fixed torus and lies in one fixed underlying Kähler class. Its determinant has a uniform positive lower bound. Its direct conformally balanced rescaling is not asserted to have a fixed harmonic mean, and no anomaly equation is imposed. Constant rescaling of \(G_\delta\) preserves each ratio in (19), so a fixed total harmonic trace can be imposed; that operation alone does not fix the entire harmonic matrix. A subsequent [balanced adjustment and covering](normalized-connection.md) does fix the full mean while preserving the divergent ratios.

In fact the construction has an inactive elliptic factor, so the earlier elliptic-factor rigidity theorem already excludes these nonconstant rescaled metrics as anomaly solutions. The counterexample proves that conformal balance alone cannot supply the proposed integrated connection estimate, even after changing to any fixed weight \(f^p\), \(p\geq1\). The normalized extension also rules out repairing that estimate merely with the full prescribed harmonic matrix. An estimate using the anomaly equation essentially, or another mechanism, remains possible. This does not settle the original global small-coupling uniqueness problem.
