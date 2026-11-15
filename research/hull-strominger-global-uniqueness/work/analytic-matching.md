# Analytic perturbation obstruction at the outer switch

The exact smooth-source family in [radial matching](radial-matching.md) cannot be carried to a fixed analytic source by the usual differentiable straight-source perturbation strategy. For every globally real-analytic periodic target, all sufficiently small-core members fail a necessary first-order matching condition. Perturbed solutions are allowed to be nonradial and their cores may move.

This is an obstruction to that specified continuation strategy, not a nonexistence theorem for compact solutions of arbitrary analytic sources. Disconnected branches, nondifferentiable continuation, and other source paths remain open. The calculations await separate review.

## Setting and statement

The subsequent [nonlinear fold analysis](nonlinear-matching.md) strengthens this boundary to a quadratic response estimate and rules out heat-regularized continuations with a compact normalized transverse response. It retains the fixed-background scope and does not exclude arbitrary analytic branches.

Use the physically rescaled family from [radial matching](radial-matching.md). Denote its fixed smooth source by \(\sigma_{\rm sm}\), its positive reciprocal by \(w_\varepsilon\), and the squared radius of its outer switch by \(S(\varepsilon)\). On the middle annulus,

\[
W(s)=C+\frac s2,\qquad
\sigma_{\rm sm}(s)=\frac{s-2C}{(s+2C)^3},
\qquad C<s<10C,
\tag{1}
\]

where \(C>0\) is the fixed spatial scale. The switch locations are distinct, depend smoothly and strictly monotonically on the core parameter, and satisfy

\[
S(\varepsilon)\longrightarrow S_0\in(C,10C)
\quad\text{as }\varepsilon\downarrow0.
\tag{2}
\]

Let \(\sigma_{\rm an}\) be any fixed globally real-analytic periodic source, with zero torus integral, and consider the common straight source path

\[
\sigma_t=\sigma_{\rm sm}
+t(\sigma_{\rm an}-\sigma_{\rm sm}).
\tag{3}
\]

**Proposition.** There is an \(\varepsilon_*>0\), depending on the chosen target, such that no \(w_\varepsilon\) with \(0<\varepsilon<\varepsilon_*\) admits a solution continuation along (3) that is differentiable at \(t=0\) as a map into \(C^2(T^2)\). Even a one-sided \(C^2\)-valued derivative would imply the contradiction.

The conclusion requires no uniform bound on these derivatives as \(\varepsilon\to0\), no common interval of existence in \(t\), and no radiality of the perturbed solution. It rules out even separate differentiable continuations of an accumulating sequence of the small-core profiles along this same source direction.

## Linearization at the outer fold

Write \(s=r^2\), and let \(a(r,\theta)\) be a reciprocal variation with source variation \(\tau(r,\theta)\). Linearize

\[
N(w)=4\sigma_{\rm sm}w^3.
\]

The radial background gives

\[
C_r a_{rr}
+\left(\frac{C_\theta}{r}+Q_r\right)a_r
+\frac{C_\theta}{r^2}a_{\theta\theta}
+E a=4w^3\tau,
\tag{4}
\]

where the derivatives \(w_s,w_{ss}\) below are in \(s\):

\[
\begin{aligned}
C_r&=w(2w_s-1),\\
C_\theta&=w(2w_s+4sw_{ss}-1)-4s w_s^2,\\
Q_r&=8r w_s(1-w_s),\\
E&=\det D^2w-\Delta w-12\sigma_{\rm sm}w^2.
\end{aligned}
\tag{5}
\]

At the switch \(S=R^2\), the exact profile has

\[
w=W,\qquad w_s=\frac12,\qquad w_{ss}=-\frac1{4W}.
\]

Consequently

\[
C_r(R)=0,\qquad C_r'(R)=-R,\qquad
C_\theta(R)=-2S,\qquad
\frac{C_\theta(R)}R+Q_r(R)=0,
\]

\[
E(R)=2-\frac{3S}{W}.
\tag{6}
\]

The outer switch is therefore characteristic in the radial direction. It differs from the inner tube degeneracy studied in [tube matching](compact-matching.md), where the radial second derivative retained a nonzero coefficient.

