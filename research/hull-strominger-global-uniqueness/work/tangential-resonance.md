# Tangential resonance and smooth parameter realization

Date: 2026-11-15. The finite radius found in [tangential-linear.md](tangential-linear.md) has two different consequences. It is a genuine positive-parameter resonance on a sufficiently large complex normal domain. It is not an obstruction to exact solutions on shrinking analytic germ domains, even when their core and every normal jet at the core have the prescribed smooth parameter expansion. This distinction prevents an inference of nonexistence for the original smooth geometric problem.

The new arguments are recorded in [tangential-fredholm-resonance.md](tangential-fredholm-resonance.md) and [tangential-positive-germ.md](tangential-positive-germ.md). They are exploration derivations awaiting separate review. This note states their combined scope and derives the precise factorial growth of the core expansion.

The later [fixed real tube construction](tangential-real-tube.md) extends the smooth realization to one fixed real normal ball, while preserving the complex-domain obstruction below. It is a linear existence result; nonlinear source integration is still open.

## Equation and category

Put
\[
q=\varepsilon+|x|^2,\qquad
A_\varepsilon=(\varepsilon-3|x|^2)I+4xx^\top.
\]
The normalized full linear equation is
\[
\mathcal L_\varepsilon P
=12P+12x\cdot\partial_xP
+A_\varepsilon:(D_x^2P+D_y^2P)=g(y_1).
\tag{1}
\]
The reciprocal variation is \(\delta w=q^3P\). In particular,
\[
\mathcal L_\varepsilon(q^{-3}H)
=q^{-3}A_\varepsilon:(D_x^2H+D_y^2H).
\tag{2}
\]

The following categories must be kept separate.

| Required solution class | Result |
| --- | --- |
| A joint analytic germ in \((x,y,\varepsilon)\) at \((0,0,0)\) | Infinite nonnegative tangential spectra can obstruct existence, even for an entire source. |
| One separated Fourier mode, holomorphic on a fixed complex normal ball | A genuine forcing resonance occurs at \(\varepsilon=R/k^2\) once that ball contains the required scaled polydisc. |
| A periodic tangential solution with infinitely many forced modes and a common complex normal ball | There are infinitely many incompatible positive parameters accumulating at zero, without assuming analytic parameter dependence. |
| Spatial analytic germs on a normal tube that can shrink with \(\varepsilon>0\) | Exact smooth parameter families exist for arbitrary analytic tangential sources; normalized formal core jets can also be realized. |
| Smooth joint extension through \(\varepsilon=0\) on a fixed real normal neighborhood, with no common complex extension | Constructed subsequently for analytic periodic tangential sources in [the fixed real tube note](tangential-real-tube.md). |

For the fixed-domain Fourier obstruction, the unknown must be periodic in the tangential coordinate, or the analysis must be restricted to the specified separated mode. A local tangential analytic germ does not justify Fourier projection of an arbitrary unknown. A common real neighborhood also does not imply a common complex neighborhood.

## Actual resonance

