# Radial Cholesky energy bound

Date: 2026-11-15. Every smooth radial Kähler bubble in complex dimension two, with a flat exterior, satisfies a dimension-only bound of its positive Cholesky-potential energy by determinant Fisher energy. No monotonicity of its radial metric coefficient is required. The corresponding balanced threefold product therefore satisfies the oscillation-free potential estimate, even with an arbitrary positive scalar warp. This excludes the radial point-bubble mechanism as a counterexample to that auxiliary estimate; it does not prove the estimate for general complex Kähler metrics. The derivation awaits separate review.

## Radial geometry

On a coordinate ball in \(\mathbb C^2\), let

\[
s=|z_1|^2+|z_2|^2,\qquad
\kappa=i\partial\bar\partial\Phi(s),\qquad
a(s)=\Phi'(s)>0.
\]

Assume \(\Phi\) is smooth at the origin and that \(a(s)=\lambda>0\) outside a fixed radius. Strict positivity is equivalent to

\[
a(s)>0,\qquad a(s)+sa'(s)>0.
\]

The difference \(\Phi(s)-\lambda s\), after subtracting an irrelevant constant, is compactly supported. It therefore defines a smooth Kähler metric on a sufficiently large fixed square complex two-torus by periodization. Several disjoint such bubbles can be inserted into the same flat background.

Use the variables

\[
t=\log s,\qquad
b=sa,\qquad
p=\frac{d\log b}{dt}=1+\frac{d\log a}{dt}>0.
\tag{1}
\]

The radial complex eigenvalue is \(ap\), the orthogonal complex eigenvalue is \(a\), and

\[
\rho=\det K=a^2p,
\qquad
u=\log\rho,
\qquad
u_t=2(p-1)+\frac{p_t}{p}.
\tag{2}
\]

Smoothness at the center gives \(p=1+O(e^t)\) as \(t\to-\infty\). In the flat exterior \(p=1\) exactly. Thus every boundary term below vanishes.

Let

\[
F=\int|\partial u|_K^2dV_K,
\qquad
I=\int|\partial\log a|_K^2dV_K.
\]

Radial integration gives, up to one common positive angular normalization factor,

\[
F=\int_{\mathbb R}b\left[2(p-1)+\frac{p_t}{p}\right]^2dt,
\qquad
I=\int_{\mathbb R}b(p-1)^2dt.
\tag{3}
\]

We suppress that common factor until the final geometric estimates; it cancels in all constants.

## Exact determinant-energy identity

Put

\[
J=\int b\left(\frac{p_t}{p}\right)^2dt.
\]

Expanding (3) and integrating its cross term gives

\[
\boxed{\quad
F=J+4\int b\bigl(p\log p-p+1\bigr)dt.
\quad}
\tag{4}
\]

Indeed, the cross term is \(4\int b\,\partial_t(p-1-\log p)dt\); integration by parts uses \(b_t=bp\). The function \(p\log p-p+1\) is nonnegative for every \(p>0\). Consequently

\[
J\leq F.
\tag{5}
\]

Equation (4) is stronger than a comparison based on the absolute value of the cross term. It retains the favorable entropy term even when \(a\) increases and \(p>1\).

## A weighted Hardy bound

Since \(p>0\), the variable \(x=\log b\) ranges monotonically over \(\mathbb R\). Set \(r=\sqrt p\). Equations (3)–(4) become

\[
\begin{aligned}
I&=\int e^x(r-r^{-1})^2dx,\\
F&=4\int e^x\left[r_x^2+2\log r-1+r^{-2}\right]dx.
\end{aligned}
\tag{6}
\]

For \(0<r\leq1\),

\[
(r-r^{-1})^2\leq2(2\log r-1+r^{-2}).
\tag{7}
\]

To check this, put \(y=r^{-2}\geq1\). The difference is \(y-y^{-1}-2\log y\), which vanishes at one and has nonnegative derivative \((y-1)^2/y^2\).

For \(r\geq1\), one instead has \((r-r^{-1})^2\leq4(r-1)^2\). The weighted Hardy inequality

\[
\int e^x[(r-1)_+]^2dx
\leq4\int e^x r_x^2dx
\tag{8}
\]

follows by integrating the derivative of \(e^x[(r-1)_+]^2\) and using Cauchy–Schwarz. The positive part is admissible by smooth approximation or direct Sobolev chain rule. The center and exterior conditions make its boundary terms zero.

Combining the low and high regions in (7)–(8) gives

\[
\boxed{\qquad I\leq4F.\qquad}
\tag{9}
\]

This holds for every positive \(p\), including nonmonotone radial profiles. In the special case \(0<p\leq1\), direct integration by parts yields the stronger \(F\geq2I+J\), but that extra hypothesis is not needed below.

## First Cholesky diagonal

Put

\[
q=\frac{|z_1|^2}{s}\in[0,1],\qquad
D=1+(p-1)q=(1-q)+pq.
\]

