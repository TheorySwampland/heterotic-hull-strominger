# Balanced determinant bound

Conformal balance on a flat complex three torus gives a sharp determinant inequality, analogous to compensated integrability for divergence-free positive tensors. Its equality family is precisely a conformally Kähler family, not only the flat metric. The bound therefore does not by itself supply the compactness required by the research proposition. The argument below is a working deduction awaiting separate review.

## Relation to compensated integrability

[Serre, Theorem 2.1 and Section 5](https://arxiv.org/html/1705.00331v4) treats periodic positive symmetric tensors with vanishing real divergence and proves an integral inequality for a power of their determinant. The proof uses a Monge–Ampère potential rather than ordinary pointwise concavity. A complex version relevant to the present balanced variable follows directly from the Calabi–Yau theorem and the matrix arithmetic–geometric mean inequality. The derivation below is self-contained apart from that classical existence theorem; it is not an assertion that Serre states the complex result.

## Statement on the flat torus

Normalize the flat reference volume to have total mass one. Write

\[
\omega=iG_{j\bar k}\,dz_j\wedge d\bar z_k,
\qquad H=\sqrt{\det G}\,G^{-1},
\qquad M=\int_XH\,dV_0.
\]

Assume \(G>0\) is smooth and conformally balanced. There is no restriction to dependence on the real coordinates. The closed form \(\|\Omega\|_\omega\omega^2\) implies, for every real periodic function \(u\),

\[
\int_X\operatorname{Tr}\bigl(H(u_{j\bar k})\bigr)\,dV_0=0.
\tag{1}
\]

This is also obtained by integrating \(i\partial\bar\partial u\) against that closed form. Define

\[
I=\int_X(\det H)^{1/2}\,dV_0.
\]

Then

\[
\boxed{\qquad I\leq(\det M)^{1/2}.\qquad}
\tag{2}
\]

Equality holds exactly when there are a Kähler matrix \(K\) in a constant Kähler class and a positive constant \(q\) such that

\[
H=q\operatorname{adj}K,
\qquad G=q^2(\det K)K.
\tag{3}
\]

Thus equality permits a nonconstant Kähler metric followed by the conformal factor prescribed by balance.

## Proof

The positive constant matrix

\[
K_0=(\det M)^{1/3}M^{-1}
\]

has determinant one. The Calabi–Yau theorem supplies a Kähler form in its class whose matrix \(K=K_0+(u_{j\bar k})\) satisfies

\[
\det K=\frac{(\det H)^{1/2}}I.
\]

The integral of the right side is one, exactly the volume compatibility condition. Equation (1) and the matrix arithmetic–geometric mean inequality give

\[
\begin{aligned}
3(\det M)^{1/3}
&=\int_X\operatorname{Tr}(HK)\,dV_0\\
&\geq3\int_X(\det H\det K)^{1/3}\,dV_0
=3I^{2/3}.
\end{aligned}
\]

This proves (2). Equality in the integral forces equality pointwise in the matrix inequality, since its defect is a continuous nonnegative function. Hence

\[
K=I^{-1/3}(\det H)^{1/2}H^{-1}.
\]

Using the determinant equation, this is equivalent to

\[
H=I^{2/3}\operatorname{adj}K,
\qquad G=I^{4/3}(\det K)K,
\]

which is (3).

Conversely, if \(K\) is Kähler in the class of a positive constant matrix \(K_0\), then cohomology gives

\[
\int_X\operatorname{adj}K\,dV_0=\operatorname{adj}K_0,
\qquad \int_X\det K\,dV_0=\det K_0.
\]

For \(H=q\operatorname{adj}K\), these identities imply \(I=q^{3/2}\det K_0=(\det M)^{1/2}\), proving the equality characterization.

## Why equality does not imply compactness

The prescribed corrected Aeppli coordinate controls \(\int G\), whereas the right side of (2) involves \(\int H\), a different quantity. Even fixing both averages and imposing equality in (2) leaves derivative growth possible before anomaly is used.

On a product of square elliptic curves, fix \(0<a<1\), put \(f_m(x)=1+a\cos(mx)\), and set \(N=\int f_m^2=1+a^2/2\), with normalized circle averages. Let \(f_i=f_m(x_i)\) and

\[
K_m=\operatorname{diag}(f_1,f_2,f_3),
\qquad
G_m=\frac{f_1f_2f_3}{N}K_m.
\]

The matrix \(K_m\) is Kähler. Directly,

\[
H_m=\frac1{\sqrt N}\operatorname{adj}K_m,
\qquad
\int_XG_m=I_3,
\qquad
\int_XH_m=N^{-1/2}I_3,
\qquad I=N^{-3/4}.
\]

Thus both mean matrices are independent of \(m\), and (2) is an equality for every \(m\). The metric remains uniformly equivalent to the reference, but its nonzero derivatives grow with \(m\). This family fails the full anomaly equation unless it is constant, by [the separated product exclusion](conformal-kahler.md).

The example does not challenge a compactness estimate using the complete system. It shows that the determinant inequality, even at equality and with both relevant mean matrices fixed, cannot replace the missing use of anomaly.

## Remaining use

The inequality gives a global bound with a precise equality family for all conformally balanced torus metrics. It may be useful if the anomaly equation can control its deficit or the conformally Kähler equality family. No such deficit estimate has been derived here. Neither curvature control nor exclusion of the remote branches follows from (2) alone.