If \(a\) is \(C^2\), evaluating (4) on the switch circle gives the necessary trace equation

\[
\boxed{\quad
\left[-2\partial_\theta^2+2-\frac{3S}{W}\right]a(R,\theta)
=4W^3\tau(R,\theta).
\quad}
\tag{7}
\]

For angular mode \(m\), put

\[
K_m=2m^2+2-\frac{3S}{W}.
\]

Its radial trace must satisfy \(K_m a_m(R)=4W^3\tau_m(R)\). In the coordinate \(z=s-S\), the mode equation has principal coefficient
\(-2Sz+O(z^2)\), first-order coefficient \(O(z)\), and zeroth-order coefficient \(K_m+O(z)\). The indicial roots are zero and one. A trace mismatch produces the leading logarithmic term

\[
\frac{K_m a_m(S)-4W^3\tau_m(S)}{2S}
\,z\log|z|,
\tag{8}
\]

which is not \(C^1\). If the trace condition holds and \(K_m\ne0\), the normal derivative remains free and the higher regular coefficients are determined. The exceptional case in the open annulus is \(m=\pm1,\ S=4C\); then smooth crossing first requires \(\tau_m(S)=0\). The radial mode has no exception there.

## Averaged condition from the core

Define the angular averages around the original core by

\[
a_0(s)=\frac1{2\pi}\int_0^{2\pi}
a(\sqrt s,\theta)\,d\theta,\qquad
\tau_0(s)=\frac1{2\pi}\int_0^{2\pi}
\tau(\sqrt s,\theta)\,d\theta.
\]

The linearized radial background decouples the angular modes, regardless of whether \(a\) itself is radial. Set

\[
\delta h(s)=\frac1s\int_0^s\tau_0(u)\,du.
\tag{9}
\]

Averaging and integrating the linearized radial equation from the center gives the variation of its first integral,

\[
(2w_s-1)(a_0)_s-2h w a_0=w^2\delta h.
\tag{10}
\]

The integration constant is zero because the original core parameter is positive and the variation is \(C^2\) at the center. At the switch, \(h=-1/(4W^2)\), so (10) fixes the trace independently of the freely varying core value:

\[
a_0(S)=2W^3\delta h(S).
\tag{11}
\]

Combining this with the radial part of (7) yields

\[
\left(2-\frac{3S}{W}\right)\delta h(S)=2\tau_0(S).
\]