The first Cholesky diagonal is

\[
A=K_{1\bar1}=aD,
\qquad
v=\log A.
\]

The variables \(t\) and \(q\) have orthogonal complex gradients in the radial Kähler metric, with

\[
|\partial t|_K^2=\frac1{sap},\qquad
|\partial q|_K^2=\frac{q(1-q)}{sa}.
\]

The angular variable \(q\) is uniformly distributed on \([0,1]\) under normalized integration over the unit three-sphere. It follows that

\[
\begin{aligned}
V_A:=\int|\partial v|_K^2dV_K
=\int b\int_0^1\biggl[
\left(p-1+\frac{p_tq}{D}\right)^2
+p q(1-q)\frac{(p-1)^2}{D^2}
\biggr]dq\,dt,
\end{aligned}
\tag{10}
\]

with the same suppressed angular factor as in (3).

For every \(p>0\) and \(q\in[0,1]\),

\[
\frac qD\leq\frac1p,
\qquad
D^2\geq4pq(1-q).
\]

Therefore (10) gives

\[
V_A\leq\frac94I+2J\leq11F.
\tag{11}
\]

The second inequality uses (5) and (9). The angular degeneration when \(p\) becomes small is included in the elementary arithmetic–geometric mean estimate; no lower bound for \(p\) is required.

## Full positive potential

For the physical tangent matrix \(K^T\), the Cholesky diagonal is \((A,\rho/A)\). The second diagonal logarithm is \(u-v\), whose energy is bounded by \(2F+2V_A\).

Its strictly lower form \(\phi_K\) satisfies

\[
\int|\phi_K|_K^2dV_K\leq F.
\tag{12}
\]

Here is the global ingredient in (12). Let \(P\) project onto the constant holomorphic line spanned by the first coordinate vector. Its second fundamental form is \(\phi_K\). The line Bochner formula, integrated on the Kähler torus, gives

\[
\int|\phi_K|^2
=-\int\operatorname{Tr}(P\operatorname{Hess}_K u).
\]

After covariant integration by parts, the right side pairs \(\nabla''P=\phi_K^*\) with \(\partial u\). There is one complementary complex index, so Cauchy–Schwarz gives \(B\leq\sqrt{BF}\), proving (12). This is also a special case of the flag mechanism in [positive potential](positive-potential.md).

Equations (11)–(12) prove

\[
\boxed{\quad
\int\Lambda_K\Pi_{K^T}\,dV_K\leq CF.
\quad}
\tag{13}
\]

For example, the displayed sufficient estimates give \(C=37\) in their common norm convention; no sharp constant is claimed. The bound is uniform over the radial profile, its scale, and its eigenvalue ratio.

The same conclusion holds for finitely many disjoint radial bubbles with a common flat exterior: all first-derivative energies split over their supports, and the constant is independent of the number of bubbles.

## Balanced threefold consequence

For any positive smooth function \(h\) on this Kähler two-torus, put

\[
G=\operatorname{diag}(hK,\rho),\qquad \rho=\det K.
\]

This metric is conformally balanced. If \(w=\log h\), its weighted torsion energy is

\[
E_T=\int\bigl(|\partial u|_K^2+|\partial w|_K^2\bigr)dV_K.
\]

Its Cholesky diagonal logarithms are \(w+v,w+u-v,u\), and its strictly lower form is \(\phi_K\). The weighted base metric factor cancels exactly as in [Cholesky calibration](cholesky-calibration.md). Hence (11)–(13) imply

\[
\boxed{\quad
\int f\Lambda_G\Pi_{G^T}\,dV_G\leq C E_T.
\quad}
\tag{14}
\]

The bound holds for arbitrary \(h\) before normalization. Constant changes of the inactive fiber coefficient, constant whole-metric rescaling, and the corresponding fiber coverings preserve the ratio in (14). When additional symmetry makes the averaged base block scalar, as for a radial warp in a symmetric bubble configuration, the constant fiber and whole-metric adjustments can impose one fixed full harmonic mean while retaining the bound. An arbitrary warp need not have that mean structure, so these operations alone are not asserted to normalize every \(h\).

These metrics have an inactive elliptic factor and cannot provide nonflat anomaly solutions. The point of (14) is the auxiliary estimate: general radial point bubbles, even with nonmonotone profiles, cannot disprove the oscillation-free Cholesky-potential bound.

## Scope

The argument uses radiality in the holomorphic Euclidean coordinates and a flat exterior. Taub–NUT is radial in its Gibbons–Hawking radius, not in this holomorphic Euclidean radius, and is not covered by (14). Its separate Euclidean-ball gluing cost is analyzed in [Taub–NUT gluing](taub-nut-gluing.md).

No universal oscillation-free estimate for arbitrary Kähler two-torus metrics or arbitrary conformally balanced threefold metrics is proved here. The nonlinear off-diagonal transport in a general Cholesky factor remains outside the radial reduction.