For a separated mode \(e^{iky_1}\), scale \(x=\sqrt\varepsilon X\), write \(\lambda=k^2\varepsilon\), and use complex normal variables
\[
u=X_1+iX_2,\qquad v=-X_1+iX_2.
\]
The equation becomes
\[
(L_0-4\partial_u\partial_v-\lambda W)p=1,
\qquad W=1+u^2+uv+v^2,
\tag{3}
\]
where
\[
L_0(u^av^b)=4(a^2-ab+b^2+2a+2b+3)u^av^b.
\]
For any \(r>1\), use the weighted coefficient space
\[
X_r=\left\{p:\sum_{a+b\,\mathrm{even}}|p_{ab}|r^{a+b}<\infty\right\}.
\]
With \(K=L_0^{-1}\), \(D=4K\partial_u\partial_v\), the bounded equivalent of (3) is
\[
(I-\lambda T)p=\frac1{12},\qquad
T=(I-D)^{-1}KW.
\tag{4}
\]
Here \(\|D\|\le r^{-2}<1\), \(K\) is compact, and \(T\) is positive compact. Its coefficient graph is strongly connected and every diagonal entry is positive. The irreducible compact positive-operator theorem gives a simple positive eigenvalue \(\rho\) and a strictly positive dual eigenfunctional; see [Chang–Wang–Wu, Theorem 1.5](https://www.aimsciences.org/article/doi/10.3934/dcds.2020054). Pairing (4) with that functional proves that the equation has no \(X_r\) solution at \(\lambda=\rho^{-1}\), including signed or complex solutions.

The positivity of the diagonal also excludes other peripheral eigenvalues. Thus the old core coefficients satisfy
\[
c_n=C_*R^{-n}+O(\beta^n),\qquad
C_*>0,\quad \beta<R^{-1},\quad R=\rho^{-1}.
\tag{5}
\]
The coefficient sequence is independent of \(r\), so \(R\) is independent of \(r>1\). The scalar core resolvent has a genuine simple pole at \(R\). An elementary certified interval is
\[
(4\sqrt3-6)^2\le R\le\frac{32}{3}.
\tag{6}
\]

If a mode solution is holomorphic on the complex normal ball \(B_\delta\), then it belongs after scaling to some \(X_r\), \(r>1\), whenever \(\sqrt\varepsilon<\delta\). Consequently a periodic source with nonzero coefficients \(g_k\) has incompatible parameters
\[
\varepsilon_k=\frac R{k^2},\qquad
\frac{\sqrt R}{|k|}<\delta.
\tag{7}
\]
An unbounded nonzero spectrum makes this sequence accumulate at zero. This is stronger than divergence of a chosen parameter series: at each such parameter the specified fixed-domain forced equation has no solution.

## Small germ and flat freedom

For every \(\varepsilon>0\), the coefficient of \(P_{x_1x_1}\) at the core is \(\varepsilon\ne0\). Cauchy–Kovalevskaya supplies spatial analytic solutions with arbitrary analytic Cauchy data on \(x_1=0\), jointly analytic with the parameter near each fixed positive value. Cauchy uniqueness glues these local families on an open tube whose normal radius can shrink as \(\varepsilon\downarrow0\). Compact positive parameter intervals admit a common tube.

The freedom is concrete. If \(h\) is any smooth scalar parameter function, then
\[
P_h(x,y,\varepsilon)
=h(\varepsilon)\frac{\varepsilon^3}{q^3}
\cosh(kx_1)e^{iky_1}
\tag{8}
\]
solves the homogeneous equation, by (2). Its core is \(h(\varepsilon)e^{iky_1}\). Its complex poles on \(q=0\) explain why it escapes the fixed-domain theorem.

Taking \(h(\varepsilon)=e^{-1/\varepsilon^2}\) for \(\varepsilon>0\) and zero for \(\varepsilon\le0\) gives a smooth homogeneous family on a fixed real normal neighborhood, flat at \(\varepsilon=0\). Indeed, \(q\ge\varepsilon\) on the real slice, so every mixed derivative is bounded by a power of \(\varepsilon^{-1}\) times the flat exponential on compact real sets. Thus even the complete formal parameter jet does not determine a smooth family in that category. This observation supplies freedom, not a forced-solution existence theorem on a fixed real neighborhood.

There is also an exact positive-parameter realization of the normalized divergent core jet on a shrinking tube. Choose
\[
0<d<D<\frac12,\qquad
\chi\in C_c^\infty([0,\infty)),\qquad
\chi=1\text{ on }[0,d],\quad
\chi=0\text{ on }[D,\infty).
\]
Write \(F(\lambda)=\sum c_n\lambda^n\). For exponentially decaying Fourier coefficients \(b_k\), the core
\[
B(\varepsilon,y_1)
=\sum_{k\ge1}b_k\chi(k^2\varepsilon)
F(k^2\varepsilon)\cos(ky_1)
\tag{9}
\]
is smooth for \(\varepsilon\ge0\) into every narrower tangential analytic strip, and
\[
\partial_\varepsilon^nB(0,y_1)
=n!c_n\sum_{k\ge1}b_kk^{2n}\cos(ky_1).
\tag{10}
\]
This follows directly from dominated convergence: the \(n\)-th parameter derivative of each summand is bounded by \(C_n|b_k|k^{2n}\).

Equation (9) is realized by actual solutions of (1). Take the zero-Cauchy-data solution for the whole source and, for the finitely many active modes, add \(\chi(k^2\varepsilon)\) times the difference between the normalized joint analytic mode branch and its zero-data solution. Both terms solve the same forced equation, so their difference is homogeneous. Parameter cutoffs preserve (1), which has no parameter derivative. For sufficiently small positive parameters, the result is exact and spatial analytic on \(|x|<c\sqrt\varepsilon\), smooth in the parameter, and realizes (10). The same construction realizes every normal jet at the core smoothly; the high-frequency remainder is flat, with bounds of the form \(\varepsilon^{-N}e^{-c'/\sqrt\varepsilon}\). See [tangential-positive-germ.md](tangential-positive-germ.md) for the recurrence and estimates. No fixed real normal neighborhood through zero is asserted.

## Gevrey size and positive Borel singularity

For the particular analytic source
\[
g(y_1)=\sum_{k\ge1}e^{-ak}\cos(ky_1),\qquad a>0,
\]
the formal core coefficient at \(y_1=0\) is
\[
A_n=c_nS_n,\qquad S_n=\sum_{k\ge1}e^{-ak}k^{2n}.
\]
The elementary sum-integral estimate for a positive unimodal function gives
\[
\left|S_n-\int_0^\infty e^{-ax}x^{2n}\,dx\right|
\le2\max_{x\ge0}e^{-ax}x^{2n}.
\]
Stirling's formula makes the right side smaller than the integral by a factor tending to zero. Combining this with (5) yields the sharp asymptotic
\[
\boxed{\quad
A_n\sim\frac{C_*}{a}\frac{(2n)!}{(Ra^2)^n}.
\quad}
\tag{11}
\]
Thus the formal coefficient sequence has Gevrey order exactly two, in the convention \(|A_n|\le CA^n(n!)^s\). This convention concerns formal coefficients; parameter derivatives carry the additional factor \(n!\).

Consider the order-two coefficient Borel transform
\[
\widehat B(t)=\sum_{n\ge0}\frac{A_n}{(2n)!}t^n.
\tag{12}
\]
Its radius is exactly \(Ra^2\). Moreover (11), by the elementary Abelian limit for a power series with convergent coefficients, gives
\[
\lim_{t\uparrow Ra^2}
\left(1-\frac{t}{Ra^2}\right)\widehat B(t)
=\frac{C_*}{a}>0.
\tag{13}
\]
So the positive Borel ray has a genuine singularity. The naive inversion
\[
\int_0^\infty e^{-s}\widehat B(\varepsilon s^2)\,ds
\]
hits it at \(s=a\sqrt{R/\varepsilon}\). Analytic continuation and a lateral or other singularity prescription would be additional work; they are not supplied here. The associated exponential scale \(e^{-a\sqrt{R/\varepsilon}}\) agrees with the flat high-frequency scale in the cutoff construction.

Smooth interpolation of the formal jet therefore remains possible and is realized by exact shrinking-domain solutions. It cannot cure the fixed-domain Fredholm incompatibility: changing a smooth parameter representative does not change the incompatible forced equation at a resonant parameter.