Since \(\tau_0=(s\delta h)'\), this is equivalently

\[
\boxed{\quad
\left(2W(s)^3\delta h(s)\right)'_{s=S}=0.
\quad}
\tag{12}
\]

The quantity \(2W^3\delta h\) is the first variation of the turning curve \((-4h)^{-1/2}\). Condition (12) is unaffected by a change of core parameter or by a nonradial variation: those freedoms were already allowed in deriving (10)–(11).

## Consequence of accumulating switch points

For the direction in (3),

\[
\tau=\sigma_{\rm an}-\sigma_{\rm sm}.
\]

Its angular average is analytic on the middle annulus. So is \(\delta h\), even though its defining integral also includes the nonanalytic transition closer to the core: that inner contribution is only a constant of integration on this annulus.

If differentiable continuations existed for infinitely many core parameters tending to zero, (12) would vanish at the distinct points \(S(\varepsilon)\to S_0\). Analyticity on the annulus would force

\[
2W^3\delta h=d
\tag{13}
\]

there, for one real constant \(d\). It follows that

\[
\tau_0(s)=\frac{d(C-s)}{2W(s)^4}.
\]

Thus the angular average of the analytic target would have to be

\[
\boxed{\quad
\mathcal A_{\rm an}(\sqrt s)
=g_d(s):=
\frac{s^2-8ds+8dC-4C^2}{(s+2C)^4}
\quad\text{on the annulus}.
\quad}
\tag{14}
\]

For every \(d\), this is a nonzero rational function, since its numerator has leading coefficient one. Along the positive real axis,

\[
g_d(r^2)=O(r^{-4}).
\tag{15}
\]

The next argument shows that (14) is impossible for any globally analytic periodic target.

## A periodic angular-average lemma

**Lemma.** Let \(F\) be periodic on \(T^2\), with absolutely summable Fourier coefficients. If its circular average about the origin satisfies

\[
\mathcal A_F(r)=o(r^{-1/2})
\quad\text{as }r\to+\infty,
\]

then \(\mathcal A_F\) vanishes identically. This need not make \(F\) itself zero: different frequencies on the same length shell can cancel in the circular average.

Write

\[
F(x)=\sum_{k\in\mathbb Z^2}c_k e^{ik\cdot x},
\qquad
a_\lambda=\sum_{|k|=\lambda}c_k.
\]

The Bessel integral gives

\[
\mathcal A_F(r)=c_0+\sum_{\lambda>0}a_\lambda J_0(\lambda r),
\qquad \sum_\lambda|a_\lambda|<\infty.
\tag{16}
\]

This integral identity is [NIST DLMF 10.9.1](https://dlmf.nist.gov/10.9.E1). Dominated convergence and \(J_0(\lambda r)\to0\) first give \(c_0=0\).

For real \(z\geq1\),

\[
J_0(z)=\sqrt{\frac2{\pi z}}\cos(z-\pi/4)+O(z^{-3/2}),
\tag{17}
\]

with a uniform constant; see the leading term and real-argument remainder bounds in [NIST DLMF §10.17](https://dlmf.nist.gov/10.17). Since the nonzero frequencies have a positive lower bound, absolute summability allows (17) to be summed uniformly:

\[
\sqrt r\,\mathcal A_F(r)
=\sqrt{\frac2\pi}\sum_{\lambda>0}
\frac{a_\lambda}{\sqrt\lambda}
\cos(\lambda r-\pi/4)+O(r^{-1}).
\tag{18}
\]

The trigonometric series on the right is absolutely and uniformly convergent and tends to zero by hypothesis. For any fixed shell \(\mu>0\), multiply it by \(e^{-i\mu r}\) and average over \(1\leq r\leq R\). Its limit is zero, whereas termwise averaging isolates

\[
\frac{a_\mu}{2\sqrt\mu}e^{-i\pi/4}.
\]

All other frequencies have zero limiting average. Absolute summability justifies exchanging the limit and sum even though the shell spacings shrink at large frequency. Hence every \(a_\mu=0\), proving the lemma.

## Analytic continuation gives the contradiction

A globally real-analytic periodic \(F\) has a holomorphic extension to a fixed complex tube around the real torus. Therefore

\[
r\longmapsto\frac1{2\pi}\int_0^{2\pi}
F(r\cos\theta,r\sin\theta)\,d\theta
\]

is holomorphic in a fixed strip of the complex \(r\)-plane, and in particular is real analytic for every real \(r\). Its Fourier coefficients are absolutely summable.

Apply this to \(F=\sigma_{\rm an}\). Equality (14) on an open interval extends by real-analytic continuation to every real \(r\), since \(g_d(r^2)\) has no real pole. Equations (15) and the lemma then force \(g_d(r^2)\equiv0\), contradicting its numerator's leading term.

Thus the analytic function

\[
s\longmapsto\left(2W^3\delta h\right)'
\]

cannot vanish identically on the middle annulus for any analytic target. Its zeros are discrete. Near the interior limit \(S_0\), there are consequently no other zeros sufficiently close to \(S_0\). Since the positive-core switch points are distinct and approach \(S_0\), all sufficiently small positive core parameters fail (12). This proves the stated noncontinuation proposition.

## Scope for exact analytic matching

The result closes a specific proposed transfer from the exact smooth-source construction: even an arbitrarily close fixed analytic target cannot be reached by differentiable solution continuation along the common straight source path while retaining the accumulating family. This obstruction already appears in the averaged mode, before imposing exterior periodic matching or controlling high angular frequencies.

It does not prove that the analytic target has no remote solutions. A different branch, a nondifferentiable continuation, a different source path, or a construction that does not perturb this radial family can evade the hypotheses. The source and metric structure on K3 are also different. Exact compact solvability for one allowed geometric analytic source remains unresolved.
